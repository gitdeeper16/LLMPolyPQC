use pqcrypto::ml_kem::ml_kem_768;
use x25519_dalek::EphemeralSecret;
fn part_a() { let (ek, dk) = ml_kem_768::keygen(); }
fn part_b() { let s = EphemeralSecret::random(); }
