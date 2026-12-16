public class Main {
    public static void main(String[] args) throws Exception {
        java.security.KeyPairGenerator x = java.security.KeyPairGenerator.getInstance("X25519");
        x.generateKeyPair();
    }
}
