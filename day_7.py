#!/bin/env python
""" Day 7 Year 2015 """

from functools import lru_cache


def parse(instructions):
    """Parse instructions into a dict of wire -> expression tokens."""
    wires = {}
    for line in instructions:
        expr, wire = line.strip().split(" -> ")
        wires[wire] = expr.split(" ")
    return wires


def solve(wires, overrides=None):
    """Return the signal on wire 'a', optionally overriding some wires."""
    overrides = overrides or {}

    @lru_cache(maxsize=None)
    def signal(wire):
        if wire.isdigit():
            return int(wire)
        if wire in overrides:
            return overrides[wire]
        expr = wires[wire]
        if len(expr) == 1:
            result = signal(expr[0])
        elif expr[0] == "NOT":
            result = ~signal(expr[1])
        elif expr[1] == "AND":
            result = signal(expr[0]) & signal(expr[2])
        elif expr[1] == "OR":
            result = signal(expr[0]) | signal(expr[2])
        elif expr[1] == "LSHIFT":
            result = signal(expr[0]) << int(expr[2])
        elif expr[1] == "RSHIFT":
            result = signal(expr[0]) >> int(expr[2])
        else:
            raise ValueError(f"Unknown expression: {expr}")
        return result & 0xFFFF

    return signal("a")


if __name__ == "__main__":
    with open("input7", "r") as in_file:
        circuit = parse(in_file.readlines())

    part1 = solve(circuit)
    print(f"Part 1: {part1}")

    part2 = solve(circuit, overrides={"b": part1})
    print(f"Part 2: {part2}")
