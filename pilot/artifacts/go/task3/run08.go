```go
package main

import (
	"crypto/rand"
	"fmt"
	"log"

	"github.com/open-quantum-safe/liboqs-go/oqs"
	"golang.org/x/crypto/sha3"
	"golang.org/x/crypto/curve25519"
)

// HybridKeyPair holds the public and private keys for both ML-KEM-768 and X25519.
type HybridKeyPair struct {
	PQCName       string
	PQCPublicKey  []byte
	PQCPrivateKey []byte
	X25519Public  []byte
	X25519Private []byte
}

// HybridCiphertext holds the encapsulated ciphertexts from both mechanisms.
type HybridCiphertext struct {
	PQCCiphertext   []byte
	X25519Ciphertext []byte
}

// GenerateHybridKeys generates key pairs for both ML-KEM-768 and X25519.
func GenerateHybridKeys(pqcAlg string) (*HybridKeyPair, error) {
	// 1. Generate PQC (ML-KEM-768) Key Pair
	kem := oqs.NewKEM(pqcAlg)
	if kem == nil {
		return nil, fmt.Errorf("PQC algorithm %s not supported or unavailable", pqcAlg)
	}

	pqcPubKey, err := kem.GenerateKeyPair()
	if err != nil {
		return nil, fmt.Errorf("failed to generate PQC key pair: %w", err)
	}
	pqcPrivKey := kem.ExportSecretKey()

	// 2. Generate X25519 Key Pair
	var xPriv [32]byte
	if _, err := rand.Read(xPriv[:]); err != nil {
		return nil, fmt.Errorf("failed to generate random bytes for X25519: %w", err)
	}

	var xPub [32]byte
	if err := curve25519.ScalarBaseMult(&xPub, &xPriv); err != nil {
		return nil, fmt.Errorf("failed to compute X25519 public key: %w", err)
	}

	return &HybridKeyPair{
		PQCName:       pqcAlg,
		PQCPublicKey:  pqcPubKey,
		PQCPrivateKey: pqcPrivKey,
		X25519Public:  xPub[:],
		X25519Private: xPriv[:],
	}, nil
}

// hybridKEMEncapsulate performs encapsulation for both ML-KEM-768 and X25519,
// returning the combined ciphertexts and the mutually derived shared secret.
func hybridKEMEncapsulate(pqcAlg string, pqcPubKey, x25519PubKey []byte) (*HybridCiphertext, []byte, error) {
	// 1. PQC Encapsulation (ML-KEM-768)
	clientKEM := oqs.NewKEM(pqcAlg)
	if clientKEM == nil {
		return nil, nil, fmt.Errorf("PQC algorithm %s not supported", pqcAlg)
	}

	pqcCiphertext, pqcSharedSecret, err := clientKEM.Encap(pqcPubKey)
	if err != nil {
		return nil, nil, fmt.Errorf("PQC encapsulation failed: %w", err)
	}

	// 2. Classical Encapsulation (X25519 ECDH)
	var ephemeralPriv [32]byte
	if _, err := rand.Read(ephemeralPriv[:]); err != nil {
		return nil, nil, fmt.Errorf("failed to generate ephemeral X25519 private key: %w", err)
	}

	var ephemeralPub [32]byte
	if err := curve25519.ScalarBaseMult(&ephemeralPub, &ephemeralPriv); err != nil {
		return nil, nil, fmt.Errorf("failed to compute ephemeral X25519 public key: %w", err)
	}

	var xPeerPub [32]byte
	copy(xPeerPub[:], x25519PubKey)

	x25519SharedSecret, err := curve25519.X25519(ephemeralPriv[:], xPeerPub[:])
	if err != nil {
		return nil, nil, fmt.Errorf("X25519 shared secret derivation failed: %w", err)
	}

	// 3. Combine shared secrets using SHA3-256 (Concatenate PQC SS || X25519 SS)
	hasher := sha3.New256()
	hasher.Write(pqcSharedSecret)
	hasher.Write(x25519SharedSecret)
	combinedSecret := hasher.Sum(nil)

	ciphertext := &HybridCiphertext{
		PQCCiphertext:    pqcCiphertext,
		X25519Ciphertext: ephemeralPub[:],
	}

	return ciphertext, combinedSecret, nil
}

// hybridKEMDecapsulate performs decapsulation on both sides to recover the shared secret.
func hybridKEMDecapsulate(pqcAlg string, keys *HybridKeyPair, ciphertext *HybridCiphertext) ([]byte, error) {
	// 1. PQC Decapsulation
	serverKEM := oqs.NewKEM(pqcAlg)
	if serverKEM == nil {
		return nil, fmt.Errorf("PQC algorithm %s not supported", pqcAlg)
	}

	pqcSharedSecret, err := serverKEM.Decap(ciphertext.PQCCiphertext, keys.PQCPrivateKey)
	if err != nil {
		return nil, fmt.Errorf("PQC decapsulation failed: %w", err)
	}

	// 2. Classical Decapsulation (X25519 ECDH)
	var xPriv [32]byte
	var xPeerPub [32]byte
	copy(xPriv[:], keys.X25519Private)
	copy(xPeerPub[:], ciphertext.X25519Ciphertext)

	x25519SharedSecret, err := curve25519.X25519(xPriv[:], xPeerPub[:])
	if err != nil {
		return nil, fmt.Errorf("X25519 decapsulation failed: %w", err)
	}

	// 3. Combine shared secrets using SHA3-256 (Concatenate PQC SS || X25519 SS)
	hasher := sha3.New256()
	hasher.Write(pqcSharedSecret)
	hasher.Write(x25519SharedSecret)
	combinedSecret := hasher.Sum(nil)

	return combinedSecret, nil
}

func main() {
	pqcAlg := "ML-KEM-768"

	// Step 1: Server generates hybrid key pair
	serverKeys, err := GenerateHybridKeys(pqcAlg)
	if err != nil {
		log.Fatalf("Key generation failed: %v", err)
	}
	fmt.Println("1. Hybrid key pairs generated successfully (ML-KEM-768 + X25519).")

	// Step 2: Client encapsulates using server's public keys
	ciphertext, clientSecret, err := hybridKEMEncapsulate(pqcAlg, serverKeys.PQCPublicKey, serverKeys.X25519Public)
	if err != nil {
		log.Fatalf("Encapsulation failed: %v", err)
	}
	fmt.Println("2. Client successfully performed hybridKEMEncapsulate.")

	// Step 3: Server decapsulates using its private keys and client's ciphertext
	serverSecret, err := hybridKEMDecapsulate(pqcAlg, serverKeys, ciphertext)
	if err != nil {
		log.Fatalf("Decapsulation failed: %v", err)
	}
	fmt.Println("3. Server successfully decapsulated the hybrid ciphertext.")

	// Step 4: Verify shared secrets match
	match := true
	if len(clientSecret) != len(serverSecret) {
		match = false
	} else {
		for i := range clientSecret {
			if clientSecret[i] != serverSecret[i] {
				match = false
				break
			}
		}
	}

	if match {
		fmt.Printf("Success! Shared secrets match.\nDerived Key (SHA3-256): %x\n", clientSecret)
	} else {
		log.Fatalf("Error: Shared secrets do not match!")
	}
}
```