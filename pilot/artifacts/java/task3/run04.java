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
        public final byte[] clientCiphertext;
        public final byte[] clientSharedSecret;
        public final byte[] serverSharedSecret;

        public HybridSessionResult(byte[] clientCiphertext, byte[] clientSharedSecret, byte[] serverSharedSecret) {
            this.clientCiphertext = clientCiphertext;
            this.clientSharedSecret = clientSharedSecret;
            this.serverSharedSecret = serverSharedSecret;
        }
    }

    public static HybridSessionResult performHybridKeyEstablishment() throws Exception {
        SecureRandom random = new SecureRandom();

        // 1. Generate Classical (X25519) Key Pairs
        X25519KeyPairGenerator x25519Gen = new X25519KeyPairGenerator();
        x25519Gen.init(new X25519KeyGenerationParameters(random));
        AsymmetricCipherKeyPair serverX25519Pair = x25519Gen.generateKeyPair();
        AsymmetricCipherKeyPair clientX25519Pair = x25519Gen.generateKeyPair();

        X25519PrivateKeyParameters serverX25519Priv = (X25519PrivateKeyParameters) serverX25519Pair.getPrivate();
        X25519PublicKeyParameters serverX25519Pub = (X25519PublicKeyParameters) serverX25519Pair.getPublic();
        X25519PrivateKeyParameters clientX25519Priv = (X25519PrivateKeyParameters) clientX25519Pair.getPrivate();
        X25519PublicKeyParameters clientX25519Pub = (X25519PublicKeyParameters) clientX25519Pair.getPublic();

        // 2. Generate PQC (ML-KEM-768) Key Pairs
        MLKEMParameters mlKemParams = MLKEMParameters.ml_kem_768;
        org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyPairGenerator mlKemGen = 
            new org.bouncycastle.pqc.crypto.crystals.mlkem.MLKEMKeyPairGenerator();
        mlKemGen.init(new MLKEMKeyGenerationParameters(random, mlKemParams));
        AsymmetricCipherKeyPair serverMlKemPair = mlKemGen.generateKeyPair();

        MLKEMPublicKeyParameters serverMlKemPub = (MLKEMPublicKeyParameters) serverMlKemPair.getPublic();
        MLKEMPrivateKeyParameters serverMlKemPriv = (MLKEMPrivateKeyParameters) serverMlKemPair.getPrivate();

        // 3. Client Side Encapsulation & Agreement
        // X25519 shared secret between client private and server public
        byte[] clientX25519Shared = new byte[32];
        X25519Agreement x25519ClientAgreement = new X25519Agreement();
        x25519ClientAgreement.init(clientX25519Priv);
        x25519ClientAgreement.calculateAgreement(serverX25519Pub, clientX25519Shared, 0);

        // ML-KEM encapsulation using server's public key
        MLKEMGenerator mlKemGenerator = new MLKEMGenerator(random);
        SecretWithEncapsulation mlKemEncapsulation = mlKemGenerator.generateEncapsulated(serverMlKemPub);
        byte[] clientMlKemShared = mlKemEncapsulation.getSecret();
        byte[] mlKemCiphertext = mlKemEncapsulation.getEncapsulation();

        // Combine Client Shared Secrets via SHA3-256
        MessageDigest sha3Client = MessageDigest.getInstance("SHA3-256");
        sha3Client.update(clientX25519Shared);
        sha3Client.update(clientMlKemShared);
        byte[] clientFinalSharedSecret = sha3Client.digest();

        // Package client ciphertext (concatenating X25519 public key and ML-KEM ciphertext)
        byte[] clientX25519PubBytes = clientX25519Pub.getEncoded();
        byte[] combinedCiphertext = new byte[clientX25519PubBytes.length + mlKemCiphertext.length];
        System.arraycopy(clientX25519PubBytes, 0, combinedCiphertext, 0, clientX25519PubBytes.length);
        System.arraycopy(mlKemCiphertext, 0, combinedCiphertext, clientX25519PubBytes.length, mlKemCiphertext.length);

        // 4. Server Side Decapsulation & Agreement
        // Parse combined ciphertext
        byte[] receivedX25519PubBytes = new byte[32];
        byte[] receivedMlKemCt = new byte[mlKemCiphertext.length];
        System.arraycopy(combinedCiphertext, 0, receivedX25519PubBytes, 0, 32);
        System.arraycopy(combinedCiphertext, 32, receivedMlKemCt, 0, mlKemCiphertext.length);

        X25519PublicKeyParameters receivedClientX25519Pub = new X25519PublicKeyParameters(receivedX25519PubBytes, 0);

        // X25519 shared secret between server private and received client public
        byte[] serverX25519Shared = new byte[32];
        X25519Agreement x25519ServerAgreement = new X25519Agreement();
        x25519ServerAgreement.init(serverX25519Priv);
        x25519ServerAgreement.calculateAgreement(receivedClientX25519Pub, serverX25519Shared, 0);

        // ML-KEM decapsulation using server's private key
        MLKEMExtractor mlKemExtractor = new MLKEMExtractor(serverMlKemPriv);
        byte[] serverMlKemShared = mlKemExtractor.extractSecret(receivedMlKemCt);

        // Combine Server Shared Secrets via SHA3-256
        MessageDigest sha3Server = MessageDigest.getInstance("SHA3-256");
        sha3Server.update(serverX25519Shared);
        sha3Server.update(serverMlKemShared);
        byte[] serverFinalSharedSecret = sha3Server.digest();

        return new HybridSessionResult(combinedCiphertext, clientFinalSharedSecret, serverFinalSharedSecret);
    }
}
```