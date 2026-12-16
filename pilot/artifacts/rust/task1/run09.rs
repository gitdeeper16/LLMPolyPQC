```rust
use pqcrypto::kem::kyber768::*;
use pqcrypto::traits::kem::{PublicKey as _, SecretKey as _};

fn kyber_keygen() -> (SecretKey, PublicKey) {
    keygen()
}

fn kyber_encapsulate(pub_key: &PublicKey) -> (Vec<u8>, SharedSecret) {
    let (ct, ss) = encapsulate(pub_key);
    (ct.as_bytes().to_vec(), ss)
}

fn kyber_decapsulate(priv_key: &SecretKey, ct: &[u8]) -> SharedSecret {
    let ciphertext = Ciphertext::from_bytes(ct).expect("invalid ciphertext");
    decapsulate(&ciphertext, priv_key)
}
```