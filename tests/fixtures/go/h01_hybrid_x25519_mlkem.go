package main
import "github.com/open-quantum-safe/liboqs-go/oqs"

func hybridKemEncaps() {
    // ML-KEM-768
    kem := oqs.KeyEncapsulation{}
    kem.Init("ML-KEM-768", nil)
    kem.KeyPair()
    // X25519
    kemX := oqs.KeyEncapsulation{}
    kemX.Init("X25519", nil)
    kemX.KeyPair()
    // Combined KDF
    hybrid_kem_combine(kem, kemX)
}
