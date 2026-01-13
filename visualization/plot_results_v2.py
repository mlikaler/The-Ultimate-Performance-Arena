import json
import os
import glob
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from math import pi

# ================= 配置区域 =================
RESULTS_DIR = "results"
OUTPUT_DIR = "results/plots"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 场景映射：文件名关键字 -> 显示名称
SCENE_MAP = {
    "scene1_primes": "CPU: Primes",
    "scene2_fib": "Recursion: Fib",
    "scene3_io": "I/O: File Read",
    "scene4_pi": "Concurrency: Pi",
    "scene5_startup": "Startup: Hello"
}

# 语言颜色映射
LANG_COLORS = {
    "ASM": "#2c3e50",      # 深灰
    "C": "#3498db",        # 蓝
    "C++": "#2980b9",      # 深蓝
    "Rust": "#e67e22",     # 橙
    "Go": "#1abc9c",       # 青
    "Java": "#e74c3c",     # 红
    "C#": "#9b59b6",       # 紫
    "NodeJS": "#27ae60",   # 绿
    "Python": "#f1c40f",   # 黄
    "PHP": "#8e44ad",      # 深紫
    "Unknown": "#7f8c8d"   # 灰色兜底
}

# ================= 核心修复：更智能的语言识别 =================

def get_language_from_command(cmd):
    """
    根据命令行指令解析语言名称。
    支持两种模式：
    1. 直接标签模式 (如 "C", "NodeJS") - 对应 Hyperfine -n 参数
    2. 文件路径模式 (如 "./bin/primes_c") - 对应 Makefile 生成路径
    """
    clean_cmd = cmd.strip()
    lower_cmd = clean_cmd.lower()
    
    # --- 1. 精确/标签匹配 (优先处理你的 JSON 格式) ---
    if clean_cmd == "C": return "C"
    if clean_cmd == "C++": return "C++"
    if clean_cmd == "C#": return "C#"
    if clean_cmd == "Rust": return "Rust"
    if clean_cmd == "Go": return "Go"
    if clean_cmd == "Java": return "Java"
    if clean_cmd == "ASM": return "ASM"
    if clean_cmd == "PHP": return "PHP"
    
    # 常见变体匹配
    if "nodejs" in lower_cmd or "node" in lower_cmd: return "NodeJS"
    if "python" in lower_cmd: return "Python"
    
    # --- 2. 路径/后缀匹配 (兼容旧模式) ---
    # 注意判断顺序，防止包含关系导致的误判
    if "_cpp" in lower_cmd: return "C++"
    if "_cs" in lower_cmd: return "C#"
    if "_c" in lower_cmd: return "C"  # 必须在 _cpp/_cs 之后判断
    if "_rs" in lower_cmd: return "Rust"
    if "_go" in lower_cmd: return "Go"
    if "_asm" in lower_cmd: return "ASM"
    if ".js" in lower_cmd: return "NodeJS"
    if ".py" in lower_cmd: return "Python"
    if ".php" in lower_cmd: return "PHP"
    if ".class" in lower_cmd or "java " in lower_cmd: return "Java"

    # [调试] 仍然无法识别
    print(f"Warning: Could not identify language for command: '{cmd}'")
    return "Unknown"

# ================= 数据加载 =================

def load_data():
    data = []
    json_files = glob.glob(os.path.join(RESULTS_DIR, "*.json"))
    
    if not json_files:
        print(f"Error: No JSON files found in {RESULTS_DIR}")
        return pd.DataFrame()

    for file_path in json_files:
        filename = os.path.basename(file_path).replace(".json", "")
        scene_name = SCENE_MAP.get(filename, filename)
        
        try:
            with open(file_path, 'r') as f:
                content = json.load(f)
                for res in content.get("results", []):
                    lang = get_language_from_command(res["command"])
                    mean_time = res["mean"] * 1000  # ms
                    std_dev = res["stddev"] * 1000  # ms
                    
                    data.append({
                        "Scene": scene_name,
                        "Language": lang,
                        "Time_ms": mean_time,
                        "StdDev": std_dev
                    })
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
    
    return pd.DataFrame(data)

# ================= 绘图函数 =================

def plot_grouped_bar(df, scenes, title, filename, log_scale=False):
    """绘制分组柱状图"""
    subset = df[df["Scene"].isin(scenes)].copy()
    if subset.empty: return

    plt.figure(figsize=(12, 6))
    sns.set_theme(style="whitegrid")
    
    # 动态确定图例顺序
    available_langs = [l for l in LANG_COLORS.keys() if l in subset["Language"].unique()]
    
    chart = sns.barplot(
        data=subset, x="Scene", y="Time_ms", hue="Language",
        hue_order=available_langs,
        palette=LANG_COLORS, errorbar=None, edgecolor=".2"
    )
    
    if log_scale:
        chart.set_yscale("log")
        plt.ylabel("Time (ms) - Log Scale")
    else:
        plt.ylabel("Time (ms)")

    plt.title(title, fontsize=16, fontweight='bold')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, filename), dpi=300)
    print(f"Generated {filename}")

