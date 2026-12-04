"""Advent of Code 2026 - Día 04"""
from pathlib import Path


def can_work(text1, text2):
    return all([a == '?' or b == '?' or a == b
                for a,b in zip(text1,text2)])

def compute_new_text_to_repeat(text1, text2):
    return [a if a != '?' else b
                for a,b in zip(text1,text2)]

def get_min_instruction_with_qm(nletters,text):
    for i in range(nletters-1, len(text) + 1):
        repeat = len(text) // i + 1
        text_to_repeat = text[0:i]

        for j in range(2,repeat+1):
            part_to_review = text[(j-1)*i:j*i]
            if not can_work(text_to_repeat, part_to_review):
                break
            else:
                text_to_repeat = compute_new_text_to_repeat(
                    text_to_repeat, part_to_review)
        else:
            return i

def get_min_instruction_with_no_qm(nletters, text):
    for i in range(nletters,len(text)+1):
        repeat = len(text) // i + 1
        repeated_text = (text[0:i]*repeat)[0:len(text)]
        if text == repeated_text:
            return i

def get_min_instruction(text):
    nletters = len(set(text))
    if nletters == 1 or (nletters == 2 and '?' in text):
        return 1
    elif '?' not in text:
       return get_min_instruction_with_no_qm(nletters, text)
    else:
        return get_min_instruction_with_qm(nletters, text)

def solve_problem1(texts):
    instructions = 0
    for text in texts:
        instructions += get_min_instruction(text)
    return instructions


def parse(path):
    with open(path) as file:
        texts = [i.strip() for i in file.readlines()]
    return texts


def part1(data):
    return solve_problem1(data)


def part2(data):
    text_2 = [''.join(data)]
    return solve_problem1(text_2)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
