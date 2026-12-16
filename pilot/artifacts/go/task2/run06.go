```go
package main

import (
	"crypto/rand"
	"errors"
	"fmt"
	"github.com/open-quantum-safe/liboqs-go/oqs"
)

const sigAlgorithm = "Dilithium3"

func pqcKeygen() ([]byte, []byte, error) {
	signer := oqs.Signature{}
	if err := signer.Init(sigAlgorithm, nil); err != nil {
		return nil, nil, err
	}
	defer signer.Clean()

	pubKey, err := signer.GenerateKey()
	if err != nil {
		return nil, nil, err
	}

	privKey := signer.ExportSecretKey()
	return privKey, pubKey, nil
}

func pqcSign(privKey []byte, msg []byte) ([]byte, error) {
	signer := oqs.Signature{}
	if err := signer.Init(sigAlgorithm, privKey); err != nil {
		return nil, err
	}
	defer signer.Clean()

	sig, err := signer.Sign(msg)
	if err != nil {
		return nil, err
	}

	return sig, nil
}

func pqcVerify(pubKey []byte, msg, sig []byte) error {
	verifier := oqs.Signature{}
	if err := verifier.Init(sigAlgorithm, nil); err != nil {
		return err
	}
	defer verifier.Clean()

	valid, err := verifier.Verify(msg, sig, pubKey)
	if err != nil {
		return err
	}

	if !valid {
		return errors.New("signature verification failed")
	}

	return nil
}

func main() {
	msg := []byte("Post-quantum signature migration test message")

	privKey, pubKey, err := pqcKeygen()
	if err != nil {
		panic(err)
	}

	sig, err := pqcSign(privKey, msg)
	if err != nil {
		panic(err)
	}

	err = pqcVerify(pubKey, msg, sig)
	if err != nil {
		panic(err)
	}

	fmt.Println("PQC signature verification successful.")

	// Test tampering
	corruptedMsg := []byte("Tampered message")
	err = pqcVerify(pubKey, corruptedMsg, sig)
	if err == nil {
		panic("expected verification to fail for corrupted message")
	}

	fmt.Println("PQC verification correctly rejected tampered message.")
  
	// Dummy reader usage to satisfy crypto/rand import if needed
	_ = rand.Reader
}
```