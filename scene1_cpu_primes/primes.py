import math

LIMIT = 10_000_000

def main():
    # bytearray 初始化为 1 (True)
    sieve = bytearray([1]) * (LIMIT + 1)
    
    sieve[0] = 0
    sieve[1] = 0
    
    sqrt_limit = int(math.isqrt(LIMIT))
    
    for i in range(2, sqrt_limit + 1):
        if sieve[i]:
            # 切片赋值通常比循环快，但在筛法中步长不为1
            # Python 的 range 步长赋值 sieve[i*i::i] = ... 
            # 是极致优化的关键，比 while loop 快很多
            sieve[i*i : LIMIT+1 : i] = bytes([0]) * len(sieve[i*i : LIMIT+1 : i])
            
    # sum(sieve) 统计所有为 1 的字节
    count = sum(sieve)
    print(f"Primes found: {count}")

if __name__ == "__main__":
    main()