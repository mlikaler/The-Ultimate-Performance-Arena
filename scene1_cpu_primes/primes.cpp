#include <iostream>
#include <vector>
#include <cmath>

const int LIMIT = 10000000;

int main() {
    // 使用 vector<char> 代替 vector<bool> 以获得更好的 CPU 缓存亲和性
    // 并避免位操作开销
    std::vector<char> sieve(LIMIT + 1, 1);
    
    sieve[0] = 0;
    sieve[1] = 0;
    
    int sqrt_limit = std::sqrt(LIMIT);
    
    for (int i = 2; i <= sqrt_limit; ++i) {
        if (sieve[i]) {
            for (int j = i * i; j <= LIMIT; j += i) {
                sieve[j] = 0;
            }
        }
    }
    
    int count = 0;
    for (int i = 0; i <= LIMIT; ++i) {
        if (sieve[i]) {
            count++;
        }
    }
    
    std::cout << "Primes found: " << count << std::endl;
    return 0;
}