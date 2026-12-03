"""Advent of Code 2025 - Día 12"""
from pathlib import Path

import numpy as np


def get_fegures_spot(spot, figures):
    figures_to_fit = []
    for i_fig, n_fig in enumerate(spot['figures']):
        for _ in range(n_fig):
            figures_to_fit.append(figures[i_fig])
    return np.array(figures_to_fit)

def could_fit(cuadr, figures_to_fit):
    available_spots = len(cuadr)*len(cuadr[1])
    necessary_spots = 0
    for fig in figures_to_fit:
        necessary_spots += np.sum(fig == "#")
    return necessary_spots <= available_spots

def check_possibility(spot, figures):
    cuadr = np.full(shape=(spot['height'],spot['width']), fill_value='.')
    figures_to_fit = get_fegures_spot(spot, figures)

    if not could_fit(cuadr, figures_to_fit):
        return False
    else:
        return True


def solve(spots, figures):
    rta = 0
    for spot in spots:
        cabe = check_possibility(spot, figures)
        rta += cabe
    return rta


def parse(path):
    with open(path) as f:
        input_complete = "".join(f.readlines())
    start = False
    figures_complete = []
    spots_complete = []
    for line in input_complete.split('\n'):
        if ":" in line and 'x' not in line:
            start = True
            figure = []
        elif start and line =='':
            start = False
            figures_complete.append(figure)
        elif start:
            figure.append(list(line))
        elif ":" in line and 'x'  in line:
            width = int(line.split('x')[0])
            height = int(line.split(':')[0].split('x')[1])
            figures_spot = line.split(': ')[1].split(' ')
            figures_spot = [int(i) for i in figures_spot]
            spots_complete.append({
                "width": width,
                "height": height,
                "figures": figures_spot
            })
    figures_complete = np.array(figures_complete)
    return spots_complete, figures_complete


def part1(data):
    return solve(*data)


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
