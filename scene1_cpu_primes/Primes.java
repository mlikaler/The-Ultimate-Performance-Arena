public class Primes {
    private static final int LIMIT = 10_000_000;

    public static void main(String[] args) {
        boolean[] sieve = new boolean[LIMIT + 1];
        
        // Java 默认为 false，我们反转逻辑或手动置 true
        // 手动置 true
        for (int i = 0; i <= LIMIT; i++) {
            sieve[i] = true;
        }
        sieve[0] = false;
        sieve[1] = false;

        int sqrtLimit = (int) Math.sqrt(LIMIT);

        for (int i = 2; i <= sqrtLimit; i++) {
            if (sieve[i]) {
                for (int j = i * i; j <= LIMIT; j += i) {
                    sieve[j] = false;
                }
            }
        }

        int count = 0;
        for (int i = 0; i <= LIMIT; i++) {
            if (sieve[i]) {
                count++;
            }
        }

        System.out.println("Primes found: " + count);
    }
}