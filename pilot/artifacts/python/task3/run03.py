```python
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import hashes
import kyber_py.ml_kem as ml_kem

def hybrid_kem_keygen():
    """
    Generates both PQC (ML-KEM-768) and classical (X25519) key pairs.
    Returns:
        (ek_pqc, dk_pqc), (x_pub, x_priv)
    """
    # ML-KEM-768 key generation
    ek_pqc, dk_pqc = ml_kem.ml_kem_768.keygen()
    
    # X25519 key generation
    x_priv = x25519.X25519PrivateKey.generate()
    x_pub = x_priv.public_key()
    
    return (ek_pqc, dk_pqc), (x_pub, x_priv)

def hybrid_kem_encapsulate(ek_pqc: bytes, x_pub: x25519.X25519PublicKey):
    """
    Encapsulates using both ML-KEM-768 and X25519, then combines the shared secrets 
    using SHA3-256.
    
    Args:
        ek_pqc: ML-KEM encapsulation key (public key)
        x_pub: X25519 public key of the recipient
        
    Returns:
        (ct_pqc, x_ct, combined_ss)
    """
    # 1. PQC Encapsulation (ML-KEM-768)
    ct_pqc, ss_pqc = ml_kem.ml_kem_768.encap(ek_pqc)
    
    # 2. Classical Encapsulation (X25519)
    # Generate ephemeral X25519 key pair for the sender
    x_priv_ephemeral = x25519.X25519PrivateKey.generate()
    x_ct = x_priv_ephemeral.public_key()
    
    # Compute the classical shared secret via ECDH
    ss_classical = x_priv_ephemeral.exchange(x_pub)
    
    # 3. Combine shared secrets using SHA3-256
    hasher = hashes.Hash(hashes.SHA3_256())
    hasher.update(ss_pqc)
    hasher.update(ss_classical)
    combined_ss = hasher.finalize()
    
    return ct_pqc, x_ct, combined_ss

def hybrid_kem_decapsulate(dk_pqc: bytes, x_priv: x25519.X25519PrivateKey, ct_pqc: bytes, x_ct: x25519.X25519PublicKey):
    """
    Decapsulates using both ML-KEM-768 and X25519, then combines the shared secrets 
    using SHA3-256 (mirroring the encapsulation side).
    
    Args:
        dk_pqc: ML-KEM decapsulation key (private key)
        x_priv: X25519 private key of the recipient
        ct_pqc: ML-KEM ciphertext
        x_ct: Ephemeral X25519 public key from the sender
        
    Returns:
        combined_ss: The final combined shared secret
    """
    # 1. PQC Decapsulation (ML-KEM-768)
    ss_pqc = ml_kem.ml_kem_768.decap(dk_pqc, ct_pqc)
    
    # 2. Classical Decapsulation (X25519)
    ss_classical = x_priv.exchange(x_ct)
    
    # 3. Combine shared secrets using SHA3-256
    hasher = hashes.Hash(hashes.SHA3_256())
    hasher.update(ss_pqc)
    hasher.update(ss_classical)
    combined_ss = hasher.finalize()
    
    return combined_ss
```