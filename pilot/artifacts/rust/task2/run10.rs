```rust
use pqcrypto::sign::dilithium3::{
    keypair, sign, verify, PublicKey, SecretKey, SignedMessage,
};

fn pqc_keygen() -> (PublicKey, SecretKey) {
    keypair()
}

fn pqc_sign(priv_key: &SecretKey, msg: &[u8]) -> SignedMessage {
    sign(msg, priv_key)
}

fn pqc_verify(pub_key: &PublicKey, msg: &[u8], signed_msg: &SignedMessage) -> bool {
    verify(signed_msg, pub_key).is_ok()
}
```