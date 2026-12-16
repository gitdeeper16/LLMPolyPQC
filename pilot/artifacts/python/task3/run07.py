```python
import os
from kyber_py.ml_kem import MLKEM768
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import hashes


def generate_hybrid_keypair():
    """Generates both PQC (ML-KEM-768) and classical (X25519) key pairs.

    Returns:
        tuple: ((pk_pqc, sk_pqc), (x_pub, x_priv))
    """
    # Generate ML-KEM-768 key pair
    pk_pqc, sk_pqc = MLKEM768.keygen()

    # Generate X25519 key pair
    x_priv = x25519.X25519PrivateKey.generate()
    x_pub = x_priv.public_key()

    return (pk_pqc, sk_pqc), (x_pub, x_priv)


def hybrid_kem_encapsulate(ek_pqc: bytes, x_pub: x25519.X25519PublicKey):
    """Encapsulates using both ML-KEM-768 and X25519, then combines the

    resulting shared secrets using SHA3-256.

    Args:
        ek_pqc (bytes): The recipient's ML-KEM-768 public key.
        x_pub (x25519.X25519PublicKey): The recipient's X25519 public key.

    Returns:
        tuple: (ct_pqc, x_ct, combined_ss)
    """
    # 1. PQC Encapsulation (ML-KEM-768)
    ct_pqc, ss_pqc = MLKEM768.encaps(ek_pqc)

    # 2. Classical Encapsulation (X25519)
    # Generate ephemeral X25519 key pair for the encapsulation side
    ephemeral_x_priv = x25519.X25519PrivateKey.generate()
    x_ct = ephemeral_x_priv.public_key()
    ss_classical = ephemeral_x_priv.exchange(x_pub)

    # 3. Combine shared secrets using SHA3-256
    digest = hashes.Hash(hashes.SHA3_256())
    digest.update(ss_pqc)
    digest.update(ss_classical)
    combined_ss = digest.finalize()

    return ct_pqc, x_ct, combined_ss


def hybrid_kem_decapsulate(
    sk_pqc: bytes,
    x_priv: x25519.X25519PrivateKey,
    ct_pqc: bytes,
    x_ct: x25519.X25519PublicKey,
) -> bytes:
    """Decapsulates using both ML-KEM-768 and X25519, then combines the

    resulting shared secrets using SHA3-256.

    Args:
        sk_pqc (bytes): The recipient's ML-KEM-768 secret key.
        x_priv (x25519.X25519PrivateKey): The recipient's X25519 private key.
        ct_pqc (bytes): The PQC ciphertext.
        x_ct (x25519.X25519PublicKey): The ephemeral X25519 public key from sender.

    Returns:
        bytes: combined_ss
    """
    # 1. PQC Decapsulation (ML-KEM-768)
    ss_pqc = MLKEM768.decaps(sk_pqc, ct_pqc)

    # 2. Classical Decapsulation (X25519)
    ss_classical = x_priv.exchange(x_ct)

    # 3. Combine shared secrets using SHA3-256
    digest = hashes.Hash(hashes.SHA3_256())
    digest.update(ss_pqc)
    digest.update(ss_classical)
    combined_ss = digest.finalize()

    return combined_ss


if __name__ == "__main__":
    # Example usage / Verification
    print("Generating hybrid key pairs...")
    pqc_keys, x_keys = generate_hybrid_keypair()
    pk_pqc, sk_pqc = pqc_keys
    x_pub, x_priv = x_keys

    print("Performing hybrid encapsulation...")
    ct_pqc, x_ct, client_ss = hybrid_kem_encapsulate(pk_pqc, x_pub)

    print("Performing hybrid decapsulation...")
    server_ss = hybrid_kem_decapsulate(sk_pqc, x_priv, ct_pqc, x_ct)

    assert client_ss == server_ss
    print("Success! Hybrid shared secrets match.")
    print(f"Shared Secret (hex): {client_ss.hex()}")
```