```go
package main

import (
	"github.com/open-quantum-safe/liboqs-go/oqs"
)

const kemName = "ML-KEM-768"

func mlKemKeygen() ([]byte, []byte) {
	client := oqs.NewKeyEncapsulation(kemName)
	defer client.Clean()

	pubKey, err := client.GenerateKey()
	if err != nil {
		panic(err)
	}
	privKey := client.ExportSecretKey()

	return privKey, pubKey
}

func mlKemEncapsulate(pubKey []byte) ([]byte, []byte) {
	client := oqs.NewKeyEncapsulation(kemName)
	defer client.Clean()

	ciphertext, sharedSecret, err := client.Encapsulate(pubKey)
	if err != nil {
		panic(err)
	}

	return ciphertext, sharedSecret
}

func mlKemDecapsulate(privKey []byte, ciphertext []byte) []byte {
	client := oqs.NewKeyEncapsulation(kemName)
	defer client.Clean()

	err := client.ImportSecretKey(privKey)
	if err != nil {
		panic(err)
	}

	sharedSecret, err := client.Decapsulate(ciphertext)
	if err != nil {
		panic(err)
	}

	return sharedSecret
}
```