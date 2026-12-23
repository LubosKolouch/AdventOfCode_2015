#!/bin/env python
""" Day 14 Year 2015 """

import re

LINE = re.compile(
    r"(\w+) can fly (\d+) km/s for (\d+) seconds, "
    r"but then must rest for (\d+) seconds\."
)

RACE_SECONDS = 2503


def parse(text):
    """Return list of (name, speed, fly_time, rest_time) from input."""
    reindeer = []
    for line in text.strip().splitlines():
        name, speed, fly_time, rest_time = LINE.fullmatch(line.strip()).groups()
        reindeer.append((name, int(speed), int(fly_time), int(rest_time)))
    return reindeer


def distance_after(reindeer, seconds):
    """Distance one reindeer covers in `seconds`, cycle by cycle."""
    _, speed, fly_time, rest_time = reindeer
    cycle = fly_time + rest_time
    full_cycles, remainder = divmod(seconds, cycle)
    flown = full_cycles * fly_time + min(remainder, fly_time)
    return flown * speed


def winning_points(reindeer, seconds):
    """Part 2 scoring: each second, the leader(s) earn one point.

    Distances are updated second by second; every reindeer tied for
    the lead at the end of a second gets a point. Returns the
    highest point total after `seconds`.
    """
    distances = [0] * len(reindeer)
    points = [0] * len(reindeer)
    for second in range(seconds):
        for i, (_, speed, fly_time, rest_time) in enumerate(reindeer):
            if second % (fly_time + rest_time) < fly_time:
                distances[i] += speed
        lead = max(distances)
        for i, distance in enumerate(distances):
            if distance == lead:
                points[i] += 1
    return max(points)


def solve(text, seconds=RACE_SECONDS):
    """Part 1: winning distance. Part 2: winning point total."""
    reindeer = parse(text)
    part1 = max(distance_after(r, seconds) for r in reindeer)
    part2 = winning_points(reindeer, seconds)
    return part1, part2


if __name__ == "__main__":
    with open("input14", "r") as in_file:
        part1, part2 = solve(in_file.read())

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
