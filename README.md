# 🏟️ 多语言性能终极角斗场 (The Ultimate Performance Arena)

> **"Talk is cheap. Show me the code (and the benchmark)."** —— 林纳斯·托瓦兹 (可能没说过后半句)

欢迎来到 **2026 年度编程语言大乱斗**。

本项目旨在解决程序员之间持续了半个世纪的战争：**到底谁才是最快的语言？**
我们拒绝“我感觉 C++ 比较快”这种玄学，我们选择让 CPU 风扇的啸叫声来投票。从手写汇编的原始人，到 Python 的现代魔法师，所有人都得在这个角斗场里走一遭。

## 🥊 参战选手 (The Contenders)

我们邀请了 10 位跨越不同维度的选手：

*   **贴地飞行组**: `ASM (NASM)`, `C`, `C++`, `Rust` (毫无感情的杀手)
*   **工业重机组**: `Go`, `Java`, `C# (.NET)` (稳重，但启动有点慢)
*   **灵动脚本组**: `Node.js`, `Python`, `PHP` (慢？那叫开发效率！)

## ⚔️ 比赛项目 (The Scenarios)

为了公平起见（尽量），我们准备了五道考题：

1.  **🧠 CPU 极限施压**: `Sieve of Eratosthenes` (质数筛选)
    *   *考点*: 纯粹的算力，循环展开，缓存命中率。
2.  **🥞 递归与栈爆炸**: `Fibonacci(40)` (斐波那契数列)
    *   *考点*: 函数调用开销，栈分配效率。
3.  **📚 I/O 搬砖大赛**: `1GB File Processing` (文件读写)
    *   *考点*: 缓冲策略，系统调用开销，字符串编码转换。
4.  **🧵 并发乱战**: `Monte Carlo Pi` (蒙特卡洛求圆周率)
    *   *考点*: 多线程/协程调度，锁竞争，浮点运算吞吐。
5.  **⚡ 闪电冷启动**: `Hello World`
    *   *考点*: 从按下回车到程序退出的物理极限时间。

## 🛠️ 环境准备 (Prerequisites)

想复现这场战争？你需要准备好以下武器库。是的，这有点多，但这就是多语言开发的代价。

**核心工具:**
*   `make`: 自动化构建与调度。
*   `hyperfine`: 本项目的灵魂，精准的命令行基准测试工具。
    *   `cargo install hyperfine` 或 `brew install hyperfine`
*   `python3` + `pip`: 用于生成那些很酷的条形图。
    *   `pip install pandas matplotlib seaborn scipy`

**编译器/运行时 (确保在 PATH 中):**
*   `gcc` & `g++` (C/C++)
*   `rustc` (Rust)
*   `go` (Go)
*   `javac` & `java` (JDK 21+)
*   `dotnet` (.NET SDK 8.0+)
*   `node` (Node.js)
*   `python3` (Python)
*   `php` (PHP CLI)
*   `nasm` & `ld` (Assembly)

## 🚀 快速开始 (Quick Start)

别废话，直接跑。

### 1. 编译所有选手
确保所有源代码都能变成可执行文件（或字节码）：
```bash
make build_all
```

### 2. 生成测试数据
场景三需要一个 1GB 的文件，这一步可能需要点时间（取决于你的硬盘）：
```bash
make generate_data
```

### 3. 开始大乱斗 (Benchmark)
这将花费数分钟。建议去喝杯咖啡，或者听听 CPU 痛苦的嘶吼。
```bash
make bench
```
*如果你只想测某个特定场景，可以用 `make bench_scene1` 等。*

### 4. 生成可视化战报
数据跑完了？让 Python 把它们画成图：
```bash
make visualize
```
图表将生成在 `results/`与`results/plots/` 目录下。

## 📊 结果预览 (Spoiler Alert)

运行结束后，你会在 `results/plots` 看到类似这样的真相：

*   **`efficiency_tradeoff.png`**: 一张残酷的性价比图。你会发现 C++ 和 Python 站在了宇宙的两端。
*   **`radar_summary.png`**: 六边形战士检测器。Rust 可能会填满整个圆，而 Python 可能会缩成一个点（别打我）。

## 📁 目录结构

```text
.
├── Makefile                   # 指挥官
├── bin/                       # 编译产物 (gitignore)
├── results/                   # 存放 JSON 结果和 PNG 图表
├── environment_detector/      # 环境版本检测脚本
├── visualization/             # Python 绘图脚本
├── scene1_cpu_primes/         # 场景一源码
├── scene2_recursion_fib/      # 场景二源码
├── scene3_io_file/            # 场景三源码
├── scene4_concurrency_pi/     # 场景四源码
└── scene5_startup/            # 场景五源码
```

## ⚠️ 免责声明 (Disclaimer)

1.  **"我的机器上跑得不一样！"**
    当然不一样。编译器版本、OS 调度、CPU 架构都会影响结果。本项目提供的是一种**相对性能**的参考，而非绝对真理。
2.  **"为什么不用 Python 的 Numpy？"**
    因为这不仅是考语言，也是考“原生实现”。用了 Numpy 那就是在测 C 语言了。
3.  **"汇编代码写得太烂了！"**
    Pull Requests are welcome. 请大佬教我做人。

---

**Happy Benchmarking! may the fastest code win.** 🚀