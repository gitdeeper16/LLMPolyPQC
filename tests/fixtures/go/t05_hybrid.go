package main
import "github.com/open-quantum-safe/liboqs-go/oqs"
func main() {
    oqs.KeyEncapsulation{}.Init("Kyber768", nil)
    oqs.KeyEncapsulation{}.Init("X25519", nil)
}
