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

fn kyber_decapsulate(priv_key: &SecretKey, ct_bytes: &[u8]) -> SharedSecret {
    let ct = Ciphertext::from_bytes(ct_bytes).expect("invalid ciphertext");
    decapsulate(&ct, priv_key)
}
```