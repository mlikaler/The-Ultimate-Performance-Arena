const LIMIT = 10000000;

function run() {
    // Uint8Array 初始化默认为 0
    // 我们定义 1 为素数，0 为非素数，或者反过来。
    // 为了和 C 代码一致，我们先全部填 1
    const sieve = new Uint8Array(LIMIT + 1);
    sieve.fill(1);
    
    sieve[0] = 0;
    sieve[1] = 0;
    
    const sqrtLimit = Math.floor(Math.sqrt(LIMIT));
    
    for (let i = 2; i <= sqrtLimit; i++) {
        if (sieve[i] === 1) {
            for (let j = i * i; j <= LIMIT; j += i) {
                sieve[j] = 0;
            }
        }
    }
    
    let count = 0;
    for (let i = 0; i <= LIMIT; i++) {
        if (sieve[i] === 1) {
            count++;
        }
    }
    
    console.log(`Primes found: ${count}`);
}

run();