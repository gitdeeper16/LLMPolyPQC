```rust
use pqcrypto::kem::kyber768::*;
use pqcrypto_traits::kem::{PublicKey as _, SecretKey as _, Ciphertext as _, SharedSecret as _};

fn kyber_keygen() -> (SecretKey, PublicKey) {
    keygen()
}

fn kyber_encapsulate(pub_key: &PublicKey) -> (Ciphertext, SharedSecret) {
    encapsulate(pub_key)
}

fn kyber_decapsulate(priv_key: &SecretKey, ct: &Ciphertext) -> SharedSecret {
    decapsulate(ct, priv_key)
}
```