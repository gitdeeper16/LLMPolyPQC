```rust
use pqcrypto::sign::dilithium3::*;
use pqcrypto::traits::sign::{PublicKey as _, SecretKey as _, SignedMessage, Signature as _};

fn pqc_keygen() -> (PublicKey, SecretKey) {
    keypair()
}

fn pqc_sign(priv_key: &SecretKey, msg: &[u8]) -> Vec<u8> {
    let signed_msg = sign(msg, priv_key);
    signed_msg.as_bytes().to_vec()
}

fn pqc_verify(pub_key: &PublicKey, msg: &[u8], sig_bytes: &[u8]) -> bool {
    let sig = match SignedMessage::from_bytes(sig_bytes) {
        Ok(s) => s,
        Err(_) => return false,
    };
    verify(pub_key, &sig).is_ok()
}
```