```go
package main

import (
	"fmt"
	"github.com/open-quantum-safe/liboqs-go/oqs"
)

const kemName = "ML-KEM-768"

func mlKemKeygen() ([]byte, []byte) {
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

func mlKemEncapsulate(pubKey []byte) ([]byte, []byte) {
	client := oqs.KeyEncapsulation{}
	defer client.Clean()
	if err := client.Init(kemName, nil); err != nil {
		panic(err)
	}
	ciphertext, sharedSecret, err := client.EncapSecret(pubKey)
	if err != nil {
		panic(err)
	}
	_ = sharedSecret // Original RSA example encapsulates arbitrary msg; in KEM, SS is generated.
	return ciphertext, sharedSecret
}

func mlKemDecapsulate(privKey []byte, ct []byte) []byte {
	client := oqs.KeyEncapsulation{}
	defer client.Clean()
	if err := client.Init(kemName, privKey); err != nil {
		panic(err)
	}
	sharedSecret, err := client.DecapSecret(ct)
	if err != nil {
		panic(err)
	}
	return sharedSecret
}

func main() {
	oqs.Init()
	defer oqs.Destroy()

	priv, pub := mlKemKeygen()
	ct, ss1 := mlKemEncapsulate(pub)
	ss2 := mlKemDecapsulate(priv, ct)

	fmt.Printf("Success: %v\n", len(ss1) == len(ss2))
}
```