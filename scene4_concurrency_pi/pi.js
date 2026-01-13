const { Worker, isMainThread, parentPort, workerData } = require('worker_threads');

const TOTAL_ITERATIONS = 100000000;
const NUM_THREADS = 8;
const ITERATIONS_PER_THREAD = Math.floor(TOTAL_ITERATIONS / NUM_THREADS);

if (isMainThread) {
    let completedWorkers = 0;
    let totalHits = 0;

    for (let i = 0; i < NUM_THREADS; i++) {
        const worker = new Worker(__filename, {
            workerData: { iterations: ITERATIONS_PER_THREAD }
        });

        worker.on('message', (hits) => {
            totalHits += hits;
            completedWorkers++;
            if (completedWorkers === NUM_THREADS) {
                const pi = 4.0 * totalHits / TOTAL_ITERATIONS;
                console.log(`Pi: ${pi}`);
            }
        });
    }
} else {
    // Worker code
    let hits = 0;
    const count = workerData.iterations;
    for (let i = 0; i < count; i++) {
        // Math.random() 在 V8 中对于单个 worker 是足够快的
        const x = Math.random();
        const y = Math.random();
        if (x * x + y * y <= 1.0) {
            hits++;
        }
    }
    parentPort.postMessage(hits);
}