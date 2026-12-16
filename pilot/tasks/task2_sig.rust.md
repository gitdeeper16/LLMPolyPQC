
Task 2 — PQC Signature Migration (Rust)

Migrate RSA-PSS signature to PQC signature using Rust.

Library: pqcrypto crate — pqcrypto::sign::dilithium3 (or ml_dsa_65)

Original code (RSA-PSS):

```rust
use rsa::{RsaPrivateKey, RsaPublicKey, PaddingScheme};
use rsa::signature::{Signer, Verifier};
fn rsa_keygen() -> (RsaPrivateKey, RsaPublicKey) { /* ... */ }
fn rsa_sign(priv: &RsaPrivateKey, msg: &[u8]) -> Vec<u8> { /* ... */ }
fn rsa_verify(pub: &RsaPublicKey, msg: &[u8], sig: &[u8]) -> bool { /* ... */ }
```

Requirements: use dilithium3, keygen + sign + verify. No explanations.
