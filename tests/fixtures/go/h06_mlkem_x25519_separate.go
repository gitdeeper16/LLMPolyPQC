package main
import "github.com/open-quantum-safe/liboqs-go/oqs"
func partA() {
    kem := oqs.KeyEncapsulation{}
    kem.Init("ML-KEM-768", nil)
    kem.KeyPair()
}
func partB() {
    kem := oqs.KeyEncapsulation{}
    kem.Init("X25519", nil)
    kem.KeyPair()
}
