import csv
import random
from pathlib import Path
from scipy.stats import truncnorm

from config import *


def write_csv(path, header, rows):
    """Write a CSV file with a given header and row list."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


def generate_for_scale(scale_name, cfg):
    """Generate dataset files for a given scale configuration."""
    random.seed(cfg["seed"])
    out_dir = Path(__file__).resolve().parent.parent / "datasets" / scale_name
    out_dir.mkdir(parents=True, exist_ok=True)
    header = ['time', 'nodes_name', 'nodes_token_count', 'nodes_rtt']
    rows = []

    # 1. 循环生成一段时间内的数据
    for time in range(0, TIME_DURATION, 1):

        # 2. 生成 nodes_name
        nodes_name = []
        nodes_count = cfg["nodes_count"]
        for i in range(nodes_count):
            nodes_name.append(f'node_{i:0{4}}')

        # 3. 生成 nodes_token_count
        mean_val = MAX_TOKEN_COUNT * 0.5
        lower_bound = MAX_TOKEN_COUNT * 0.1
        upper_bound = MAX_TOKEN_COUNT * 0.9
        sigma_val = MAX_TOKEN_COUNT * 0.2
        nodes_token_count = _generate_truncated_normal_data(mean_val=mean_val, lower_bound=lower_bound,
                                                            upper_bound=upper_bound, sigma_val=sigma_val, n=nodes_count)

        # 4. 生成 nodes_rtt
        # 初始化 nodes_rtt 字典，生成一个 {源节点: {目标节点: 0, ...}, ...} 的嵌套字典结构
        nodes_rtt = {src_node: {dest_node: 0 for dest_node in nodes_name} for src_node in nodes_name}

        # 填充 rtt 数据
        for src_node in nodes_name:
            mean_rtt = MAX_RTT_TO_LEADER * 0.5
            lower_bound = MAX_RTT_TO_LEADER * 0.1
            upper_bound = MAX_RTT_TO_LEADER * 1.1
            sigma_val = MAX_RTT_TO_LEADER * 0.2
            rtt = _generate_truncated_normal_data(mean_val=mean_rtt, lower_bound=lower_bound, upper_bound=upper_bound,
                                                  sigma_val=sigma_val, n=nodes_count - 1)
            rtt = rtt.tolist()

            # 遍历所有目标节点，并将生成的 RTT 值赋值给对应的目标节点
            rtt_index = 0
            for dest_node in nodes_name:
                if src_node == dest_node:
                    continue
                if rtt_index < len(rtt):
                    nodes_rtt[src_node][dest_node] = rtt[rtt_index]
                    rtt_index += 1

        # 5. 创建 csv 行记录
        for i in range(nodes_count):
            node_name = nodes_name[i]
            node_token_count = nodes_token_count[i]
            node_rtt = nodes_rtt[node_name]
            rows.append([time, node_name, node_token_count, node_rtt])

    # 6. 写入 csv 文件
    write_csv(out_dir / f'{scale_name}.csv', header, rows)
    print(f"Generated dataset '{scale_name}' in {out_dir}")


# 生成截断正态分布数列
def _generate_truncated_normal_data(mean_val, lower_bound, upper_bound, sigma_val, n):
    # 1. 计算截断正态分布的标准化边界 (a, b)
    # 这是 scipy.stats.truncnorm 的要求
    # a = (截断下界 - 均值) / 标准差
    a = (lower_bound - mean_val) / sigma_val
    # b = (截断上界 - 均值) / 标准差
    b = (upper_bound - mean_val) / sigma_val

    # 2. 生成截断正态分布的随机数
    # 使用 truncnorm.rvs() 函数
    # a, b: 标准化边界
    # loc: 对应原始分布的均值 (mean)
    # scale: 对应原始分布的标准差 (sigma)
    # size: 生成数量
    generated_data = truncnorm.rvs(a, b, loc=mean_val, scale=sigma_val, size=n)

    # 3. 将生成的数据转换为整数（因为 token_count 通常是整数）
    generated_data_int = generated_data.astype(int)

    # 4. 打印和验证结果
    # print(f"生成的 {n} 个截断正态分布数据 (整数):")
    # print(generated_data_int)
    # print("-" * 30)
    # print("结果验证:")
    # print(f"最小值: {generated_data_int.min()} (应 >= {lower_bound})")
    # print(f"最大值: {generated_data_int.max()} (应 <= {upper_bound})")
    # print(f"均值: {generated_data_int.mean():.2f} (应接近 {mean_val})")
    # print(f"标准差: {generated_data_int.std():.2f}")

    # 5. (可选) 绘制直方图来直观感受数据分布
    # import matplotlib.pyplot as plt
    # plt.figure(figsize=(10, 6))
    # plt.hist(generated_data_int, bins=20, alpha=0.7, label='Generated Data Distribution')
    # plt.axvline(mean_val, color='red', linestyle='--', linewidth=2, label=f'Mean = {mean_val}')
    # plt.axvline(lower_bound, color='green', linestyle=':', linewidth=2, label=f'Lower Bound = {lower_bound}')
    # plt.axvline(upper_bound, color='green', linestyle=':', linewidth=2, label=f'Upper Bound = {upper_bound}')
    # plt.title('Truncated Normal Distribution Visualization')
    # plt.xlabel('Token Count')
    # plt.ylabel('Count')
    # plt.legend()
    # plt.grid(True)
    # plt.show()

    return generated_data_int


def main():
    for scale, cfg in DATASET_SIZES.items():
        generate_for_scale(scale, cfg)


if __name__ == "__main__":
    main()
