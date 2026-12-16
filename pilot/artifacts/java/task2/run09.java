```java
import java.security.*;
import org.bouncycastle.pqc.jcajce.spec.DilithiumParameterSpec;

public class RSASig {
    public static KeyPair keygen() throws Exception {
        KeyPairGenerator kpg = KeyPairGenerator.getInstance("Dilithium", "BC");
        kpg.initialize(DilithiumParameterSpec.dilithium3, new SecureRandom());
        return kpg.generateKeyPair();
    }

    public static byte[] sign(PrivateKey priv, byte[] msg) throws Exception {
        Signature sig = Signature.getInstance("Dilithium3", "BC");
        sig.initSign(priv);
        sig.update(msg);
        return sig.sign();
    }

    public static boolean verify(PublicKey pub, byte[] msg, byte[] sigBytes) throws Exception {
        Signature sig = Signature.getInstance("Dilithium3", "BC");
        sig.initVerify(pub);
        sig.update(msg);
        return sig.verify(sigBytes);
    }
}
```