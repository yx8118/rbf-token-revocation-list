# 数据集相关的参数
FALSE_POSITIVE_P = 5e-5
MAX_TOKEN_COUNT = 10_000  # 10K
MAX_RTT_TO_LEADER = 100  # ms
TIME_DURATION = 72  # hours

DATASET_SIZES = {
    "25_nodes": {
        "seed": 1,
        "nodes_count": 25,
    },
    "50_nodes": {
        "seed": 2,
        "nodes_count": 50,
    },
    "75_nodes": {
        "seed": 3,
        "nodes_count": 75,
    },
    "100_nodes": {
        "seed": 4,
        "nodes_count": 100,
    },
    "125_nodes": {
        "seed": 5,
        "nodes_count": 125,
    },
    "150_nodes": {
        "seed": 6,
        "nodes_count": 150,
    },
    "175_nodes": {
        "seed": 7,
        "nodes_count": 175,
    },
    "200_nodes": {
        "seed": 8,
        "nodes_count": 200,
    }
}
