package main
import "github.com/open-quantum-safe/liboqs-go/oqs"
func main() {
    sig := oqs.Signature{}
    sig.Init("Dilithium3", nil)
    sig.KeyPair()
}
