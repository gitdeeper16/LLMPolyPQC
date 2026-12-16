```go
package main

import (
	"fmt"

	"github.com/open-quantum-safe/liboqs-go/oqs"
)

const kemName = "ML-KEM-768"

type PQCKeypair struct {
	PublicKey  []byte
	PrivateKey []byte
}

func pqcKeygen() (*PQCKeypair, error) {
	if !oqs.IsKEMEnabled(kemName) {
		return nil, fmt.Errorf("KEM %s not enabled", kemName)
	}

	client := oqs.NewKeyEncapsulation(kemName)
	defer client.Clean()

	pubKey, err := client.GenerateKey()
	if err != nil {
		return nil, err
	}

	privKey := client.ExportSecretKey()

	return &PQCKeypair{
		PublicKey:  pubKey,
		PrivateKey: privKey,
	}, nil
}

func pqcEncapsulate(pubKey []byte) ([]byte, []byte, error) {
	client := oqs.NewKeyEncapsulation(kemName)
	defer client.Clean()

	ciphertext, sharedSecret, err := client.Encapsulate(pubKey)
	if err != nil {
		return nil, nil, err
	}

	return ciphertext, sharedSecret, nil
}

func pqcDecapsulate(privKey []byte, ciphertext []byte) ([]byte, error) {
	client := oqs.NewKeyEncapsulation(kemName)
	defer client.Clean()

	if err := client.ImportSecretKey(privKey); err != nil {
		return nil, err
	}

	sharedSecret, err := client.Decapsulate(ciphertext)
	if err != nil {
		return nil, err
	}

	return sharedSecret, nil
}
```