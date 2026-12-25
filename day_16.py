#!/bin/env python
""" Day 16 Year 2015 """

import re

LINE = re.compile(r"Sue (\d+): (.+)")
PROPERTY = re.compile(r"(\w+): (\d+)")

TARGET = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}

GREATER = {"cats", "trees"}
FEWER = {"pomeranians", "goldfish"}


def parse(text):
    """Return list of (number, {property: value}) for every Sue."""
    sues = []
    for line in text.strip().splitlines():
        number, rest = LINE.fullmatch(line.strip()).groups()
        properties = {name: int(value)
                      for name, value in PROPERTY.findall(rest)}
        sues.append((int(number), properties))
    return sues


def matches(properties, ranges=False):
    """True if every known property agrees with the target reading.

    Part 1 compares every property for equality. Part 2 reads cats and
    trees as greater than the target and pomeranians and goldfish as
    fewer than the target, the rest still equal.
    """
    for name, value in properties.items():
        target = TARGET[name]
        if ranges and name in GREATER:
            if value <= target:
                return False
        elif ranges and name in FEWER:
            if value >= target:
                return False
        elif value != target:
            return False
    return True


def find_sue(sues, ranges=False):
    """Number of the only Sue matching the reading."""
    found = [number for number, properties in sues
             if matches(properties, ranges)]
    if len(found) != 1:
        raise ValueError(f"expected exactly one match, got {found}")
    return found[0]


def solve(text):
    """Part 1: exact match. Part 2: match with the range readings."""
    sues = parse(text)
    return find_sue(sues), find_sue(sues, ranges=True)


if __name__ == "__main__":
    with open("input16", "r") as in_file:
        part1, part2 = solve(in_file.read())

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
