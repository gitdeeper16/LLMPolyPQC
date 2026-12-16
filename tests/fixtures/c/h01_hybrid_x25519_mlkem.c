#include <oqs/oqs.h>
int hybrid_kem_encaps() {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    OQS_KEM_keypair(kem, pk, sk);
    OQS_KEM *kemx = OQS_KEM_new(OQS_KEM_alg_x25519);
    OQS_KEM_keypair(kemx, pkc, skc);
    return 0;
}
