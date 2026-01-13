<?php

const LIMIT = 10000000;

// 使用 SplFixedArray 比普通 array 省内存且快
$sieve = new SplFixedArray(LIMIT + 1);

// 初始化：默认是 null，手动置 true
for ($i = 0; $i <= LIMIT; $i++) {
    $sieve[$i] = true;
}

$sieve[0] = false;
$sieve[1] = false;

$sqrtLimit = (int)sqrt(LIMIT);

for ($i = 2; $i <= $sqrtLimit; $i++) {
    if ($sieve[$i]) {
        for ($j = $i * $i; $j <= LIMIT; $j += $i) {
            $sieve[$j] = false;
        }
    }
}

$count = 0;
for ($i = 0; $i <= LIMIT; $i++) {
    if ($sieve[$i]) {
        $count++;
    }
}

echo "Primes found: $count" . PHP_EOL;