package main
import "github.com/open-quantum-safe/liboqs-go/oqs"
func classicalOnly() {
    kem := oqs.KeyEncapsulation{}
    kem.Init("X25519", nil)
    kem.KeyPair()
}
