use pqcrypto::kyber::kyber768;
use x25519_dalek::EphemeralSecret;
fn main() {
    kyber768::keypair();
    EphemeralSecret::random();
}
