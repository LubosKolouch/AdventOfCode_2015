#!/bin/env python
""" Day 20 Year 2015 """

from array import array


def smallest_prime_factors(limit):
    """Smallest prime factor of every integer up to limit (linear sieve)."""
    spf = array("I", bytes(4 * (limit + 1)))
    primes = []
    for i in range(2, limit + 1):
        if spf[i] == 0:
            spf[i] = i
            primes.append(i)
        smallest = spf[i]
        for prime in primes:
            if prime > smallest or i * prime > limit:
                break
            spf[i * prime] = prime
    return spf


def divisor_sum(number, spf):
    """Sum of all divisors of number, from its prime factorisation."""
    total = 1
    while number > 1:
        prime = spf[number]
        term = 1
        power = 1
        while number % prime == 0:
            number //= prime
            power *= prime
            term += power
        total *= term
    return total


def first_house_part1(target):
    """Lowest house receiving at least target presents, 10 per elf number.

    House h is visited exactly by the elves numbered with a divisor of
    h, so it receives 10 times the divisor sum of h. House h receives
    more than 10 * h presents (elves 1 and h both visit), so the
    answer is below target // 10 and a smallest-prime-factor sieve up
    to that bound covers every candidate.
    """
    limit = target // 10
    spf = smallest_prime_factors(limit)
    for house in range(1, limit + 1):
        if 10 * divisor_sum(house, spf) >= target:
            return house
    raise ValueError("no house reaches the target")


def first_house_part2(target):
    """Lowest house receiving at least target presents under Part 2 rules.

    Each elf now stops after its first 50 houses and delivers 11
    presents per elf number, so presents are accumulated with a sieve:
    elf e adds 11 * e to houses e, 2e, ..., 50e. House h still gets
    elves 1 and h, hence more than 11 * h presents, so sieving up to
    target // 11 covers the answer.
    """
    limit = target // 11
    presents = array("I", bytes(4 * (limit + 1)))
    for elf in range(1, limit + 1):
        last = min(limit, 50 * elf)
        delivered = 11 * elf
        for house in range(elf, last + 1, elf):
            presents[house] += delivered
    for house in range(1, limit + 1):
        if presents[house] >= target:
            return house
    raise ValueError("no house reaches the target")


def solve(text):
    """Return (Part 1 house, Part 2 house) for the target in text."""
    target = int(text.strip())
    return first_house_part1(target), first_house_part2(target)


def main():
    with open("input20", encoding="utf-8") as handle:
        part1, part2 = solve(handle.read())
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")


if __name__ == "__main__":
    main()
