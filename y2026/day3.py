#!/usr/bin/env python
from AdventOfCode import read_data
from common import FrozenPoint as Point

# TODO: Use Tim's method of getting the delta of two trees instead of checking every possible rotation and size.

def squares(grid, tree, size, check_rotations):
    """
    Find all squares that can be made when the `tree` is the top-left tree.

    If checking rotations, `tree` is the top tree.

    Args:
        grid: Set of all tree Points.
        tree: The top-left tree, as a Point instance.
        size: The maximum size of square to look for.
        check_rotations: If True, include all possible rotations.

    Returns:
        The count of tree squares that can be made.
    """
    if size == 0:
        return 0

    count = 0
    for rotation in range(size if check_rotations else 1):
        for offset in [(size-rotation, rotation),
                       (-rotation, size-rotation),
                       (size-2*rotation, size)]:
            if tree + offset not in grid:
                break
        else:
            # Square!
            count += 1
    return count + squares(grid, tree, size - 1, check_rotations)


def solve(lines, rotate):
    """
    Find all instances of where the input trees ('#') make the 4 corners of a square.

    Args:
        lines: The input, where each '#' is a tree.
        rotate: Whether to check rotations.

    Returns:
        Count of all tree-squares in the input grid.
    """
    grid = set()
    for y, line in enumerate(lines):
        for x, char in enumerate(line):
            if char == '#':
                grid.add(Point(x, y))

    max_size = len(lines[0])
    count = 0
    for tree in grid:
        size = max_size - (0 if rotate else tree.x)
        count += squares(grid, tree, size, check_rotations=rotate)
    return count


def main():
    lines = read_data()
    answer1 = solve(lines, rotate=False)
    answer2 = solve(lines, rotate=True)
    return answer1, answer2


expected_answers = 300, 1219
