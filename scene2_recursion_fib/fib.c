#include <stdio.h>
#include <stdlib.h>

long fib(long n) {
    if (n <= 1) return n;
    return fib(n - 1) + fib(n - 2);
}

int main(int argc, char *argv[]) {
    long n = 40;
    if (argc > 1) {
        n = atol(argv[1]);
    }
    
    long result = fib(n);
    printf("Fib(%ld) = %ld\n", n, result);
    return 0;
}