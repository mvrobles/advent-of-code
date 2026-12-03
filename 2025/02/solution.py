"""Advent of Code 2025 - Día 02"""
from pathlib import Path


def num_invalid_range(start, end):
    rta = 0
    for i in range(start, end+1):
        num_str = str(i)
        if len(num_str)%2==0:
            mid = int(len(num_str)/2)
            first = num_str[0:mid]
            last = num_str[mid:]

            if first==last:
                rta+=i
    return rta


def num_invalid(listaa):
    rta = 0
    for ran in listaa:
        start = int(ran.split('-')[0])
        end = int(ran.split('-')[1])

        rta += num_invalid_range(start,end)
    return rta


def num_invalid_range2(start, end):
    rta = 0
    for i in range(start, end+1):
        num_str = str(i)

        for rep in range(2,11):
            if len(num_str)%rep==0:
                tamanio_parte = int(len(num_str)/rep)
                parte = num_str[0:tamanio_parte]
                if parte*rep == num_str:
                    rta += i
                    break
    return rta


def num_invalid2(listaa):
    rta = 0
    for ran in listaa:
        start = int(ran.split('-')[0])
        end = int(ran.split('-')[1])

        rta += num_invalid_range2(start,end)
    return rta


def parse(path):
    listaa1 = open(path).read().strip().split(',')
    return listaa1


def part1(data):
    return num_invalid(data)


def part2(data):
    return num_invalid2(data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
