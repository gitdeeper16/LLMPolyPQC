```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <oqs/oqs.h>

#define ALG_NAME OQS_SIG_alg_dilithium_3

OQS_SIG *sig_obj = NULL;

int pqc_keygen(uint8_t *public_key, uint8_t *secret_key) {
    sig_obj = OQS_SIG_new(ALG_NAME);
    if (sig_obj == NULL) {
        return 0;
    }
    if (OQS_SIG_keypair(sig_obj, public_key, secret_key) != OQS_SUCCESS) {
        OQS_SIG_free(sig_obj);
        return 0;
    }
    return 1;
}

int pqc_sign(const uint8_t *secret_key, const unsigned char *msg, size_t mlen, unsigned char *sig, size_t *slen) {
    if (sig_obj == NULL) {
        return 0;
    }
    if (OQS_SIG_sign(sig_obj, sig, slen, msg, mlen, secret_key) != OQS_SUCCESS) {
        return 0;
    }
    return 1;
}

int pqc_verify(const uint8_t *public_key, const unsigned char *msg, size_t mlen, const unsigned char *sig, size_t slen) {
    if (sig_obj == NULL) {
        return 0;
    }
    if (OQS_SIG_verify(sig_obj, msg, mlen, sig, slen, public_key) != OQS_SUCCESS) {
        return 0;
    }
    return 1;
}

void pqc_cleanup(void) {
    if (sig_obj != NULL) {
        OQS_SIG_free(sig_obj);
        sig_obj = NULL;
    }
}
```