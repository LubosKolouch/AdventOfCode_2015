#!/bin/env python
""" Day 17 Year 2015 """

from collections import Counter

TARGET = 150


def count_combinations(containers, target):
    """Count subsets of containers summing to target, grouped by size.

    Containers of equal capacity are distinct, so each container is
    considered individually. Dynamic programming over (sum, count):
    ways[(total, used)] is the number of subsets reaching that state.
    """
    ways = Counter({(0, 0): 1})
    for capacity in containers:
        for (total, used), count in list(ways.items()):
            if total + capacity <= target:
                ways[(total + capacity, used + 1)] += count
    return {used: count for (total, used), count in ways.items()
            if total == target}


def solve(containers, target=TARGET):
    """Return (all combinations, combinations using fewest containers)."""
    by_size = count_combinations(containers, target)
    return sum(by_size.values()), by_size[min(by_size)]


def main():
    with open("input17", encoding="utf-8") as handle:
        containers = [int(line) for line in handle if line.strip()]
    part1, part2 = solve(containers)
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
