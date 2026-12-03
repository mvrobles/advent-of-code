"""Advent of Code 2026 - Día 03"""
from pathlib import Path


def solve_part1(input):
    n = len(input)
    n_squares = 0

    for i in range(n-1):
        for j1 in range(n-1):
            for j2 in range(j1+1, n):
                if input[i][j1] == '#' and input[i][j2] == '#':
                    len_square = j2-j1
                    if (i + len_square < n and
                        input[i + len_square][j1] == '#' and
                        input[i + len_square][j2] == '#'):
                        n_squares += 1

    return n_squares


def solve_part2(input):
    n = len(input)
    n_squares = 0

    for i1 in range(n-1):
        for j1 in range(n-1):
            for i2 in range(i1, n):
                for j2 in range(j1+1, n):

                    if (input[i1][j1] == '#' and
                        input[i2][j2] == '#'):

                        h, l =  i2-i1, j2-j1

                        if (i2 + l < n and
                            i1 + l < n and
                            j1 - h >= 0 and
                            j2 - h >= 0 and
                            input[i2 + l][j2 - h] == '#' and
                            input[i1 + l][j1 - h] == '#'):
                            n_squares += 1

    return n_squares


def parse(path):
    with open(path, 'r') as file:
        input = file.readlines()
        input = [list(i.strip()) for i in input]
    return input


def part1(data):
    return solve_part1(data)


def part2(data):
    return solve_part2(data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
