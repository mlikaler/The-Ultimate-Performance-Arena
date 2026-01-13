#!/bin/bash

echo "========================================"
echo "       System Hardware & OS Info        "
echo "========================================"

# 1. 内核版本检测
echo -n "OS Kernel:    "
uname -sr

# 2. 内存大小检测 (尝试使用 free，回退到 /proc/meminfo)
echo -n "Total Memory: "
if command -v free >/dev/null 2>&1; then
    # Linux standard
    free -h | awk '/^Mem:/ {print $2}'
elif [ -f /proc/meminfo ]; then
    # Linux fallback
    grep MemTotal /proc/meminfo | awk '{printf "%.2f GB\n", $2/1024/1024}'
elif [ "$(uname)" == "Darwin" ]; then
    # macOS support
    sysctl -n hw.memsize | awk '{printf "%.2f GB\n", $1/1024/1024/1024}'
else
    echo "Unknown"
fi

# 3. CPU 型号检测
echo -n "CPU Model:    "
if [ -f /proc/cpuinfo ]; then
    grep -m1 'model name' /proc/cpuinfo | cut -d: -f2 | sed 's/^[ \t]*//'
elif [ "$(uname)" == "Darwin" ]; then
    sysctl -n machdep.cpu.brand_string
else
    echo "Unknown"
fi

echo -e "\n========================================"
echo "          Toolchain Versions            "
echo "========================================"

# 辅助函数：打印版本或提示未安装
check_version() {
    local name=$1
    local cmd_str=$2
    echo -n "$name: "
    # 填充空格以对齐
    local spaces=$(( 16 - ${#name} ))
    for i in $(seq 1 $spaces); do echo -n " "; done
    
    if eval "$cmd_str" >/dev/null 2>&1; then
        # 执行命令并只取第一行
        eval "$cmd_str" | head -n1
    else
        echo "Not Installed"
    fi
}

check_version "C (GCC)" "gcc --version"
check_version "C++ (G++)" "g++ --version"
check_version "ASM (NASM)" "nasm -v"
check_version "Rust" "rustc --version"
check_version "Go" "go version"
check_version "Java" "java -version 2>&1"
check_version "C# (.NET)" "dotnet --version"
check_version "Node.js" "node --version"
check_version "Python" "python3 --version"
check_version "PHP" "php --version"