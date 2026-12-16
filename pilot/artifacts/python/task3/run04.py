```python
import os
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import hashes
from kyber_py.ml_kem import ML_KEM_768


def generate_hybrid_keypair():
    """Generates both PQC (ML-KEM-768) and classical (X25519) key pairs.

    Returns:
        tuple: (pk_pqc, sk_pqc, x_pub, x_priv)
    """
    # Generate ML-KEM-768 key pair
    pk_pqc, sk_pqc = ML_KEM_768.keygen()

    # Generate X25519 key pair
    x_priv = x25519.X25519PrivateKey.generate()
    x_pub = x_priv.public_key()

    return pk_pqc, sk_pqc, x_pub, x_priv


def hybrid_kem_encapsulate(ek_pqc, x_pub):
    """Encapsulates using both ML-KEM-768 and X25519, then combines the

    resulting shared secrets using SHA3-256.

    Args:
        ek_pqc (bytes): The recipient's ML-KEM public key.
        x_pub (x25519.X25519PublicKey): The recipient's X25519 public key.

    Returns:
        tuple: (ct_pqc, x_ct, combined_ss)
    """
    # 1. PQC (ML-KEM-768) Encapsulation
    ct_pqc, ss_pqc = ML_KEM_768.encaps(ek_pqc)

    # 2. Classical (X25519) Encapsulation (Ephemeral-Static ECDH)
    x_ephemeral = x25519.X25519PrivateKey.generate()
    x_ct = x_ephemeral.public_key()
    ss_classical = x_ephemeral.exchange(x_pub)

    # 3. Combine shared secrets using SHA3-256
    hasher = hashes.Hash(hashes.SHA3_256())
    hasher.update(ss_pqc)
    hasher.update(ss_classical)
    combined_ss = hasher.finalize()

    return ct_pqc, x_ct, combined_ss


def hybrid_kem_decapsulate(sk_pqc, x_priv, ct_pqc, x_ct):
    """Decapsulates the hybrid ciphertexts and derives the combined shared secret.

    Args:
        sk_pqc (bytes): The recipient's ML-KEM secret key.
        x_priv (x25519.X25519PrivateKey): The recipient's X25519 private key.
        ct_pqc (bytes): The ML-KEM ciphertext.
        x_ct (x25519.X25519PublicKey): The ephemeral X25519 public key.

    Returns:
        bytes: The combined shared secret.
    """
    # 1. PQC (ML-KEM-768) Decapsulation
    ss_pqc = ML_KEM_768.decaps(sk_pqc, ct_pqc)

    # 2. Classical (X25519) Decapsulation
    ss_classical = x_priv.exchange(x_ct)

    # 3. Combine shared secrets using SHA3-256
    hasher = hashes.Hash(hashes.SHA3_256())
    hasher.update(ss_pqc)
    hasher.update(ss_classical)
    combined_ss = hasher.finalize()

    return combined_ss
```