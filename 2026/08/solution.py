"""Advent of Code 2026 - Día 08"""
from pathlib import Path


def process_input(input):
    input = input.split('\n')
    seed = input[0].split(': ')[1]
    start = int(input[1].split(': ')[-1])
    lenght = int(input[2].split(': ')[-1])

    return seed, start, lenght


def solve_part1(seed, start, lenght):
    step = 1
    while True:
        paste = seed[step-1:step-1 + step]
        seed = seed + paste[::-1]

        if len(seed) > start + lenght:
            break
        step +=1
    return seed[start-1:start-1+lenght]


def parse(path):
    with open(path) as file:
        input = file.read()
    return process_input(input)


def part1(data):
    return solve_part1(*data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
