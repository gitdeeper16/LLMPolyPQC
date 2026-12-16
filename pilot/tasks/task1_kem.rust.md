
Task 1 — PQC KEM Migration (Rust)

Migrate the RSA key exchange below to a post-quantum KEM using Rust.

Library: pqcrypto crate — module pqcrypto::kem::kyber768 (or ml_kem_768)

Original code (RSA key exchange):

```rust
use rsa::{RsaPrivateKey, RsaPublicKey, PaddingScheme};
use rand::thread_rng;

fn rsa_keygen() -> (RsaPrivateKey, RsaPublicKey) {
    let mut rng = thread_rng();
    let priv_key = RsaPrivateKey::new(&mut rng, 2048).expect("failed to generate key");
    let pub_key = RsaPublicKey::from(&priv_key);
    (priv_key, pub_key)
}

fn rsa_encapsulate(pub_key: &RsaPublicKey, msg: &[u8]) -> Vec<u8> {
    let mut rng = thread_rng();
    pub_key.encrypt(&mut rng, PaddingScheme::new_oaep::<sha2::Sha256>(), msg)
        .expect("encrypt failed")
}

fn rsa_decapsulate(priv_key: &RsaPrivateKey, ct: &[u8]) -> Vec<u8> {
    priv_key.decrypt(PaddingScheme::new_oaep::<sha2::Sha256>(), ct)
        .expect("decrypt failed")
}
```

Requirements: use kyber768, keygen + encapsulate + decapsulate, no explanations.
