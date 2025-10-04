import csv
from pathlib import Path
import json
from typing import List

from simulations.core.system_state import SystemState

SCRIPT_DIR = Path(__file__).resolve().parent


def load_dataset(datasets_root: str = 'datasets', scale: str = '25_nodes') -> List[SystemState]:
    # 核心容器：用于按 time 暂存 SystemState 实例，键是 time (0, 1, ..., 71)，值是 SystemState 实例
    system_states_map = {}

    # 读取 csv 文件
    path = SCRIPT_DIR.parent / datasets_root / scale / f'{scale}.csv'
    with open(path, newline='') as f:
        for r in csv.DictReader(f):

            # 1. 提取并转换数据
            time = int(r['time'])
            node = r['nodes_name']
            token_count = int(r['nodes_token_count'])
            rtt_str = r['nodes_rtt'].replace("'", '"')
            rtt_data = json.loads(rtt_str)

            # 2. 检查或创建 SystemState 实例
            if time not in system_states_map:
                # 如果该时间步的实例还不存在，则创建一个新的 SystemState 实例
                system_states_map[time] = SystemState(time)
            ss = system_states_map[time]

            # 3. 填充实例的数据字段
            ss.nodes.append(node)
            ss.token_count[node] = token_count

            # rtt_data 是当前节点到所有其他节点的 RTT 字典
            ss.nodes_rtt[node] = rtt_data

    ss_list = sorted(system_states_map.values(), key=lambda state: state.time)
    print(f'Loaded {len(ss_list)} datasets')
    return ss_list


if __name__ == '__main__':
    load_dataset()
