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
    // 1. PQC Encapsulation (Kyber768)
    let (pqc_shared_secret, pqc_ciphertext) = kyber_encapsulate(ek_pqc);

    // 2. Classical Encapsulation (X25519)
    let peer_x_pub = *x_pub;
    let x_secret = EphemeralSecret::random();
    let x_public = X25519PublicKey::from(&x_secret);
    let x_shared_secret = x_secret.diffie_hellman(&peer_x_pub);

    // 3. Combine shared secrets via SHA3-256
    let mut hasher = Sha3_256::new();
    hasher.update(pqc_shared_secret.as_bytes());
    hasher.update(x_shared_secret.as_bytes());
    let combined_key: [u8; 32] = hasher.finalize().into();

    // 4. Return combined shared secret and ciphertexts (PQC ciphertext, X25519 public key)
    (combined_key, (pqc_ciphertext.as_bytes().to_vec(), *x_public.as_bytes()))
}

pub fn hybrid_kem_decapsulate(
    sk_pqc: &KyberSecretKey,
    x_secret: EphemeralSecret,
    ciphertext: &(Vec<u8>, [u8; 32]),
) -> [u8; 32] {
    let (pqc_ct_bytes, x_pub_bytes) = ciphertext;

    // 1. PQC Decapsulation
    let pqc_ct = pqcrypto_kyber::kyber768::Ciphertext::from_bytes(pqc_ct_bytes)
        .expect("Invalid PQC ciphertext");
    let pqc_shared_secret = pqcrypto_kyber::kyber768::decapsulate(&pqc_ct, sk_pqc);

    // 2. Classical Decapsulation
    let x_pub = X25519PublicKey::from(*x_pub_bytes);
    let x_shared_secret = x_secret.diffie_hellman(&x_pub);

    // 3. Combine shared secrets via SHA3-256
    let mut hasher = Sha3_256::new();
    hasher.update(pqc_shared_secret.as_bytes());
    hasher.update(x_shared_secret.as_bytes());
    hasher.finalize().into()
}
```