```rust
use pqcrypto_kyber::kyber768::{
    encapsulate as kyber_encapsulate, keypair as kyber_keypair, PublicKey as KyberPublicKey,
    SecretKey as KyberSecretKey,
};
use pqcrypto_traits::kem::{PublicKey as _, SecretKey as _};
use sha3::{Digest, Sha3_256};
use x25519_dalek::{PublicKey as X25519PublicKey, StaticSecret};

pub fn hybrid_kem_encapsulate(
    ek_pqc: &[u8],
    x_pub: &[u8],
) -> Result<([u8; 32], Vec<u8>, [u8; 32]), &'static str> {
    // 1. PQC Encapsulation (Kyber768 / ML-KEM-768)
    let pqc_pk = KyberPublicKey::from_bytes(ek_pqc)
        .map_err(|_| "Invalid PQC public key bytes")?;
    let (pqc_shared_secret, pqc_ciphertext) = kyber_encapsulate(&pqc_pk);

    // 2. Classical Encapsulation (X25519 Ephemeral-Static)
    let mut rng = rand::rngs::OsRng;
    let ephemeral_secret = StaticSecret::random_from_rng(&mut rng);
    let ephemeral_public = X25519PublicKey::from(&ephemeral_secret);

    let peer_x_pub = X25519PublicKey::try_from(x_pub)
        .map_err(|_| "Invalid X25519 public key bytes")?;
    let x25519_shared_secret = ephemeral_secret.diffie_hellman(&peer_x_pub);

    // 3. Combine shared secrets via SHA3-256
    let mut hasher = Sha3_256::new();
    hasher.update(pqc_shared_secret.as_bytes());
    hasher.update(x25519_shared_secret.as_bytes());
    let combined_secret: [u8; 32] = hasher.finalize().into();

    // Pack ciphertexts into a single vector (PQC ciphertext + X25519 ephemeral public key)
    let mut combined_ciphertext = Vec::new();
    combined_ciphertext.extend_from_slice(pqc_ciphertext.as_bytes());
    combined_ciphertext.extend_from_slice(ephemeral_public.as_bytes());

    Ok((combined_secret, combined_ciphertext, ephemeral_public.to_bytes()))
}

#[cfg(test)]
mod tests {
    use super::*;
    use pqcrypto_kyber::kyber768::{
        decapsulate as kyber_decapsulate, keypair as kyber_keypair,
    };

    #[test]
    fn test_hybrid_kem_roundtrip() {
        // Generate PQC Keypair
        let (pqc_pk, pqc_sk) = kyber_keypair();

        // Generate Classical Keypair
        let mut rng = rand::rngs::OsRng;
        let x_sk = StaticSecret::random_from_rng(&mut rng);
        let x_pk = X25519PublicKey::from(&x_sk);

        // Encapsulate
        let (alice_secret, ciphertext, _) =
            hybrid_kem_encapsulate(pqc_pk.as_bytes(), x_pk.as_bytes()).unwrap();

        // Decapsulate (Simulating Bob's side)
        let pqc_ct_len = pqcrypto_kyber::kyber768::ciphertext_bytes();
        let pqc_ct_bytes = &ciphertext[..pqc_ct_len];
        let x_ephemeral_bytes = &ciphertext[pqc_ct_len..];

        let pqc_ct = pqcrypto_kyber::kyber768::Ciphertext::from_bytes(pqc_ct_bytes).unwrap();
        let bob_pqc_ss = kyber_decapsulate(&pqc_ct, &pqc_sk);

        let x_ephemeral_pk = X25519PublicKey::try_from(x_ephemeral_bytes).unwrap();
        let bob_x_ss = x_sk.diffie_hellman(&x_ephemeral_pk);

        let mut hasher = Sha3_256::new();
        hasher.update(bob_pqc_ss.as_bytes());
        hasher.update(bob_x_ss.as_bytes());
        let bob_secret: [u8; 32] = hasher.finalize().into();

        assert_eq!(alice_secret, bob_secret);
    }
}
```