using System;
using System.Threading;
using System.Threading.Tasks;

const int TOTAL_ITERATIONS = 100_000_000;
const int NUM_THREADS = 8;
const int ITERATIONS_PER_THREAD = TOTAL_ITERATIONS / NUM_THREADS;

long totalHits = 0;

Parallel.For(0, NUM_THREADS,
    // 本地状态初始化
    () => 0L, 
    // 循环体
    (i, loopState, localHits) => 
    {
        // Random.Shared 在 .NET 6+ 是线程安全的，但在紧密循环中
        // 创建本地 Random 实例通常更快，避免内部实现的开销
        // 为了极致性能，我们使用 System.Random 实例
        var rng = new Random(i * 12345);
        for (int j = 0; j < ITERATIONS_PER_THREAD; j++)
        {
            double x = rng.NextDouble();
            double y = rng.NextDouble();
            if (x * x + y * y <= 1.0)
            {
                localHits++;
            }
        }
        return localHits;
    },
    // 线程结束时的聚合操作
    (finalLocalHits) => 
    {
        Interlocked.Add(ref totalHits, finalLocalHits);
    }
);

double pi = 4.0 * totalHits / TOTAL_ITERATIONS;
Console.WriteLine($"Pi: {pi}");