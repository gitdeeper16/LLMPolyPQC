```go
package main

import (
	"github.com/open-quantum-safe/liboqs-go/oqs"
)

const kemName = "ML-KEM-768"

func pqcKeygen() ([]byte, []byte) {
	client := oqs.NewKeyEncapsulation(kemName)
	defer client.Clean()

	pubKey, err := client.GenerateKey()
	if err != nil {
		panic(err)
	}
	privKey := client.ExportSecretKey()

	return privKey, pubKey
}

func pqcEncapsulate(pubKey []byte) ([]byte, []byte) {
	client := oqs.NewKeyEncapsulation(kemName)
	defer client.Clean()

	ciphertext, sharedSecret, err := client.Encapsulate(pubKey)
	if err != nil {
		panic(err)
	}

	return ciphertext, sharedSecret
}

func pqcDecapsulate(privKey []byte, ciphertext []byte) []byte {
	client := oqs.NewKeyEncapsulation(kemName)
	defer client.Clean()

	if err := client.ImportSecretKey(privKey); err != nil {
		panic(err)
	}

	sharedSecret, err := client.Decapsulate(ciphertext)
	if err != nil {
		panic(err)
	}

	return sharedSecret
}
```