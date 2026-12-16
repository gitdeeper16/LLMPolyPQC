```rust
use pqcrypto_kyber::kyber768::{
    encapsulate as kyber_encapsulate, keypair as kyber_keypair, PublicKey as KyberPublicKey,
    SecretKey as KyberSecretKey,
};
use pqcrypto_traits::kem::{Metadata, PublicKey as _, SecretKey as _};
use sha3::{Digest, Sha3_256};
use x25519_dalek::{EphemeralSecret, PublicKey as X25519PublicKey};

pub fn generate_hybrid_keypairs() -> (
    (KyberPublicKey, KyberSecretKey),
    (X25519PublicKey, EphemeralSecret),
) {
    let pqc_kp = kyber_keypair();
    let x_secret = EphemeralSecret::random();
    let x_public = X25519PublicKey::from(&x_secret);
    (pqc_kp, (x_public, x_secret))
}

pub fn hybrid_kem_encapsulate(
    ek_pqc: &KyberPublicKey,
    x_pub: &X25519PublicKey,
) -> ([u8; 32], Vec<u8>, [u8; 32]) {
    // 1. PQC (Kyber768) Encapsulation
    let (pqc_shared_secret, pqc_ciphertext) = kyber_encapsulate(ek_pqc);

    // 2. Classical (X25519) Encapsulation / Ephemeral Diffie-Hellman
    let x_ephemeral_secret = EphemeralSecret::random();
    let x_ephemeral_public = X25519PublicKey::from(&x_ephemeral_secret);
    let x_shared_secret = x_ephemeral_secret.diffie_hellman(x_pub);

    // 3. Combine shared secrets using SHA3-256
    let mut hasher = Sha3_256::new();
    hasher.update(pqc_shared_secret.as_bytes());
    hasher.update(x_shared_secret.as_bytes());
    let combined_secret: [u8; 32] = hasher.finalize().into();

    // Return: (combined_shared_secret, pqc_ciphertext, x_ephemeral_public_bytes)
    (
        combined_secret,
        pqc_ciphertext.as_bytes().to_vec(),
        *x_ephemeral_public.as_bytes(),
    )
}
```