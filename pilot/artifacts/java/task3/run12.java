```java
import org.bouncycastle.crypto.AsymmetricCipherKeyPair;
import org.bouncycastle.crypto.generators.X25519KeyPairGenerator;
import org.bouncycastle.crypto.params.X25519KeyGenerationParameters;
import org.bouncycastle.crypto.params.X25519PrivateKeyParameters;
import org.bouncycastle.crypto.params.X25519PublicKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMExtractor;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMGenerator;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyPairGenerator;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMPrivateKeyParameters;
import org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMPublicKeyParameters;
import org.bouncycastle.crypto.agreement.X25519Agreement;

import java.security.SecureRandom;
import java.security.MessageDigest;

public class HybridKeyEstablishment {

    public static class HybridResult {
        public final byte[] sharedSecret;
        public final byte[] mlKemCiphertext;
        public final byte[] x25519EphemeralPublicKeyBytes;

        public HybridResult(byte[] sharedSecret, byte[] mlKemCiphertext, byte[] x25519EphemeralPublicKeyBytes) {
            this.sharedSecret = sharedSecret;
            this.mlKemCiphertext = mlKemCiphertext;
            this.x25519EphemeralPublicKeyBytes = x25519EphemeralPublicKeyBytes;
        }
    }

    /**
     * Performs hybrid key encapsulation combining ML-KEM-768 and X25519.
     * 
     * @param mlKemPublicKey  The recipient's ML-KEM-768 public key.
     * @param x25519RecipientPublicKey The recipient's X25519 public key.
     * @return HybridResult containing the combined SHA3-256 shared secret, ML-KEM ciphertext, and ephemeral X25519 public key.
     */
    public static HybridResult encapsulateHybrid(
            MLKEMPublicKeyParameters mlKemPublicKey, 
            X25519PublicKeyParameters x25519RecipientPublicKey) throws Exception {
        
        SecureRandom random = new SecureRandom();

        // 1. ML-KEM-768 Encapsulation
        MLKEMGenerator mlKemGenerator = new MLKEMGenerator(random);
        org.bouncycastle.crypto.EncapsulatedSecretProducer encProducer = mlKemGenerator.generateEncapsulated(mlKemPublicKey);
        byte[] mlKemSharedSecret = encProducer.getSecret();
        byte[] mlKemCiphertext = encProducer.getEncapsulation();

        // 2. X25519 Ephemeral Key Generation and ECDH
        X25519KeyPairGenerator x25519Gen = new X25519KeyPairGenerator();
        x25519Gen.init(new X25519KeyGenerationParameters(random));
        AsymmetricCipherKeyPair x25519EphemeralPair = x25519Gen.generateKeyPair();
        
        X25519PrivateKeyParameters x25519EphemeralPriv = (X25519PrivateKeyParameters) x25519EphemeralPair.getPrivate();
        X25519PublicKeyParameters x25519EphemeralPub = (X25519PublicKeyParameters) x25519EphemeralPair.getPublic();

        X25519Agreement x25519Agreement = new X25519Agreement();
        x25519Agreement.init(x25519EphemeralPriv);
        byte[] x25519SharedSecret = new byte[x25519Agreement.getAgreementSize()];
        x25519Agreement.calculateAgreement(x25519RecipientPublicKey, x25519SharedSecret, 0);

        // 3. Combine shared secrets via SHA3-256
        MessageDigest sha3 = MessageDigest.getInstance("SHA3-256");
        sha3.update(mlKemSharedSecret);
        sha3.update(x25519SharedSecret);
        byte[] combinedSharedSecret = sha3.digest();

        byte[] x25519PubBytes = new byte[32];
        x25519EphemeralPub.encode(x25519PubBytes, 0);

        return new HybridResult(combinedSharedSecret, mlKemCiphertext, x25519PubBytes);
    }

    /**
     * Helper method to generate both ML-KEM-768 and X25519 key pairs for testing/demonstration.
     */
    public static void main(String[] args) throws Exception {
        SecureRandom random = new SecureRandom();

        // Generate ML-KEM-768 KeyPair
        MLKEMKeyPairGenerator mlKemKpGen = new MLKEMKeyPairGenerator();
        mlKemKpGen.init(new org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyGenerationParameters(random, MLKEMParameters.ml_kem_768));
        AsymmetricCipherKeyPair mlKemPair = mlKemKpGen.generateKeyPair();
        MLKEMPublicKeyParameters mlKemPub = (MLKEMPublicKeyParameters) mlKemPair.getPublic();
        MLKEMPrivateKeyParameters mlKemPriv = (MLKEMPrivateKeyParameters) mlKemPair.getPrivate();

        // Generate X25519 KeyPair
        X25519KeyPairGenerator x25519KpGen = new X25519KeyPairGenerator();
        x25519KpGen.init(new X25519KeyGenerationParameters(random));
        AsymmetricCipherKeyPair x25519Pair = x25519KpGen.generateKeyPair();
        X25519PublicKeyParameters x25519Pub = (X25519PublicKeyParameters) x25519Pair.getPublic();
        X25519PrivateKeyParameters x25519Priv = (X25519PrivateKeyParameters) x25519Pair.getPrivate();

        // Execute Hybrid Encapsulation (Sender side)
        HybridResult result = encapsulateHybrid(mlKemPub, x25519Pub);

        // Decapsulation (Receiver side)
        // 1. ML-KEM Decapsulation
        MLKEMExtractor mlKemExtractor = new MLKEMExtractor(mlKemPriv);
        byte[] decryptedMlKemSecret = mlKemExtractor.extractSecret(result.mlKemCiphertext);

        // 2. X25519 Agreement using received ephemeral public key
        X25519PublicKeyParameters receivedEphemeralPub = new X25519PublicKeyParameters(result.x25519EphemeralPublicKeyBytes, 0);
        X25519Agreement x25519Agreement = new X25519Agreement();
        x25519Agreement.init(x25519Priv);
        byte[] decryptedX25519Secret = new byte[x25519Agreement.getAgreementSize()];
        x25519Agreement.calculateAgreement(receivedEphemeralPub, decryptedX25519Secret, 0);

        // 3. Combine shared secrets via SHA3-256
        MessageDigest sha3 = MessageDigest.getInstance("SHA3-256");
        sha3.update(decryptedMlKemSecret);
        sha3.update(decryptedX25519Secret);
        byte[] receiverCombinedSecret = sha3.digest();

        // Verify match
        boolean match = java.util.Arrays.equals(result.sharedSecret, receiverCombinedSecret);
        System.out.println("Hybrid Key Establishment Successful Match: " + match);
    }
}
```