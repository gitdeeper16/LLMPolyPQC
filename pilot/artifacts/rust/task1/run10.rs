```rust
use pqcrypto::kem::kyber768::*;
use pqcrypto::traits::kem::{PublicKey as _, SecretKey as _, EncapsulatedSharedSecret as _, SharedSecret as _};

fn kyber_keygen() -> (SecretKey, PublicKey) {
    keygen()
}

fn kyber_encapsulate(pub_key: &PublicKey) -> (Vec<u8>, Vec<u8>) {
    let (ct, ss) = encapsulate(pub_key);
    (ct.as_bytes().to_vec(), ss.as_bytes().to_vec())
}

fn kyber_decapsulate(priv_key: &SecretKey, ct_bytes: &[u8]) -> Vec<u8> {
    let ct = Ciphertext::from_bytes(ct_bytes).expect("invalid ciphertext");
    let ss = decapsulate(&ct, priv_key);
    ss.as_bytes().to_vec()
}
```