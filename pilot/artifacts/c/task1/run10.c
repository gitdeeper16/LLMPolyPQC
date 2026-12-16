```c
#include <oqs/oqs.h>
#include <stdlib.h>

typedef struct {
    OQS_KEM *kem;
    uint8_t *public_key;
    uint8_t *secret_key;
} pqc_kem_ctx_t;

pqc_kem_ctx_t *pqc_keygen(void) {
    pqc_kem_ctx_t *ctx = malloc(sizeof(pqc_kem_ctx_t));
    if (!ctx) return NULL;

    ctx->kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    if (!ctx->kem) {
        free(ctx);
        return NULL;
    }

    ctx->public_key = malloc(ctx->kem->length_public_key);
    ctx->secret_key = malloc(ctx->kem->length_secret_key);

    if (!ctx->public_key || !ctx->secret_key ||
        OQS_KEM_keypair(ctx->kem, ctx->public_key, ctx->secret_key) != OQS_SUCCESS) {
        if (ctx->public_key) free(ctx->public_key);
        if (ctx->secret_key) free(ctx->secret_key);
        OQS_KEM_free(ctx->kem);
        free(ctx);
        return NULL;
    }

    return ctx;
}

int pqc_encapsulate(const uint8_t *public_key, unsigned char *ct, unsigned char *ss) {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    if (!kem) return 0;

    int ret = (OQS_KEM_encaps(kem, ct, ss, public_key) == OQS_SUCCESS);
    OQS_KEM_free(kem);
    return ret;
}

int pqc_decapsulate(const pqc_kem_ctx_t *ctx, const unsigned char *ct, unsigned char *ss) {
    if (!ctx || !ctx->kem) return 0;
    return (OQS_KEM_decaps(ctx->kem, ss, ct, ctx->secret_key) == OQS_SUCCESS);
}

void pqc_free(pqc_kem_ctx_t *ctx) {
    if (ctx) {
        if (ctx->public_key) free(ctx->public_key);
        if (ctx->secret_key) free(ctx->secret_key);
        OQS_KEM_free(ctx->kem);
        free(ctx);
    }
}
```