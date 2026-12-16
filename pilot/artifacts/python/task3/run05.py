```python
import os
from kyber_py.ml_kem import MLKEM768
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import hashes


def hybrid_kem_generate_keys():
    """Generates both ML-KEM-768 and X25519 key pairs.

    Returns:
        tuple: (ek_pqc, dk_pqc), (x_pub, x_priv)
    """
    # Generate ML-KEM-768 key pair
    ek_pqc, dk_pqc = MLKEM768.keygen()

    # Generate X25519 key pair
    x_priv = x25519.X25519PrivateKey.generate()
    x_pub = x_priv.public_key()

    return (ek_pqc, dk_pqc), (x_pub, x_priv)


def hybrid_kem_encapsulate(ek_pqc: bytes, x_pub: x25519.X25519PublicKey):
    """Encapsulates using both ML-KEM-768 and X25519, then combines the secrets

    using SHA3-256.

    Args:
        ek_pqc: ML-KEM-768 encapsulation key (public key)
        x_pub: X25519 public key of the recipient

    Returns:
        tuple: (ct_pqc, x_ct, combined_ss)
    """
    # 1. PQC (ML-KEM-768) Encapsulation
    ct_pqc, ss_pqc = MLKEM768.encaps(ek_pqc)

    # 2. Classical (X25519) Ephemeral Key Generation & Encapsulation
    x_ephem_priv = x25519.X25519PrivateKey.generate()
    x_ephem_pub = x_ephem_priv.public_key()
    x_ct = x_ephem_pub.public_bytes_raw()

    # Compute classical shared secret via ECDH
    ss_classical = x_ephem_priv.exchange(x_pub)

    # 3. Combine shared secrets using SHA3-256
    hasher = hashes.Hash(hashes.SHA3_256())
    hasher.update(ss_pqc)
    hasher.update(ss_classical)
    combined_ss = hasher.finalize()

    return ct_pqc, x_ct, combined_ss


def hybrid_kem_decapsulate(
    dk_pqc: bytes,
    x_priv: x25519.X25519PrivateKey,
    ct_pqc: bytes,
    x_ct: bytes,
) -> bytes:
    """Decapsulates using both ML-KEM-768 and X25519, then combines the secrets

    using SHA3-256 (Receiver side).

    Args:
        dk_pqc: ML-KEM-768 decapsulation key (private key)
        x_priv: X25519 private key of the recipient
        ct_pqc: ML-KEM-768 ciphertext
        x_ct: X25519 ephemeral public key (ciphertext)

    Returns:
        bytes: combined_ss (SHA3-256 of concatenated shared secrets)
    """
    # 1. PQC (ML-KEM-768) Decapsulation
    ss_pqc = MLKEM768.decaps(dk_pqc, ct_pqc)

    # 2. Classical (X25519) Decapsulation
    x_ephem_pub = x25519.X25519PublicKey.from_public_bytes(x_ct)
    ss_classical = x_priv.exchange(x_ephem_pub)

    # 3. Combine shared secrets using SHA3-256
    hasher = hashes.Hash(hashes.SHA3_256())
    hasher.update(ss_pqc)
    hasher.update(ss_classical)
    combined_ss = hasher.finalize()

    return combined_ss
```