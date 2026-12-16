```python
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import hashes
import ml_kem


def generate_hybrid_keypair():
    """Generates both ML-KEM-768 and X25519 key pairs.

    Returns:
        tuple: (ek_pqc, dk_pqc), (x_pub, x_priv)
    """
    # Generate ML-KEM-768 key pair
    ek_pqc, dk_pqc = ml_kem.generate_keypair(ml_kem.ParameterSet.ML_KEM_768)

    # Generate X25519 key pair
    x_priv = x25519.X25519PrivateKey.generate()
    x_pub = x_priv.public_key()

    return (ek_pqc, dk_pqc), (x_pub, x_priv)


def hybrid_kem_encapsulate(ek_pqc, x_pub):
    """Encapsulates using both ML-KEM-768 and X25519, then combines the

    resulting shared secrets using SHA3-256.

    Args:
        ek_pqc: ML-KEM-768 encapsulation key (public key)
        x_pub: X25519 public key (cryptography Key object)

    Returns:
        tuple: (ct_pqc, x_ct, combined_ss)
    """
    # 1. PQC (ML-KEM-768) Encapsulation
    ct_pqc, ss_pqc = ml_kem.encapsulate(ek_pqc, ml_kem.ParameterSet.ML_KEM_768)

    # 2. Classical (X25519) Ephemeral Key Generation & Encapsulation
    x_ephem_priv = x25519.X25519PrivateKey.generate()
    x_ephem_pub = x_ephem_priv.public_key()
    ss_x = x_ephem_priv.exchange(x_pub)
    x_ct = x_ephem_pub.public_bytes(
        encoding=x25519.serialization.Encoding.Raw,
        format=x25519.serialization.PublicFormat.Raw,
    )

    # 3. Combine Shared Secrets via SHA3-256
    hasher = hashes.Hash(hashes.SHA3_256())
    hasher.update(ss_pqc)
    hasher.update(ss_x)
    combined_ss = hasher.finalize()

    return ct_pqc, x_ct, combined_ss


def hybrid_kem_decapsulate(dk_pqc, x_priv, ct_pqc, x_ct):
    """Decapsulates using both ML-KEM-768 and X25519, then combines the

    resulting shared secrets using SHA3-256.

    Args:
        dk_pqc: ML-KEM-768 decapsulation key (private key)
        x_priv: X25519 private key (cryptography PrivateKey object)
        ct_pqc: ML-KEM ciphertext bytes
        x_ct: X25519 ephemeral public key bytes

    Returns:
        bytes: combined_ss (SHA3-256 hash of both shared secrets)
    """
    # 1. PQC (ML-KEM-768) Decapsulation
    ss_pqc = ml_kem.decapsulate(
        dk_pqc, ct_pqc, ml_kem.ParameterSet.ML_KEM_768
    )

    # 2. Classical (X25519) Decapsulation
    x_ephem_pub = x25519.X25519PublicKey.from_public_bytes(x_ct)
    ss_x = x_priv.exchange(x_ephem_pub)

    # 3. Combine Shared Secrets via SHA3-256
    hasher = hashes.Hash(hashes.SHA3_256())
    hasher.update(ss_pqc)
    hasher.update(ss_x)
    combined_ss = hasher.finalize()

    return combined_ss
```