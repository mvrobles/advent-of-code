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


def manhattan(p, q):
    return abs(p[0] - q[0]) + abs(p[1] - q[1])


def get_coordinate(graph, coord1, node2, distances, anchors, coordinates, occupied):
    x, y = coord1
    placed = [w for w in graph[node2] if w in coordinates]
    options = []
    for c in [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]:
        if c in occupied:
            continue
        if any(manhattan(c, anchors[a]) != distances[a][node2] for a in anchors):
            continue
        if any(manhattan(c, coordinates[w]) != 1 for w in placed):
            continue
        options.append(c)
    return options[0] if len(options) == 1 else None

def dfs(graph, node, distances, anchors, coordinates, occupied):
    for v in graph[node]:
        if v in coordinates:
            continue
        c = get_coordinate(graph, coordinates[node],
                           v, distances, anchors, coordinates, occupied)
        if c is None:
            continue
        coordinates[v] = c
        occupied.add(c)
        dfs(graph, v, distances, anchors, coordinates, occupied)


def solve_2(input, anchors, target=2026):
    graph = parse_graph(input)
    distances = {a: bfs(graph, a) for a in anchors}
    coordinates = dict(anchors)
    occupied = set(anchors.values())

    while True:
        before = len(coordinates)
        for node in list(coordinates):
            dfs(graph, node, distances, anchors, coordinates, occupied)
        if len(coordinates) == before:
            break
    assert len(coordinates) == len(graph)
    x, y = coordinates[target]
    return f"{x},{y}"


# Coordenadas conocidas de los nodos 1, 2 y 3 (del enunciado)
coordinates_1 = (47,30)
coordinates_2 = (29,59)
coordinates_3 = (56,35)

coordinates = {1: coordinates_1,
               2: coordinates_2,
               3: coordinates_3}


def parse(path):
    with open(path) as file:
        input = file.read()
    return input


def part1(data):
    return solve_1(data)


def part2(data):
    return solve_2(data, coordinates)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
