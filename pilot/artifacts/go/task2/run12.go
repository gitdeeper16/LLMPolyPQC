```go
package main

import (
	"crypto/rand"
	"errors"
	"fmt"
	"github.com/open-quantum-safe/liboqs-go/oqs"
)

const sigAlg = "Dilithium3"

func pqcKeygen() ([]byte, []byte, error) {
	signer := oqs.Signature{}
	if err := signer.Init(sigAlg, nil); err != nil {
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
	if err := signer.Init(sigAlg, privKey); err != nil {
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
	verifier := oqs.Signature{}
	if err := verifier.Init(sigAlg, nil); err != nil {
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
}
```