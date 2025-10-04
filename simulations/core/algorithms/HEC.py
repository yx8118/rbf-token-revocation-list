import math

from config import *
from simulations.core.system_state import SystemState

# 提前计算常量
log_p_false_target = math.log(FALSE_POSITIVE_P)
log2_squared = math.log(2) ** 2


def hec(ss: SystemState):
    nodes = ss.nodes
    token_count = ss.token_count
    nodes_rtt = ss.nodes_rtt

    # 1、计算每个节点所需的内存（mem_required）
    mem_r = {node: 0.0 for node in nodes}
    for node, token_count in token_count.items():
        mem_r[node] = - (token_count * log_p_false_target) / log2_squared

    # 2、计算每个节点的可共享内存（mem_shared）
    mem_s = {node: 0.0 for node in nodes}
    for node, required in mem_r.items():
        mem_s[node] = 2 ** math.ceil(math.log2(required)) - required  # 向上取整，减去需求值

    # 3、对 mem_required（物品）从大到小排序
    mem_r_list = sorted(mem_r.items(), key=lambda x: x[1], reverse=True)

    # 4、迭代
    communities = {node: [] for node in nodes}
    while mem_r_list:
        follower, required = mem_r_list.pop(0)  # 取出最大的物品

        # 对 mem_shared（背包）从小到大排序
        mem_s_list = sorted(mem_s.items(), key=lambda x: x[1])
        for leader, shared in mem_s_list:  # 按剩余容量从小到大依次检查背包

            # 5、判断是否满足约束条件：共享容量约束
            if follower == leader or required > shared:
                continue

            # 6、检查是否满足约束条件：不超过延迟约束
            rtt = (nodes_rtt[leader][follower] + nodes_rtt[follower][leader]) * 0.5
            if rtt > MAX_RTT_TO_LEADER:
                continue

            # 7、找到了可共享的节点，扣减可共享容量
            mem_s[leader] = mem_s[leader] - required

            # 8、关闭 follower_node 的内存
            del mem_s[follower]

            # 9、记录社区划分
            communities[leader].append(follower)
            del communities[follower]
            break

    return communities
