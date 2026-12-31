#!/bin/env python
""" Day 22 Year 2015 """

import heapq
import re

PLAYER_HIT_POINTS = 50
PLAYER_MANA = 500

# Spell name -> (mana cost, instant boss damage, instant heal,
#                effect duration in turns). Effect spells deal no
# instant damage; their timers are tracked in the state.
SPELLS = {
    "Magic Missile": (53, 4, 0, 0),
    "Drain": (73, 2, 2, 0),
    "Shield": (113, 0, 0, 6),
    "Poison": (173, 0, 0, 6),
    "Recharge": (229, 0, 0, 5),
}
EFFECT_INDEX = {"Shield": 0, "Poison": 1, "Recharge": 2}


def apply_effects(player_hp, mana, boss_hp, timers):
    """Apply active effects at the start of a turn.

    Returns (player_hp, mana, boss_hp, timers, armor) where armor is
    the Shield bonus in force during this turn. Each active effect
    applies first, then its timer drops by one; an effect whose
    timer reaches zero ends and may be recast that same turn.
    """
    shield, poison, recharge = timers
    armor = 7 if shield > 0 else 0
    if poison > 0:
        boss_hp -= 3
    if recharge > 0:
        mana += 101
    timers = tuple(max(0, timer - 1) for timer in timers)
    return player_hp, mana, boss_hp, timers, armor


def cast_and_boss_turn(state, spell_name, boss_damage, hard):
    """Play one full round from the start of a player turn.

    State is (player_hp, mana, boss_hp, timers) before start-of-turn
    effects. Returns ("win", None), ("lose", None) or
    ("continue", next_state) at the start of the next player turn.
    """
    player_hp, mana, boss_hp, timers = state
    if hard:
        player_hp -= 1
        if player_hp <= 0:
            return "lose", None
    player_hp, mana, boss_hp, timers, _ = apply_effects(
        player_hp, mana, boss_hp, timers)
    if boss_hp <= 0:
        return "win", None

    cost, damage, heal, duration = SPELLS[spell_name]
    if mana < cost:
        return "lose", None
    if duration and timers[EFFECT_INDEX[spell_name]] > 0:
        return "lose", None
    mana -= cost
    boss_hp -= damage
    player_hp += heal
    if duration:
        timers = list(timers)
        timers[EFFECT_INDEX[spell_name]] = duration
        timers = tuple(timers)
    if boss_hp <= 0:
        return "win", None

    # Boss turn: effects apply first, then the boss attacks.
    player_hp, mana, boss_hp, timers, armor = apply_effects(
        player_hp, mana, boss_hp, timers)
    if boss_hp <= 0:
        return "win", None
    player_hp -= max(1, boss_damage - armor)
    if player_hp <= 0:
        return "lose", None
    return "continue", (player_hp, mana, boss_hp, timers)


def least_mana_to_win(boss_hp, boss_damage, hard=False,
                      player_hp=PLAYER_HIT_POINTS, mana=PLAYER_MANA):
    """Dijkstra over fight states, cheapest total mana spent first.

    The first winning state popped from the priority queue has the
    least mana spent, since every spell adds a positive cost.
    """
    start = (player_hp, mana, boss_hp, (0, 0, 0))
    # Queue entries are (spent, tiebreaker, state); a state of None
    # marks a won fight, so the first one popped is the cheapest win.
    queue = [(0, 0, start)]
    counter = 1
    best_spent = {start: 0}
    while queue:
        spent, _, state = heapq.heappop(queue)
        if state is None:
            return spent
        if spent > best_spent.get(state, spent):
            continue
        # Effects at the start of the player turn may already kill
        # the boss; that win costs nothing beyond mana already spent.
        if _win_before_cast(state, boss_damage, hard):
            return spent
        for spell_name in SPELLS:
            outcome, next_state = cast_and_boss_turn(
                state, spell_name, boss_damage, hard)
            total = spent + SPELLS[spell_name][0]
            if outcome == "win":
                heapq.heappush(queue, (total, counter, None))
                counter += 1
            elif outcome == "continue":
                if total < best_spent.get(next_state, float("inf")):
                    best_spent[next_state] = total
                    heapq.heappush(queue, (total, counter, next_state))
                    counter += 1
    raise ValueError("no winning spell sequence")


def _win_before_cast(state, boss_damage, hard):
    """True if effects at the start of the player turn kill the boss."""
    player_hp, mana, boss_hp, timers = state
    if hard:
        player_hp -= 1
        if player_hp <= 0:
            return False
    _, _, boss_hp, _, _ = apply_effects(player_hp, mana, boss_hp, timers)
    return boss_hp <= 0


def solve(text):
    """Return (least mana to win, least mana to win on hard)."""
    boss_hp, boss_damage = (int(value)
                            for value in re.findall(r"\d+", text))
    return (least_mana_to_win(boss_hp, boss_damage),
            least_mana_to_win(boss_hp, boss_damage, hard=True))


def main():
    with open("input22", encoding="utf-8") as handle:
        part1, part2 = solve(handle.read())
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
