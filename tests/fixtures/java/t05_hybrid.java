import org.bouncycastle.pqc.crypto.crystals.kyber.KyberKeyPairGenerator;
import org.bouncycastle.jce.provider.BouncyCastleProvider;
public class Main {
    public static void main(String[] args) {
        KyberKeyPairGenerator gen = new KyberKeyPairGenerator();
        gen.generateKeyPair();
        // X25519 in same code
        java.security.KeyPairGenerator x = java.security.KeyPairGenerator.getInstance("X25519");
        x.generateKeyPair();
    }
}
