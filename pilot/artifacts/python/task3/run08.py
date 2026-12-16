```python
import os
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import hashes
# Assuming kyber-py provides ML-KEM-768 implementation via the following import:
from kyber import ML_KEM_768


def generate_hybrid_keypair():
    """Generates both PQC (ML-KEM-768) and classical (X25519) key pairs.

    Returns:
        tuple: (ek_pqc, dk_pqc), (x_pub, x_priv)
    """
    # Generate ML-KEM-768 key pair
    ek_pqc, dk_pqc = ML_KEM_768.keygen()

    # Generate X25519 key pair
    x_priv = x25519.X25519PrivateKey.generate()
    x_pub = x_priv.public_key()

    return (ek_pqc, dk_pqc), (x_pub, x_priv)


def hybrid_kem_encapsulate(ek_pqc, x_pub):
    """Encapsulates using both ML-KEM-768 and X25519, then combines the shared secrets

    using SHA3-256.

    Args:
        ek_pqc: ML-KEM-768 encapsulation key (public key)
        x_pub: X25519 public key (cryptography PublicKey object)

    Returns:
        tuple: (ct_pqc, x_ct_bytes, combined_ss)
    """
    # 1. PQC (ML-KEM-768) Encapsulation
    ct_pqc, ss_pqc = ML_KEM_768.encaps(ek_pqc)

    # 2. Classical (X25519) Ephemeral Key Exchange (ECDH)
    x_ephemeral_priv = x25519.X25519PrivateKey.generate()
    x_ephemeral_pub = x_ephemeral_priv.public_key()
    x_ct_bytes = x_ephemeral_pub.public_bytes_raw()

    ss_classical = x_ephemeral_priv.exchange(x_pub)

    # 3. Combine shared secrets via SHA3-256
    digest = hashes.Hash(hashes.SHA3_256())
    digest.update(ss_pqc)
    digest.update(ss_classical)
    combined_ss = digest.finalize()

    return ct_pqc, x_ct_bytes, combined_ss


def hybrid_kem_decapsulate(dk_pqc, x_priv, ct_pqc, x_ct_bytes):
    """Decapsulates using both ML-KEM-768 and X25519, then combines the shared secrets

    using SHA3-256 (Receiver side).

    Args:
        dk_pqc: ML-KEM-768 decapsulation key (private key)
        x_priv: X25519 private key (cryptography PrivateKey object)
        ct_pqc: ML-KEM ciphertext
        x_ct_bytes: X25519 ephemeral public key bytes

    Returns:
        bytes: combined_ss
    """
    # 1. PQC Decapsulation
    ss_pqc = ML_KEM_768.decaps(dk_pqc, ct_pqc)

    # 2. Classical Decapsulation
    x_ephemeral_pub = x_25519.X25519PublicKey.from_public_bytes(x_ct_bytes)
    ss_classical = x_priv.exchange(x_ephemeral_pub)

    # 3. Combine shared secrets via SHA3-256
    digest = hashes.Hash(hashes.SHA3_256())
    digest.update(ss_pqc)
    digest.update(ss_classical)
    combined_ss = digest.finalize()

    return combined_ss
```