```rust
use pqcrypto_kyber::kyber768::{
    encapsulate as kyber_encapsulate, keypair as kyber_keypair, PublicKey as KyberPublicKey,
    SecretKey as KyberSecretKey,
};
use pqcrypto_traits::kem::{Metadata, PublicKey as _, SecretKey as _};
use sha3::{Digest, Sha3_256};
use x25519_dalek::{EphemeralSecret, PublicKey as X25519PublicKey};

pub struct HybridCiphertext {
    pub pqc_ciphertext: Vec<u8>,
    pub x_ciphertext: [u8; 32],
}

pub fn hybrid_kem_generate_keys() -> (
    (KyberPublicKey, KyberSecretKey),
    (X25519PublicKey, EphemeralSecret),
) {
    let pqc_keys = kyber_keypair();
    let x_secret = EphemeralSecret::random_from_rng(rand::thread_rng());
    let x_public = X25519PublicKey::from(&x_secret);
    (pqc_keys, (x_public, x_secret))
}

pub fn hybrid_kem_encapsulate(
    ek_pqc: &KyberPublicKey,
    x_pub: &X25519PublicKey,
) -> ([u8; 32], HybridCiphertext) {
    // 1. PQC (Kyber768) encapsulation
    let (pqc_shared_secret, pqc_ct) = kyber_encapsulate(ek_pqc);

    // 2. Classical (X25519) encapsulation
    let x_client_secret = EphemeralSecret::random_from_rng(rand::thread_rng());
    let x_client_public = X25519PublicKey::from(&x_client_secret);
    let x_shared_secret = x_client_secret.diffie_hellman(x_pub);

    // 3. Combine shared secrets using SHA3-256
    let mut hasher = Sha3_256::new();
    hasher.update(pqc_shared_secret.as_bytes());
    hasher.update(x_shared_secret.as_bytes());
    let combined_key: [u8; 32] = hasher.finalize().into();

    let ciphertext = HybridCiphertext {
        pqc_ciphertext: pqc_ct.as_bytes().to_vec(),
        x_ciphertext: *x_client_public.as_bytes(),
    };

    (combined_key, ciphertext)
}
```