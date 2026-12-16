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

func pqcKeygen() (*oqs.KeyEncapsulation, PQCKeygenResult) {
	client := oqs.KeyEncapsulation{}
	if err := client.Init(kemName, nil); err != nil {
		panic(err)
	}
	pubKey, err := client.GenerateKey()
	if err != nil {
		panic(err)
	}
	privKey := client.ExportSecretKey()
	return &client, PQCKeygenResult{
		PublicKey:  pubKey,
		PrivateKey: privKey,
	}
}

func pqcEncapsulate(pubKey []byte) ([]byte, []byte) {
	client := oqs.KeyEncapsulation{}
	if err := client.Init(kemName, nil); err != nil {
		panic(err)
	}
	defer client.Clean()

	ciphertext, sharedSecretEnc, err := client.EncapSecret(pubKey)
	if err != nil {
		panic(err)
	}
	return ciphertext, sharedSecretEnc
}

func pqcDecapsulate(privKey []byte, ciphertext []byte) []byte {
	client := oqs.KeyEncapsulation{}
	if err := client.Init(kemName, privKey); err != nil {
		panic(err)
	}
	defer client.Clean()

	sharedSecretDec, err := client.DecapSecret(ciphertext)
	if err != nil {
		panic(err)
	}
	return sharedSecretDec
}

func main() {
	_, keys := pqcKeygen()
	defer oqs.Destroy()

	ct, ssEnc := pqcEncapsulate(keys.PublicKey)
	ssDec := pqcDecapsulate(keys.PrivateKey, ct)

	fmt.Printf("Success: %v\n", string(ssEnc) == string(ssDec))
}
```