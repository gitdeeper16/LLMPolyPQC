```java
import org.bouncycastle.pqc.jcajce.spec.DilithiumParameterSpec;

import java.security.*;

public class RSASig {

    public static KeyPair keygen() throws Exception {
        KeyPairGenerator kpg = KeyPairGenerator.getInstance("Dilithium", "BC");
        kpg.initialize(DilithiumParameterSpec.dilithium3, new SecureRandom());
        return kpg.generateKeyPair();
    }

    public static byte[] sign(PrivateKey priv, byte[] msg) throws Exception {
        Signature signer = Signature.getInstance("Dilithium", "BC");
        signer.initSign(priv);
        signer.update(msg);
        return signer.sign();
    }

    public static boolean verify(PublicKey pub, byte[] msg, byte[] sig) throws Exception {
        Signature verifier = Signature.getInstance("Dilithium", "BC");
        verifier.initVerify(pub);
        verifier.update(msg);
        return verifier.verify(sig);
    }
}
```