use std::thread;

const TOTAL_ITERATIONS: usize = 100_000_000;
const NUM_THREADS: usize = 8;
const ITERATIONS_PER_THREAD: usize = TOTAL_ITERATIONS / NUM_THREADS;

// 简单的 Xorshift RNG，避免引入外部依赖
struct Xorshift {
    state: u32,
}

impl Xorshift {
    fn new(seed: u32) -> Self {
        Self { state: if seed == 0 { 1 } else { seed } }
    }

    // 生成 [0, 1) 的 f64
    fn next_f64(&mut self) -> f64 {
        let mut x = self.state;
        x ^= x << 13;
        x ^= x >> 17;
        x ^= x << 5;
        self.state = x;
        // 归一化到 [0, 1)
        (x as f64) / (u32::MAX as f64)
    }
}

fn main() {
    let mut handles = vec![];

    for i in 0..NUM_THREADS {
        handles.push(thread::spawn(move || {
            let mut rng = Xorshift::new(i as u32 + 12345);
            let mut hits = 0;
            
            for _ in 0..ITERATIONS_PER_THREAD {
                let x = rng.next_f64();
                let y = rng.next_f64();
                if x * x + y * y <= 1.0 {
                    hits += 1;
                }
            }
            hits
        }));
    }

    let mut total_hits = 0;
    for handle in handles {
        total_hits += handle.join().unwrap();
    }

    let pi = 4.0 * (total_hits as f64) / (TOTAL_ITERATIONS as f64);
    println!("Pi: {:.10}", pi);
}