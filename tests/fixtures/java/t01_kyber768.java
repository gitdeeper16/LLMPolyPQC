import org.bouncycastle.pqc.jcajce.provider.BouncyCastlePQCProvider;
import org.bouncycastle.pqc.crypto.crystals.kyber.KyberKeyPairGenerator;
import org.bouncycastle.pqc.crypto.crystals.kyber.KyberParameters;
public class Main {
    public static void main(String[] args) {
        KyberKeyPairGenerator gen = new KyberKeyPairGenerator();
        gen.init(new org.bouncycastle.pqc.crypto.crystals.kyber.KyberKeyGenerationParameters(null, KyberParameters.kyber768));
        gen.generateKeyPair();
    }
}
