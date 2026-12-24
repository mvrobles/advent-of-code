"""Advent of Code 2026 - Día 10"""
from pathlib import Path

from scipy.optimize import linear_sum_assignment
import numpy as np


def process_input(text):
    return [
        [
            list(line) for line in r.split('\n')
        ]
        for r in text.strip().split('\n\n')
        ]


def get_neighbors(row, col, region):
    neighbors = set()
    if row > 0 and region[row-1][col] != '#':
        neighbors.add((row-1,col))
    if col > 0 and region[row][col-1] != '#':
        neighbors.add((row,col-1))
    if row < len(region) -1 and region[row+1][col] != '#':
        neighbors.add((row+1,col))
    if col < len(region[0]) -1 and region[row][col+1] != '#':
        neighbors.add((row,col+1))
    return neighbors

def find_shortest_path(row, col, region):
    visited = {(row,col): 0}
    queue = []
    queue.append((row,col))

    shelters = {}
    while queue:
        row, col = queue.pop(0)
        if region[row][col] == 'S':
            shelters[(row,col)] = visited[(row,col)]
        neighbors = get_neighbors(row, col, region)

        for neigh in neighbors:
            if neigh not in visited:
                queue.append(neigh)
                visited[neigh] = visited[(row,col)] + 1
    return shelters

def get_robots(region):
    robots = []
    for row in range(len(region)):
        for col in range(len(region[0])):
            if region[row][col] == '@':
                robots.append((row,col))
    return robots


def solve_part1(regions):
    rta = 1
    for region in regions:
        robots = get_robots(region)
        distancias = [find_shortest_path(row, col, region) for (row, col) in robots]
        refugios = [(r, c) for r in range(len(region))
                           for c in range(len(region[0])) if region[r][c] == 'S']

        D = np.array([[d.get(s, 10**9) for s in refugios] for d in distancias])

        filas, columnas = linear_sum_assignment(D)
        minimo = int(D[filas, columnas].sum())
        rta *= minimo

    return rta


def parse(path):
    with open(path) as file:
        input = file.read()
    return process_input(input)


def part1(data):
    return solve_part1(data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
