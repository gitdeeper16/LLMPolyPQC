```go
package main

import (
	"fmt"
	"github.com/open-quantum-safe/liboqs-go/oqs"
)

const kemName = "ML-KEM-768"

type PQCKeygenResult struct {
	PublicKey  []byte
	PrivateKey []byte
}

func pqcKeygen() (*PQCKeygenResult, error) {
	if !oqs.IsKEMEnabled(kemName) {
		return nil, fmt.Errorf("%s is not enabled", kemName)
	}

	client := oqs.KeyEncapsulation{}
	if err := client.Init(kemName, nil); err != nil {
		return nil, err
	}
	defer client.Clean()

	pubKey, err := client.GenerateKey()
	if err != nil {
		return nil, err
	}

	privKey := client.ExportSecretKey()

	return &PQCKeygenResult{
		PublicKey:  pubKey,
		PrivateKey: privKey,
	}, nil
}

func pqcEncapsulate(pubKey []byte) ([]byte, []byte, error) {
	client := oqs.KeyEncapsulation{}
	if err := client.Init(kemName, nil); err != nil {
		return nil, nil, err
	}
	defer client.Clean()

	ciphertext, sharedSecret, err := client.Encapsulate(pubKey)
	if err != nil {
		return nil, nil, err
	}

	return ciphertext, sharedSecret, nil
}

func pqcDecapsulate(privKey []byte, ciphertext []byte) ([]byte, error) {
	client := oqs.KeyEncapsulation{}
	if err := client.Init(kemName, privKey); err != nil {
		return nil, err
	}
	defer client.Clean()

	sharedSecret, err := client.Decapsulate(ciphertext)
	if err != nil {
		return nil, err
	}

	return sharedSecret, nil
}
```