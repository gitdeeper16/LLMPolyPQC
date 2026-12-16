import java.security.KeyPairGenerator;
public class Main {
    public static void main(String[] args) throws Exception {
        KeyPairGenerator gen = KeyPairGenerator.getInstance("RSA");
        gen.initialize(2048);
        gen.generateKeyPair();
    }
}
