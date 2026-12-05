"""Advent of Code 2026 - Día 05"""
from pathlib import Path
from itertools import product


def append_number(display, num: str):
    return display + num

def multiply_number(display: str, num: str):
    return str(int(display) * int(num))

def replace_number(display, num1, num2):
    return ''.join([let if let != num1 else num2 for let in display])

def divide_number(display: str, num: str):
    return str(int(display) // int(num))

def convert_dec_to_octal(num: str) -> str:
    return oct(int(num))[2:]

def remove_right_most(display):
    if len(display) == 1:
        return "0"
    return display[:-1]


def parse_instructions(instructions):
    functions = []
    for instruction in instructions.split():
        ins = instruction[1:-1]
        if ins[0] == '*':
            functions.append(lambda d, n=ins[1:]: multiply_number(d, n))
        elif ins[0] == '/':
            functions.append(lambda d, n=ins[1:]: divide_number(d, n))
        elif '->' in ins:
            a, b = ins.split('->')
            functions.append(lambda d, a=a, b=b: replace_number(d, a, b))
        elif ins == 'oct':
            functions.append(convert_dec_to_octal)
        elif ins == 'bksp':
            functions.append(remove_right_most)
        else:
            functions.append(lambda d, n=ins: append_number(d, n))
    return functions


def possible_displays_sum(puzzle_input, up_to=3):
    possible_displays = set()

    for i in range(1,up_to + 1):
        for comb in product(parse_instructions(puzzle_input), repeat=i):
            display = "0"
            for fun in comb:
                display = fun(display)
            possible_displays.add(int(display))

    return sum(possible_displays)


def parse(path):
    return open(path).read().strip()


def part1(data):
    return possible_displays_sum(data, 3)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
