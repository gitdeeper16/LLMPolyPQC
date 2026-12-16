#include <oqs/oqs.h>
void part_a() {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    OQS_KEM_keypair(kem, pk, sk);
}
void part_b() {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_x25519);
    OQS_KEM_keypair(kem, pk, sk);
}
