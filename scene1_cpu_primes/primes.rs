fn main() {
    const LIMIT: usize = 10_000_000;
    
    // vec![true; N] 在 Rust 中非常高效
    let mut sieve = vec![true; LIMIT + 1];
    sieve[0] = false;
    sieve[1] = false;

    let sqrt_limit = (LIMIT as f64).sqrt() as usize;

    for i in 2..=sqrt_limit {
        if sieve[i] {
            // Step loop
            let mut j = i * i;
            while j <= LIMIT {
                sieve[j] = false;
                j += i;
            }
        }
    }

    let count: usize = sieve.iter().filter(|&&x| x).count();
    println!("Primes found: {}", count);
}