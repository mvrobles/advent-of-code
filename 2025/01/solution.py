"""Advent of Code 2025 - Día 01"""
from pathlib import Path

import pandas as pd


def rotate_one(starting, rotation):
    letter = rotation[0]
    movements = int(rotation[1:])

    if letter == 'L':
        return (starting - movements) % 100
    elif letter == 'R':
        return (starting + movements) % 100

def rotate(rotations):
    starting = 50
    number_zeros = 0

    for r in rotations:
        starting = rotate_one(starting, r)
        if starting == 0:
            number_zeros += 1
    return number_zeros


def rotate_one_p2(starting, rotation):
    letter = rotation[0]
    movements = int(rotation[1:])

    if letter == 'L':
        return (starting - movements) % 100
    elif letter == 'R':
        return (starting + movements) % 100

def passed_through_0(start, rotation):
    letter = rotation[0]
    movements = int(rotation[1:])

    if letter == 'L':
        falta_para_cero = start
        if start == 0:
            falta_para_cero = 100
    else:
        falta_para_cero = 100-start
        if start == 0:
            falta_para_cero = 100
    if movements >= falta_para_cero:
        return (movements-falta_para_cero)//100 + 1
    else:
        return 0


def rotate_p2(rotations):
    starting = 50
    number_zeros = 0
    for r in rotations:
        prev_starting = starting
        starting = rotate_one_p2(starting, r)
        number_zeros += passed_through_0(prev_starting, r)

        prev_starting = starting
    return number_zeros


def parse(path):
    df = pd.read_csv(path, header = None)
    rotatios_complete = df[0].values
    return rotatios_complete


def part1(data):
    return rotate(data)


def part2(data):
    return rotate_p2(data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
