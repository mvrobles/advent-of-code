"""Advent of Code 2025 - Día 10"""
from pathlib import Path

import itertools
import numpy as np
from tqdm import tqdm
import cvxpy as cp


def apply_change(manual, change):
    for i in change:
        i_int = int(i)
        if manual[i_int]=='.':
            manual[i_int] = '#'
        else:
            manual[i_int] = '.'

def find_mink(button, manual):
    for k in tqdm(range(1,len(button))):
        subsets = list(itertools.combinations(button, k))
        for subset in subsets:
            manual_copy = manual[::]
            for change in subset:
                apply_change(manual_copy, change)
            if "#" not in manual_copy:
                return k

def solve(indicator_line, button_wiring):
    rta = 0
    for manual, button in zip(indicator_line, button_wiring):
        k = find_mink(button, manual)
        rta += k
    return rta


def create_A(button, n):
    matrix_A = []
    for s in button:
        row_s = [0]*n
        for i in s:
            row_s[int(i)] = 1
        matrix_A.append(row_s)
    return np.array(matrix_A).T

def solve_one_lp(A, b):
    n = len(A[0])
    y = cp.Variable(n, integer=True)
    constraints = [A @ y == b, y >= 0]
    objective = cp.Minimize(cp.sum(y))
    prob = cp.Problem(objective, constraints)
    return int(prob.solve(solver=cp.CBC))

def solve_part2(button_wiring, quiero):
    rta = 0
    for b, q in zip(button_wiring, quiero):
        A = create_A(b, len(q))
        b = np.array(q)

        rta += solve_one_lp(A,b)
    return rta


def parse(path):
    with open(path) as f:
        input_manual_complete = f.readlines()

    input_manual_complete = [l.strip() for l in input_manual_complete]

    indicator_line_complete = [list(l.split(' ')[0].replace('[','').replace(']','')) for l in input_manual_complete]
    button_wiring_complete = [l.split(' ')[1:-1] for l in input_manual_complete]
    button_wiring_complete = [[i.replace('(','').replace(')','').split(',') for i in l] for l in button_wiring_complete]
    button_wiring_complete = [[set(i) for i in l] for l in button_wiring_complete]
    return indicator_line_complete, button_wiring_complete


def parse_part2(path):
    with open(path) as f:
        input_manual_complete = f.readlines()

    input_manual_complete = [l.strip() for l in input_manual_complete]

    button_wiring_complete = [l.split(' ')[1:-1] for l in input_manual_complete]
    button_wiring_complete = [[i.replace('(','').replace(')','').split(',') for i in l] for l in button_wiring_complete]
    button_wiring_complete = [[set(i) for i in l] for l in button_wiring_complete]

    quiero_complete = [l.split(' ')[-1].replace('{','').replace('}','').split(',') for l in input_manual_complete]
    quiero_complete = [[int(i) for i in l] for l in quiero_complete]
    return button_wiring_complete, quiero_complete


def part1(data):
    return solve(*data)


def part2(data):
    return solve_part2(*data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(parse_part2(Path(__file__).parent / "input.txt")))
