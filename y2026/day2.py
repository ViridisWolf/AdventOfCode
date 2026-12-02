#!/usr/bin/env python

from AdventOfCode import read_data


def part1(line):
    """
    Calculate how far a robot moves.

    There is a repeating series of colored waypoints in the order of "roygbv". A robot moves forward to the next
    waypoint of the specified color, where the puzzle input specifies a sequence of colors.

    Args:
        line: string of the color sequence.

    Returns:
        The total distance moved.
    """
    offset = {x:index for index, x in enumerate('roygbv')}
    current_pos = 0
    total_movement = 0

    for color in line:
        next_pos = offset[color]
        movement = next_pos - current_pos
        if movement <= 0:
            movement += 6

        total_movement += movement
        current_pos = next_pos

    return total_movement


def part2(line):
    """Return the maximum distance the robot could move if its program order is re-arranged."""
    # The farthest option is always to move to the same color if possible, and the robot starts on red.
    # Then, the max will be to switch to the farthest new color (i.e., reverse waypoint order) and do all of that color.
    new_program = ''
    for color in 'rvbgyo':
        new_program += color*line.count(color)
    return part1(new_program)


def main():
    lines = read_data()
    answer1 = part1(lines[0])
    answer2 = part2(lines[0])
    return answer1, answer2


expected_answers = 3660, 6067
