```python
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import hashes
import kyber_py.ml_kem as ml_kem

def hybrid_kem_keygen():
    """
    Generates key pairs for both ML-KEM-768 (PQC) and X25519 (Classical).
    Returns:
        (ek_pqc, dk_pqc): ML-KEM-768 encapsulation key and decapsulation key.
        (x_pub, x_priv): X25519 public key and private key.
    """
    # Generate ML-KEM-768 key pair
    ek_pqc, dk_pqc = ml_kem.ml_kem_768.generate_keypair()
    
    # Generate X25519 key pair
    x_priv = x25519.X25519PrivateKey.generate()
    x_pub = x_priv.public_key()
    
    return (ek_pqc, dk_pqc), (x_pub, x_priv)

def hybrid_kem_encapsulate(ek_pqc: bytes, x_pub: x25519.X25519PublicKey):
    """
    Encapsulates a shared secret using both ML-KEM-768 and X25519.
    Combines the resulting shared secrets using SHA3-256.
    
    Args:
        ek_pqc: ML-KEM-768 encapsulation key.
        x_pub: X25519 public key of the recipient.
        
    Returns:
        tuple: (ct_pqc, x_ct, combined_ss)
            - ct_pqc: ML-KEM-768 ciphertext
            - x_ct: X25519 ephemeral public key (ciphertext)
            - combined_ss: 32-byte combined shared secret via SHA3-256
    """
    # 1. PQC (ML-KEM-768) Encapsulation
    ct_pqc, ss_pqc = ml_kem.ml_kem_768.encapsulate(ek_pqc)
    
    # 2. Classical (X25519) Ephemeral Key Establishment
    x_eph_priv = x25519.X25519PrivateKey.generate()
    x_ct = x_eph_priv.public_key()
    
    # Perform Diffie-Hellman exchange
    ss_x25519 = x_eph_priv.exchange(x_pub)
    
    # Serialize X25519 public key bytes for combination
    x_ct_bytes = x_ct.public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw
    ) if 'serialization' in globals() else x_ct.public_bytes(
        encoding=x25519.serialization.Encoding.Raw,
        format=x25519.serialization.PublicFormat.Raw
    )
    
    # Fallback serialization if needed
    try:
        from cryptography.hazmat.primitives import serialization
        x_ct_bytes = x_ct.public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw
        )
    except Exception:
        # If raw format is handled differently depending on cryptography version
        pass

    # 3. Combine shared secrets using SHA3-256
    sha3 = hashes.Hash(hashes.SHA3_256())
    sha3.update(ss_pqc)
    sha3.update(ss_x25519)
    combined_ss = sha3.finalize()
    
    return ct_pqc, x_ct, combined_ss

def hybrid_kem_decapsulate(dk_pqc, x_priv: x25519.X25519PrivateKey, ct_pqc: bytes, x_ct: x25519.X25519PublicKey):
    """
    Decapsulates the hybrid ciphertext on the receiver side to derive the shared secret.
    
    Args:
        dk_pqc: ML-KEM-768 decapsulation key.
        x_priv: X25519 private key of the recipient.
        ct_pqc: ML-KEM-768 ciphertext.
        x_ct: X25519 ephemeral public key from the sender.
        
    Returns:
        bytes: 32-byte combined shared secret via SHA3-256.
    """
    # 1. PQC (ML-KEM-768) Decapsulation
    ss_pqc = ml_kem.ml_kem_768.decapsulate(dk_pqc, ct_pqc)
    
    # 2. Classical (X25519) Decapsulation (DH)
    ss_x25519 = x_priv.exchange(x_ct)
    
    # 3. Combine shared secrets using SHA3-256
    sha3 = hashes.Hash(hashes.SHA3_256())
    sha3.update(ss_pqc)
    sha3.update(ss_x25519)
    combined_ss = sha3.finalize()
    
    return combined_ss
```