```rust
use pqcrypto_kyber::kyber768::{
    encapsulate as kyber_encapsulate, keypair as kyber_keypair, PublicKey as KyberPublicKey,
    SecretKey as KyberSecretKey,
};
use pqcrypto_traits::kem::{Metadata, PublicKey as _, SecretKey as _};
use sha3::{Digest, Sha3_256};
use x25519_dalek::{EphemeralSecret, PublicKey as X25519PublicKey};

pub fn generate_hybrid_keypair() -> (
    (KyberPublicKey, X25519PublicKey),
    (KyberSecretKey, EphemeralSecret),
) {
    // Generate PQC (Kyber768 / ML-KEM-768) keypair
    let (kyber_pk, kyber_sk) = kyber_keypair();

    // Generate Classical (X25519) keypair
    let x_secret = EphemeralSecret::random_from_rng(rand::thread_rng());
    let x_public = X25519PublicKey::from(&x_secret);

    ((kyber_pk, x_public), (kyber_sk, x_secret))
}

pub fn hybrid_kem_encapsulate(
    ek_pqc: &KyberPublicKey,
    x_pub: &X25519PublicKey,
) -> ([u8; 32], (Vec<u8>, [u8; 32])) {
    // 1. PQC Encapsulation
    let (kyber_ss, kyber_ct) = kyber_encapsulate(ek_pqc);

    // 2. Classical (X25519) Encapsulation
    let x_ephemeral_secret = EphemeralSecret::random_from_rng(rand::thread_rng());
    let x_ephemeral_public = X25519PublicKey::from(&x_ephemeral_secret);
    let x_shared_secret = x_ephemeral_secret.diffie_hellman(x_pub);

    // 3. Combine shared secrets via SHA3-256
    let mut hasher = Sha3_256::new();
    hasher.update(kyber_ss.as_bytes());
    hasher.update(x_shared_secret.as_bytes());
    let result = hasher.finalize();

    let mut hybrid_shared_secret = [0u8; 32];
    hybrid_shared_secret.copy_from_slice(&result);

    // Return the final 32-byte shared secret, and the ciphertexts/public values needed by the receiver:
    // (Kyber Ciphertext, X25519 Ephemeral Public Key bytes)
    (
        hybrid_shared_secret,
        (kyber_ct.as_bytes().to_vec(), x_ephemeral_public.to_bytes()),
    )
}

pub fn hybrid_kem_decapsulate(
    sk_pqc: &KyberSecretKey,
    x_secret: EphemeralSecret,
    kyber_ct_bytes: &[u8],
    x_ephemeral_pub_bytes: &[u8],
) -> Result<[u8; 32], &'static str> {
    let kyber_ct = pqcrypto_kyber::kyber768::Ciphertext::from_bytes(kyber_ct_bytes)
        .map_err(|_| "Invalid Kyber ciphertext")?;

    let kyber_ss = pqcrypto_kyber::kyber768::decapsulate(&kyber_ct, sk_pqc);

    let x_ephemeral_pub = X25519PublicKey::from(*x_ephemeral_pub_bytes);
    let x_shared_secret = x_secret.diffie_hellman(&x_ephemeral_pub);

    let mut hasher = Sha3_256::new();
    hasher.update(kyber_ss.as_bytes());
    hasher.update(x_shared_secret.as_bytes());
    let result = hasher.finalize();

    let mut hybrid_shared_secret = [0u8; 32];
    hybrid_shared_secret.copy_from_slice(&result);

    Ok(hybrid_shared_secret)
}
```