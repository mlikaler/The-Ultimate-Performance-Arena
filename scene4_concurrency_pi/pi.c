#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
#include <stdint.h>

#define TOTAL_ITERATIONS 100000000
#define NUM_THREADS 8
#define ITERATIONS_PER_THREAD (TOTAL_ITERATIONS / NUM_THREADS)

// 简单的快速随机数生成器状态
typedef struct {
    uint32_t x;
    uint32_t y;
    uint32_t z;
    uint32_t w;
} xorshift128_state;

// 初始化种子
void xorshift128_init(xorshift128_state *state, uint32_t seed) {
    state->x = seed;
    state->y = seed * 1812433253 + 1;
    state->z = state->y * 1812433253 + 1;
    state->w = state->z * 1812433253 + 1;
}

// 生成随机数 [0, UINT32_MAX]
uint32_t xorshift128(xorshift128_state *state) {
    uint32_t t = state->x;
    t ^= t << 11;
    t ^= t >> 8;
    state->x = state->y;
    state->y = state->z;
    state->z = state->w;
    state->w = state->w ^ (state->w >> 19) ^ t;
    return state->w;
}

void* worker(void* arg) {
    long thread_id = (long)arg;
    long long count = 0;
    
    // 线程独立的 RNG 状态
    xorshift128_state state;
    xorshift128_init(&state, (uint32_t)(thread_id + 12345));

    // 预计算最大值的倒数，将除法转为乘法
    double scale = 1.0 / (double)UINT32_MAX;

    for (int i = 0; i < ITERATIONS_PER_THREAD; i++) {
        double x = xorshift128(&state) * scale;
        double y = xorshift128(&state) * scale;
        
        if (x * x + y * y <= 1.0) {
            count++;
        }
    }
    
    return (void*)count;
}

int main() {
    pthread_t threads[NUM_THREADS];
    long long total_hits = 0;

    for (long i = 0; i < NUM_THREADS; i++) {
        pthread_create(&threads[i], NULL, worker, (void*)i);
    }

    for (int i = 0; i < NUM_THREADS; i++) {
        void* ret;
        pthread_join(threads[i], &ret);
        total_hits += (long long)ret;
    }

    double pi = 4.0 * (double)total_hits / (double)TOTAL_ITERATIONS;
    printf("Pi: %.10f\n", pi);
    
    return 0;
}