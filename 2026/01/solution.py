"""Advent of Code 2026 - Día 01"""
from pathlib import Path


def parse(path):
    with open(path) as file:
        input2 = file.readlines()
        input2_list = [int(i.split()[0]) for i in input2]
    return input2_list


def contar(input2_list):
    """Cuenta cuántas veces aparece cada número y ordena de más a menos frecuente."""
    count = {}
    for i in input2_list:
        if i not in count.keys():
            count[i] = 1
        else:
            count[i] += 1

    count = dict(sorted(count.items(), key=lambda item: -item[1]))
    return count


def part1(data):
    count = contar(data)
    return list(count)[0] * list(count)[1] * list(count)[2]


def part2(data):
    count = contar(data)
    return list(count)[-1] * list(count)[-2] * list(count)[-3]


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
