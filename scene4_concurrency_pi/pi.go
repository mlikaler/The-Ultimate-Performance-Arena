package main

import (
	"fmt"
	"math/rand"
	"sync"
	"sync/atomic"
	"time"
)

const TOTAL_ITERATIONS = 100_000_000
const NUM_WORKERS = 8
const ITERATIONS_PER_WORKER = TOTAL_ITERATIONS / NUM_WORKERS

func main() {
	var wg sync.WaitGroup
	var totalHits int64

	wg.Add(NUM_WORKERS)

	for i := 0; i < NUM_WORKERS; i++ {
		go func(seedOffset int) {
			defer wg.Done()
			// 每个 Goroutine 必须有自己的 Source，否则会有锁竞争
			r := rand.New(rand.NewSource(time.Now().UnixNano() + int64(seedOffset)))
			
			localHits := 0
			for j := 0; j < ITERATIONS_PER_WORKER; j++ {
				x := r.Float64()
				y := r.Float64()
				if x*x+y*y <= 1.0 {
					localHits++
				}
			}
			atomic.AddInt64(&totalHits, int64(localHits))
		}(i)
	}

	wg.Wait()

	pi := 4.0 * float64(totalHits) / float64(TOTAL_ITERATIONS)
	fmt.Printf("Pi: %.10f\n", pi)
}