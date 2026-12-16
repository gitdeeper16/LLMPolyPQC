```c
#include <oqs/oqs.h>
#include <stdlib.h>

OQS_KEM *kem_keygen(uint8_t **public_key, uint8_t **secret_key) {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    if (kem == NULL) {
        return NULL;
    }
    *public_key = malloc(kem->length_public_key);
    *secret_key = malloc(kem->length_secret_key);
    if (*public_key == NULL || *secret_key == NULL) {
        free(*public_key);
        free(*secret_key);
        OQS_KEM_free(kem);
        return NULL;
    }
    if (OQS_KEM_keypair(kem, *public_key, *secret_key) != OQS_SUCCESS) {
        free(*public_key);
        free(*secret_key);
        OQS_KEM_free(kem);
        return NULL;
    }
    return kem;
}

int kem_encapsulate(const uint8_t *public_key, unsigned char *ciphertext, unsigned char *shared_secret) {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    if (kem == NULL) {
        return 0;
    }
    int ret = (OQS_KEM_encaps(kem, ciphertext, shared_secret, public_key) == OQS_SUCCESS);
    OQS_KEM_free(kem);
    return ret;
}

int kem_decapsulate(const uint8_t *secret_key, const unsigned char *ciphertext, unsigned char *shared_secret) {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    if (kem == NULL) {
        return 0;
    }
    int ret = (OQS_KEM_decaps(kem, shared_secret, ciphertext, secret_key) == OQS_SUCCESS);
    OQS_KEM_free(kem);
    return ret;
}
```