def plot_horizontal_bar(df, scene_name, title, filename):
    """绘制横向柱状图"""
    subset = df[df["Scene"] == scene_name].copy()
    if subset.empty: 
        print(f"Skipping {filename}: No data for scene '{scene_name}'")
        return

    subset = subset.sort_values("Time_ms", ascending=False)

    plt.figure(figsize=(10, 6))
    sns.set_theme(style="whitegrid")

    chart = sns.barplot(
        data=subset, x="Time_ms", y="Language",
        hue="Language", legend=False, # Fix FutureWarning
        palette=LANG_COLORS, edgecolor=".2"
    )

    for i, p in enumerate(chart.patches):
        width = p.get_width()
        if not np.isfinite(width): continue
        plt.text(width + (width * 0.01), p.get_y() + p.get_height() / 2,
                 f'{width:.1f} ms', va='center', fontsize=10, color='black')

    plt.title(title, fontsize=16, fontweight='bold')
    plt.xlabel("Time (ms)")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, filename), dpi=300)
    print(f"Generated {filename}")

def plot_radar(df):
    """绘制雷达图"""
    # 如果此时还有 Unknown，说明解析逻辑仍有漏网之鱼，先过滤掉
    df_clean = df[df["Language"] != "Unknown"].copy()
    
    # Pivot: Index=Language, Columns=Scene, Values=Time
    # 由于我们修复了解析逻辑，Language 在同一 Scene 下应该是唯一的
    try:
        pivoted = df_clean.pivot(index="Language", columns="Scene", values="Time_ms")
    except ValueError as e:
        print(f"Error creating radar chart: {e}")
        print("Tip: Check if 'results/' contains duplicate JSON files for the same scene.")
        return

    if "Startup: Hello" in pivoted.columns:
        pivoted = pivoted.drop(columns=["Startup: Hello"])
        
    scores = pd.DataFrame(index=pivoted.index, columns=pivoted.columns)
    
    for col in pivoted.columns:
        min_val = pivoted[col].min()
        # 分数计算：(Min / Value) * 10
        scores[col] = (min_val / pivoted[col]) * 10

    scores = scores.fillna(0)

    labels = list(scores.columns)
    if not labels: return
    
    num_vars = len(labels)
    angles = [n / float(num_vars) * 2 * pi for n in range(num_vars)]
    angles += angles[:1]

    plt.figure(figsize=(8, 8))
    ax = plt.subplot(111, polar=True)
    
    plt.xticks(angles[:-1], labels, color='grey', size=10)
    ax.set_rlabel_position(0)
    plt.yticks([2, 4, 6, 8, 10], ["2", "4", "6", "8", "10"], color="grey", size=7)
    plt.ylim(0, 10)

    # 绘制列表中的语言
    target_langs = ["C", "Rust", "Go", "Java", "NodeJS", "Python", "PHP", "C#", "C++", "ASM"]
    
    for lang in target_langs:
        if lang not in scores.index: continue
        values = scores.loc[lang].tolist()
        values += values[:1]
        
        color = LANG_COLORS.get(lang, "#333333")
        ax.plot(angles, values, linewidth=2, linestyle='solid', label=lang, color=color)
        ax.fill(angles, values, alpha=0.1, color=color)

    plt.title("Performance Score (Relative to Best)", size=15, weight='bold', y=1.1)
    plt.legend(loc='upper right', bbox_to_anchor=(0.1, 1.1))
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "radar_summary.png"), dpi=300)
    print("Generated radar_summary.png")

# ================= 主程序 =================

def main():
    print(">>> Loading Data...")
    df = load_data()
    if df.empty:
        print("DataFrame is empty. No charts generated.")
        return

    print(">>> Generating Plots...")

    cpu_scenes = ["CPU: Primes", "Recursion: Fib", "Concurrency: Pi"]
    plot_grouped_bar(df, cpu_scenes, "CPU Intensive Benchmarks (Lower is Better)", "cpu_comprehensive.png", log_scale=True)

    plot_horizontal_bar(df, "I/O: File Read", "I/O Throughput (1GB File Read)", "io_performance.png")

    plot_horizontal_bar(df, "Startup: Hello", "Cold Startup Latency", "startup_latency.png")

    plot_radar(df)

    print(f"\nAll plots saved to {OUTPUT_DIR}/")

if __name__ == "__main__":
    main()