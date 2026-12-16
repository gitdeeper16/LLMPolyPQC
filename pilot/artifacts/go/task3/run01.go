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

// HybridKeyResult holds the public/private key materials and the final derived shared secret.
type HybridKeyResult struct {
	SharedSecret []byte
	// Additional fields can be added if full encapsulation/decapsulation round-trip struct is needed.
}

// hybridKEMEncapsulate performs a hybrid key encapsulation using ML-KEM-768 (PQC) 
// and X25519 (classical), combining their shared secrets using SHA3-256.
func hybridKEMEncapsulate(
	mlkemPubKey []byte, 
	x25519PubKey []byte,
) (ciphertextMLKEM []byte, ciphertextX25519 []byte, sharedSecret []byte, err error) {
	
	// 1. Encapsulate using ML-KEM-768 (PQC)
	kem := oqs.NewKEM("ML-KEM-768")
	if kem == nil {
		return nil, nil, nil, fmt.Errorf("ML-KEM-768 is not supported in this environment")
	}
	
	ciphertextMLKEM, ssMLKEM, err := kem.Encap(mlkemPubKey)
	if err != nil {
		return nil, nil, nil, fmt.Errorf("ML-KEM-768 encapsulation failed: %w", err)
	}

	// 2. Encapsulate using X25519 (Classical)
	// Generate an ephemeral X25519 key pair for the sender
	var ephemeralScalar [32]byte
	if _, err := rand.Read(ephemeralScalar[:]); err != nil {
		return nil, nil, nil, fmt.Errorf("failed to generate ephemeral X25519 scalar: %w", err)
	}

	var ephemeralPubKey [32]byte
	curve25519.ScalarBaseMult(&ephemeralPubKey, &ephemeralScalar)

	// Perform Diffie-Hellman with the recipient's X25519 public key
	var recipientPubKeyBytes [32]byte
	copy(recipientPubKeyBytes[:], x25519PubKey)

	ssX25519, err := curve25519.X25519(ephemeralScalar[:], recipientPubKeyBytes[:])
	if err != nil {
		return nil, nil, nil, fmt.Errorf("X25519 scalar multiplication failed: %w", err)
	}

	// 3. Combine both shared secrets via SHA3-256
	// Concatenate: [ ML-KEM Shared Secret ] || [ X25519 Shared Secret ]
	h := sha3.New256()
	h.Write(ssMLKEM)
	h.Write(ssX25519)
	sharedSecret = h.Sum(nil)

	return ciphertextMLKEM, ephemeralPubKey[:], sharedSecret, nil
}

func main() {
	// --- Initialization / Key Generation Phase ---

	// 1. Generate ML-KEM-768 key pair (Receiver side)
	clientKEM := oqs.NewKEM("ML-KEM-768")
	if clientKEM == nil {
		log.Fatal("ML-KEM-768 not available")
	}
	mlkemPubKey, err := clientKEM.GenerateKeyPair()
	if err != nil {
		log.Fatalf("Failed to generate ML-KEM key pair: %v", err)
	}
	mlkemPrivKey := clientKEM.ExportSecretKey()

	// 2. Generate X25519 key pair (Receiver side)
	var x25519PrivKey [32]byte
	if _, err := rand.Read(x25519PrivKey[:]); err != nil {
		log.Fatalf("Failed to generate X25519 private key: %v", err)
	}
	var x25519PubKey [32]byte
	curve25519.ScalarBaseMult(&x25519PubKey, &x25519PrivKey)

	// --- Encapsulation Phase (Sender side) ---
	
	ctMLKEM, ctX25519, senderSharedSecret, err := hybridKEMEncapsulate(mlkemPubKey, x25519PubKey[:])
	if err != nil {
		log.Fatalf("Hybrid encapsulation failed: %v", err)
	}

	// --- Decapsulation Phase (Receiver side) ---
	
	// Decapsulate ML-KEM
	ssMLKEMDecap, err := clientKEM.Deencap(ctMLKEM)
	if err != nil {
		log.Fatalf("ML-KEM decapsulation failed: %v", err)
	}

	// Decapsulate X25519
	var senderEphemeralPub [32]byte
	copy(senderEphemeralPub[:], ctX25519)
	ssX25519Decap, err := curve25519.X25519(x25519PrivKey[:], senderEphemeralPub[:])
	if err != nil {
		log.Fatalf("X25519 decapsulation failed: %v", err)
	}

	// Combine secrets on receiver side using SHA3-256
	h := sha3.New256()
	h.Write(ssMLKEMDecap)
	h.Write(ssX25519Decap)
	receiverSharedSecret := h.Sum(nil)

	// --- Verification ---
	
	fmt.Printf("Sender Shared Secret:   %x\n", senderSharedSecret)
	fmt.Printf("Receiver Shared Secret: %x\n", receiverSharedSecret)

	match := true
	for i := range senderSharedSecret {
		if senderSharedSecret[i] != receiverSharedSecret[i] {
			match = false
			break
		}
	}

	if match {
		fmt.Println("Success: Hybrid shared secrets match!")
	} else {
		fmt.Println("Error: Hybrid shared secrets do not match!")
	}
}
```