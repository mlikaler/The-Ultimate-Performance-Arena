#include <iostream>
#include <vector>
#include <thread>
#include <atomic>
#include <random>

const int TOTAL_ITERATIONS = 100000000;
const int NUM_THREADS = 8;
const int ITERATIONS_PER_THREAD = TOTAL_ITERATIONS / NUM_THREADS;

// 使用 atomic 汇总结果
std::atomic<long long> global_hits(0);

void worker(int seed_offset) {
    // 线程独立的随机数引擎
    // std::mt19937 稍重，这里为了速度使用 minstd_rand (LCG) 或自定义
    // 为了性能测试公平性，使用轻量级引擎
    std::minstd_rand rng(seed_offset + 12345);
    std::uniform_real_distribution<double> dist(0.0, 1.0);

    long long local_hits = 0;
    for (int i = 0; i < ITERATIONS_PER_THREAD; ++i) {
        double x = dist(rng);
        double y = dist(rng);
        if (x * x + y * y <= 1.0) {
            local_hits++;
        }
    }
    
    global_hits += local_hits;
}

int main() {
    std::vector<std::thread> threads;
    
    for (int i = 0; i < NUM_THREADS; ++i) {
        threads.emplace_back(worker, i);
    }
    
    for (auto& t : threads) {
        t.join();
    }
    
    double pi = 4.0 * global_hits / TOTAL_ITERATIONS;
    std::cout << "Pi: " << pi << std::endl;
    
    return 0;
}