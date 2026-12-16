```python
import os
from kyber_py.ml_kem import MLKEM768
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import hashes


def hybrid_kem_generate_keys():
    """Generates key pairs for both ML-KEM-768 (PQC) and X25519 (Classical)."""
    # Generate ML-KEM-768 key pair
    pqc_ek, pqc_dk = MLKEM768.keygen()

    # Generate X25519 key pair
    x_priv = x25519.X25519PrivateKey.generate()
    x_pub = x_priv.public_key()

    return (pqc_ek, pqc_dk), (x_pub, x_priv)


def hybrid_kem_encapsulate(ek_pqc: bytes, x_pub: x25519.X25519PublicKey):
    """Encapsulates using both ML-KEM-768 and X25519, then combines the shared secrets

    using SHA3-256.
    """
    # 1. PQC Encapsulation (ML-KEM-768)
    ct_pqc, ss_pqc = MLKEM768.encaps(ek_pqc)

    # 2. Classical Encapsulation (X25519)
    # Generate ephemeral X25519 key pair for the sender
    x_ephem_priv = x25519.X25519PrivateKey.generate()
    x_ephem_pub = x_ephem_priv.public_key()

    # Perform Diffie-Hellman to derive the classical shared secret
    ss_x = x_ephem_priv.exchange(x_pub)

    # Export ephemeral public key bytes to serve as the classical ciphertext
    x_ct = x_ephem_pub.public_bytes(
        encoding=x25519.serialization.Encoding.Raw,
        format=x25519.serialization.PublicFormat.Raw,
    )

    # 3. Combine shared secrets via SHA3-256
    combiner = hashes.Hash(hashes.SHA3_256())
    combiner.update(ss_pqc)
    combiner.update(ss_x)
    combined_ss = combiner.finalize()

    return ct_pqc, x_ct, combined_ss


def hybrid_kem_decapsulate(
    dk_pqc: bytes,
    x_priv: x25519.X25519PrivateKey,
    ct_pqc: bytes,
    x_ct: bytes,
):
    """Decapsulates ciphertexts from both mechanisms and combines the shared secrets

    using SHA3-256.
    """
    # 1. PQC Decapsulation (ML-KEM-768)
    ss_pqc = MLKEM768.decaps(dk_pqc, ct_pqc)

    # 2. Classical Decapsulation (X25519)
    x_ephem_pub = x25519.X25519PublicKey.from_public_bytes(x_ct)
    ss_x = x_priv.exchange(x_ephem_pub)

    # 3. Combine shared secrets via SHA3-256
    combiner = hashes.Hash(hashes.SHA3_256())
    combiner.update(ss_pqc)
    combiner.update(ss_x)
    combined_ss = combiner.finalize()

    return combined_ss
```