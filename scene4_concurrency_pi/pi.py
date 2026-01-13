import multiprocessing
import random
import sys

TOTAL_ITERATIONS = 100_000_000
NUM_PROCESSES = 8
ITERATIONS_PER_PROCESS = TOTAL_ITERATIONS // NUM_PROCESSES

def compute_chunk(iterations):
    hits = 0
    # 局部变量查找比全局快
    rand = random.random 
    for _ in range(iterations):
        x = rand()
        y = rand()
        if x*x + y*y <= 1.0:
            hits += 1
    return hits

def main():
    with multiprocessing.Pool(processes=NUM_PROCESSES) as pool:
        # 分发任务
        results = pool.map(compute_chunk, [ITERATIONS_PER_PROCESS] * NUM_PROCESSES)
    
    total_hits = sum(results)
    pi = 4.0 * total_hits / TOTAL_ITERATIONS
    print(f"Pi: {pi}")

if __name__ == '__main__':
    main()