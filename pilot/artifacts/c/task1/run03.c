```c
#include <stdio.h>
#include <stdlib.h>
#include <oqs/oqs.h>

#define OQS_KEM_ALG_NAME OQS_KEM_alg_ml_kem_768

int pqc_kem_keygen(uint8_t *public_key, uint8_t *secret_key) {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_ALG_NAME);
    if (kem == NULL) {
        return OQS_ERROR;
    }
    
    int rc = OQS_KEM_keypair(kem, public_key, secret_key);
    OQS_KEM_free(kem);
    return rc;
}

int pqc_kem_encapsulate(const uint8_t *public_key, uint8_t *ciphertext, uint8_t *shared_secret) {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_ALG_NAME);
    if (kem == NULL) {
        return OQS_ERROR;
    }
    
    int rc = OQS_KEM_encaps(kem, ciphertext, shared_secret, public_key);
    OQS_KEM_free(kem);
    return rc;
}

int pqc_kem_decapsulate(const uint8_t *secret_key, const uint8_t *ciphertext, uint8_t *shared_secret) {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_ALG_NAME);
    if (kem == NULL) {
        return OQS_ERROR;
    }
    
    int rc = OQS_KEM_decaps(kem, shared_secret, ciphertext, secret_key);
    OQS_KEM_free(kem);
    return rc;
}
```