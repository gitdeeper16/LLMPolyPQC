package main
import "github.com/open-quantum-safe/liboqs-go/oqs"
func main() {
    kem := oqs.KeyEncapsulation{}
    kem.Init("Kyber768", nil)
    kem.KeyPair()
}
