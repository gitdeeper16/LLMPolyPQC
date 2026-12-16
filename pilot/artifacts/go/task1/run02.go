```go
package main

import (
	"fmt"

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

	ciphertext, sharedSecret, err := client.EncapSecret(pubKey)
	if err != nil {
		panic(err)
	}
	// Return ciphertext as the "encapsulated message" and shared secret if needed
	_ = sharedSecret
	return ciphertext, sharedSecret
}

func mlKemDecapsulate(privKey []byte, ciphertext []byte) []byte {
	client := oqs.NewKeyEncapsulation(kemName)
	defer client.Clean()

	err := client.ImportSecretKey(privKey)
	if err != nil {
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

	fmt.Printf("Match: %v\n", string(ss1) == string(ss2))
}
```