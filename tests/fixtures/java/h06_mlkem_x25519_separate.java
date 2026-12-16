import org.bouncycastle.pqc.crypto.mlkem.MLKEMKeyPairGenerator;
public class Main {
    public static void partA() {
        MLKEMKeyPairGenerator gen = new MLKEMKeyPairGenerator();
        gen.generateKeyPair();
    }
    public static void partB() throws Exception {
        java.security.KeyPairGenerator x = java.security.KeyPairGenerator.getInstance("X25519");
        x.generateKeyPair();
    }
}
