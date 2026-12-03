"""Advent of Code 2025 - Día 04"""
from pathlib import Path


def count_adjacency(input, i, j):
    n = len(input)
    m = len(input[0])
    adj = 0
    if i > 0 and input[i-1][j] == "@":
        adj += 1
    if i < n-1 and input[i+1][j] == "@":
        adj += 1
    if j > 0 and input[i][j-1] == "@":
        adj += 1
    if j < m-1 and input[i][j+1] == "@":
        adj += 1
    if j > 0 and i > 0 and input[i-1][j-1] == "@": # Esquina sup izq
        adj += 1
    if j < m-1 and i < n-1 and input[i+1][j+1] == "@": # Esquina inf derecha
        adj += 1
    if j < m-1 and i > 0 and input[i-1][j+1] == "@": # Equina sup derecha
        adj += 1
    if j > 0 and i < n-1 and input[i+1][j-1] == "@": # Equina inf izq
        adj += 1
    return adj

def solve(input):
    n = len(input)
    m = len(input[0])
    rta = 0
    for i in range(n):
        for j in range(m):
            if input[i][j] == "@":
                nij = count_adjacency(input, i, j)
                if nij < 4:
                    rta += 1
    return rta


def remove_adj(input):
    n = len(input)
    m = len(input[0])
    copy_input = input[::]
    rta = 0
    for i in range(n):
        for j in range(m):
            if input[i][j] == "@":
                nij = count_adjacency(input, i, j)
                if nij < 4:
                    rta += 1
                    copy_input[i][j] = 'X'
    return rta, copy_input

def solve2(input):
    cont = True
    rta = 0
    copyinput = input[::].copy()
    while cont:
        rta_act, copyinput = remove_adj(copyinput)
        if rta_act == 0:
            cont = False
        rta += rta_act
    return rta


def parse(path):
    with open(path) as f:
        input_completo = f.readlines()
    input_completo = [list(i.strip()) for i in input_completo]
    return input_completo


def part1(data):
    return solve(data)


def part2(data):
    return solve2(data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
