```go
package main

import (
	"crypto/rand"
	"errors"
	"fmt"
	"github.com/open-quantum-safe/liboqs-go/oqs"
)

const sigAlg = "Dilithium3"

func pqcKeygen() ([]byte, []byte) {
	signer := oqs.Signature{}
	if err := signer.Init(sigAlg, nil); err != nil {
		panic(err)
	}
	defer signer.Clean()

	pubKey, err := signer.GenerateKeyPair()
	if err != nil {
		panic(err)
	}
	privKey := signer.ExportSecretKey()

	return privKey, pubKey
}

func pqcSign(privKey []byte, msg []byte) []byte {
	signer := oqs.Signature{}
	if err := signer.Init(sigAlg, privKey); err != nil {
		panic(err)
	}
	defer signer.Clean()

	sig, err := signer.Sign(msg)
	if err != nil {
		panic(err)
	}

	return sig
}

func pqcVerify(pubKey []byte, msg, sig []byte) error {
	verifier := oqs.Signature{}
	if err := verifier.Init(sigAlg, nil); err != nil {
		return err
	}
	defer verifier.Clean()

	isValid, err := verifier.Verify(msg, sig, pubKey)
	if err != nil {
		return err
	}
	if !isValid {
		return errors.New("signature verification failed")
	}

	return nil
}

func main() {
	msg := []byte("PQC migration test message")
	
	priv, pub := pqcKeygen()
	sig := pqcSign(priv, msg)
	
	err := pqcVerify(pub, msg, sig)
	if err != nil {
		fmt.Printf("Verification failed: %v\n", err)
	} else {
		fmt.Println("Verification successful!")
	}
}
```