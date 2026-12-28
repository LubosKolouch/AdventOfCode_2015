#!/bin/env python
""" Day 19 Year 2015 """

import heapq
import re


def parse(text):
    """Split the input into (replacements, medicine molecule)."""
    rules_text, molecule = text.strip().split("\n\n")
    rules = [tuple(line.split(" => ")) for line in rules_text.splitlines()]
    return rules, molecule.strip()


def distinct_after_one(rules, molecule):
    """Count distinct molecules reachable by exactly one replacement."""
    results = set()
    for source, target in rules:
        start = 0
        while True:
            index = molecule.find(source, start)
            if index < 0:
                break
            results.add(molecule[:index] + target + molecule[index + len(source):])
            start = index + 1
    return len(results)


def adjusted_length(molecule):
    """Token count with Rn/Ar pairs and Y separators discounted.

    Every replacement in this rule set raises this count by exactly
    one (a plain two-token product, or an Rn ... Ar group whose Y
    separators each come with an extra token), so it bounds how many
    reverse steps can still be needed.
    """
    tokens = re.findall(r"[A-Z][a-z]?|e", molecule)
    return (
        len(tokens)
        - tokens.count("Rn")
        - tokens.count("Ar")
        - 2 * tokens.count("Y")
    )


def fewest_steps(rules, molecule):
    """Fewest replacements turning "e" into the molecule.

    IDA* search backwards from the molecule to "e", applying the
    replacements in reverse, longest product first. The adjusted
    length (minus the single starting token) is an admissible
    heuristic because no reverse step lowers it by more than one;
    for this rule set every step lowers it by exactly one, so the
    bound is tight and the longest-first reduction attains it.
    """
    def heuristic(current):
        return max(0, adjusted_length(current) - 1)

    def search(current, steps, limit, seen):
        if current == "e":
            return steps
        estimate = steps + heuristic(current)
        if estimate > limit:
            return estimate
        if seen.get(current, limit + 1) <= steps:
            return None
        seen[current] = steps
        options = []
        for source, target in rules:
            start = 0
            while True:
                index = current.find(target, start)
                if index < 0:
                    break
                options.append((-len(target), index, source, target))
                start = index + 1
        next_limit = None
        for _, index, source, target in sorted(options):
            reduced = current[:index] + source + current[index + len(target):]
            result = search(reduced, steps + 1, limit, seen)
            if result is not None and result <= limit:
                return result
            if result is not None and (next_limit is None or result < next_limit):
                next_limit = result
        return next_limit

    limit = heuristic(molecule)
    while True:
        result = search(molecule, 0, limit, {})
        if result is not None and result <= limit:
            return result
        if result is None:
            raise ValueError("molecule cannot be reduced to e")
        limit = result


def solve(text):
    """Return (distinct one-step molecules, fewest steps from e)."""
    rules, molecule = parse(text)
    return distinct_after_one(rules, molecule), fewest_steps(rules, molecule)


def main():
    with open("input19", encoding="utf-8") as handle:
        part1, part2 = solve(handle.read())
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
