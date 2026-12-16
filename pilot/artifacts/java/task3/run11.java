```java
import org.bouncycastle.crypto.AsymmetricCipherKeyPair;
import org.bouncycastle.crypto.generators.X25519KeyPairGenerator;
import org.bouncycastle.crypto.params.X25519KeyGenerationParameters;
import org.bouncycastle.crypto.params.X25519PrivateKeyParameters;
import org.bouncycastle.crypto.params.X25519PublicKeyParameters;
import org.bouncycastle.pqc.crypto.mlkem.MLKEMExtractor;
import org.bouncycastle.pqc.crypto.mlkem.MLKEMGenerator;
import org.bouncycastle.pqc.crypto.mlkem.MLKEMKeyGenerationParameters;
import org.bouncycastle.pqc.crypto.mlkem.MLKEMKeyPairGenerator;
import org.bouncycastle.pqc.crypto.mlkem.MLKEMParameters;
import org.bouncycastle.pqc.crypto.mlkem.MLKEMPrivateKeyParameters;
import org.bouncycastle.pqc.crypto.mlkem.MLKEMPublicKeyParameters;

import java.security.SecureRandom;
import java.security.MessageDigest;

public class HybridKeyEstablishment {

    public static class HybridSessionResult {
        private final byte[] clientCiphertext;
        private final byte[] serverSharedSecret;
        private final byte[] clientSharedSecret;

        public HybridSessionResult(byte[] clientCiphertext, byte[] serverSharedSecret, byte[] clientSharedSecret) {
            this.clientCiphertext = clientCiphertext;
            this.serverSharedSecret = serverSharedSecret;
            this.clientSharedSecret = clientSharedSecret;
        }

        public byte[] getClientCiphertext() { return clientCiphertext; }
        public byte[] getServerSharedSecret() { return serverSharedSecret; }
        public byte[] getClientSharedSecret() { return clientSharedSecret; }
    }

    public static HybridSessionResult performHybridKeyEstablishment() throws Exception {
        SecureRandom random = new SecureRandom();

        // 1. Generate ML-KEM-768 Key Pair (PQC)
        MLKEMKeyPairGenerator mlKemKpGen = new MLKEMKeyPairGenerator();
        mlKemKpGen.init(new MLKEMKeyGenerationParameters(random, MLKEMParameters.ml_kem_768));
        AsymmetricCipherKeyPair mlKemKeyPair = mlKemKpGen.generateKeyPair();
        MLKEMPublicKeyParameters mlKemPubKey = (MLKEMPublicKeyParameters) mlKemKeyPair.getPublic();
        MLKEMPrivateKeyParameters mlKemPrivKey = (MLKEMPrivateKeyParameters) mlKemKeyPair.getPrivate();

        // 2. Generate X25519 Key Pair (Classical)
        X25519KeyPairGenerator x25519KpGen = new X25519KeyPairGenerator();
        x25519KpGen.init(new X25519KeyGenerationParameters(random));
        AsymmetricCipherKeyPair x25519KeyPair = x25519KpGen.generateKeyPair();
        X25519PublicKeyParameters x25519PubKey = (X25519PublicKeyParameters) x25519KeyPair.getPublic();
        X25519PrivateKeyParameters x25519PrivKey = (X25519PrivateKeyParameters) x25519KeyPair.getPrivate();

        // 3. Client Side: Encapsulate both
        // ML-KEM Encapsulation
        MLKEMGenerator mlKemGenerator = new MLKEMGenerator(random);
        org.bouncycastle.crypto.EncapsulatedSecretProducer encProducer = mlKemGenerator.generateEncapsulated(mlKemPubKey);
        byte[] mlKemCiphertext = encProducer.getEncapsulation();
        byte[] mlKemSharedSecretClient = encProducer.getSecret();

        // X25519 Ephemeral Key Pair Generation for Client's contribution
        AsymmetricCipherKeyPair x25519ClientEphemeral = x25519KpGen.generateKeyPair();
        X25519PublicKeyParameters x25519ClientPub = (X25519PublicKeyParameters) x25519ClientEphemeral.getPublic();
        X25519PrivateKeyParameters x25519ClientPriv = (X25519PrivateKeyParameters) x25519ClientEphemeral.getPrivate();

        // Compute X25519 Shared Secret on Client side
        byte[] x25519SharedSecretClient = new byte[32];
        x25519ClientPriv.generateSecret(x25519PubKey, x25519SharedSecretClient, 0);

        // Package Client Ciphertext (ML-KEM Ciphertext || X25519 Client Public Key)
        byte[] x25519ClientPubBytes = new byte[32];
        x25519ClientPub.encode(x25519ClientPubBytes, 0);
        
        byte[] clientCiphertext = new byte[mlKemCiphertext.length + x25519ClientPubBytes.length];
        System.arraycopy(mlKemCiphertext, 0, clientCiphertext, 0, mlKemCiphertext.length);
        System.arraycopy(x25519ClientPubBytes, 0, clientCiphertext, mlKemCiphertext.length, x25519ClientPubBytes.length);

        // Combine Client Shared Secrets via SHA3-256
        byte[] clientSharedSecret = combineSecretsSha3_256(mlKemSharedSecretClient, x25519SharedSecretClient);

        // 4. Server Side: Decapsulate both
        // Extract ML-KEM and X25519 parts from client ciphertext
        byte[] receivedMlKemCt = new byte[mlKemCiphertext.length];
        System.arraycopy(clientCiphertext, 0, receivedMlKemCt, 0, mlKemCiphertext.length);

        byte[] receivedX25519PubBytes = new byte[32];
        System.arraycopy(clientCiphertext, mlKemCiphertext.length, receivedX25519PubBytes, 0, 32);
        X25519PublicKeyParameters receivedX25519ClientPub = new X25519PublicKeyParameters(receivedX25519PubBytes, 0);

        // ML-KEM Decapsulation
        MLKEMExtractor mlKemExtractor = new MLKEMExtractor(mlKemPrivKey);
        byte[] mlKemSharedSecretServer = mlKemExtractor.extractSecret(receivedMlKemCt);

        // X25519 Decapsulation (ECDH)
        byte[] x25519SharedSecretServer = new byte[32];
        x25519PrivKey.generateSecret(receivedX25519ClientPub, x25519SharedSecretServer, 0);

        // Combine Server Shared Secrets via SHA3-256
        byte[] serverSharedSecret = combineSecretsSha3_256(mlKemSharedSecretServer, x25519SharedSecretServer);

        return new HybridSessionResult(clientCiphertext, serverSharedSecret, clientSharedSecret);
    }

    private static byte[] combineSecretsSha3_256(byte[] pqcSecret, byte[] classicalSecret) throws Exception {
        MessageDigest digest = MessageDigest.getInstance("SHA3-256");
        digest.update(pqcSecret);
        digest.update(classicalSecret);
        return digest.digest();
    }
}
```