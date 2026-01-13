import java.util.ArrayList;
import java.util.List;
import java.util.concurrent.*;

public class Pi {
    private static final int TOTAL_ITERATIONS = 100_000_000;
    private static final int NUM_THREADS = 8;
    private static final int ITERATIONS_PER_THREAD = TOTAL_ITERATIONS / NUM_THREADS;

    public static void main(String[] args) throws InterruptedException, ExecutionException {
        // 使用 WorkStealingPool (ForkJoinPool)
        ExecutorService executor = Executors.newFixedThreadPool(NUM_THREADS);
        List<Future<Long>> results = new ArrayList<>();

        for (int i = 0; i < NUM_THREADS; i++) {
            results.add(executor.submit(() -> {
                long hits = 0;
                // ThreadLocalRandom 避免了并发竞争
                ThreadLocalRandom rng = ThreadLocalRandom.current();
                for (int j = 0; j < ITERATIONS_PER_THREAD; j++) {
                    double x = rng.nextDouble();
                    double y = rng.nextDouble();
                    if (x * x + y * y <= 1.0) {
                        hits++;
                    }
                }
                return hits;
            }));
        }

        long totalHits = 0;
        for (Future<Long> f : results) {
            totalHits += f.get();
        }

        executor.shutdown();

        double pi = 4.0 * totalHits / TOTAL_ITERATIONS;
        System.out.println("Pi: " + pi);
    }
}