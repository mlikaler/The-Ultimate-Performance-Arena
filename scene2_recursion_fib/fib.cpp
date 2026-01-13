#include <iostream>
#include <string>

long fib(long n) {
    if (n <= 1) return n;
    return fib(n - 1) + fib(n - 2);
}

int main(int argc, char* argv[]) {
    long n = 40;
    if (argc > 1) {
        n = std::stol(argv[1]);
    }
    
    long result = fib(n);
    std::cout << "Fib(" << n << ") = " << result << std::endl;
    return 0;
}