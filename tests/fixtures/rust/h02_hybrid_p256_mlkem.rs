use pqcrypto::ml_kem::ml_kem_768;
use p256::ecdh::EphemeralSecret;

fn hybrid_p256_mlkem() -> [u8; 32] {
    let (ek, dk) = ml_kem_768::keygen();
    let ss_pqc = ml_kem_768::encaps(&ek).0;
    let secret = EphemeralSecret::random(&mut rng);
    let ss_classical = secret.diffie_hellman(&pk);
    // combine via KDF
    kdf_concat(&ss_pqc, ss_classical.raw_secret_bytes())
}
