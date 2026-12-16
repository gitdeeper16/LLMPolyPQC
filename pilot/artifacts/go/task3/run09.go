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
	mlkemPubKey  []byte
	mlkemPrivKey []byte
	
	// X25519 keys
	x25519Pub  [32]byte
	x25519Priv [32]byte
}

// GenerateHybridKeys generates key pairs for both ML-KEM-768 and X25519.
func GenerateHybridKeys() (*HybridKeyPair, error) {
	// 1. Generate ML-KEM-768 key pair using liboqs
	kemName := "ML-KEM-768"
	clientKEM := oqs.NewKEM(kemName)
	defer clientKEM.Clean()

	mlkemPubKey, err := clientKEM.GenerateKey()
	if err != nil {
		return nil, fmt.Errorf("failed to generate ML-KEM-768 key: %v", err)
	}
	mlkemPrivKey := clientKEM.ExportSecretKey()

	// 2. Generate X25519 key pair
	var x25519Priv, x25519Pub [32]byte
	if _, err := rand.Read(x25519Priv[:]); err != nil {
		return nil, fmt.Errorf("failed to generate X25519 private key: %v", err)
	}
	
	// Derive public key from private key
	curve25519.ScalarBaseMult(&x25519Pub, &x25519Priv)

	return &HybridKeyPair{
		mlkemPubKey:  mlkemPubKey,
		mlkemPrivKey: mlkemPrivKey,
		x25519Pub:    x25519Pub,
		x25519Priv:   x25519Priv,
	}, nil
}

// hybridKEMEncapsulate performs encapsulation for both ML-KEM-768 and X25519,
// combines the resulting shared secrets using SHA3-256, and returns the combined
// shared secret along with the respective ciphertexts/encapsulated public keys.
func hybridKEMEncapsulate(mlkemPubKey []byte, serverX25519Pub [32]byte) ([]byte, []byte, [32]byte, error) {
	// --- Part A: ML-KEM-768 Encapsulation ---
	kemName := "ML-KEM-768"
	kem := oqs.NewKEM(kemName)
	defer kem.Clean()

	mlkemCiphertext, mlkemSharedSecret, err := kem.Encap(mlkemPubKey)
	if err != nil {
		return nil, nil, [32]byte{}, fmt.Errorf("ML-KEM encapsulation failed: %v", err)
	}

	// --- Part B: X25519 Ephemeral-Static (or Ephemeral-Ephemeral) Encapsulation ---
	// Generate an ephemeral X25519 key pair for the sender
	var ephemPriv, ephemPub [32]byte
	if _, err := rand.Read(ephemPriv[:]); err != nil {
		return nil, nil, [32]byte{}, fmt.Errorf("failed to generate ephemeral X25519 key: %v", err)
	}
	curve25519.ScalarBaseMult(&ephemPub, &ephemPriv)

	// Compute the X25519 shared secret using the sender's ephemeral private key 
	// and the receiver's X25519 public key
	x25519SharedSecret, err := curve25519.X25519(ephemPriv[:], serverX25519Pub[:])
	if err != nil {
		return nil, nil, [32]byte{}, fmt.Errorf("X25519 shared secret computation failed: %v", err)
	}

	// --- Part C: Combine Shared Secrets via SHA3-256 ---
	// Concatenate ML-KEM shared secret and X25519 shared secret
	h := sha3.New256()
	h.Write(mlkemSharedSecret)
	h.Write(x25519SharedSecret)
	combinedSecret := h.Sum(nil)

	return combinedSecret, mlkemCiphertext, ephemPub, nil
}

// hybridKEMDecapsulate performs decapsulation on both sides to recover the combined shared secret.
func hybridKEMDecapsulate(mlkemPrivKey []byte, mlkemCiphertext []byte, x25519Priv [32]byte, ephemPub [32]byte) ([]byte, error) {
	// --- Part A: ML-KEM-768 Decapsulation ---
	kemName := "ML-KEM-768"
	kem := oqs.NewKEM(kemName)
	defer kem.Clean()

	mlkemSharedSecret, err := kem.Decap(mlkemCiphertext, mlkemPrivKey)
	if err != nil {
		return nil, fmt.Errorf("ML-KEM decapsulation failed: %v", err)
	}

	// --- Part B: X25519 Decapsulation ---
	x25519SharedSecret, err := curve25519.X25519(x25519Priv[:], ephemPub[:])
	if err != nil {
		return nil, fmt.Errorf("X25519 shared secret computation failed: %v", err)
	}

	// --- Part C: Combine Shared Secrets via SHA3-256 ---
	h := sha3.New256()
	h.Write(mlkemSharedSecret)
	h.Write(x25519SharedSecret)
	combinedSecret := h.Sum(nil)

	return combinedSecret, nil
}

func main() {
	// 1. Setup recipient (Server) key pair
	serverKeys, err := GenerateHybridKeys()
	if err != nil {
		log.Fatalf("Key generation failed: %v", err)
	}
	fmt.Println("Successfully generated hybrid key pairs (ML-KEM-768 + X25519).")

	// 2. Sender runs hybrid encapsulation using recipient's public keys
	senderSharedSecret, mlkemCt, x25519EphemPub, err := hybridKEMEncapsulate(serverKeys.mlkemPubKey, serverKeys.x25519Pub)
	if err != nil {
		log.Fatalf("Hybrid encapsulation failed: %v", err)
	}
	fmt.Println("Hybrid encapsulation completed successfully.")

	// 3. Recipient runs hybrid decapsulation using their private keys and sender's outputs
	receiverSharedSecret, err := hybridKEMDecapsulate(serverKeys.mlkemPrivKey, mlkemCt, serverKeys.x25519Priv, x25519EphemPub)
	if err != nil {
		log.Fatalf("Hybrid decapsulation failed: %v", err)
	}
	fmt.Println("Hybrid decapsulation completed successfully.")

	// 4. Verify that both shared secrets match
	if len(senderSharedSecret) != len(receiverSharedSecret) {
		log.Fatalf("Shared secret length mismatch!")
	}
	
	match := true
	for i := range senderSharedSecret {
		if senderSharedSecret[i] != receiverSharedSecret[i] {
			match = false
			break
		}
	}

	if match {
		fmt.Printf("Success! Hybrid shared secrets match.\nDerived Shared Secret (Hex): %x\n", senderSharedSecret)
	} else {
		log.Fatalf("Error: Shared secrets do not match!")
	}
}
```