#!/bin/env python
""" Day 13 Year 2015 """

import re
from itertools import permutations

LINE = re.compile(
    r"(\w+) would (gain|lose) (\d+) happiness units by sitting next to (\w+)\."
)


def parse(text):
    """Return (guest list, directed happiness dict) parsed from input."""
    happiness = {}
    guests = []
    for line in text.strip().splitlines():
        person, verb, amount, neighbour = LINE.fullmatch(line.strip()).groups()
        value = int(amount) if verb == "gain" else -int(amount)
        happiness[person, neighbour] = value
        if person not in guests:
            guests.append(person)
    return guests, happiness


def best_total(guests, happiness):
    """Maximum total happiness over all circular seatings.

    The first guest is fixed to remove rotations; every adjacent pair
    (including the wrap-around pair) contributes both directed values.
    Pairs missing from the dict count as 0, which covers the neutral
    extra guest in Part 2.
    """
    first, rest = guests[0], guests[1:]
    best = None
    for order in permutations(rest):
        seating = (first,) + order
        total = sum(
            happiness.get((a, b), 0) + happiness.get((b, a), 0)
            for a, b in zip(seating, seating[1:] + seating[:1])
        )
        if best is None or total > best:
            best = total
    return best


def solve(text):
    """Part 1: guests only. Part 2: add yourself, neutral to everyone."""
    guests, happiness = parse(text)
    part1 = best_total(guests, happiness)
    part2 = best_total(guests + ["You"], happiness)
    return part1, part2


if __name__ == "__main__":
    with open("input13", "r") as in_file:
        part1, part2 = solve(in_file.read())

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
