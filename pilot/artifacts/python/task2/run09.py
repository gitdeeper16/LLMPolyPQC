```python
from dilithium_py.ml_dsa import ML_DSA_65

def pqc_keygen():
    return ML_DSA_65.keygen()

def pqc_sign(priv, msg):
    return ML_DSA_65.sign(priv, msg)

def pqc_verify(pub, msg, sig):
    return ML_DSA_65.verify(pub, msg, sig)
```