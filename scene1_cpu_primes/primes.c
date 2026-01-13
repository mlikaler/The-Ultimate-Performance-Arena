#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define LIMIT 10000000

int main()
{
    // 使用 char 数组，比 int 节省内存，且比位操作更利于 CPU 流水线
    char *sieve = (char *)malloc(LIMIT + 1);
    if (!sieve)
        return 1;

    // 初始化：假设都是素数 (1)
    memset(sieve, 1, LIMIT + 1);

    sieve[0] = 0;
    sieve[1] = 0;

    int sqrt_limit = (int)sqrt(LIMIT);

    for (int i = 2; i <= sqrt_limit; ++i)
    {
        if (sieve[i])
        {
            // 从 i*i 开始筛选
            for (int j = i * i; j <= LIMIT; j += i)
            {
                sieve[j] = 0;
            }
        }
    }

    int count = 0;
    for (int i = 0; i <= LIMIT; ++i)
    {
        if (sieve[i])
        {
            count++;
        }
    }

    printf("Primes found: %d\n", count);

    free(sieve);
    return 0;
}