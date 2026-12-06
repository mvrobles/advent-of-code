"""Advent of Code 2026 - Día 06"""
from pathlib import Path
from collections import deque, defaultdict
INF = float("inf")


def parse_graph(text):
    graph = defaultdict(set)
    for line in text.strip().splitlines():
        a, bs = line.split('-')
        a = int(a)
        graph[a]
        for b in bs.split(','):
            if b.strip():
                b = int(b)
                graph[a].add(b)
                graph[b].add(a)
    return graph

def bfs(graph, s):
    dist = {s: 0}
    q = deque([s])
    while q:
        u = q.popleft()
        for v in graph[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist

def find_corner(graph):
    corners = []
    for n in graph.keys():
        if len(graph[n]) == 2:
            corners.append(n)
    return corners

def solve_1(input):
    graph = parse_graph(input)
    n = len(graph)
    corners = find_corner(graph)
    assert len(corners) == 4
    distances = [bfs(graph, c) for c in corners]
    for u in graph:
        if len({d[u] for d in distances}) == 1:
            return u


def parse(path):
    with open(path) as file:
        input = file.read()
    return input


def part1(data):
    return solve_1(data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
