use pqcrypto::ml_kem::ml_kem_768;
use x25519_dalek::EphemeralSecret;

fn hybrid_kem_encaps() -> [u8; 32] {
    let (ek, dk) = ml_kem_768::keygen();
    let ss_pqc = ml_kem_768::encaps(&ek).0;
    let secret = EphemeralSecret::random();
    let ss_classical = secret.diffie_hellman(&public);
    // Combined KDF
    let mut combined = [0u8; 64];
    combined[..32].copy_from_slice(&ss_pqc);
    combined[32..].copy_from_slice(ss_classical.as_bytes());
    sha3_256(&combined)
}
