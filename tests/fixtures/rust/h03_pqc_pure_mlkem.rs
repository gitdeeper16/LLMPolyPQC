use pqcrypto::ml_kem::ml_kem_768;
fn pure_pqc() { let (ek, dk) = ml_kem_768::keygen(); }
