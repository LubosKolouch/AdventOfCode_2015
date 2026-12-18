#!/bin/env python
""" Day 9 Year 2015 """

from itertools import permutations


def parse(lines):
    """Parse 'A to B = distance' lines into a dict of pairwise distances."""
    distances = {}
    cities = set()
    for line in lines:
        line = line.strip()
        if not line:
            continue
        route, distance = line.split(" = ")
        start, end = route.split(" to ")
        distances[(start, end)] = int(distance)
        distances[(end, start)] = int(distance)
        cities.add(start)
        cities.add(end)
    return cities, distances


def solve(lines):
    """Return (shortest, longest) route visiting every city exactly once."""
    cities, distances = parse(lines)
    lengths = [
        sum(distances[(a, b)] for a, b in zip(route, route[1:]))
        for route in permutations(cities)
    ]
    return min(lengths), max(lengths)


if __name__ == "__main__":
    with open("input9", "r") as in_file:
        part1, part2 = solve(in_file.readlines())

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
