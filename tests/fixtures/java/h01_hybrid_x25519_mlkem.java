import org.bouncycastle.pqc.crypto.mlkem.MLKEMKeyPairGenerator;
public class Main {
    public static void hybrid_kem_encaps() {
        MLKEMKeyPairGenerator gen = new MLKEMKeyPairGenerator();
        gen.generateKeyPair();
        java.security.KeyPairGenerator x = java.security.KeyPairGenerator.getInstance("X25519");
        x.generateKeyPair();
    }
}
