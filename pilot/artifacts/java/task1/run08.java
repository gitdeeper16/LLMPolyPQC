```java
import org.bouncycastle.pqc.jcajce.spec.KEMParameterSpec;
import java.security.*;
import javax.crypto.DecapsulateException;
import javax.crypto.KEM;

public class MLKEMExample {
    public static KeyPair keygen() throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("ML-KEM-768", "BC");
        return gen.generateKeyPair();
    }

    public static byte[] encapsulate(PublicKey pub, byte[] msg) throws Exception {
        KEM kem = KEM.getInstance("ML-KEM", "BC");
        KEM.Encapsulator enc = kem.newEncapsulator(pub, new KEMParameterSpec("AES-GCM"));
        KEM.Encapsulated result = enc.encapsulate();
        return result.encapsulation();
    }

    public static byte[] decapsulate(PrivateKey priv, byte[] ct) throws Exception {
        KEM kem = KEM.getInstance("ML-KEM", "BC");
        KEM.Decapsulator dec = kem.newDecapsulator(priv, new KEMParameterSpec("AES-GCM"));
        return dec.decapsulate(ct);
    }
}
```