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
	// ML-KEM-768 keys
	pqKemClient *oqs.KeyEncapsulation
	pqPublicKey []byte
	pqSecretKey []byte

	// X25519 keys
	xPrivate [32]byte
	xPublic  [32]byte
}

// GenerateHybridKeys generates key pairs for both ML-KEM-768 and X25519.
func GenerateHybridKeys() (*HybridKeyPair, error) {
	// 1. Initialize ML-KEM-768 (Post-Quantum KEM)
	pqKem := oqs.KeyEncapsulation{}
	if err := pqKem.Init("ML-KEM-768", nil); err != nil {
		return nil, fmt.Errorf("failed to initialize ML-KEM-768: %w", err)
	}

	pqPublicKey, err := pqKem.GenerateKeyPair()
	if err != nil {
		pqKem.Clean()
		return nil, fmt.Errorf("failed to generate ML-KEM-768 keypair: %w", err)
	}
	pqSecretKey := pqKem.ExportSecretKey()

	// 2. Initialize X25519 (Classical KEM via ECDH)
	var xPriv, xPub [32]byte
	if _, err := rand.Read(xPriv[:]); err != nil {
		pqKem.Clean()
		return nil, fmt.Errorf("failed to generate random bytes for X25519: %w", err)
	}
	
	// Scalar mult with base point yields the X25519 public key
	if err := curve25519.ScalarBaseMult(&xPub, &xPriv); err != nil {
		pqKem.Clean()
		return nil, fmt.Errorf("failed to compute X25519 public key: %w", err)
	}

	return &HybridKeyPair{
		pqKemClient: &pqKem,
		pqPublicKey: pqPublicKey,
		pqSecretKey: pqSecretKey,
		xPrivate:    xPriv,
		xPublic:     xPub,
	}, nil
}

// Clean securely frees unmanaged memory used by liboqs.
func (kp *HybridKeyPair) Clean() {
	if kp.pqKemClient != nil {
		kp.pqKemClient.Clean()
	}
}

// hybridKEMEncapsulate performs the encapsulation on the sender side,
// generating ciphertexts and shared secrets for both ML-KEM-768 and X25519,
// and combines them using SHA3-256 to derive the final hybrid shared secret.
func hybridKEMEncapsulate(pqPubKey []byte, xServerPublic [32]byte) (pqCiphertext []byte, xClientPublic []byte, hybridSecret []byte, err error) {
	// 1. PQC Encapsulation (ML-KEM-768)
	pqKemServer := oqs.KeyEncapsulation{}
	if err := pqKemServer.Init("ML-KEM-768", nil); err != nil {
		return nil, nil, nil, fmt.Errorf("server failed to init ML-KEM-768: %w", err)
	}
	defer pqKemServer.Clean()

	pqCiphertext, pqSharedSecret, err := pqKemServer.Encap(pqPubKey)
	if err != nil {
		return nil, nil, nil, fmt.Errorf("ML-KEM-768 encapsulation failed: %w", err)
	}

	// 2. Classical Encapsulation (X25519 Ephemeral-Static ECDH)
	var xEphemeralPriv, xEphemeralPub [32]byte
	if _, err := rand.Read(xEphemeralPriv[:]); err != nil {
		return nil, nil, nil, fmt.Errorf("failed to generate X25519 ephemeral private key: %w", err)
	}

	if err := curve25519.ScalarBaseMult(&xEphemeralPub, &xEphemeralPriv); err != nil {
		return nil, nil, nil, fmt.Errorf("failed to compute X25519 ephemeral public key: %w", err)
	}

	xSharedSecret, err := curve25519.X25519(xEphemeralPriv[:], xServerPublic[:])
	if err != nil {
		return nil, nil, nil, fmt.Errorf("X25519 shared secret computation failed: %w", err)
	}

	// 3. Combine both shared secrets using SHA3-256 (KDF)
	hasher := sha3.New256()
	hasher.Write(pqSharedSecret)
	hasher.Write(xSharedSecret)
	hybridSecret = hasher.Sum(nil)

	return pqCiphertext, xEphemeralPub[:], hybridSecret, nil
}

// hybridKEMDecapsulate performs decapsulation on the receiver side using the private keys.
func hybridKEMDecapsulate(kp *HybridKeyPair, pqCiphertext []byte, xClientPublic []byte) ([]byte, error) {
	// 1. PQC Decapsulation (ML-KEM-768)
	pqSharedSecret, err := kp.pqKemClient.Decap(pqCiphertext)
	if err != nil {
		return nil, fmt.Errorf("ML-KEM-768 decapsulation failed: %w", err)
	}

	// 2. Classical Decapsulation (X25519 Static-Ephemeral ECDH)
	var xClientPubArr [32]byte
	copy(xClientPubArr[:], xClientPublic)

	xSharedSecret, err := curve25519.X25519(kp.xPrivate[:], xClientPubArr[:])
	if err != nil {
		return nil, fmt.Errorf("X25519 shared secret decapsulation failed: %w", err)
	}

	// 3. Combine both shared secrets using SHA3-256 (KDF)
	hasher := sha3.New256()
	hasher.Write(pqSharedSecret)
	hasher.Write(xSharedSecret)
	hybridSecret := hasher.Sum(nil)

	return hybridSecret, nil
}

func main() {
	// Step 1: Receiver generates hybrid key pair
	receiverKeys, err := GenerateHybridKeys()
	if err != nil {
		log.Fatalf("Key generation failed: %v", err)
	}
	defer receiverKeys.Clean()

	fmt.Println("Successfully generated Hybrid Key Pair (ML-KEM-768 + X25519).")

	// Step 2: Sender encapsulates using receiver's public keys via hybridKEMEncapsulate
	pqCt, xClientPub, senderSecret, err := hybridKEMEncapsulate(receiverKeys.pqPublicKey, receiverKeys.xPublic)
	if err != nil {
		log.Fatalf("Encapsulation failed: %v", err)
	}

	fmt.Println("Encapsulation completed successfully.")

	// Step 3: Receiver decapsulates using private keys
	receiverSecret, err := hybridKEMDecapsulate(receiverKeys, pqCt, xClientPub)
	if err != nil {
		log.Fatalf("Decapsulation failed: %v", err)
	}

	fmt.Println("Decapsulation completed successfully.")

	// Step 4: Verify that both shared secrets match
	if len(senderSecret) != len(receiverSecret) {
		log.Fatalf("Shared secrets length mismatch!")
	}

	match := true
	for i := range senderSecret {
		if senderSecret[i] != receiverSecret[i] {
			match = false
			break
		}
	}

	if match {
		fmt.Printf("SUCCESS: Hybrid shared secrets match!\nDerived Key: %x\n", senderSecret)
	} else {
		log.Fatalf("FAILURE: Hybrid shared secrets do not match.")
	}
}
```