#include <oqs/oqs.h>
int main() {
    OQS_KEM *kem = OQS_KEM_new(OQS_KEM_alg_ml_kem_768);
    OQS_KEM_keypair(kem, pk, sk);
    return 0;
}
