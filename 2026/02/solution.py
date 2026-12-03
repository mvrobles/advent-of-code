"""Advent of Code 2026 - Día 02"""
from pathlib import Path

orden = ['r', 'o', 'y', 'g', 'b', 'v']


def parse(path):
    return open(path).read().strip()


def crear_distancias():
    distancias = {}
    for i in range(6):
        for j in range(6):
            distancias[orden[i], orden[j]] = (j-i) % len(orden) if i != j else 6
    return distancias


def part1(program):
    letra = 'r'
    total = 0
    for i in program:
        if i != letra:
            total += (orden.index(i) - orden.index(letra)) % len(orden)
        else:
            total += 6
        letra = i
    return total


def part2(program):
    program = list(program)
    distancias = crear_distancias()

    letra = 'r'
    total = 0
    while len(program) > 0:
        max_posible = 0
        letra_nueva = None
        ind = None
        for i in program:
            if distancias[letra,i] > max_posible:
                max_posible = distancias[letra,i]
                letra_nueva = i
                ind = program.index(i)

        total += max_posible
        letra = letra_nueva
        program.pop(ind)
    return total


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
