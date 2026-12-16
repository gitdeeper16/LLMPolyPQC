package main
import "github.com/open-quantum-safe/liboqs-go/oqs"
func purePQC() {
    kem := oqs.KeyEncapsulation{}
    kem.Init("ML-KEM-768", nil)
    kem.KeyPair()
}
