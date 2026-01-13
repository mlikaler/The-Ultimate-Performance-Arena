import json
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors
import os

RESULTS_DIR = 'results'

def plot_scene(json_file):
    with open(json_file, 'r') as f:
        data = json.load(f)
    
    results = data['results']
    # 按平均时间排序 (耗时短的在前 -> 列表索引0为最短)
    results.sort(key=lambda x: x['mean'])
    
    if not results:
        print(f"No results in {json_file}")
        return

    # 提取基准时间 (最短时间)
    baseline_mean = results[0]['mean']

    labels = []
    means_ms = []   # 毫秒
    stds_ms = []    # 毫秒
    ratios = []     # 相对倍数
    
    for res in results:
        # --- 1. 标签处理 ---
        cmd = res['command']
        if 'parameters' in res and 'id' in res['parameters']:
             label = res['parameters']['id']
        else:
            # 简化命令显示
            label = cmd.split(' ')[0].split('/')[-1] 
            if label in ['python3', 'python', 'node', 'php', 'java', 'ruby', 'go', 'deno']:
                 parts = cmd.split(' ')
                 if len(parts) > 1:
                     script_name = parts[1].split('/')[-1]
                     label = f"{label} ({script_name})"
        
        # --- 2. 数据转换 (Seconds -> Milliseconds) ---
        mean_ms_val = res['mean'] * 1000
        std_ms_val = res['stddev'] * 1000
        ratio = res['mean'] / baseline_mean
        
        labels.append(label)
        means_ms.append(mean_ms_val)
        stds_ms.append(std_ms_val)
        ratios.append(ratio)

    # --- 3. 绘图设置 ---
    # 高度自动适应数据量，最少6英寸，每个条目增加高度
    fig_height = max(6, len(labels) * 0.5)
    fig, ax = plt.subplots(figsize=(12, fig_height))
    
    # --- 4. 渐变色逻辑 ---
    # 使用 RdYlGn_r (红黄绿反转)，值越小(快)越绿，值越大(慢)越红
    cmap = cm.get_cmap('RdYlGn_r') 
    norm = mcolors.Normalize(vmin=min(means_ms), vmax=max(means_ms))
    
    # 避免最大最小值相等导致的颜色单一
    if max(means_ms) == min(means_ms):
        colors = [cmap(0.5) for _ in means_ms]
    else:
        colors = [cmap(norm(value)) for value in means_ms]

    # --- 5. 绘制柱状图 ---
    # zorder=3 确保柱子盖在网格线上
    bars = ax.barh(labels, means_ms, xerr=stds_ms, capsize=4, 
                   color=colors, edgecolor='black', linewidth=0.5, alpha=0.85, zorder=3)

    # --- 6. 关键：反转Y轴，使第一名(耗时最短)在最上方 ---
    ax.invert_yaxis()

    # --- 7. 精细化文字标注 ---
    # 计算文字的放置位置 (在误差线右侧一点)
    max_x_value = max(means_ms) # 用于计算画布右边界
    
    for i, bar in enumerate(bars):
        width = bar.get_width()
        y_pos = bar.get_y() + bar.get_height() / 2
        
        # 数据准备
        ratio_val = ratios[i]
        mean_val = means_ms[i]
        std_val = stds_ms[i]
        err_val = stds_ms[i] # 误差棒长度
        
        # 文字起始位置：柱子长度 + 误差棒长度 + 缓冲距离
        text_x = width + err_val + (max_x_value * 0.02)
        
        # 格式化文本
        # 第一部分：倍数 (如 1.00x)
        ratio_text = f"{ratio_val:.2f}x"
        # 第二部分：详细时间
        time_text = f"{mean_val:.1f} ms"
        # 第三部分：标准差
        std_text = f"± {std_val:.1f}"
        
        # 组合显示：使用不同的颜色或粗细很难在一个 text 调用里实现，
        # 所以这里用简单的字符串排版，中间用竖线或空格分隔
        # 格式:  1.00x  |  123.4 ms ± 1.2
        full_text = f"{ratio_text}   {time_text}  ({std_text})"
        
        # 特殊处理：如果是基准（第一名），倍数文本加重提示
        font_weight = 'bold' if i == 0 else 'normal'
        text_color = '#000000'
        
        ax.text(text_x, y_pos, full_text, 
                va='center', ha='left', 
                fontsize=10, fontweight=font_weight, color=text_color)

    # --- 8. 样式美化 ---
    ax.set_xlabel('Time (ms) - Lower is Better', fontsize=11, fontweight='bold', labelpad=10)
    ax.set_title(f'Benchmark Comparison: {os.path.basename(json_file)}', fontsize=14, pad=15)
    
    # 垂直网格线，透明度低一点
    ax.grid(axis='x', linestyle='--', alpha=0.4, zorder=0)
    
    # 去掉上方和右侧的边框线，看起来更清爽
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False) # 左侧线也可以去掉，只留文字
    
    # 扩展 X 轴范围，给右侧文字留足空间 (这里留 25%-30% 的余量)
    # 计算最长的文字大约占多少数据单位是一件难事，这里用经验值 1.3 倍
    ax.set_xlim(0, max_x_value * 1.35)

    plt.tight_layout()
    output_path = json_file.replace('.json', '.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Generated chart: {output_path}")
    plt.close()

def main():
    if not os.path.exists(RESULTS_DIR):
        print(f"Directory {RESULTS_DIR} not found.")
        return

    files = [f for f in os.listdir(RESULTS_DIR) if f.endswith('.json')]
    if not files:
        print(f"No .json files found in {RESULTS_DIR}")
        return

    for file in files:
        plot_scene(os.path.join(RESULTS_DIR, file))

if __name__ == "__main__":
    main()