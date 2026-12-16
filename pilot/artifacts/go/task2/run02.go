```go
package main

import (
	"crypto/rand"
	"errors"
	"fmt"

	"github.com/open-quantum-safe/liboqs-go/oqs"
)

const sigAlg = "Dilithium3"

type pqcPrivateKey struct {
	raw []byte
}

type pqcPublicKey struct {
	raw []byte
}

func pqcKeygen() (*pqcPrivateKey, *pqcPublicKey, error) {
	signer := oqs.Signature{}
	if err := signer.Init(sigAlg, nil); err != nil {
		return nil, nil, err
	}
	defer signer.Clean()

	pubKey, err := signer.GenerateKeyPair()
	if err != nil {
		return nil, nil, err
	}

	privKey := signer.ExportSecretKey()

	return &pqcPrivateKey{raw: privKey}, &pqcPublicKey{raw: pubKey}, nil
}

func pqcSign(priv *pqcPrivateKey, msg []byte) ([]byte, error) {
	signer := oqs.Signature{}
	if err := signer.Init(sigAlg, priv.raw); err != nil {
		return nil, err
	}
	defer signer.Clean()

	sig, err := signer.Sign(msg)
	if err != nil {
		return nil, err
	}

	return sig, nil
}

func pqcVerify(pub *pqcPublicKey, msg, sig []byte) error {
	verifier := oqs.Signature{}
	if err := verifier.Init(sigAlg, nil); err != nil {
		return err
	}
	defer verifier.Clean()

	isValid, err := verifier.Verify(msg, sig, pub.raw)
	if err != nil {
		return err
	}

	if !isValid {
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

	fmt.Println("PQC signature verification successful.")
}
```