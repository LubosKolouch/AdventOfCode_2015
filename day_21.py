#!/bin/env python
""" Day 21 Year 2015 """

import re
from itertools import combinations

# Shop inventory as (cost, damage, armor) tuples.
WEAPONS = [(8, 4, 0), (10, 5, 0), (25, 6, 0), (40, 7, 0), (74, 8, 0)]
ARMOR = [(13, 0, 1), (31, 0, 2), (53, 0, 3), (75, 0, 4), (102, 0, 5)]
RINGS = [(25, 1, 0), (50, 2, 0), (100, 3, 0),
         (20, 0, 1), (40, 0, 2), (80, 0, 3)]

PLAYER_HIT_POINTS = 100


def loadouts():
    """Yield (cost, damage, armor) for every legal purchase.

    Exactly one weapon, at most one armor piece and zero to two
    distinct rings; the shop stocks one of each item.
    """
    ring_choices = [()]
    ring_choices += [(ring,) for ring in RINGS]
    ring_choices += list(combinations(RINGS, 2))
    for weapon in WEAPONS:
        for armor in [None] + ARMOR:
            for rings in ring_choices:
                items = [weapon] + ([armor] if armor else []) + list(rings)
                yield tuple(sum(stats) for stats in zip(*items))


def player_wins(player_hp, player_damage, player_armor, boss):
    """True if the player, attacking first, kills the boss in time."""
    boss_hp, boss_damage, boss_armor = boss
    dealt = max(1, player_damage - boss_armor)
    # Turns the player needs; the boss attacks one time fewer,
    # because the player strikes first and the fight ends on the kill.
    turns = -(-boss_hp // dealt)
    taken = (turns - 1) * max(1, boss_damage - player_armor)
    return taken < player_hp


def solve(text):
    """Return (cheapest winning cost, most expensive losing cost)."""
    boss = tuple(int(value) for value in re.findall(r"\d+", text))
    winning = []
    losing = []
    for cost, damage, armor in loadouts():
        if player_wins(PLAYER_HIT_POINTS, damage, armor, boss):
            winning.append(cost)
        else:
            losing.append(cost)
    return min(winning), max(losing)


def main():
    with open("input21", encoding="utf-8") as handle:
        part1, part2 = solve(handle.read())
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
