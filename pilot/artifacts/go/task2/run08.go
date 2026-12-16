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

func pqcSign(privKey, msg []byte) ([]byte, error) {
	signer := oqs.Signature{}
	if err := signer.Init(sigAlg, privKey); err != nil {
		return nil, err
	}
	defer signer.Clean()

	sig, err := signer.Sign(msg)
	if err != nil {
		return nil, err
	}
	return sig, nil
}

func pqcVerify(pubKey, msg, sig []byte) error {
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
	priv, pub, err := pqcKeygen()
	if err != nil {
		panic(err)
	}

	msg := make([]byte, 32)
	rand.Read(msg)

	sig, err := pqcSign(priv, msg)
	if err != nil {
		panic(err)
	}

	err = pqcVerify(pub, msg, sig)
	if err != nil {
		panic(err)
	}

	fmt.Println("PQC signature verified successfully.")
}
```