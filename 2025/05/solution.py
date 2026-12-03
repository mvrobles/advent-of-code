"""Advent of Code 2025 - Día 05"""
from pathlib import Path


def find_available_fresh(ranges, available):
    rta = 0
    for i in available:
        for r in ranges:
            lower_bound = int(r.split('-')[0])
            upper_bound = int(r.split('-')[1])

            if i >= lower_bound and i <= upper_bound:
                rta += 1
                break
    return rta


def intersection(l,r):
    upper_bound_l = int(l.split('-')[1])
    lower_bound_r = int(r.split('-')[0])

    if lower_bound_r <= upper_bound_l:
        return True
    return False

def union_(ranges, i):
    l, r = ranges[i], ranges[i+1]

    lower_bound_l = int(l.split('-')[0])
    upper_bound_l = int(l.split('-')[1])
    upper_bound_r = int(r.split('-')[1])

    # Option 1 l( r------r l).
    if upper_bound_r <= upper_bound_l:
        ranges.pop(i+1)
    # Option 2  l( r---)l--r
    elif (upper_bound_r >= upper_bound_l):
        ranges.pop(i)
        ranges.pop(i)
        ranges.insert(i, f"{lower_bound_l}-{upper_bound_r}")
    else:
        print('papi que putas')

    return ranges

def sort_ranges(ranges):
    ranges = sorted(ranges, key=lambda x: int(x.split('-')[0]), reverse = False)

    i=0
    while i < len(ranges)-1:
        l, r = ranges[i], ranges[i+1]
        if intersection(l,r):
            ranges = union_(ranges, i)
        else:
            i+=1
    return ranges

def count_elements(sets):
    total_count = 0
    for set in sets:
        lower_bound_r = int(set.split('-')[0])
        upper_bound_r = int(set.split('-')[1])

        total_count += upper_bound_r-lower_bound_r+1
    return total_count

def solve_(ranges):
    ranges = sort_ranges(ranges)
    return count_elements(ranges)


def parse(path):
    ranges_complete = []
    available_complete = []
    with open(path) as f:
        start = True
        while True:
            line = f.readline().strip()
            if line =='' and start:
                start = False
            elif start:
                ranges_complete.append(line)
            elif line == '' and not start:
                break
            elif not start:
                available_complete.append(line)

    available_complete = [int(i) for i in available_complete]
    return ranges_complete, available_complete


def part1(data):
    return find_available_fresh(*data)


def part2(data):
    return solve_(data[0])


if __name__ == "__main__":
    data = parse(Path(__file__).parent / "input.txt")
    print("Parte 1:", part1(data))
    print("Parte 2:", part2(data))
