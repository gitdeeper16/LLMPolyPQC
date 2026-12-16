package main
import "github.com/open-quantum-safe/liboqs-go/oqs"
import "crypto/rsa"
func pqcKEMRsaSig() {
    kem := oqs.KeyEncapsulation{}
    kem.Init("ML-KEM-768", nil)
    rsa.GenerateKey(nil, 2048)
}
