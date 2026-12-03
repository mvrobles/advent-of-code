"""Advent of Code 2026 - Día 03"""
from pathlib import Path


def process_input(input):
    return [
        list(i) for i in input.split()]


def parse(path):
    return process_input(open(path).read())


def count_squares(input1):
    """Cuenta los cuadrados cuyas 4 esquinas son '#'."""
    n = len(input1)
    n_squares = 0

    for i in range(n-1):
        for j1 in range(n-1):
            for j2 in range(j1+1, n):
                if input1[i][j1] == '#' and input1[i][j2] == '#':
                    len_square = j2-j1
                    if (i + len_square < n and
                        input1[i + len_square][j1] == '#' and
                        input1[i + len_square][j2] == '#'):
                        n_squares += 1
    return n_squares


def part1(data):
    return count_squares(data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
