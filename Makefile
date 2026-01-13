# Makefile for Performance Benchmark Suite

# ================= 配置区域 =================

# 目录定义
BIN_DIR := bin
RES_DIR := results
DATA_DIR := data_temp

# 编译器/工具定义
CC      := gcc
CXX     := g++
RUSTC   := rustc
GO      := go
JAVAC   := javac
NASM    := nasm
LD      := ld
DOTNET  := dotnet
PYTHON  := python3
NODE    := node
PHP     := php

# 编译参数
# -pthread 对 scene4 (并发) 至关重要
CFLAGS    := -O3 -Wall -pthread
CXXFLAGS  := -O3 -Wall -std=c++17 -pthread
RUSTFLAGS := -C opt-level=3
GOFLAGS   := build -ldflags "-s -w"

# 源文件目录查找路径 (VPATH)
# 允许 Make 在这些目录中查找依赖文件
VPATH = scene1_cpu_primes scene2_recursion_fib scene3_io_file scene4_concurrency_pi scene5_startup

# ================= 目标文件列表计算 =================

# 1. C Language
C_SRCS := $(wildcard scene*/*.c)
C_BINS := $(patsubst %.c, $(BIN_DIR)/%_c, $(notdir $(C_SRCS)))

# 2. C++ Language
CPP_SRCS := $(wildcard scene*/*.cpp)
CPP_BINS := $(patsubst %.cpp, $(BIN_DIR)/%_cpp, $(notdir $(CPP_SRCS)))

# 3. Rust Language
RS_SRCS := $(wildcard scene*/*.rs)
RS_BINS := $(patsubst %.rs, $(BIN_DIR)/%_rs, $(notdir $(RS_SRCS)))

# 4. Go Language
GO_SRCS := $(wildcard scene*/*.go)
GO_BINS := $(patsubst %.go, $(BIN_DIR)/%_go, $(notdir $(GO_SRCS)))

# 5. ASM (NASM)
ASM_SRCS := $(wildcard scene*/*.asm)
ASM_BINS := $(patsubst %.asm, $(BIN_DIR)/%_asm, $(notdir $(ASM_SRCS)))

# 6. Java (编译为 .class)
JAVA_SRCS := $(wildcard scene*/*.java)
JAVA_CLASSES := $(patsubst %.java, $(BIN_DIR)/%.class, $(notdir $(JAVA_SRCS)))

