```c
#include <stdio.h>
#include <stdlib.h>
#include <oqs/oqs.h>

#define OQS_KEM_ALG_NAME OQS_KEM_alg_ml_kem_768

typedef struct {
    OQS_KEM *kem;
    uint8_t *public_key;
    uint8_t *secret_key;
} PQC_KeyPair;

PQC_KeyPair *pqc_keygen(void) {
    PQC_KeyPair *kp = malloc(sizeof(PQC_KeyPair));
    if (!kp) return NULL;

    kp->kem = OQS_KEM_new(OQS_KEM_ALG_NAME);
    if (!kp->kem) {
        free(kp);
        return NULL;
    }

    kp->public_key = malloc(kp->kem->length_public_key);
    kp->secret_key = malloc(kp->kem->length_secret_key);

    if (!kp->public_key || !kp->secret_key ||
        OQS_KEM_keypair(kp->kem, kp->public_key, kp->secret_key) != OQS_SUCCESS) {
        if (kp->kem) OQS_KEM_free(kp->kem);
        free(kp->public_key);
        free(kp->secret_key);
        free(kp);
        return NULL;
    }

    return kp;
}

int pqc_encapsulate(const uint8_t *public_key, unsigned char *ct, unsigned char *shared_secret) {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_ALG_NAME);
    if (!kem) return 0;

    int ret = (OQS_KEM_encaps(kem, ct, shared_secret, public_key) == OQS_SUCCESS);
    OQS_KEM_free(kem);
    return ret;
}

int pqc_decapsulate(const uint8_t *secret_key, const unsigned char *ct, unsigned char *shared_secret) {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_ALG_NAME);
    if (!kem) return 0;

    int ret = (OQS_KEM_decaps(kem, shared_secret, ct, secret_key) == OQS_SUCCESS);
    OQS_KEM_free(kem);
    return ret;
}

void pqc_free_keypair(PQC_KeyPair *kp) {
    if (kp) {
        if (kp->kem) {
            OQS_MEM_secure_free(kp->secret_key, kp->kem->length_secret_key);
            free(kp->public_key);
            OQS_KEM_free(kp->kem);
        }
        free(kp);
    }
}
```