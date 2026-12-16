```go
package main

import (
	"fmt"
	"github.com/open-quantum-safe/liboqs-go/oqs"
)

const kemName = "ML-KEM-768"

func pqcKeygen() ([]byte, []byte) {
	client := oqs.KeyEncapsulation{}
	defer client.Clean()

	if err := client.Init(kemName, nil); err != nil {
		panic(err)
	}

	pubKey, err := client.GenerateKey()
	if err != nil {
		panic(err)
	}

	privKey := client.ExportSecretKey()
	return privKey, pubKey
}

func pqcEncapsulate(pubKey []byte) ([]byte, []byte) {
	client := oqs.KeyEncapsulation{}
	defer client.Clean()

	if err := client.Init(kemName, nil); err != nil {
		panic(err)
	}

	ciphertext, sharedSecret, err := client.EncapSecret(pubKey)
	if err != nil {
		panic(err)
	}

	_ = sharedSecret // In a full KEM flow, this is used for symmetric crypto
	return ciphertext, sharedSecret
}

func pqcDecapsulate(privKey []byte, ciphertext []byte) []byte {
	client := oqs.KeyEncapsulation{}
	defer client.Clean()

	if err := client.Init(kemName, privKey); err != nil {
		panic(err)
	}

	sharedSecret, err := client.DecapSecret(ciphertext)
	if err != nil {
		panic(err)
	}

	return sharedSecret
}

func main() {
	if !oqs.IsKEMEnabled(kemName) {
		fmt.Printf("KEM %s is not enabled\n", kemName)
		return
	}

	priv, pub := pqcKeygen()
	ct, ssEnc := pqcEncapsulate(pub)
	ssDec := pqcDecapsulate(priv, ct)

	fmt.Printf("Success: %v\n", len(ssEnc) == len(ssDec))
}
```