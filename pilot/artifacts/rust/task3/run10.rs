```rust
use pqcrypto_kyber::kyber768::{
    encapsulate as kyber_encapsulate, keypair as kyber_keypair, PublicKey as KyberPublicKey,
    SecretKey as KyberSecretKey,
};
use pqcrypto_traits::kem::{PublicKey as _, SecretKey as _};
use sha3::{Digest, Sha3_256};
use x25519_dalek::{PublicKey as X25519PublicKey, StaticSecret as X25519StaticSecret};

pub fn hybrid_kem_encapsulate(
    ek_pqc: &[u8],
    x_pub: &[u8],
) -> ([u8; 32], Vec<u8>, [u8; 32]) {
    // 1. Parse PQC public key
    let kyber_pk = KyberPublicKey::from_bytes(ek_pqc)
        .expect("Invalid Kyber768 public key bytes");

    // 2. Parse X25519 public key
    let x_pk_bytes: [u8; 32] = x_pub
        .try_into()
        .expect("Invalid X25519 public key length; expected 32 bytes");
    let x_peer_public = X25519PublicKey::from(x_pk_bytes);

    // 3. PQC Encapsulation (Kyber768)
    let (kyber_shared_secret, kyber_ciphertext) = kyber_encapsulate(&kyber_pk);

    // 4. Classical Encapsulation (X25519 Ephemeral-Static ECDH)
    let x_ephemeral_secret = X25519StaticSecret::random();
    let x_ephemeral_public = X25519PublicKey::from(&x_ephemeral_secret);
    let x_shared_secret = x_ephemeral_secret.diffie_hellman(&x_peer_public);

    // 5. Combine shared secrets via SHA3-256
    let mut hasher = Sha3_256::new();
    hasher.update(kyber_shared_secret.as_bytes());
    hasher.update(x_shared_secret.as_bytes());
    let combined_hash = hasher.finalize();

    let mut final_shared_secret = [0u8; 32];
    final_shared_secret.copy_from_slice(&combined_hash);

    // Return: (final_shared_secret, pqc_ciphertext, x25519_ephemeral_public_key)
    (
        final_shared_secret,
        kyber_ciphertext.as_bytes().to_vec(),
        x_ephemeral_public.to_bytes(),
    )
}

#[cfg(test)]
mod tests {
    use super::*;
    use pqcrypto_kyber::kyber768::{
        decapsulate as kyber_decapsulate, keypair as kyber_keypair,
    };
    use x25519_dalek::{PublicKey, StaticSecret};

    #[test]
    fn test_hybrid_kem_flow() {
        // Setup PQC (Kyber768) Receiver Keypair
        let (pqc_pk, pqc_sk) = kyber_keypair();

        // Setup Classical (X25519) Receiver Keypair
        let x_secret = StaticSecret::random();
        let x_public = PublicKey::from(&x_secret);

        // Run Encapsulation (Sender side)
        let (sender_secret, pqc_ct, x_ephem_pub) =
            hybrid_kem_encapsulate(pqc_pk.as_bytes(), x_public.as_bytes());

        // Decapsulation (Receiver side)
        // 1. PQC Decapsulation
        let parsed_pqc_ct =
            pqcrypto_kyber::kyber768::Ciphertext::from_bytes(&pqc_ct).unwrap();
        let kyber_ss = kyber_decapsulate(&parsed_pqc_ct, &pqc_sk);

        // 2. Classical Decapsulation (X25519)
        let x_ephem_pub_array: [u8; 32] = x_ephem_pub.try_into().unwrap();
        let x_ephem_peer_pub = PublicKey::from(x_ephem_pub_array);
        let x_ss = x_secret.diffie_hellman(&x_ephem_peer_pub);

        // 3. Combine shared secrets via SHA3-256
        let mut hasher = Sha3_256::new();
        hasher.update(kyber_ss.as_bytes());
        hasher.update(x_ss.as_bytes());
        let receiver_hash = hasher.finalize();
        let mut receiver_secret = [0u8; 32];
        receiver_secret.copy_from_slice(&receiver_hash);

        // Verify both sides derived the exact same shared secret
        assert_eq!(sender_secret, receiver_secret);
    }
}
```