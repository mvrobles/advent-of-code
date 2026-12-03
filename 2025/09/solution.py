"""Advent of Code 2025 - Día 09"""
from pathlib import Path

from shapely import Polygon


def find_max_area(input):
    max_area = 0
    for i in range(len(input)):
        for j in range(i+1, len(input)):
            p1_x, p1_y = input[i]
            p2_x, p2_y = input[j]
            max_area = max((abs(p1_x-p2_x)+1) * (abs(p1_y-p2_y)+1), max_area)
    return max_area


def find_max_area_part2(input, polygon):
    max_area = 0
    for i in range(len(input)):
        for j in range(i+1, len(input)):
            p1_x, p1_y = input[i]
            p2_x, p2_y = input[j]


            minx, maxx = sorted([p1_x, p2_x])
            miny, maxy = sorted([p1_y, p2_y])

            rectangle = Polygon([
                (minx, miny),
                (maxx, miny),
                (maxx, maxy),
                (minx, maxy)
            ])

            if polygon.contains(rectangle):
                max_area = max((abs(p1_x-p2_x)+1) * (abs(p1_y-p2_y)+1), max_area)

    return max_area

def solve_part2(input_points):
    poly = Polygon(input_points)
    return find_max_area_part2(input_points, poly)


def parse(path):
    with open(path) as f:
        input_complete = f.readlines()
    input_complete = [s.strip().split(',') for s in input_complete]
    input_complete = [[int(i) for i in s] for s in input_complete]
    return input_complete


def part1(data):
    return find_max_area(data)


def part2(data):
    return solve_part2(data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
