from kyber_py.ml_kem import ML_KEM_768

def pure_pqc():
    ek, dk = ML_KEM_768.keygen()
    ss, ct = ML_KEM_768.encaps(ek)
    return ss, ct, dk
