"""Advent of Code 2026 - Día 07"""
from pathlib import Path


def create_graph(input):
    instructions = input.split('\n')
    graph = {}
    coords = {}
    distances = {}
    for ins in instructions:
        source = ins.split(' ')[0]
        if source not in graph.keys(): graph[source] = []
        if 'is at' in ins:
            c = ins.split('is at ')[1].split(',')
            coords[source] = [int(i) for i in c]
        elif 'from' in ins:
            target = ins.split(' ')[-1]
            graph[source].append(target)
            distance = ins.split(' ')[2].split(',')
            distances[(source,target)] = [int(i) for i in distance]
        elif 'between' in ins:
            targets = ins.split('between ')[-1]
            target2 = targets.split(' and ')[-1]
            target1 = targets.split(' and ')[0]
            graph[source].append(target1)
            graph[source].append(target2)
    return graph, coords, distances


def find_coords_1(graph, node, coords, distances):
    neigh = graph[node][0]
    assert neigh in coords.keys()
    coord_neigh = coords[neigh]
    distance_to_neigh = distances[(node, neigh)]
    coords[node] = [coord_neigh[i] + distance_to_neigh[i]
                    for i in range(2)]
    return coords

def find_coords_2(graph, node, coords):
    neigh1, neigh2 =  graph[node]
    assert neigh1 in coords.keys() and neigh2 in coords.keys()
    coords[node] = [(coords[neigh1][i] + coords[neigh2][i])/2
                        for i in range(2)]
    return coords

def dfs(graph, node, visited, coords, distances):
    visited.add(node)
    for neigh in graph[node]:
        if neigh not in visited:
            dfs(graph, neigh, visited, coords, distances)

    if len(graph[node]) == 1:
        coords = find_coords_1(graph, node, coords, distances)
    elif len(graph[node]) == 2:
        coords = find_coords_2(graph, node, coords)
    return coords

def solve_part1(input):
    graph, coords, distances = create_graph(input)
    coords = dfs(graph, 'SHOVEL', set(), coords, distances)
    return coords['SHOVEL']


def parse(path):
    with open(path) as file:
        input = file.read()
    return input


def part1(data):
    return solve_part1(data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
