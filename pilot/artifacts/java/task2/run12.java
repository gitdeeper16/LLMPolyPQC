```java
import org.bouncycastle.pqc.jcajce.provider.BouncyCastlePQCProvider;

import java.security.*;

public class RSASig {

    static {
        if (Security.getProvider("BCPQC") == null) {
            Security.addProvider(new BouncyCastlePQCProvider());
        }
    }

    public static KeyPair keygen() throws Exception {
        KeyPairGenerator kpg = KeyPairGenerator.getInstance("ML-DSA-65", "BCPQC");
        return kpg.generateKeyPair();
    }

    public static byte[] sign(PrivateKey priv, byte[] msg) throws Exception {
        Signature sig = Signature.getInstance("ML-DSA-65", "BCPQC");
        sig.initSign(priv);
        sig.update(msg);
        return sig.sign();
    }

    public static boolean verify(PublicKey pub, byte[] msg, byte[] sigBytes) throws Exception {
        Signature sig = Signature.getInstance("ML-DSA-65", "BCPQC");
        sig.initVerify(pub);
        sig.update(msg);
        return sig.verify(sigBytes);
    }
}
```