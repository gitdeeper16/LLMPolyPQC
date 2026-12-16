use pqcrypto::dilithium::dilithium3;
fn main() { dilithium3::keypair(); dilithium3::sign(b"msg"); }
