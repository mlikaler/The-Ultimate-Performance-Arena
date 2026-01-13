import json
import os
import glob
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy.stats import gmean

# ================= 配置区域 =================
RESULTS_DIR = "results"
OUTPUT_DIR = "results/plots"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 语言颜色映射 (与主脚本保持一致)
LANG_COLORS = {
    "ASM": "#2c3e50", "C": "#3498db", "C++": "#2980b9", "Rust": "#e67e22",
    "Go": "#1abc9c", "Java": "#e74c3c", "C#": "#9b59b6", "NodeJS": "#27ae60",
    "Python": "#f1c40f", "PHP": "#8e44ad", "Unknown": "#7f8c8d"
}

# 源代码目录映射 (用于自动统计 LOC)
SRC_DIRS = [
    "scene1_cpu_primes", "scene2_recursion_fib", "scene3_io_file",
    "scene4_concurrency_pi", "scene5_startup"
]

# 后缀映射
EXT_MAP = {
    "C": ".c", "C++": ".cpp", "Rust": ".rs", "Go": ".go",
    "Java": ".java", "C#": ".cs", "NodeJS": ".js",
    "Python": ".py", "PHP": ".php", "ASM": ".asm"
}

# ================= 辅助函数 =================

def get_language_from_command(cmd):
    """解析语言名称 (复用之前的逻辑)"""
    clean_cmd = cmd.strip()
    # 优先匹配直接标签
    if clean_cmd in LANG_COLORS: return clean_cmd
    # 模糊匹配
    lower = clean_cmd.lower()
    if "node" in lower or ".js" in lower: return "NodeJS"
    if "python" in lower or ".py" in lower: return "Python"
    if "_cpp" in lower: return "C++"
    if "_cs" in lower: return "C#"
    if "_c" in lower: return "C"
    if "_rs" in lower: return "Rust"
    if "_go" in lower: return "Go"
    if "_asm" in lower: return "ASM"
    if ".php" in lower: return "PHP"
    if "java" in lower: return "Java"
    return "Unknown"

def count_lines_of_code():
    """
    遍历源码目录统计各语言的总行数。
    如果找不到文件，使用基于之前示例代码的估算值。
    """
    loc_stats = {lang: 0 for lang in LANG_COLORS if lang != "Unknown"}
    files_found = 0

    print(">>> Counting Lines of Code (LOC)...")
    
    for folder in SRC_DIRS:
        if not os.path.exists(folder): continue
        for lang, ext in EXT_MAP.items():
            # 查找该目录下该后缀的所有文件
            files = glob.glob(os.path.join(folder, f"*{ext}"))
            for fpath in files:
                try:
                    with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
                        # 简单的非空行统计
                        lines = [line for line in f.readlines() if line.strip()]
                        loc_stats[lang] += len(lines)
                        files_found += 1
                except Exception:
                    pass

    # 如果没找到源文件（比如用户只运行了 benchmark 但没下载源码），使用估算值兜底
    # 这些值基于本文章提供的示例代码大概行数总和
    if files_found < 5:
        print("Warning: Source files not found. Using fallback LOC estimates.")
        return {
            "ASM": 350,    # 汇编极其冗长
            "C": 220,      # 手动内存管理，啰嗦
            "C++": 180,    # 标准库省了一些事
            "Rust": 160,   # 逻辑严密，行数中等
            "Java": 150,   # Boilerplate 较多
            "Go": 140,     # 强制格式化，中规中矩
            "C#": 130,     # 语法糖较多
            "PHP": 90,     # 比较精简
            "NodeJS": 85,  # 简洁
            "Python": 65   # 极简，伪代码级的
        }
    
    return loc_stats

def get_runtime_performance():
    """计算各语言的几何平均耗时 (Geometric Mean Time)"""
    data = []
    json_files = glob.glob(os.path.join(RESULTS_DIR, "*.json"))
    
    if not json_files:
        return {}

    raw_data = []
    for file_path in json_files:
        try:
            with open(file_path, 'r') as f:
                content = json.load(f)
                for res in content.get("results", []):
                    lang = get_language_from_command(res["command"])
                    if lang != "Unknown":
                        raw_data.append({"Language": lang, "Time": res["mean"]})
        except: pass
    
    df = pd.DataFrame(raw_data)
    if df.empty: return {}

    # 计算几何平均数 (更能代表综合性能，受极值影响小)
    # Group by Language and calculate geometric mean
    perf_stats = df.groupby("Language")["Time"].apply(gmean).to_dict()
    
    # 转换为毫秒
    return {k: v * 1000 for k, v in perf_stats.items()}

# ================= 绘图核心 =================

def plot_tradeoff():
    # 1. 获取数据
    loc_data = count_lines_of_code()
    time_data = get_runtime_performance()
    
    # 2. 合并数据
    langs = []
    x_time = []
    y_loc = []
    colors = []
    
    print("\nData for Trade-off Chart:")
    print(f"{'Language':<10} | {'Time (ms)':<10} | {'LOC':<10}")
    print("-" * 36)
    
    for lang in LANG_COLORS:
        if lang in loc_data and lang in time_data and lang != "Unknown":
            langs.append(lang)
            x_time.append(time_data[lang])
            y_loc.append(loc_data[lang])
            colors.append(LANG_COLORS[lang])
            print(f"{lang:<10} | {time_data[lang]:<10.2f} | {loc_data[lang]:<10}")

    if not langs:
        print("Error: No sufficient data to plot.")
        return

    # 3. 绘图
    plt.figure(figsize=(10, 8))
    sns.set_theme(style="whitegrid")
    
    # 散点图
    plt.scatter(x_time, y_loc, c=colors, s=150, alpha=0.8, edgecolors="black")
    
    # 对数坐标轴 (因为 Python 比 ASM 慢太多)
    plt.xscale("log")
    
    # 4. 标注文字
    for i, lang in enumerate(langs):
        # 给文字一点偏移，防止重叠
        x_offset = x_time[i] * 1.1
        y_offset = y_loc[i]
        
        # 特殊调整几个容易重叠的标签位置
        if lang == "C++": y_offset -= 10
        if lang == "C": y_offset += 10
        
        plt.text(x_offset, y_offset, lang, fontsize=11, fontweight='bold', color=colors[i])

    # 5. 添加背景区域注解 (Humorous Context)
    ax = plt.gca()
    ylim = ax.get_ylim()
    xlim = ax.get_xlim()
    
    # 左上角：硬核区
    plt.text(min(x_time), max(y_loc), "Hardcore System Zone\n(Fast but Verbose)", 
             ha='left', va='top', fontsize=12, color='gray', alpha=0.5, style='italic')
    
    # 右下角：脚本区
    plt.text(max(x_time), min(y_loc), "Scripting Zone\n(Slow but Concise)", 
             ha='right', va='bottom', fontsize=12, color='gray', alpha=0.5, style='italic')

    # 6. 装饰
    plt.title("The Ultimate Trade-off: Runtime vs. Dev Efficiency", fontsize=16, fontweight='bold')
    plt.xlabel("Geometric Mean Runtime (ms) - Log Scale\n(← Faster)", fontsize=12)
    plt.ylabel("Lines of Code (Total)\n(Lower = Less Typing)", fontsize=12)
    
    plt.grid(True, which="both", ls="--", alpha=0.3)
    plt.tight_layout()
    
    save_path = os.path.join(OUTPUT_DIR, "efficiency_tradeoff.png")
    plt.savefig(save_path, dpi=300)
    print(f"\nGenerated {save_path}")

if __name__ == "__main__":
    plot_tradeoff()