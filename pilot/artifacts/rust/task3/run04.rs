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
    let x_secret = EphemeralSecret::random_from_rng(rand::rngs::OsRng);
    let x_public = X25519PublicKey::from(&x_secret);

    ((kyber_pk, x_public), (kyber_sk, x_secret))
}

pub fn hybrid_kem_encapsulate(
    ek_pqc: &[u8],
    x_pub: &[u8],
) -> Result<([u8; 32], Vec<u8>), &'static str> {
    let kyber_pk = KyberPublicKey::from_bytes(ek_pqc)
        .map_err(|_| "Failed to parse Kyber public key")?;

    let x_pub_array: [u8; 32] = x_pub
        .try_into()
        .map_err(|_| "Invalid X25519 public key length")?;
    let x_peer_public = X25519PublicKey::from(x_pub_array);

    // PQC Encapsulation
    let (kyber_shared, kyber_ciphertext) = kyber_encapsulate(&kyber_pk);

    // Classical X25519 Encapsulation (Ephemeral-Static or Ephemeral-Ephemeral depending on usage)
    let x_ephemeral_secret = EphemeralSecret::random_from_rng(rand::rngs::OsRng);
    let x_ephemeral_public = X25519PublicKey::from(&x_ephemeral_secret);
    let x_shared = x_ephemeral_secret.diffie_hellman(&x_peer_public);

    // Combine shared secrets via SHA3-256
    let mut hasher = Sha3_256::new();
    hasher.update(kyber_shared.as_bytes());
    hasher.update(x_shared.as_bytes());
    let combined_secret: [u8; 32] = hasher.finalize().into();

    // Ciphertext contains both the Kyber ciphertext and the X25519 ephemeral public key
    let mut ciphertext = Vec::with_capacity(kyber_ciphertext.as_bytes().len() + 32);
    ciphertext.extend_from_slice(kyber_ciphertext.as_bytes());
    ciphertext.extend_from_slice(x_ephemeral_public.as_bytes());

    Ok((combined_secret, ciphertext))
}

pub fn hybrid_kem_decapsulate(
    sk_pqc: &KyberSecretKey,
    x_secret: EphemeralSecret,
    ciphertext: &[u8],
) -> Result<[u8; 32], &'static str> {
    let kyber_ct_len = pqcrypto_kyber::kyber768::ciphertext_bytes();
    if ciphertext.len() < kyber_ct_len + 32 {
        return Err("Ciphertext too short");
    }

    let kyber_ct_bytes = &ciphertext[..kyber_ct_len];
    let x_pub_bytes = &ciphertext[kyber_ct_len..kyber_ct_len + 32];

    let kyber_ct = pqcrypto_kyber::kyber768::CipherText::from_bytes(kyber_ct_bytes)
        .map_err(|_| "Failed to parse Kyber ciphertext")?;

    let x_peer_public = X25519PublicKey::try_from(x_pub_bytes)
        .map_err(|_| "Failed to parse X25519 ephemeral public key")?;

    let kyber_shared = pqcrypto_kyber::kyber768::decapsulate(&kyber_ct, sk_pqc);
    let x_shared = x_secret.diffie_hellman(&x_peer_public);

    let mut hasher = Sha3_256::new();
    hasher.update(kyber_shared.as_bytes());
    hasher.update(x_shared.as_bytes());
    let combined_secret: [u8; 32] = hasher.finalize().into();

    Ok(combined_secret)
}
```