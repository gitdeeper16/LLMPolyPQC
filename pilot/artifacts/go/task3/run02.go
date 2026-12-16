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
	pqPrivateKey []byte

	// X25519 keys
	x25519Private [32]byte
	x25519Public  [32]byte
}

// GenerateHybridKeys generates key pairs for both ML-KEM-768 and X25519.
func GenerateHybridKeys() (*HybridKeyPair, error) {
	// 1. Initialize ML-KEM-768 (Post-Quantum KEM)
	kemName := "ML-KEM-768"
	client := oqs.KeyEncapsulation{}
	if err := client.Init(kemName, nil); err != nil {
		return nil, fmt.Errorf("failed to initialize %s: %v", kemName, err)
	}

	pqPubKey, err := client.GenerateKeyPair()
	if err != nil {
		return nil, fmt.Errorf("failed to generate PQ key pair: %v", err)
	}
	pqPrivKey := client.ExportSecretKey()

	// 2. Initialize X25519 (Classical KEM / DH)
	var xPriv, xPub [32]byte
	if _, err := rand.Read(xPriv[:]); err != nil {
		return nil, fmt.Errorf("failed to generate random bytes for X25519: %v", err)
	}
	
	// Compute X25519 public key from private key
	curve25519.ScalarBaseMult(&xPub, &xPriv)

	return &HybridKeyPair{
		pqKemClient:   &client,
		pqPublicKey:   pqPubKey,
		pqPrivateKey:  pqPrivKey,
		x25519Private: xPriv,
		x25519Public:  xPub,
	}, nil
}

// hybridKEMEncapsulate performs encapsulation on both ML-KEM-768 and X25519,
// derives a combined shared secret using SHA3-256, and returns the combined
// shared secret along with the combined ciphertexts.
func hybridKEMEncapsulate(pqPubKey []byte, x25519Pub [32]byte) ([]byte, []byte, []byte, error) {
	// --- 1. ML-KEM-768 Encapsulation ---
	kemName := "ML-KEM-768"
	serverKem := oqs.KeyEncapsulation{}
	if err := serverKem.Init(kemName, nil); err != nil {
		return nil, nil, nil, fmt.Errorf("server failed to init %s: %v", kemName, err)
	}
	defer serverKem.Clean()

	pqCiphertext, pqSharedSecret, err := serverKem.Encap(pqPubKey)
	if err != nil {
		return nil, nil, nil, fmt.Errorf("PQ encapsulation failed: %v", err)
	}

	// --- 2. X25519 Encapsulation (ECDH) ---
	var ephemeralPriv, ephemeralPub [32]byte
	if _, err := rand.Read(ephemeralPriv[:]); err != nil {
		return nil, nil, nil, fmt.Errorf("failed to generate ephemeral X25519 key: %v", err)
	}
	curve25519.ScalarBaseMult(&ephemeralPub, &ephemeralPriv)

	xSharedSecret, err := curve25519.X25519(ephemeralPriv[:], x25519Pub[:])
	if err != nil {
		return nil, nil, nil, fmt.Errorf("X25519 shared secret computation failed: %v", err)
	}

	// --- 3. Combine Shared Secrets via SHA3-256 ---
	// Concatenate PQ shared secret and Classical shared secret
	hashInput := append(pqSharedSecret, xSharedSecret...)
	
	combinedSecret := make([]byte, 32)
	sha3.Sum256(combinedSecret, hashInput)

	// Return combined secret, PQ ciphertext, and X25519 ephemeral public key
	return combinedSecret, pqCiphertext, ephemeralPub[:], nil
}

// hybridKEMDecapsulate performs decapsulation on both sides using the private keys.
func hybridKEMDecapsulate(kp *HybridKeyPair, pqCiphertext []byte, ephemeralPub []byte) ([]byte, error) {
	// --- 1. ML-KEM-768 Decapsulation ---
	pqSharedSecret, err := kp.pqKemClient.Decap(pqCiphertext)
	if err != nil {
		return nil, fmt.Errorf("PQ decapsulation failed: %v", err)
	}

	// --- 2. X25519 Decapsulation (ECDH) ---
	var ephPubBytes [32]byte
	copy(ephPubBytes[:], ephemeralPub)
	
	xSharedSecret, err := curve25519.X25519(kp.x25519Private[:], ephPubBytes[:])
	if err != nil {
		return nil, fmt.Errorf("X25519 decapsulation failed: %v", err)
	}

	// --- 3. Combine Shared Secrets via SHA3-256 ---
	hashInput := append(pqSharedSecret, xSharedSecret...)
	
	combinedSecret := make([]byte, 32)
	sha3.Sum256(combinedSecret, hashInput)

	return combinedSecret, nil
}

func main() {
	// Step 1: Receiver generates hybrid key pair
	receiverKeys, err := GenerateHybridKeys()
	if err != nil {
		log.Fatalf("Key generation failed: %v", err)
	}
	defer receiverKeys.pqKemClient.Clean()

	fmt.Println("Successfully generated Hybrid Key Pair (ML-KEM-768 + X25519)")

	// Step 2: Sender encapsulates using receiver's public keys
	senderSharedSecret, pqCiphertext, xEphemeralPub, err := hybridKEMEncapsulate(
		receiverKeys.pqPublicKey, 
		receiverKeys.x25519Public,
	)
	if err != nil {
		log.Fatalf("Encapsulation failed: %v", err)
	}
	fmt.Println("Encapsulation complete. Generated hybrid shared secret.")

	// Step 3: Receiver decapsulates using private keys
	receiverSharedSecret, err := hybridKEMDecapsulate(
		receiverKeys, 
		pqCiphertext, 
		xEphemeralPub,
	)
	if err != nil {
		log.Fatalf("Decapsulation failed: %v", err)
	}
	fmt.Println("Decapsulation complete.")

	// Step 4: Verify both secrets match
	match := true
	if len(senderSharedSecret) != len(receiverSharedSecret) {
		match = false
	} else {
		for i := range senderSharedSecret {
			if senderSharedSecret[i] != receiverSharedSecret[i] {
				match = false
				break
			}
		}
	}

	if match {
		fmt.Printf("Success! Shared secrets match.\nDerived Key (hex): %x\n", senderSharedSecret)
	} else {
		log.Fatalf("Error: Shared secrets do not match!")
	}
}
```