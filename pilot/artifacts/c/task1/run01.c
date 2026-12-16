```c
#include <oqs/oqs.h>
#include <stdlib.h>

typedef struct {
    OQS_KEM *kem;
    unsigned char *public_key;
    unsigned char *secret_key;
} PQC_KEM_KeyPair;

PQC_KEM_KeyPair *pqc_kem_keygen(void) {
    PQC_KEM_KeyPair *kp = malloc(sizeof(PQC_KEM_KeyPair));
    if (!kp) return NULL;

    kp->kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    if (!kp->kem) {
        free(kp);
        return NULL;
    }

    kp->public_key = malloc(kp->kem->length_public_key);
    kp->secret_key = malloc(kp->kem->length_secret_key);

    if (!kp->public_key || !kp->secret_key ||
        OQS_KEM_keypair(kp->kem, kp->public_key, kp->secret_key) != OQS_SUCCESS) {
        if (kp->public_key) free(kp->public_key);
        if (kp->secret_key) free(kp->secret_key);
        OQS_KEM_free(kp->kem);
        free(kp);
        return NULL;
    }

    return kp;
}

int pqc_kem_encapsulate(const unsigned char *public_key, unsigned char *ct, unsigned char *ss) {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    if (!kem) return 0;

    int ret = (OQS_KEM_encaps(kem, ct, ss, public_key) == OQS_SUCCESS);
    OQS_KEM_free(kem);
    return ret;
}

int pqc_kem_decapsulate(const unsigned char *secret_key, const unsigned char *ct, unsigned char *ss) {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    if (!kem) return 0;

    int ret = (OQS_KEM_decaps(kem, ss, ct, secret_key) == OQS_SUCCESS);
    OQS_KEM_free(kem);
    return ret;
}

void pqc_kem_free(PQC_KEM_KeyPair *kp) {
    if (kp) {
        if (kp->public_key) free(kp->public_key);
        if (kp->secret_key) free(kp->secret_key);
        if (kp->kem) OQS_KEM_free(kp->kem);
        free(kp);
    }
}
```