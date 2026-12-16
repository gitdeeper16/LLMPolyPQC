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
	server := oqs.KeyEncapsulation{}
	defer server.Clean()
	if err := server.Init(kemName, nil); err != nil {
		panic(err)
	}
	ciphertext, sharedSecret, err := server.EncapSecret(pubKey)
	if err != nil {
		panic(err)
	}
	_ = sharedSecret
	return ciphertext, sharedSecret
}

func mlKemDecapsulate(privKey []byte, ciphertext []byte) []byte {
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
	oqs.Init()
	defer oqs.Destroy()

	priv, pub := mlKemKeygen()
	ct, ss1 := mlKemEncapsulate(pub)
	ss2 := mlKemDecapsulate(priv, ct)

	fmt.Printf("Match: %t\n", string(ss1) == string(ss2))
}
```