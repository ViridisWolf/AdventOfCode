#!/usr/bin/env python
from cmath import inf

import bisect
from math import inf
from types import SimpleNamespace

from AdventOfCode import read_data

angle = SimpleNamespace(right=(1, 0), left=(-1, 0), up=(0, -1), down=(0, 1))


def display(city, visited):
    """Display the map with the route shown."""
    width = max(x for x,y in city.keys())
    height = max(y for x,y in city.keys())
    print()
    for y in range(height+1):
        line = []
        for x in range(width+1):
            loc = x, y
            if loc in visited:
                line.append('.')
            else:
                line.append(str(city[loc]))
        print(''.join(line))


def get_best(visited, loc, direction, steps):
    """Return the best found compatible heat loss for the specified location."""
    return visited.get((loc, direction, steps), inf)

    # # The below code tried to add an optimization, but it never found anything better.
    # if steps < step_min:
    #     # If we haven't reached the minimum steps yet, then a longer path to the same location would have different
    #     # options, not necessarily better or worse options.
    #     best = visited.get((loc, direction, steps), inf)
    # else:
    #     # Once we've reached the minimum steps, then using fewer steps to reach a location is better because it
    #     # provides strictly more options.
    #     best = inf
    #     for step in range(step_min, steps + 1):
    #         best = min(best, visited.get((loc, direction, steps), inf))
    # return best


def parts(data, step_min=0, step_max=3):
    """
    Find the route through the city which losses the least heat.

    Args:
        data: The heat loss map of the city blocks.
        step_min: The minimum path length that the crucible can go before turning.
        step_max: The maximum path length that the crucible can go before turning.

    Returns: The least heat loss possible.
    """
    city = {}
    destination = len(data[0]) - 1, len(data) - 1
    for y, line in enumerate(data):
        for x, char in enumerate(line):
            loss = int(char)
            city[(x, y)] = loss

    best_finish = inf
    visited = {}

    # Using tuple instead of dict for the stack items would be a bit faster, but dict makes adding display() easier.
    stack = [{'loc': (0, 0), 'loss': 0, 'angle': angle.right, 'steps': 0, 'path': set()}]
    while stack:
        current = stack.pop()
        cur_direction = current['angle']

        for next_dir in [angle.right, angle.left, angle.up, angle.down]:
            next_location = current['loc'][0] + next_dir[0], current['loc'][1] + next_dir[1]
            next_loss = current['loss'] + city.get(next_location, inf)
            next_steps = 1 if cur_direction != next_dir else current['steps'] + 1

            if cur_direction[0] == -next_dir[0] and cur_direction[1] == -next_dir[1]:
                # Can't turn 180 degrees.
                continue
            if next_loss == inf:
                # Out of bounds.
                continue
            if cur_direction != next_dir and 0 < current['steps'] < step_min:
                # Can't turn yet, but zero steps means that we haven't started and don't have a direction yet.
                continue
            if next_steps > step_max:
                # Can't do another consecutive step in this direction.
                continue
            if next_loss >= best_finish:
                # There is no point in continuing.  This needs to be separate check from the per city block check
                # because the finish doesn't care about direction.
                continue

            if next_location == destination:
                if next_steps < step_min:
                    # Can't stop in time!
                    continue
                # We're there!
                # print(f"Found a path with {next_loss} heat loss.")
                # display(city, current['path'])
                # assert next_loss <= best_finish
                best_finish = next_loss
                continue

            # Check if there is a better path to the next location.
            best = get_best(visited, next_location, next_dir, next_steps)
            if best <= next_loss:
                # There was already a better route to this spot with the same or better turn options.
                continue
            visited[(next_location, next_dir, next_steps)] = next_loss

            item = {'loc': next_location, 'loss': next_loss, 'angle': next_dir, 'steps': next_steps}
            # Uncomment the following line for display() to work.
            # item['path'] = current['path'] | {next_location}
            bisect.insort(stack, item, key=lambda x: -x['loss'])
    return best_finish


def main():
    data = read_data()
    answer1 = parts(data, step_min=0, step_max=3)
    answer2 = parts(data, step_min=4, step_max=10)
    return answer1, answer2


expected_answers = 791, 900
