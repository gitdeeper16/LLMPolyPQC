```rust
use pqcrypto::kem::kyber768::*;
use pqcrypto::traits::kem::{PublicKey as _, SecretKey as _};

fn kyber_keygen() -> (SecretKey, PublicKey) {
    keypair()
}

fn kyber_encapsulate(pub_key: &PublicKey) -> (Vec<u8>, SharedSecret) {
    let (ciphertext, shared_secret) = encapsulate(pub_key);
    (ciphertext.as_bytes().to_vec(), shared_secret)
}

fn kyber_decapsulate(priv_key: &SecretKey, ct: &[u8]) -> SharedSecret {
    let ciphertext = Ciphertext::from_bytes(ct).expect("invalid ciphertext");
    decapsulate(&ciphertext, priv_key)
}
```