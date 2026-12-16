```rust
use pqcrypto_kyber::kyber768::{
    encapsulate as kyber_encapsulate, keypair as kyber_keypair, PublicKey as KyberPublicKey,
    SecretKey as KyberSecretKey,
};
use pqcrypto_traits::kem::{Metadata, PublicKey as _, SecretKey as _};
use sha3::{Digest, Sha3_256};
use x25519_dalek::{PublicKey as X25519PublicKey, StaticSecret};

pub fn generate_hybrid_keypair() -> (
    (KyberPublicKey, KyberSecretKey),
    (X25519PublicKey, StaticSecret),
) {
    let pqc_kp = kyber_keypair();
    let x_secret = StaticSecret::random();
    let x_public = X25519PublicKey::from(&x_secret);
    (pqc_kp, (x_public, x_secret))
}

pub fn hybrid_kem_encapsulate(
    ek_pqc: &[u8],
    x_pub: &[u8; 32],
) -> ([u8; 32], Vec<u8>, [u8; 32]) {
    let kyber_pk = KyberPublicKey::from_bytes(ek_pqc)
        .expect("Invalid Kyber public key bytes");
    let (pqc_shared, pqc_ciphertext) = kyber_encapsulate(&kyber_pk);

    let ephemeral_secret = StaticSecret::random();
    let ephemeral_public = X25519PublicKey::from(&ephemeral_secret);
    let peer_public = X25519PublicKey::from(*x_pub);
    let x25519_shared = ephemeral_secret.diffie_hellman(&peer_public);

    let mut hasher = Sha3_256::new();
    hasher.update(pqc_shared.as_bytes());
    hasher.update(x25519_shared.as_bytes());
    let combined_secret: [u8; 32] = hasher.finalize().into();

    let mut ciphertext = Vec::new();
    ciphertext.extend_from_slice(pqc_ciphertext.as_bytes());
    ciphertext.extend_from_slice(ephemeral_public.as_bytes());

    (combined_secret, ciphertext, ephemeral_public.to_bytes())
}

pub fn hybrid_kem_decapsulate(
    dk_pqc: &KyberSecretKey,
    x_secret: &StaticSecret,
    ciphertext: &[u8],
) -> [u8; 32] {
    let pqc_len = pqcrypto_kyber::kyber768::ciphertext_bytes();
    let x25519_len = 32;

    assert_eq!(
        ciphertext.len(),
        pqc_len + x25519_len,
        "Invalid ciphertext length"
    );

    let pqc_ct_bytes = &ciphertext[..pqc_len];
    let x_pub_bytes = &ciphertext[pqc_len..];

    let pqc_ct = pqcrypto_kyber::kyber768::Ciphertext::from_bytes(pqc_ct_bytes)
        .expect("Invalid Kyber ciphertext");
    let pqc_shared = pqcrypto_kyber::kyber768::decapsulate(&pqc_ct, dk_pqc);

    let mut x_pub_array = [0u8; 32];
    x_pub_array.copy_from_slice(x_pub_bytes);
    let ephemeral_public = X25519PublicKey::from(x_pub_array);
    let x25519_shared = x_secret.diffie_hellman(&ephemeral_public);

    let mut hasher = Sha3_256::new();
    hasher.update(pqc_shared.as_bytes());
    hasher.update(x25519_shared.as_bytes());
    hasher.finalize().into()
}
```