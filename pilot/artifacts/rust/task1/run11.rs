```rust
use pqcrypto::kem::kyber768::*;
use pqcrypto::traits::kem::{PublicKey as _, SecretKey as _, EncapsulatedSharedSecret as _, DecapsulatedSharedSecret as _};

fn kyber_keygen() -> (PublicKey, SecretKey) {
    keygen()
}

fn kyber_encapsulate(pub_key: &PublicKey) -> (Vec<u8>, Vec<u8>) {
    let (ciphertext, shared_secret) = encapsulate(pub_key);
    (ciphertext.as_bytes().to_vec(), shared_secret.as_bytes().to_vec())
}

fn kyber_decapsulate(priv_key: &SecretKey, ct: &[u8]) -> Vec<u8> {
    let ciphertext = Ciphertext::from_bytes(ct).expect("invalid ciphertext");
    let shared_secret = decapsulate(&ciphertext, priv_key);
    shared_secret.as_bytes().to_vec()
}
```