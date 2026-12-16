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
	signer := oqs.Sign{}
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
	signer := oqs.Sign{}
	if err := signer.Init(sigAlgorithm, privKey); err != nil {
		return nil, err
	}
	defer signer.Clean()

	signature, err := signer.Sign(msg)
	if err != nil {
		return nil, err
	}

	return signature, nil
}

func pqcVerify(pubKey []byte, msg, sig []byte) error {
	verifier := oqs.Sign{}
	if err := verifier.Init(sigAlgorithm, nil); err != nil {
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
	msg := []byte("Post-quantum signature migration test using Dilithium3")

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

	fmt.Println("PQC signature verification successful!")
}
```