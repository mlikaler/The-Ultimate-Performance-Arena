<?php

function fib($n) {
    if ($n <= 1) return $n;
    return fib($n - 1) + fib($n - 2);
}

$n = 40;
if ($argc > 1) {
    $n = (int)$argv[1];
}

$result = fib($n);
echo "Fib($n) = $result" . PHP_EOL;