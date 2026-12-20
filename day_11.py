#!/bin/env python
""" Day 11 Year 2015 """


def is_valid(password):
    """Check the three corporate password rules."""
    if any(letter in password for letter in "iol"):
        return False
    has_straight = any(
        ord(password[i]) + 1 == ord(password[i + 1])
        and ord(password[i]) + 2 == ord(password[i + 2])
        for i in range(len(password) - 2)
    )
    if not has_straight:
        return False
    pairs = set()
    i = 0
    while i < len(password) - 1:
        if password[i] == password[i + 1]:
            pairs.add(password[i])
            i += 2
        else:
            i += 1
    return len(pairs) >= 2


def increment(password):
    """Increment a password like counting, skipping i, o and l."""
    letters = list(password)
    i = len(letters) - 1
    while i >= 0:
        if letters[i] == "z":
            letters[i] = "a"
            i -= 1
        else:
            letters[i] = chr(ord(letters[i]) + 1)
            break
    # A forbidden letter can never become valid by incrementing to its
    # right, so bump it and restart the tail at "a".
    for i, letter in enumerate(letters):
        if letter in "iol":
            letters[i] = chr(ord(letter) + 1)
            letters[i + 1:] = ["a"] * (len(letters) - i - 1)
            break
    return "".join(letters)


def next_password(password):
    """Return the next valid password after the given one."""
    password = increment(password.strip())
    while not is_valid(password):
        password = increment(password)
    return password


def solve(password):
    """Return the next two valid passwords."""
    part1 = next_password(password)
    part2 = next_password(part1)
    return part1, part2


if __name__ == "__main__":
    with open("input11", "r") as in_file:
        part1, part2 = solve(in_file.read())

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
