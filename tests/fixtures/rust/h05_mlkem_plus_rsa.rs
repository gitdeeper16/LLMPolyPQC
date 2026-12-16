use pqcrypto::ml_kem::ml_kem_768;
use rsa::RsaPrivateKey;
fn pqc_kem_rsa_sig() {
    let (ek, dk) = ml_kem_768::keygen();
    let rsa_key = RsaPrivateKey::new(&mut rng, 2048);
}
