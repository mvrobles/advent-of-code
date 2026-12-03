"""Advent of Code 2025 - Día 06"""
from pathlib import Path

import re
import numpy as np


def solve(input):
    total_answer = 0
    for col in range(len(input[0])):
        op = input[-1][col]
        result = 0 if op == '+' else 1

        for row in input[:-1]:
            if op == "+":
                result += int(row[col])
            else:
                result *= int(row[col])
        total_answer+=result
    return total_answer


def solve_problem(problem):
    op = problem[-1,0]
    result = 0 if op == '+' else 1

    to_operate = []
    for col in range(len(problem[0])):
        num = ''
        for row in range(len(problem)-1):
            if problem[row][col] != ' ':
                num += problem[row][col]
        to_operate.append(num)

    for n in to_operate:
        if op == "+":
            result += int(n)
        else:
            result *= int(n)
    return result

def solve_part2(input):
    ncols = len(input[0])
    rta = 0
    start = 0
    for i in range(1,ncols):
        if input[-1,i] in ['+', '*']:
            problem = input[:,start:i-1]
            rta += solve_problem(problem)
            start = i
    rta += solve_problem(input[:,start:ncols])
    return rta


def parse(path):
    with open(path) as f:
        input_complete = f.readlines()
    input_complete = [l.strip() for l in input_complete]
    input_complete = [re.sub(' +', ' ', l) for l in input_complete]
    input_complete = [l.split(' ') for l in input_complete]
    return input_complete


def parse_part2(path):
    with open(path) as f:
        input_complete = f.readlines()
    input_complete = [l.replace('\n', '') for l in input_complete]
    input_complete = [list(l) for l in input_complete]
    input_complete = np.array(input_complete)
    return input_complete


def part1(data):
    return solve(data)


def part2(data):
    return solve_part2(data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(parse_part2(Path(__file__).parent / "input.txt")))
