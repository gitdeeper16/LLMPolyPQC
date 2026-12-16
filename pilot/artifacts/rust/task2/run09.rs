```rust
use pqcrypto::sign::dilithium3::{
    keygen, sign, verify, PublicKey, SecretKey, SignedMessage,
};

fn pqc_keygen() -> (PublicKey, SecretKey) {
    keygen()
}

fn pqc_sign(priv_key: &SecretKey, msg: &[u8]) -> SignedMessage {
    sign(msg, priv_key)
}

fn pqc_verify(pub_key: &PublicKey, msg: &[u8], sig: &SignedMessage) -> bool {
    verify(sig, pub_key).is_ok()
}
```