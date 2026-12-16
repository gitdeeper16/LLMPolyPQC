#include <oqs/oqs.h>
int hybrid_p256_mlkem() {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    OQS_KEM_keypair(kem, pk, sk);
    OQS_KEM *kemp = OQS_KEM_new("P-256");
    OQS_KEM_keypair(kemp, pkp, skp);
    return 0;
}
