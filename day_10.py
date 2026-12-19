#!/bin/env python
""" Day 10 Year 2015 """

from itertools import groupby


def look_and_say(sequence):
    """Read a digit sequence aloud: each run becomes its length + digit."""
    return "".join(f"{len(list(run))}{digit}" for digit, run in groupby(sequence))


def solve(sequence):
    """Return lengths after 40 and 50 look-and-say iterations."""
    sequence = sequence.strip()
    for _ in range(40):
        sequence = look_and_say(sequence)
    part1 = len(sequence)
    for _ in range(10):
        sequence = look_and_say(sequence)
    return part1, len(sequence)


if __name__ == "__main__":
    with open("input10", "r") as in_file:
        part1, part2 = solve(in_file.read())

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
