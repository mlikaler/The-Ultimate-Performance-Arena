function fib(n) {
    if (n <= 1) return n;
    return fib(n - 1) + fib(n - 2);
}

const args = process.argv.slice(2);
const n = args.length > 0 ? parseInt(args[0]) : 40;

const result = fib(n);
console.log(`Fib(${n}) = ${result}`);