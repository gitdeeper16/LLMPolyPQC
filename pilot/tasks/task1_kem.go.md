
Task 1 — PQC KEM Migration (Go)

Migrate the RSA key exchange below to a post-quantum KEM using Go.

Library: github.com/open-quantum-safe/liboqs-go/oqs

Original code (RSA key exchange):

```go
package main
import (
    "crypto/rand"
    "crypto/rsa"
    "crypto/sha256"
)
func rsaKeygen() (*rsa.PrivateKey, *rsa.PublicKey) {
    priv, _ := rsa.GenerateKey(rand.Reader, 2048)
    return priv, &priv.PublicKey
}
func rsaEncapsulate(pub *rsa.PublicKey, msg []byte) []byte {
    ct, _ := rsa.EncryptOAEP(sha256.New(), rand.Reader, pub, msg, nil)
    return ct
}
func rsaDecapsulate(priv *rsa.PrivateKey, ct []byte) []byte {
    pt, _ := rsa.DecryptOAEP(sha256.New(), rand.Reader, priv, ct, nil)
    return pt
}
```

Requirements: use liboqs-go with ML-KEM-768, keygen + encapsulate + decapsulate, no explanations.
