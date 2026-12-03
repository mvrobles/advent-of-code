"""Advent of Code 2025 - Día 11"""
from pathlib import Path

from functools import lru_cache


def dfs(graph, node):
    if node == 'out':
        return 1
    rta = 0
    for neigh in graph[node]:
        rta += dfs(graph, neigh)
    return rta


def dfs_part2(graph, start):

    @lru_cache(None)
    def go(node, visit_dac, visit_fft):
        if node == 'dac':
            visit_dac = True
        if node == 'fft':
            visit_fft = True
        if node == 'out':
            return 1 if (visit_dac and visit_fft) else 0

        total = 0
        for neigh in graph.get(node, []):
            total += go(neigh, visit_dac, visit_fft)
        return total

    return go(start, False, False)


def parse(path):
    with open(path) as f:
        input_complete = f.readlines()
    input_complete = [l.strip() for l in input_complete]
    input_complete = [{i.split(': ')[0]: "".join(i.split(': ')[1:]).split(' ')} for i in input_complete]
    input_complete = {k: v for d in input_complete for k, v in d.items()}
    return input_complete


def part1(data):
    return dfs(data, 'you')


def part2(data):
    return dfs_part2(data, 'svr')


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
