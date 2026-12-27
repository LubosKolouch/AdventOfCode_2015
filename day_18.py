#!/bin/env python
""" Day 18 Year 2015 """


def force_corners(grid):
    """Switch the four corner lights on in place."""
    grid[0][0] = grid[0][-1] = grid[-1][0] = grid[-1][-1] = True
    return grid


def step(grid, stuck_corners=False):
    """Advance the grid one simultaneous Game of Life step.

    A light stays on with 2 or 3 on neighbours, an off light turns
    on with exactly 3; neighbours outside the edge count as off.
    With stuck_corners the four corners are forced back on.
    """
    height, width = len(grid), len(grid[0])
    next_grid = []
    for y in range(height):
        row = []
        for x in range(width):
            neighbours = sum(
                1
                for dy in (-1, 0, 1)
                for dx in (-1, 0, 1)
                if (dx or dy)
                and 0 <= y + dy < height
                and 0 <= x + dx < width
                and grid[y + dy][x + dx]
            )
            row.append(neighbours == 3 or (grid[y][x] and neighbours == 2))
        next_grid.append(row)
    if stuck_corners:
        force_corners(next_grid)
    return next_grid


def count_after(lines, steps, stuck_corners=False):
    """Count lights on after the given number of steps."""
    grid = [[char == "#" for char in line] for line in lines]
    if stuck_corners:
        force_corners(grid)
    for _ in range(steps):
        grid = step(grid, stuck_corners)
    return sum(sum(row) for row in grid)


def solve(lines, steps=100):
    """Return (lights after steps, same with corners stuck on)."""
    return count_after(lines, steps), count_after(lines, steps, True)


def main():
    with open("input18", encoding="utf-8") as handle:
        lines = [line.strip() for line in handle if line.strip()]
    part1, part2 = solve(lines)
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
