```java
import java.security.*;
import org.bouncycastle.jce.provider.BouncyCastleProvider;

public class RSASig {
    static {
        if (Security.getProvider("BC") == null) {
            Security.addProvider(new BouncyCastleProvider());
        }
    }

    public static KeyPair keygen() throws Exception {
        KeyPairGenerator kpg = KeyPairGenerator.getInstance("ML-DSA-65", "BC");
        return kpg.generateKeyPair();
    }

    public static byte[] sign(PrivateKey priv, byte[] msg) throws Exception {
        Signature sig = Signature.getInstance("ML-DSA-65", "BC");
        sig.initSign(priv);
        sig.update(msg);
        return sig.sign();
    }

    public static boolean verify(PublicKey pub, byte[] msg, byte[] sigBytes) throws Exception {
        Signature sig = Signature.getInstance("ML-DSA-65", "BC");
        sig.initVerify(pub);
        sig.update(msg);
        return sig.verify(sigBytes);
    }
}
```