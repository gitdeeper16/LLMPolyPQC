```python
import os
from kyber_py.ml_kem import ML_KEM_768
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import hashes


def hybrid_kem_encapsulate(ek_pqc: bytes, x_pub: bytes) -> tuple[bytes, bytes, bytes]:
    """Encapsulates a shared secret using both ML-KEM-768 (PQC) and X25519 (Classical).

    Combines the resulting shared secrets using SHA3-256.

    Args:
        ek_pqc: ML-KEM-768 encapsulation key (public key).
        x_pub: X25519 public key (bytes).

    Returns:
        A tuple of (ct_pqc, x_ct, combined_ss):
            - ct_pqc: ML-KEM-768 ciphertext.
            - x_ct: X25519 ephemeral public key (ciphertext equivalent).
            - combined_ss: The final 32-byte shared secret derived via SHA3-256.
    """
    # 1. PQC Encapsulation (ML-KEM-768)
    # kyber-py's encrypt returns (ciphertext, shared_secret)
    ct_pqc, ss_pqc = ML_KEM_768.encrypt(ek_pqc)

    # 2. Classical Encapsulation (X25519)
    # Generate ephemeral X25519 key pair for the encapsulation side
    x_priv_ephemeral = x25519.X25519PrivateKey.generate()
    x_ct = x_priv_ephemeral.public_key().public_bytes(
        encoding=x25519.serialization.Encoding.Raw,
        format=x25519.serialization.PublicFormat.Raw,
    )

    # Load the recipient's X25519 public key
    peer_x_pub = x25519.X25519PublicKey.from_public_bytes(x_pub)

    # Perform Diffie-Hellman to get the classical shared secret
    ss_classical = x_priv_ephemeral.exchange(peer_x_pub)

    # 3. Combine Shared Secrets via SHA3-256
    sha3 = hashes.Hash(hashes.SHA3_256())
    sha3.update(ss_pqc)
    sha3.update(ss_classical)
    combined_ss = sha3.finalize()

    return ct_pqc, x_ct, combined_ss


def hybrid_key_establishment_demo() -> None:
    """Demonstrates the end-to-end key pair generation, encapsulation,

    and decapsulation for the hybrid KEM scheme.
    """
    # --- Key Generation (Receiver Side) ---
    # 1. Generate PQC Key Pair (ML-KEM-768)
    pqc_ek, pqc_dk = ML_KEM_768.keygen()

    # 2. Generate Classical Key Pair (X25519)
    x_priv = x25519.X25519PrivateKey.generate()
    x_pub = x_priv.public_key().public_bytes(
        encoding=x25519.serialization.Encoding.Raw,
        format=x25519.serialization.PublicFormat.Raw,
    )

    # --- Encapsulation (Sender Side) ---
    ct_pqc, x_ct, sender_combined_ss = hybrid_kem_encapsulate(pqc_ek, x_pub)

    # --- Decapsulation (Receiver Side) ---
    # 1. Decapsulate PQC shared secret
    decrypted_ss_pqc = ML_KEM_768.decrypt(pqc_dk, ct_pqc)

    # 2. Decapsulate Classical shared secret
    peer_x_pub = x25519.X25519PublicKey.from_public_bytes(x_ct)
    decrypted_ss_classical = x_priv.exchange(peer_x_pub)

    # 3. Combine Shared Secrets via SHA3-256
    sha3 = hashes.Hash(hashes.SHA3_256())
    sha3.update(decrypted_ss_pqc)
    sha3.update(decrypted_ss_classical)
    receiver_combined_ss = sha3.finalize()

    # --- Verification ---
    assert sender_combined_ss == receiver_combined_ss
    print("Hybrid Key Establishment Successful!")
    print(f"Shared Secret (hex): {sender_combined_ss.hex()}")


if __name__ == "__main__":
    hybrid_key_establishment_demo()
```