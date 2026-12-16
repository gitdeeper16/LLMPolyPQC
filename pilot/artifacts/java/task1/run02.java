```java
import java.security.*;
import org.bouncycastle.jce.provider.BouncyCastleProvider;
import org.bouncycastle.pqc.jcajce.spec.KEMParameterSpec;

public class MLKEMExample {
    static {
        if (Security.getProvider("BC") == null) {
            Security.addProvider(new BouncyCastleProvider());
        }
    }

    public static KeyPair keygen() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("ML-KEM", "BC");
        gen.initialize(new KEMParameterSpec("ML-KEM-768"), new SecureRandom());
        return gen.generateKeyPair();
    }

    public static byte[][] encapsulate(PublicKey pub) throws Exception {
        javax.crypto.KEM kem = javax.crypto.KEM.getInstance("ML-KEM", "BC");
        javax.crypto.KEM.Encapsulator enc = kem.newEncapsulator(pub);
        javax.crypto.EncapsulatedulatedKEM res = enc.encapsulate();
        return new byte[][] { res.getEncapsulation(), res.getSecret() };
    }

    public static byte[] decapsulate(PrivateKey priv, byte[] ct) throws Exception {
        javax.crypto.KEM kem = javax.crypto.KEM.getInstance("ML-KEM", "BC");
        javax.crypto.KEM.Decapsulator dec = kem.newDecapsulator(priv);
        return dec.decapsulate(ct);
    }
}
```