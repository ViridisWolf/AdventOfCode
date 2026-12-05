#!/usr/bin/env python
from AdventOfCode import read_data


def check_pattern(pattern, barcode):
    """Return True if the instruction pattern can produce the barcode."""
    for index, color in enumerate(barcode):
        index = index % len(pattern)
        instr = pattern[index]
        if color != '?' and color != instr:
            if instr == '?':
                # Update the pattern to whatever it needs to be.
                pattern = pattern[:index] + color + pattern[index+1:]
            else:
                return False
    return True


def solve(lines, join=False):
    """
    Find the minimum instruction length to produce the barcodes.

    Each instruction pattern is repeated until the desired barcode length is met.  A '?' indicates a don't-care value.

    Args:
        lines: List of barcode strings.
        join: Whether to join the lines into one large barcode.

    Returns:
        The minimum instruction length.
    """
    if join:
        lines = ["".join(lines)]

    count = 0
    for line in lines:
        pattern = ""
        for char in line:
            pattern = pattern + char
            if check_pattern(pattern, line):
                break
        count += len(pattern)
    return count


def main():
    lines = read_data()
    answer1 = solve(lines)
    answer2 = solve(lines, join=True)
    return answer1, answer2


expected_answers = 7954, 1755
