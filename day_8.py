#!/bin/env python
""" Day 8 Year 2015 """


def memory_length(literal):
    """Return the length of the string value of a quoted literal.

    Only three escape sequences occur: \\\\ for a backslash, \\" for a
    quote and \\xHH for a character given by its hexadecimal code.
    """
    inner = literal[1:-1]
    length = 0
    index = 0
    while index < len(inner):
        if inner[index] == "\\":
            # \xHH consumes four characters, \\ and \" consume two;
            # each escape sequence stands for a single character.
            index += 4 if inner[index + 1] == "x" else 2
        else:
            index += 1
        length += 1
    return length


def encoded_length(literal):
    """Return the length of the literal encoded as a new string literal.

    Encoding wraps the whole literal in quotes and escapes every
    backslash and double quote it contains.
    """
    return len(literal) + literal.count("\\") + literal.count('"') + 2


def solve(lines):
    """Return (part 1, part 2) answers for the given string literals."""
    literals = [line.strip() for line in lines if line.strip()]
    code = sum(len(literal) for literal in literals)
    memory = sum(memory_length(literal) for literal in literals)
    encoded = sum(encoded_length(literal) for literal in literals)
    return code - memory, encoded - code


if __name__ == "__main__":
    with open("input8", "r") as in_file:
        part1, part2 = solve(in_file.readlines())

    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")
