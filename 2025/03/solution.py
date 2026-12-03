"""Advent of Code 2025 - Día 03"""
from pathlib import Path

import pandas as pd


def find_joltage(ent):
    ent = str(ent)
    first_digit = max(ent[0:-1])
    id_first = ent.index(first_digit)
    last_digit = max(ent[id_first+1:])

    return int(first_digit+last_digit)

def solve(entrada):
    rta = 0
    for ent in entrada:
        rta += find_joltage(ent)
    return rta


def find_max_i(ent, i):
    ent = list(str(ent))
    if len(ent) == 1:
        return ent[0], ""
    if i == 1:
        return max(ent), ""

    digit = max(ent[0:-i+1])
    id_digit = ent.index(digit)
    return digit, "".join(ent[id_digit+1:])

def find_max_12(ent):
    rta = ''
    for i in range(12,0,-1):
        digit, ent = find_max_i(ent, i)
        rta += str(digit)
    return int(rta)

def solve_2(entradas):
    rta = 0
    for ent in entradas:
        m = find_max_12(ent)
        rta += m
    return rta


def parse(path):
    entrada_completa = pd.read_csv(path,header = None)[0].values
    return entrada_completa


def part1(data):
    return solve(data)


def part2(data):
    return solve_2(data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
