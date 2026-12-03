"""Advent of Code 2025 - Día 08"""
from pathlib import Path

from scipy.spatial.distance import cdist
import numpy as np


class UnionFind:
    def __init__(self, size):
        # Initialize the parent array with each
        # element as its own representative
        self.parent = list(range(size))

    def find(self, i):

        # If i itself is root or representative
        if self.parent[i] == i:
            return i

        # Else recursively find the representative
        # of the parent
        return self.find(self.parent[i])

    def unite(self, i, j):

        # Representative of set containing i
        irep = self.find(i)

        # Representative of set containing j
        jrep = self.find(j)

        if irep == jrep:
            return False

        # Make the representative of i's set
        # be the representative of j's set
        self.parent[irep] = jrep
        return True


def fusion(input, n_shortest):
    D = cdist(input, input, metric='euclidean')
    D.shape

    for i in range(len(D)):
        D[i,i] = np.inf

    connections = 0
    uf = UnionFind(len(input))

    while connections < n_shortest:
        row, col = np.unravel_index(np.argmin(D), D.shape)
        uf.unite(row, col)
        connections += 1
        D[row, col] = np.inf
        D[col, row] = np.inf
    return uf

def solve_part1(input, n_shortest):
    uf = fusion(input, n_shortest)
    circuits = {}
    for i in range(len(input)):
        parent_i = uf.find(i)
        if parent_i in circuits.keys():
            circuits[parent_i].append(i)
        else:
            circuits[parent_i] = [i]

    sorted_by_lenght = dict(sorted(circuits.items(), key=lambda item: len(item[1]), reverse=True))
    rta = 1
    for k in list(sorted_by_lenght.keys())[:3]:
        rta *= len(sorted_by_lenght[k])
    return rta


def is_not_connected(uf, input):
    circuits = {}
    for i in range(len(input)):
        parent_i = uf.find(i)
        if parent_i in circuits.keys():
            circuits[parent_i].append(i)
        else:
            circuits[parent_i] = [i]
    if len(circuits.keys()) == 1:
        return False
    else:
        return True

def fusion_part2(input, cota):
    D = cdist(input, input, metric='euclidean')
    D.shape

    for i in range(len(D)):
        D[i,i] = np.inf

    connections = 0
    uf = UnionFind(len(input))

    cont = True
    while cont:
        row, col = np.unravel_index(np.argmin(D), D.shape)
        uf.unite(row, col)
        connections += 1
        D[row, col] = np.inf
        D[col, row] = np.inf
        if connections > cota:
            cont = is_not_connected(uf, input)

    return input[row], input[col]

def solve_part2(input, cota):
    p1,p2 =  fusion_part2(input, cota)
    return p1[0]*p2[0]


def parse(path):
    with open(path) as f:
        input_complete = f.readlines()
    input_complete = [i.strip() for i in input_complete]
    input_complete = [i.split(',') for i in input_complete]
    input_complete = [[int(i) for i in j] for j in input_complete]
    return input_complete


def part1(data):
    return solve_part1(data, 1000)


def part2(data):
    return solve_part2(data, 1000)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
