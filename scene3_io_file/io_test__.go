package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

const FILE_PATH = "scene3_io_file/test_data.txt"
const TARGET_STR = "Copyright"

func main() {
	file, err := os.Open(FILE_PATH)
	if err != nil {
		panic(err)
	}
	defer file.Close()

	// 默认缓冲区 4KB，Scanner 内部可增长
	scanner := bufio.NewScanner(file)
	
	// 分配一个更大的初始 Buffer 可以稍微提升性能
	buf := make([]byte, 64*1024)
	scanner.Buffer(buf, 10*1024*1024) // max 10MB line

	var totalLines int64 = 0
	var matchCount int64 = 0

	for scanner.Scan() {
		totalLines++
		// Bytes() 比 Text() 少一次 string 分配，
        // 但为了包含 substring 检查逻辑的公平性，使用 string 检查
		if strings.Contains(scanner.Text(), TARGET_STR) {
			matchCount++
		}
	}

	if err := scanner.Err(); err != nil {
		fmt.Fprintln(os.Stderr, "reading standard input:", err)
	}

	fmt.Printf("Total lines: %d\n", totalLines)
	fmt.Printf("Matches found: %d\n", matchCount)
}