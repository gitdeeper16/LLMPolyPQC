#include <oqs/oqs.h>
int main() {
    OQS_SIG *sig = OQS_SIG_new(OQS_SIG_alg_dilithium_3);
    OQS_SIG_keypair(sig, pk, sk);
    return 0;
}
