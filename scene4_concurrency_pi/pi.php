<?php

$total_iterations = 100000000;
$num_workers = 8;
$iterations_per_worker = (int)($total_iterations / $num_workers);

$pids = [];
$pipes = [];

for ($i = 0; $i < $num_workers; $i++) {
    // 创建通信管道 [read, write]
    $pair = stream_socket_pair(STREAM_PF_UNIX, STREAM_SOCK_STREAM, STREAM_IPPROTO_IP);
    $pipes[$i] = $pair[0]; // 父进程读端

    $pid = pcntl_fork();

    if ($pid == -1) {
        die("Could not fork worker $i");
    } elseif ($pid) {
        // 父进程
        $pids[$i] = $pid;
        fclose($pair[1]); // 关闭父进程中的写端
    } else {
        // 子进程
        fclose($pair[0]); // 关闭子进程中的读端
        
        // 使用 mt_rand (Mersenne Twister) 或 Random\Randomizer (PHP 8.2+)
        // mt_rand 在 PHP 中性能尚可
        $hits = 0;
        $max = mt_getrandmax();
        
        for ($j = 0; $j < $iterations_per_worker; $j++) {
            $x = mt_rand() / $max;
            $y = mt_rand() / $max;
            if (($x*$x + $y*$y) <= 1.0) {
                $hits++;
            }
        }

        // 发送结果
        fwrite($pair[1], (string)$hits);
        fclose($pair[1]);
        exit(0);
    }
}

// 汇总结果
$total_hits = 0;
for ($i = 0; $i < $num_workers; $i++) {
    $content = stream_get_contents($pipes[$i]);
    $total_hits += (int)$content;
    fclose($pipes[$i]);
    pcntl_waitpid($pids[$i], $status);
}

$pi = 4.0 * $total_hits / $total_iterations;
echo "Pi: $pi" . PHP_EOL;