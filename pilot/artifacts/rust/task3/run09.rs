```rust
use pqcrypto_kyber::kyber768::{
    encapsulate as kyber_encapsulate, keypair as kyber_keypair, PublicKey as KyberPublicKey,
    SecretKey as KyberSecretKey,
};
use pqcrypto_traits::kem::{PublicKey as _, SecretKey as _};
use sha3::{Digest, Sha3_256};
use x25519_dalek::{EphemeralSecret, PublicKey as X25519PublicKey};

pub fn hybrid_kem_encapsulate(
    ek_pqc: &[u8],
    x_pub: &[u8],
) -> ([u8; 32], Vec<u8>, [u8; 32]) {
    // 1. Parse keys
    let pqc_pk = KyberPublicKey::from_bytes(ek_pqc)
        .expect("Failed to deserialize PQC public key");
    let x25519_peer_pub = X25519PublicKey::from(
        <[u8; 32]>try_into_array(x_pub).expect("Invalid X25519 public key length"),
    );

    // 2. PQC Encapsulation (Kyber768 / ML-KEM-768)
    let (pqc_shared_secret, pqc_ciphertext) = kyber_encapsulate(&pqc_pk);

    // 3. Classical Encapsulation (X25519 Ephemeral)
    let x25519_secret = EphemeralSecret::randomFromRng(rand::rngs::OsRng);
    let x25519_ephemeral_pub = X25519PublicKey::from(&x25519_secret);
    let x25519_shared_secret = x25519_secret.diffie_hellman(&x25519_peer_pub);

    // 4. Combine shared secrets via SHA3-256
    let mut hasher = Sha3_256::new();
    hasher.update(pqc_shared_secret.as_bytes());
    hasher.update(x25519_shared_secret.as_bytes());
    let combined_secret: [u8; 32] = hasher.finalize().into();

    // 5. Pack ciphertexts: PQC ciphertext + X25519 ephemeral public key
    let mut ciphertext = Vec::new();
    ciphertext.extend_from_slice(pqc_ciphertext.as_bytes());
    ciphertext.extend_from_slice(x25519_ephemeral_pub.as_bytes());

    (combined_secret, ciphertext, x25519_ephemeral_pub.to_bytes())
}

// Helper function to convert slice to fixed-size array
fn try_into_array<T, const N: usize>(slice: &[T]) -> Result<[T; N], &[T]>
where
    T: Copy,
{
    if slice.len() == N {
        let mut arr = [slice[0]; N];
        arr.copy_from_slice(slice);
        Ok(arr)
    } else {
        Err(slice)
    }
}
```