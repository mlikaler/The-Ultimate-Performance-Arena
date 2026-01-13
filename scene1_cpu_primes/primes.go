package main

import (
	"fmt"
	"math"
)

const LIMIT = 10000000

func main() {
	sieve := make([]bool, LIMIT+1)
	
	// 初始化，Go 默认是 false，我们反过来逻辑或者手动置 true
	// 为了方便，先手动置 true
	for i := 0; i <= LIMIT; i++ {
		sieve[i] = true
	}
	sieve[0] = false
	sieve[1] = false

	sqrtLimit := int(math.Sqrt(float64(LIMIT)))

	for i := 2; i <= sqrtLimit; i++ {
		if sieve[i] {
			for j := i * i; j <= LIMIT; j += i {
				sieve[j] = false
			}
		}
	}

	count := 0
	for i := 0; i <= LIMIT; i++ {
		if sieve[i] {
			count++
		}
	}

	fmt.Printf("Primes found: %d\n", count)
}