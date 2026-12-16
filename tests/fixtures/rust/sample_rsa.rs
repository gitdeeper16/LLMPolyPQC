use rsa::{RsaPrivateKey, RsaPublicKey};
fn main() {
    let mut rng = rand::thread_rng();
    let priv_key = RsaPrivateKey::new(&mut rng, 2048).unwrap();
}
