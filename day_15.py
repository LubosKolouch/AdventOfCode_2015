#!/bin/env python
""" Day 15 Year 2015 """

import re
from itertools import combinations

LINE = re.compile(
    r"(\w+): capacity (-?\d+), durability (-?\d+), flavor (-?\d+), "
    r"texture (-?\d+), calories (-?\d+)"
)

TOTAL_TEASPOONS = 100


def parse(text):
    """Return list of (name, capacity, durability, flavor, texture, calories)."""
    ingredients = []
    for line in text.strip().splitlines():
        name, *values = LINE.fullmatch(line.strip()).groups()
        ingredients.append((name, *(int(v) for v in values)))
    return ingredients


def amounts(total, count):
    """Yield every way to split `total` teaspoons among `count` ingredients."""
    if count == 1:
        yield (total,)
        return
    for cuts in combinations(range(total + count - 1), count - 1):
        parts = []
        previous = -1
        for cut in cuts:
            parts.append(cut - previous - 1)
            previous = cut
        parts.append(total + count - 2 - previous)
        yield tuple(parts)


def score(ingredients, teaspoons):
    """Cookie score: product of the four property totals, floored at 0."""
    result = 1
    for prop in range(1, 5):
        total = sum(amount * ing[prop]
                    for amount, ing in zip(teaspoons, ingredients))
        result *= max(total, 0)
    return result


def calories(ingredients, teaspoons):
    """Total calories of a cookie recipe."""
    return sum(amount * ing[5]
               for amount, ing in zip(teaspoons, ingredients))


def best_score(ingredients, calorie_target=None):
    """Highest score over all 100-teaspoon recipes.

    With `calorie_target` set, only recipes with exactly that many
    calories count.
    """
    best = 0
    for teaspoons in amounts(TOTAL_TEASPOONS, len(ingredients)):
        if calorie_target is not None:
            if calories(ingredients, teaspoons) != calorie_target:
                continue
        best = max(best, score(ingredients, teaspoons))
    return best


def solve(text):
    """Part 1: best score. Part 2: best score at exactly 500 calories."""
    ingredients = parse(text)
    part1 = best_score(ingredients)
    part2 = best_score(ingredients, calorie_target=500)
    return part1, part2


if __name__ == "__main__":
    with open("input15", "r") as in_file:
        part1, part2 = solve(in_file.read())

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
