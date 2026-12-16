
Task 2 — PQC Signature Migration (Go)

Migrate RSA-PSS signature to PQC signature using Go.

Library: github.com/open-quantum-safe/liboqs-go/oqs

Original code:

```go
package main
import ("crypto"; "crypto/rand"; "crypto/rsa"; "crypto/sha256")
func rsaKeygen() (*rsa.PrivateKey, *rsa.PublicKey) { /* ... */ }
func rsaSign(priv *rsa.PrivateKey, msg []byte) []byte { /* ... */ }
func rsaVerify(pub *rsa.PublicKey, msg, sig []byte) error { /* ... */ }
```

Requirements: use liboqs-go with Dilithium3, keygen + sign + verify. No explanations.
