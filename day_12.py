#!/bin/env python
""" Day 12 Year 2015 """

import json


def sum_numbers(node, ignore_red=False):
    """Sum all numbers in a parsed JSON document.

    With ignore_red, an object with any property value "red" is
    skipped together with everything inside it; "red" inside an
    array has no effect.
    """
    if isinstance(node, int):
        return node
    if isinstance(node, list):
        return sum(sum_numbers(item, ignore_red) for item in node)
    if isinstance(node, dict):
        if ignore_red and "red" in node.values():
            return 0
        return sum(sum_numbers(value, ignore_red) for value in node.values())
    return 0


def solve(document):
    """Return the plain sum and the sum ignoring "red" objects."""
    data = json.loads(document)
    return sum_numbers(data), sum_numbers(data, ignore_red=True)


if __name__ == "__main__":
    with open("input12", "r") as in_file:
        part1, part2 = solve(in_file.read())

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
