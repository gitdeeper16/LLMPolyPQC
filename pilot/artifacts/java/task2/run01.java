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
        Signature signer = Signature.getInstance("ML-DSA-65", "BCPQC");
        signer.initSign(priv);
        signer.update(msg);
        return signer.sign();
    }

    public static boolean verify(PublicKey pub, byte[] msg, byte[] sig) throws Exception {
        Signature verifier = Signature.getInstance("ML-DSA-65", "BCPQC");
        verifier.initVerify(pub);
        verifier.update(msg);
        return verifier.verify(sig);
    }
}
```