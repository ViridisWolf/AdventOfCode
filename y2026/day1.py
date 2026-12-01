#!/usr/bin/env python

import math

from AdventOfCode import read_data


def both(data):
    """
    Find the 3 most common IDs and 3 least common IDs.

    Args:
        data: lines of IDs, one ID instance per line.

    Returns:
        Product of the most common, and product of the least common.
    """
    counts = {}
    for line in data:
        counts[line] = counts.get(line, 0) + 1
    ids = sorted(counts, key=counts.get)
    top3 = map(int, ids[-3:])
    bottom3 = map(int, ids[:3])
    return math.prod(top3), math.prod(bottom3)


def part1_orig(data):
    counts = {}
    for line in data:
        counts[line] = counts.get(line, 0) + 1
    ids = [(k, v) for k,v in counts.items()]
    ids.sort(key=lambda x: x[1])
    prod = int(ids[-1][0]) * int(ids[-2][0]) * int(ids[-3][0])
    return prod


def main():
    lines = read_data()
    return both(lines)


expected_answers = 134626765, 220355787
