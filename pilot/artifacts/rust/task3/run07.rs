```rust
use pqcrypto_kyber::kyber768::{
    encapsulate as kyber_encapsulate, keypair as kyber_keypair, PublicKey as KyberPublicKey,
    SecretKey as KyberSecretKey,
};
use pqcrypto_traits::kem::{Metadata, PublicKey as _, SecretKey as _};
use sha3::{Digest, Sha3_256};
use x25519_dalek::{EphemeralSecret, PublicKey as XPublicKey};

pub fn generate_hybrid_keypair() -> (
    (KyberPublicKey, KyberSecretKey),
    (XPublicKey, EphemeralSecret),
) {
    let pqc_kp = kyber_keypair();
    let x_secret = EphemeralSecret::random();
    let x_public = XPublicKey::from(&x_secret);
    (pqc_kp, (x_public, x_secret))
}

pub fn hybrid_kem_encapsulate(
    ek_pqc: &KyberPublicKey,
    x_pub: &XPublicKey,
) -> ([u8; 32], Vec<u8>, [u8; 32]) {
    let (pqc_shared, pqc_ciphertext) = kyber_encapsulate(ek_pqc);

    let x_secret = EphemeralSecret::random();
    let x_ephemeral_pub = XPublicKey::from(&x_secret);
    let x_shared = x_secret.diffie_hellman(x_pub);

    let mut hasher = Sha3_256::new();
    hasher.update(pqc_shared.as_bytes());
    hasher.update(x_shared.as_bytes());
    let combined_secret: [u8; 32] = hasher.finalize().into();

    let mut ciphertext = Vec::new();
    ciphertext.extend_from_slice(pqc_ciphertext.as_bytes());
    ciphertext.extend_from_slice(x_ephemeral_pub.as_bytes());

    (combined_secret, ciphertext, x_ephemeral_pub.to_bytes())
}
```