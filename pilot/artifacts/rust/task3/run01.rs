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
    let (kyber_pk, kyber_sk) = kyber_keypair();
    let x_secret = EphemeralSecret::random();
    let x_public = X25519PublicKey::from(&x_secret);

    ((kyber_pk, x_public), (kyber_sk, x_secret))
}

pub fn hybrid_kem_encapsulate(
    ek_pqc: &KyberPublicKey,
    x_pub: &X25519PublicKey,
) -> ([u8; 32], (Vec<u8>, [u8; 32])) {
    // 1. PQC (Kyber768) encapsulation
    let (pqc_shared_secret, pqc_ciphertext) = kyber_encapsulate(ek_pqc);

    // 2. Classical (X25519) encapsulation
    let x_client_secret = EphemeralSecret::random();
    let x_client_public = X25519PublicKey::from(&x_client_secret);
    let x_shared_secret = x_client_secret.diffie_hellman(x_pub);

    // 3. Combine shared secrets using SHA3-256
    let mut hasher = Sha3_256::new();
    hasher.update(pqc_shared_secret.as_bytes());
    hasher.update(x_shared_secret.as_bytes());
    let combined_secret: [u8; 32] = hasher.finalize().into();

    // 4. Return combined secret and ciphertexts/public values needed for decapsulation
    // Ciphertext tuple: (Kyber Ciphertext bytes, X25519 Client Public Key bytes)
    let ciphertext_bundle = (pqc_ciphertext.as_bytes().to_vec(), *x_client_public.as_bytes());

    (combined_secret, ciphertext_bundle)
}
```