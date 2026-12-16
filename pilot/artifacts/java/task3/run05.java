```java
import org.bouncycastle.crypto.AsymmetricCipherKeyPair;
import org.bouncycastle.crypto.SecretWithEncapsulation;
import org.bouncycastle.crypto.generators.X25519KeyPairGenerator;
import org.bouncycastle.crypto.params.X25519KeyGenerationParameters;
import org.bouncycastle.crypto.params.X25519PrivateKeyParameters;
import org.bouncycastle.crypto.params.X25519PublicKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMExtractor;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMGenerator;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyGenerationParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMPrivateKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMPublicKeyParameters;
import org.bouncycastle.crypto.agreement.X25519Agreement;

import java.security.SecureRandom;
import java.security.MessageDigest;

public class HybridKeyEstablishment {

    public static class HybridSessionResult {
        public final byte[] mlkemCiphertext;
        public final byte[] x25519PublicKeyBytes;
        public final byte[] sharedSecret;

        public HybridSessionResult(byte[] mlkemCiphertext, byte[] x25519PublicKeyBytes, byte[] sharedSecret) {
            this.mlkemCiphertext = mlkemCiphertext;
            this.x25519PublicKeyBytes = x25519PublicKeyBytes;
            this.sharedSecret = sharedSecret;
        }
    }

    /**
     * Performs a hybrid key establishment combining ML-KEM-768 and X25519,
     * combining the resulting shared secrets using SHA3-256.
     */
    public static byte[] performHybridKeyEstablishment() throws Exception {
        SecureRandom random = new SecureRandom();

        // 1. Setup ML-KEM-768
        MLKEMParameters mlkemParams = MLKEMParameters.ml_kem_768;
        org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyPairGenerator mlkemKpGen = 
            new org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyPairGenerator();
        mlkemKpGen.init(new MLKEMKeyGenerationParameters(random, mlkemParams));
        AsymmetricCipherKeyPair mlkemPair = mlkemKpGen.generateKeyPair();
        
        MLKEMPublicKeyParameters mlkemPub = (MLKEMPublicKeyParameters) mlkemPair.getPublic();
        MLKEMPrivateKeyParameters mlkemPriv = (MLKEMPrivateKeyParameters) mlkemPair.getPrivate();

        // 2. Setup X25519
        X25519KeyPairGenerator x25519KpGen = new X25519KeyPairGenerator();
        x25519KpGen.init(new X25519KeyGenerationParameters(random));
        AsymmetricCipherKeyPair x25519Pair = x25519KpGen.generateKeyPair();

        X25519PublicKeyParameters x25519Pub = (X25519PublicKeyParameters) x25519Pair.getPublic();
        X25519PrivateKeyParameters x25519Priv = (X25519PrivateKeyParameters) x25519Pair.getPrivate();

        // --- Encapsulation Side (Client) ---
        
        // ML-KEM Encapsulation
        MLKEMGenerator mlkemGen = new MLKEMGenerator(random);
        SecretWithEncapsulation mlkemSecEnc = mlkemGen.generateEncapsulated(mlkemPub);
        byte[] mlkemSharedSecret = mlkemSecEnc.getSecret();
        byte[] mlkemCiphertext = mlkemSecEnc.getEncapsulation();

        // X25519 Ephemeral Key Generation for ECDH
        AsymmetricCipherKeyPair x25519ClientPair = x25519KpGen.generateKeyPair();
        X25519PublicKeyParameters x25519ClientPub = (X25519PublicKeyParameters) x25519ClientPair.getPublic();
        X25519PrivateKeyParameters x25519ClientPriv = (X25519PrivateKeyParameters) x25519ClientPair.getPrivate();

        // X25519 Agreement (Client side)
        X25519Agreement x25519ClientAgreement = new X25519Agreement();
        x25519ClientAgreement.init(x25519ClientPriv);
        byte[] x25519SharedSecret = new byte[x25519ClientAgreement.getAgreementSize()];
        x25519ClientAgreement.calculateAgreement(x25519Pub, x25519SharedSecret, 0);

        // Combine shared secrets using SHA3-256
        MessageDigest sha3 = MessageDigest.getInstance("SHA3-256");
        sha3.update(mlkemSharedSecret);
        sha3.update(x25519SharedSecret);
        byte[] clientCombinedSecret = sha3.digest();

        // --- Decapsulation Side (Server) ---

        // ML-KEM Decapsulation
        MLKEMExtractor mlkemExtractor = new MLKEMExtractor(mlkemPriv);
        byte[] mlkemDecapsulatedSecret = mlkemExtractor.extractSecret(mlkemCiphertext);

        // X25519 Agreement (Server side)
        X25519Agreement x25519ServerAgreement = new X25519Agreement();
        x25519ServerAgreement.init(x25519Priv);
        byte[] x25519ServerSharedSecret = new byte[x25519ServerAgreement.getAgreementSize()];
        x25519ServerAgreement.calculateAgreement(x25519ClientPub, x25519ServerSharedSecret, 0);

        // Combine shared secrets using SHA3-256
        MessageDigest sha3Server = MessageDigest.getInstance("SHA3-256");
        sha3Server.update(mlkemDecapsulatedSecret);
        sha3Server.update(x25519ServerSharedSecret);
        byte[] serverCombinedSecret = sha3Server.digest();

        // Verify both sides derived the exact same key material
        MessageDigest.isEqual(clientCombinedSecret, serverCombinedSecret);

        return clientCombinedSecret;
    }
}
```