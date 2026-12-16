import org.bouncycastle.pqc.crypto.mlkem.MLKEMKeyPairGenerator;
public class Main {
    public static void hybrid_p256_mlkem() throws Exception {
        MLKEMKeyPairGenerator gen = new MLKEMKeyPairGenerator();
        gen.generateKeyPair();
        java.security.KeyPairGenerator p = java.security.KeyPairGenerator.getInstance("secp256r1");
        p.generateKeyPair();
    }
}
