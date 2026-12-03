"""Advent of Code 2025 - Día 07"""
from pathlib import Path

import numpy as np


def count_splits_intento_2(graph):
    splits = 0
    new_graph = graph[::]

    for i in range(1, len(graph)):
        for j in range(len(graph[0])):
            if graph[i-1][j] == 'S':
                new_graph[i][j] = '|'
            if new_graph[i-1][j] == '|' and graph[i][j] == '^':
                    new_graph[i][j-1] = '|'
                    new_graph[i][j+1] = '|'
                    splits+=1
            elif new_graph[i-1][j] == '|':
                 new_graph[i][j] = '|'
            else:
                new_graph[i][j] = graph[i][j]
    return splits


def solve(graph, node_start):
    from functools import lru_cache

    @lru_cache(None)
    def dfs(node):
        i, j = node
        if i >= len(graph)-1:
            return 1
        if graph[i][j] == '^':
            return dfs((i+1,j-1)) + dfs((i+1,j+1))
        else:
            return dfs((i+1,j))
    return dfs(node_start)


def parse(path):
    with open(path) as f:
        input_complete = f.readlines()
    input_complete = [list(i.strip()) for i in input_complete]
    return input_complete


def part1(data):
    return count_splits_intento_2(data)


def part2(data):
    return solve(np.array(data), (0,70))


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
