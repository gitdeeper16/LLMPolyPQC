package main
import "github.com/open-quantum-safe/liboqs-go/oqs"

func hybridP256MLKEM() {
    kem := oqs.KeyEncapsulation{}
    kem.Init("ML-KEM-768", nil)
    kem.KeyPair()
    kemP := oqs.KeyEncapsulation{}
    kemP.Init("P-256", nil)
    kemP.KeyPair()
    hybrid_combine(kem, kemP)
}
