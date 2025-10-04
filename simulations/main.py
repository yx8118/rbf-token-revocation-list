from simulations.core.algorithms.HEC import hec
from simulations.core.dataset_loader import load_dataset


def main():
    ss_list = load_dataset(datasets_root='datasets', scale='200_nodes')
    for ss in ss_list:
        communities = hec(ss)
        print(f'社区划分结果：数量 {len(communities)}')

        for leader, followers in communities.items():
            print(f'Leader {leader} has {len(followers)} followers')

        print()


if __name__ == '__main__':
    main()
