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
	pubKey, err := client.GenerateKeypair()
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
	ciphertext, sharedSecret, err := client.Encapsulate(pubKey)
	if err != nil {
		panic(err)
	}
	_ = sharedSecret
	return ciphertext
}

func mlKemDecapsulate(privKey []byte, ct []byte) []byte {
	client := oqs.KeyEncapsulation{}
	defer client.Clean()
	if err := client.Init(kemName, privKey); err != nil {
		panic(err)
	}
	sharedSecret, err := client.Decapsulate(ct)
	if err != nil {
		panic(err)
	}
	return sharedSecret
}

func main() {
	priv, pub := mlKemKeygen()
	ct := mlKemEncapsulate(pub)
	pt := mlKemDecapsulate(priv, ct)
	fmt.Printf("Success, shared secret length: %d\n", len(pt))
}
```