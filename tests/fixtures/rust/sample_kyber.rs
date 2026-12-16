use pqcrypto::kyber::kyber768;

fn main() {
    let (pk, sk) = kyber768::keypair();
    let (ct, ss) = kyber768::encapsulate(&pk);
    let ss2 = kyber768::decapsulate(&ct, &sk);
    assert_eq!(ss, ss2);
}
