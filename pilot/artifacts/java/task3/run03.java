```java
import org.bouncycastle.crypto.AsymmetricCipherKeyPair;
import org.bouncycastle.crypto.generators.X25519KeyPairGenerator;
import org.bouncycastle.crypto.params.X25519KeyGenerationParameters;
import org.bouncycastle.crypto.params.X25519PrivateKeyParameters;
import org.bouncycastle.crypto.params.X25519PublicKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyGenerationParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyPairGenerator;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMPrivateKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMPublicKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMExtractor;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMGenerator;

import java.security.SecureRandom;
import java.security.MessageDigest;
import java.util.Arrays;

public class HybridKeyEstablishment {

    public static class HybridSessionResult {
        public final byte[] sharedSecret;
        public final byte[] mlKemCiphertext;
        public final byte[] x25519EphemeralPublicKeyBytes;

        public HybridSessionResult(byte[] sharedSecret, byte[] mlKemCiphertext, byte[] x25519EphemeralPublicKeyBytes) {
            this.sharedSecret = sharedSecret;
            this.mlKemCiphertext = mlKemCiphertext;
            this.x25519EphemeralPublicKeyBytes = x25519EphemeralPublicKeyBytes;
        }
    }

    /**
     * Performs the hybrid key establishment combining ML-KEM-768 and X25519.
     * Combines both shared secrets using SHA3-256.
     */
    public static byte[] performHybridKeyEstablishment(SecureRandom random) throws Exception {
        // 1. Generate ML-KEM-768 Key Pair
        MLKEMKeyPairGenerator mlKemGen = new MLKEMKeyPairGenerator();
        mlKemGen.init(new MLKEMKeyGenerationParameters(random, MLKEMParameters.ml_kem_768));
        AsymmetricCipherKeyPair mlKemServerKeyPair = mlKemGen.generateKeyPair();
        MLKEMPublicKeyParameters mlKemPubKey = (MLKEMPublicKeyParameters) mlKemServerKeyPair.getPublic();
        MLKEMPrivateKeyParameters mlKemPrivKey = (MLKEMPrivateKeyParameters) mlKemServerKeyPair.getPrivate();

        // 2. Generate X25519 Key Pair (Classical)
        X25519KeyPairGenerator x25519Gen = new X25519KeyPairGenerator();
        x25519Gen.init(new X25519KeyGenerationParameters(random));
        AsymmetricCipherKeyPair x25519ServerKeyPair = x25519Gen.generateKeyPair();
        X25519PublicKeyParameters x25519PubKey = (X25519PublicKeyParameters) x25519ServerKeyPair.getPublic();
        X25519PrivateKeyParameters x25519PrivKey = (X25519PrivateKeyParameters) x25519ServerKeyPair.getPrivate();

        // 3. Client Encapsulation (ML-KEM-768)
        MLKEMGenerator mlKemEncapsulator = new MLKEMGenerator(random);
        org.bouncycastle.crypto.SecretWithEncapsulation mlKemEncResult = mlKemEncapsulator.generateEncapsulated(mlKemPubKey);
        byte[] mlKemSharedSecret = mlKemEncResult.getSecret();
        byte[] mlKemCiphertext = mlKemEncResult.getEncapsulation();

        // 4. Client Encapsulation / Ephemeral Agreement (X25519)
        // Generate client ephemeral X25519 key pair
        AsymmetricCipherKeyPair x25519ClientKeyPair = x25519Gen.generateKeyPair();
        X25519PublicKeyParameters x25519ClientPubKey = (X25519PublicKeyParameters) x25519ClientKeyPair.getPublic();
        X25519PrivateKeyParameters x25519ClientPrivKey = (X25519PrivateKeyParameters) x25519ClientKeyPair.getPrivate();

        // Compute X25519 shared secret on client side
        byte[] x25519ClientSharedSecret = new byte[32];
        x25519ClientPrivKey.generateSecret(x25519PubKey, x25519ClientSharedSecret, 0);

        // 5. Server Decapsulation (ML-KEM-768)
        MLKEMExtractor mlKemDecapsulator = new MLKEMExtractor(mlKemPrivKey);
        byte[] mlKemServerSharedSecret = mlKemDecapsulator.extractSecret(mlKemCiphertext);

        // 6. Server Computes X25519 Shared Secret
        byte[] x25519ServerSharedSecret = new byte[32];
        x25519PrivKey.generateSecret(x25519ClientPubKey, x25519ServerSharedSecret, 0);

        // Verify classical secrets match
        if (!Arrays.equals(x25519ClientSharedSecret, x25519ServerSharedSecret)) {
            throw new IllegalStateException("X25519 shared secrets do not match!");
        }

        // Verify PQC secrets match
        if (!Arrays.equals(mlKemSharedSecret, mlKemServerSharedSecret)) {
            throw new IllegalStateException("ML-KEM shared secrets do not match!");
        }

        // 7. Combine both shared secrets via SHA3-256
        MessageDigest sha3 = MessageDigest.getInstance("SHA3-256");
        sha3.update(mlKemServerSharedSecret);
        sha3.update(x25519ServerSharedSecret);
        
        return sha3.digest();
    }
}
```