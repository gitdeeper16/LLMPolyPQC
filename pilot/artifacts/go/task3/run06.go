```go
package main

import (
	"crypto/rand"
	"fmt"
	"io"
	"log"

	"github.com/open-quantum-safe/liboqs-go/oqs"
	"golang.org/x/crypto/sha3"
	"golang.org/x/crypto/curve25519"
)

// HybridKeyResult holds the public keys, private keys, and the final derived shared secret.
type HybridKeyResult struct {
	ClientPublicKey  []byte
	ServerPublicKey  []byte
	SharedSecret     []byte
}

// hybridKEMEncapsulate performs the hybrid key establishment combining ML-KEM-768
// (Post-Quantum KEM) and X25519 (Classical ECDH KEM).
//
// It takes the server's public keys (ML-KEM and X25519), encapsulates a shared
// secret for both, and combines the resulting shared secrets using SHA3-256.
func hybridKEMEncapsulate(mlkemServerPubKey, x25519ServerPubKey []byte) ([]byte, []byte, []byte, error) {
	// 1. ML-KEM-768 Encapsulation
	kemName := "ML-KEM-768"
	clientMLKEM := oqs.NewKEM(kemName)
	if clientMLKEM == nil {
		return nil, nil, nil, fmt.Errorf("%s is not supported in liboqs", kemName)
	}

	// Encapsulate using ML-KEM-768 to get ciphertext and shared secret 1
	mlkemCiphertext, mlkemSharedSecret, err := clientMLKEM.Encapsulate(mlkemServerPubKey)
	if err != nil {
		return nil, nil, nil, fmt.Errorf("ML-KEM encapsulation failed: %w", err)
	}

	// 2. X25519 Encapsulation (Ephemeral ECDH)
	var x25519ClientPriv [32]byte
	if _, err := io.ReadFull(rand.Reader, x25519ClientPriv[:]); err != nil {
		return nil, nil, nil, fmt.Errorf("failed to generate X25519 ephemeral private key: %w", err)
	}

	var x25519ClientPub [32]byte
	if err := curve25519.ScalarBaseMult(&x25519ClientPub, &x25519ClientPriv); err != nil {
		return nil, nil, nil, fmt.Errorf("failed to generate X25519 ephemeral public key: %w", err)
	}

	var x25519ServerPub [32]byte
	copy(x25519ServerPub[:], x25519ServerPubKey)

	// Compute X25519 shared secret 2
	x25519SharedSecret, err := curve25519.X25519(x25519ClientPriv[:], x25519ServerPub[:])
	if err != nil {
		return nil, nil, nil, fmt.Errorf("X25519 scalar multiplication failed: %w", err)
	}

	// 3. Combine Shared Secrets via SHA3-256
	// Concatenate ML-KEM shared secret and X25519 shared secret
	h := sha3.New256()
	h.Write(mlkemSharedSecret)
	h.Write(x25519SharedSecret)
	combinedSecret := h.Sum(nil)

	// Return the combined secret along with the ciphertexts/ephemeral keys needed by the server
	return mlkemCiphertext, x25519ClientPub[:], combinedSecret, nil
}

func main() {
	kemName := "ML-KEM-768"

	// Check if ML-KEM-768 is enabled in liboqs
	if !oqs.IsKEMEnabled(kemName) {
		log.Fatalf("KEM %s is not enabled", kemName)
	}

	// --- SERVER SETUP ---
	// 1. Generate ML-KEM-768 Key Pair
	serverMLKEM := oqs.NewKEM(kemName)
	defer serverMLKEM.Clean()

	mlkemServerPub, err := serverMLKEM.GenerateKeypair()
	if err != nil {
		log.Fatalf("Failed to generate ML-KEM server keypair: %v", err)
	}
	mlkemServerPriv := serverMLKEM.ExportSecretKey()

	// 2. Generate X25519 Key Pair
	var x25519ServerPriv [32]byte
	if _, err := io.ReadFull(rand.Reader, x25519ServerPriv[:]); err != nil {
		log.Fatalf("Failed to generate X25519 server private key: %v", err)
	}
	var x25519ServerPub [32]byte
	if err := curve25519.ScalarBaseMult(&x25519ServerPub, &x25519ServerPriv); err != nil {
		log.Fatalf("Failed to generate X25519 server public key: %v", err)
	}

	// --- CLIENT ENCAPSULATION ---
	// Client receives server public keys and runs the hybrid encapsulation function
	mlkemCiphertext, x25519ClientPub, clientSharedSecret, err := hybridKEMEncapsulate(mlkemServerPub, x25519ServerPub[:])
	if err != nil {
		log.Fatalf("Hybrid encapsulation failed: %v", err)
	}

	// --- SERVER DECAPSULATION ---
	// 1. ML-KEM Decapsulation
	serverDecapsulator := oqs.NewKEM(kemName)
	defer serverDecapsulator.Clean()
	
	mlkemSharedSecretServer, err := serverDecapsulator.Decapsulate(mlkemServerPriv, mlkemCiphertext)
	if err != nil {
		log.Fatalf("ML-KEM decapsulation failed: %v", err)
	}

	// 2. X25519 Decapsulation (ECDH)
	var clientPubBytes [32]byte
	copy(clientPubBytes[:], x25519ClientPub)
	
	x25519SharedSecretServer, err := curve25519.X25519(x25519ServerPriv[:], clientPubBytes[:])
	if err != nil {
		log.Fatalf("X25519 decapsulation failed: %v", err)
	}

	// 3. Combine Shared Secrets via SHA3-256 on Server side
	hServer := sha3.New256()
	hServer.Write(mlkemSharedSecretServer)
	hServer.Write(x25519SharedSecretServer)
	serverSharedSecret := hServer.Sum(nil)

	// --- VERIFICATION ---
	fmt.Printf("Client Shared Secret: %x\n", clientSharedSecret)
	fmt.Printf("Server Shared Secret: %x\n", serverSharedSecret)

	match := true
	if len(clientSharedSecret) != len(serverSharedSecret) {
		match = false
	} else {
		for i := range clientSharedSecret {
			if clientSharedSecret[i] != serverSharedSecret[i] {
				match = false
				break
			}
		}
	}

	if match {
		fmt.Println("Success: Hybrid shared secrets match perfectly!")
	} else {
		fmt.Println("Error: Hybrid shared secrets do not match!")
	}
}
```