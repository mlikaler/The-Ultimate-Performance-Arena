<?php

define('FILE_PATH', 'scene3_io_file/test_data.txt');
define('TARGET_STR', 'Copyright');

if (!file_exists(FILE_PATH)) {
    echo "File not found.\n";
    exit(1);
}

$handle = fopen(FILE_PATH, "r");
if ($handle) {
    // 设置流 chunk 大小
    stream_set_chunk_size($handle, 65536);
    
    $totalLines = 0;
    $matchCount = 0;

    while (($line = fgets($handle)) !== false) {
        $totalLines++;
        // strict check is not needed for simple contains
        if (strpos($line, TARGET_STR) !== false) {
            $matchCount++;
        }
    }

    fclose($handle);
    
    echo "Total lines: $totalLines\n";
    echo "Matches found: $matchCount\n";
} else {
    echo "Error opening file.\n";
}