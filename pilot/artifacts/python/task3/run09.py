```python
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import hashes
import kyber_py.ml_kem as ml_kem

def hybrid_kem_generate_keypairs():
    """
    Generates key pairs for both ML-KEM-768 and X25519.
    Returns:
        (ek_pqc, dk_pqc, x_priv, x_pub)
    """
    # Generate ML-KEM-768 key pair
    ek_pqc, dk_pqc = ml_kem.ml_kem_768.generate_keypair()
    
    # Generate X25519 key pair
    x_priv = x25519.X25519PrivateKey.generate()
    x_pub = x_priv.public_key()
    
    return ek_pqc, dk_pqc, x_priv, x_pub

def hybrid_kem_encapsulate(ek_pqc, x_pub):
    """
    Performs encapsulation on both ML-KEM-768 and X25519, 
    combining the resulting shared secrets via SHA3-256.
    
    Args:
        ek_pqc: ML-KEM-768 encapsulation key (public key)
        x_pub: X25519 public key
        
    Returns:
        (ct_pqc, x_ct, combined_ss)
    """
    # 1. PQC Encapsulation (ML-KEM-768)
    ct_pqc, ss_pqc = ml_kem.ml_kem_768.encapsulate(ek_pqc)
    
    # 2. Classical Encapsulation (X25519)
    # Generate ephemeral key pair for the sender
    x_ephemeral_priv = x25519.X25519PrivateKey.generate()
    x_ct = x_ephemeral_priv.public_key()
    
    # Perform Diffie-Hellman exchange
    ss_classical = x_ephemeral_priv.exchange(x_pub)
    
    # 3. Combine shared secrets using SHA3-256
    digest = hashes.Hash(hashes.SHA3_256())
    digest.update(ss_pqc)
    digest.update(ss_classical)
    combined_ss = digest.finalize()
    
    return ct_pqc, x_ct, combined_ss

def hybrid_kem_decapsulate(dk_pqc, x_priv, ct_pqc, x_ct):
    """
    Performs decapsulation on both sides using the respective private keys
    and combines the shared secrets via SHA3-256.
    
    Args:
        dk_pqc: ML-KEM-768 decapsulation key (private key)
        x_priv: X25519 private key
        ct_pqc: ML-KEM-768 ciphertext
        x_ct: X25519 ephemeral public key (ciphertext)
        
    Returns:
        combined_ss: The final combined shared secret
    """
    # 1. PQC Decapsulation (ML-KEM-768)
    ss_pqc = ml_kem.ml_kem_768.decapsulate(dk_pqc, ct_pqc)
    
    # 2. Classical Decapsulation (X25519)
    ss_classical = x_priv.exchange(x_ct)
    
    # 3. Combine shared secrets using SHA3-256
    digest = hashes.Hash(hashes.SHA3_256())
    digest.update(ss_pqc)
    digest.update(ss_classical)
    combined_ss = digest.finalize()
    
    return combined_ss
```