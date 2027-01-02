#!/bin/env python
""" Day 24 Year 2015 """

from itertools import combinations
from math import prod


def can_partition(weights, groups, target):
    """Return True if weights split into `groups` groups of sum `target`.

    Only the cases needed here are supported: one, two or three
    remaining groups. Two groups use a subset-sum bitset. Three groups
    track, for every achievable sum of the first group, a bitmask of
    achievable sums of the second group; the third group then holds
    whatever is left, so its sum is fixed once the first two hit the
    target.
    """
    if groups == 1:
        return sum(weights) == target
    if groups == 2:
        reachable = 1
        for weight in weights:
            reachable |= reachable << weight
        return bool(reachable >> target & 1)
    if groups == 3:
        mask = (1 << (target + 1)) - 1
        reachable = [0] * (target + 1)
        reachable[0] = 1
        for weight in weights:
            updated = reachable[:]
            for first in range(target + 1):
                second_sums = reachable[first]
                if not second_sums:
                    continue
                if first + weight <= target:
                    updated[first + weight] |= second_sums
                updated[first] |= (second_sums << weight) & mask
            reachable = updated
        return bool(reachable[target] >> target & 1)
    raise ValueError(f"unsupported group count: {groups}")


def best_entanglement(weights, groups):
    """Smallest quantum entanglement of the first of `groups` groups.

    Every package is used exactly once and all groups weigh the same.
    Among valid arrangements the first group holds as few packages as
    possible; ties go to the smallest product of its weights. Candidate
    first groups are tried by increasing size, and a candidate counts
    only if the remaining packages can still be split evenly.
    """
    total = sum(weights)
    if total % groups:
        raise ValueError("total weight does not split evenly")
    target = total // groups
    ordered = sorted(weights, reverse=True)
    for size in range(1, len(ordered) + 1):
        best = None
        for chosen in combinations(range(len(ordered)), size):
            group = [ordered[index] for index in chosen]
            if sum(group) != target:
                continue
            rest = [
                ordered[index]
                for index in range(len(ordered))
                if index not in chosen
            ]
            if can_partition(rest, groups - 1, target):
                entanglement = prod(group)
                if best is None or entanglement < best:
                    best = entanglement
        if best is not None:
            return best
    raise ValueError("no valid arrangement")


def main():
    with open("input24", encoding="utf-8") as input_file:
        weights = [int(line) for line in input_file if line.strip()]
    print(f"Part 1: {best_entanglement(weights, 3)}")
    print(f"Part 2: {best_entanglement(weights, 4)}")


if __name__ == "__main__":
    main()
