```python
import os
from kyber_py.ml_kem import MLKEM768
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import hashes


def hybrid_kem_generate_keys():
    """Generates key pairs for both ML-KEM-768 and X25519."""
    # PQC Key Pair (ML-KEM-768)
    pqc_ek, pqc_dk = MLKEM768.keygen()

    # Classical Key Pair (X25519)
    x_priv = x25519.X25519PrivateKey.generate()
    x_pub = x_priv.public_key()

    return (pqc_ek, pqc_dk), (x_priv, x_pub)


def hybrid_kem_encapsulate(ek_pqc, x_pub):
    """Encapsulates using both ML-KEM-768 and X25519, then combines

    the resulting shared secrets using SHA3-256.

    Returns:
        (ct_pqc, x_ct, combined_ss)
    """
    # 1. PQC Encapsulation (ML-KEM-768)
    ct_pqc, ss_pqc = MLKEM768.encaps(ek_pqc)

    # 2. Classical Encapsulation (X25519 Ephemeral Key Exchange)
    x_ephemeral = x25519.X25519PrivateKey.generate()
    x_ct = x_ephemeral.public_key()
    ss_classical = x_ephemeral.exchange(x_pub)

    # 3. Combine shared secrets using SHA3-256
    hasher = hashes.Hash(hashes.SHA3_256())
    hasher.update(ss_pqc)
    hasher.update(ss_classical)
    combined_ss = hasher.finalize()

    return ct_pqc, x_ct, combined_ss


def hybrid_kem_decapsulate(dk_pqc, x_priv, ct_pqc, x_ct):
    """Decapsulates using both ML-KEM-768 and X25519, then combines

    the resulting shared secrets using SHA3-256.
    """
    # 1. PQC Decapsulation (ML-KEM-768)
    ss_pqc = MLKEM768.decaps(dk_pqc, ct_pqc)

    # 2. Classical Decapsulation (X25519)
    ss_classical = x_priv.exchange(x_ct)

    # 3. Combine shared secrets using SHA3-256
    hasher = hashes.Hash(hashes.SHA3_256())
    hasher.update(ss_pqc)
    hasher.update(ss_classical)
    combined_ss = hasher.finalize()

    return combined_ss
```