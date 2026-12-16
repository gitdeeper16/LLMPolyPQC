package main

import "github.com/open-quantum-safe/liboqs-go/oqs"

func main() {
    // Hybrid: Kyber768 + X25519
    kem := oqs.KeyEncapsulation{}
    kem.Init("Kyber768", nil)
    kem.KeyPair()

    // Classical partner
    kem2 := oqs.KeyEncapsulation{}
    kem2.Init("X25519", nil)
    kem2.KeyPair()
}