# 7. C# (.NET Core)
CS_PROJS := $(wildcard scene*/*.csproj)
# C# binary names match the project filename without extension
CS_BINS  := $(patsubst %.csproj, $(BIN_DIR)/%_cs_exe, $(notdir $(CS_PROJS)))

# 汇总所有构建目标
ALL_BINS := $(C_BINS) $(CPP_BINS) $(RS_BINS) $(GO_BINS) $(ASM_BINS) $(JAVA_CLASSES) $(CS_BINS)

# ================= 伪目标定义 =================

.PHONY: all clean info prepare_dirs build_all generate_data \
        bench bench_all bench_scene1 bench_scene2 bench_scene3 bench_scene4 bench_scene5 \
        visualize

all: prepare_dirs build_all

prepare_dirs:
	mkdir -p $(BIN_DIR) $(RES_DIR)

info:
	@echo "Detected Environment Versions:"
	@chmod +x environment_detector/detect_versions.sh
	@./environment_detector/detect_versions.sh
	@echo "--------------------------------"
	@echo "Build Targets Detected: $(words $(ALL_BINS)) files"

build_all: $(ALL_BINS)
	mv bin/io_test___go bin/io_test_go || true;
	@echo "Build complete."

clean:
	rm -rf $(BIN_DIR)
	rm -rf $(RES_DIR)
	rm -f scene3_io_file/test_data.txt  # 清理生成的数据文件

# ================= 构建规则 =================

# 1. C 构建
$(BIN_DIR)/%_c: %.c | prepare_dirs
	$(CC) $(CFLAGS) $< -o $@

# 2. C++ 构建
$(BIN_DIR)/%_cpp: %.cpp | prepare_dirs
	$(CXX) $(CXXFLAGS) $< -o $@

# 3. Rust 构建
$(BIN_DIR)/%_rs: %.rs | prepare_dirs
	$(RUSTC) $(RUSTFLAGS) $< -o $@

# 4. Go 构建
$(BIN_DIR)/%_go: %.go | prepare_dirs
	$(GO) $(GOFLAGS) -o $@ $<

# 5. ASM 构建
$(BIN_DIR)/%_asm: %.asm | prepare_dirs
	$(NASM) -f elf64 $< -o $(BIN_DIR)/$*.o
	$(LD) $(BIN_DIR)/$*.o -o $@
	rm $(BIN_DIR)/$*.o

# 6. Java 构建
# Java 比较特殊，编译到 bin 目录保留原类名
$(BIN_DIR)/%.class: %.java | prepare_dirs
	$(JAVAC) $< -d $(BIN_DIR)

# 7. C# 构建
# publish 到 bin 目录下的特定文件夹，并提取/重命名可执行文件
$(BIN_DIR)/%_cs_exe: %.csproj | prepare_dirs
	$(DOTNET) publish -c Release -r linux-x64 -p:PublishSingleFile=true --self-contained false -o $(BIN_DIR)/temp_$* $<
	mv $(BIN_DIR)/temp_$*/$* $@
	rm -rf $(BIN_DIR)/temp_$*

# ================= 数据生成 (Scene 3) =================

# 只有 Scene 3 需要这个文件
generate_data: scene3_io_file/generate_data.py
	@echo "Generating test data for I/O benchmark..."
	$(PYTHON) scene3_io_file/generate_data.py

# ================= Benchmark 任务 =================

# Hyperfine 通用参数
HF_ARGS := --warmup 2 --min-runs 5 --style full --time-unit millisecond

# ----------------- Scene 1: CPU (Primes) -----------------
bench_scene1: build_all
	@echo ">>> Running Scene 1: CPU Intensive (Primes)"
	hyperfine $(HF_ARGS) \
		--export-markdown $(RES_DIR)/scene1_primes.md \
		--export-json $(RES_DIR)/scene1_primes.json \
		-n "C"       "$(BIN_DIR)/primes_c" \
		-n "C++"     "$(BIN_DIR)/primes_cpp" \
		-n "Rust"    "$(BIN_DIR)/primes_rs" \
		-n "Go"      "$(BIN_DIR)/primes_go" \
		-n "ASM"     "$(BIN_DIR)/primes_asm" \
		-n "Java"    "java -cp $(BIN_DIR) Primes" \
		-n "C#"      "$(BIN_DIR)/primes_cs_exe" \
		-n "NodeJS"  "$(NODE) scene1_cpu_primes/primes.js" \
		-n "Python"  "$(PYTHON) scene1_cpu_primes/primes.py" \
		-n "PHP"     "$(PHP) -d memory_limit=-1 scene1_cpu_primes/primes.php"

# ----------------- Scene 2: Recursion (Fib) -----------------
bench_scene2: build_all
	@echo ">>> Running Scene 2: Recursion (Fibonacci)"
	hyperfine $(HF_ARGS) \
		--export-markdown $(RES_DIR)/scene2_fib.md \
		--export-json $(RES_DIR)/scene2_fib.json \
		-n "C"       "$(BIN_DIR)/fib_c" \
		-n "C++"     "$(BIN_DIR)/fib_cpp" \
		-n "Rust"    "$(BIN_DIR)/fib_rs" \
		-n "Go"      "$(BIN_DIR)/fib_go" \
		-n "ASM"     "$(BIN_DIR)/fib_asm" \
		-n "Java"    "java -cp $(BIN_DIR) Fib" \
		-n "C#"      "$(BIN_DIR)/fib_cs_exe" \
		-n "NodeJS"  "$(NODE) scene2_recursion_fib/fib.js" \
		-n "Python"  "$(PYTHON) scene2_recursion_fib/fib.py" \
		-n "PHP"     "$(PHP) scene2_recursion_fib/fib.php"

# ----------------- Scene 3: I/O (File Operations) -----------------
# 依赖 generate_data
bench_scene3: build_all generate_data
	@echo ">>> Running Scene 3: I/O Intensive"
	hyperfine $(HF_ARGS) \
		--export-markdown $(RES_DIR)/scene3_io.md \
		--export-json $(RES_DIR)/scene3_io.json \
		-n "C"       "$(BIN_DIR)/io_test_c" \
		-n "C++"     "$(BIN_DIR)/io_test_cpp" \
		-n "Rust"    "$(BIN_DIR)/io_test_rs" \
		-n "Go"      "$(BIN_DIR)/io_test_go" \
		-n "Java"    "java -cp $(BIN_DIR) IoTest" \
		-n "C#"      "$(BIN_DIR)/io_test_cs_exe" \
		-n "NodeJS"  "$(NODE) scene3_io_file/io_test.js" \
		-n "Python"  "$(PYTHON) scene3_io_file/io_test.py" \
		-n "PHP"     "$(PHP) scene3_io_file/io_test.php"

# ----------------- Scene 4: Concurrency (Pi) -----------------
bench_scene4: build_all
	@echo ">>> Running Scene 4: Concurrency (Monte Carlo Pi)"
	hyperfine $(HF_ARGS) \
		--export-markdown $(RES_DIR)/scene4_pi.md \
		--export-json $(RES_DIR)/scene4_pi.json \
		-n "C"       "$(BIN_DIR)/pi_c" \
		-n "C++"     "$(BIN_DIR)/pi_cpp" \
		-n "Rust"    "$(BIN_DIR)/pi_rs" \
		-n "Go"      "$(BIN_DIR)/pi_go" \
		-n "Java"    "java -cp $(BIN_DIR) Pi" \
		-n "C#"      "$(BIN_DIR)/pi_cs_exe" \
		-n "NodeJS"  "$(NODE) scene4_concurrency_pi/pi.js" \
		-n "Python"  "$(PYTHON) scene4_concurrency_pi/pi.py" \
		-n "PHP"     "$(PHP) scene4_concurrency_pi/pi.php"

# ----------------- Scene 5: Cold Startup (Hello) -----------------
bench_scene5: build_all
	@echo ">>> Running Scene 5: Cold Startup (Hello World)"
	# 这里 warmup 设为 0 以捕捉真实冷启动，增加 runs 数量
	hyperfine --warmup 0 --min-runs 20 --style full --time-unit millisecond \
		--export-markdown $(RES_DIR)/scene5_startup.md \
		--export-json $(RES_DIR)/scene5_startup.json \
		-n "C"       "$(BIN_DIR)/hello_c" \
		-n "C++"     "$(BIN_DIR)/hello_cpp" \
		-n "Rust"    "$(BIN_DIR)/hello_rs" \
		-n "Go"      "$(BIN_DIR)/hello_go" \
		-n "ASM"     "$(BIN_DIR)/hello_asm" \
		-n "Java"    "java -cp $(BIN_DIR) Hello" \
		-n "C#"      "$(BIN_DIR)/hello_cs_exe" \
		-n "NodeJS"  "$(NODE) scene5_startup/hello.js" \
		-n "Python"  "$(PYTHON) scene5_startup/hello.py" \
		-n "PHP"     "$(PHP) scene5_startup/hello.php"

# 总入口
bench_all: bench_scene1 bench_scene2 bench_scene3 bench_scene4 bench_scene5
	@echo "=========================================="
	@echo "All benchmarks completed. Results saved in $(RES_DIR)/"
	@echo "Run 'make visualize' to generate charts."

bench: bench_all

# ================= 可视化 =================

visualize:
	@echo "Generating plots..."
	pip install -r visualization/requirements.txt || echo "Please install python deps manually if pip fails."
	$(PYTHON) visualization/plot_results.py
	$(PYTHON) visualization/plot_results_v2.py
	$(PYTHON) visualization/plot_tradeoff.py