#!/usr/bin/env python

import itertools
from functools import cache

from AdventOfCode import read_data
from math import inf

valves = {}


@cache
def get_all_paths(current):
    """
    Get the path costs to every valve location (including the time to open the valve).

    :param current: The string name of the current valve.
    :return: Dictionary of the paths to every valve, where the value is the cost.
    """

    global valves

    # Get the paths (and thus distances) from this valve to all other valves.
    paths = {current: 1}  # The 1 is because it takes one minute to open a valve at the destination.
    stack = [current]
    while stack:
        valve = stack.pop()
        old_cost = paths[valve]
        for tunnel, cost in valves[valve]['tunnels'].items():
            new_cost = old_cost + cost
            if paths.get(tunnel, inf) > new_cost:
                paths[tunnel] = new_cost
                # If we've found a shorter path, we'll need to re-check everything from that node.
                stack.append(tunnel)

    return paths


@cache
def get_paths(current, selectable):
    """
    Get the path costs to every selectable valve location (including the time to open the valve).

    :param current: The string name of the current valve.
    :param selectable: Which of the valves may be chosen as possible destinations.
    :return: Dictionary of the paths to every valve, where the value is the cost.
    """
    paths = get_all_paths(current)
    # Remove any destinations which are not selectable.
    paths = {k: v for k, v in paths.items() if k in selectable}

    return paths


@cache
def get_best_flow_recursive(start_location, available_time, targets):
    """
    Try all possible orders to open the valves, and return the highest amount of pressure that can be released.

    :param start_location: The starting/current location.
    :param available_time: The amount of time remaining.
    :param targets: The available target valves, which must have positive flow rate.
    :return: The highest amount of pressure that can be released.
    """
    global valves

    if not targets:
        return 0

    best_flow = 0
    for destination, cost in get_paths(start_location, targets).items():
        new_time = available_time - cost
        if new_time <= 0:
            continue

        new_flowed = valves[destination]['flow'] * new_time
        if new_time >= 3:
            # Require a time of 3+ because the first 2 minutes will be consumed moving and opening.
            new_flowed += get_best_flow_recursive(destination, new_time, tuple([t for t in targets if t != destination]))
        best_flow = max(best_flow, new_flowed)

    return best_flow


def try_all_splits(start_location, available_time):
    global valves
    # Choose first which valves will be handled by the human and by the elephant.
    # For both the human and elephant, get the best possible result.
    # Try all possible combinations of splitting the valves between the human and elephant.
    human = []
    elephant = []
    valve_names = [k for k, v in valves.items() if v['flow'] > 0]
    for n in range(len(valve_names)//4, len(valve_names)//2 + 1):
        # Don't really need to remove redundant combinations here because of caching used later.
        for combo in itertools.combinations(valve_names, n):
            human.append(combo)
            elephant.append(tuple([v for v in valve_names if v not in combo]))

    best = 0
    for pair1, pair2 in zip(human, elephant):
        result = get_best_flow_recursive(start_location, available_time, pair1)
        result += get_best_flow_recursive(start_location, available_time, pair2)
        best = max(best, result)

    return best


def reduce_map(valves):
    """Take out valves with no possible flow."""
    # Don't remove 'AA' because that's the starting node.
    for broken in [v for v in valves.values() if v['flow'] == 0 and v['valve'] != 'AA']:
        while broken['tunnels']:
            # Connect the tunnels together.
            valve1, dist1 = broken['tunnels'].popitem()
            tunnels1 = valves[valve1]['tunnels']
            for valve2, dist2 in broken['tunnels'].items():
                tunnels2 = valves[valve2]['tunnels']
                tunnels1[valve2] = min(dist1 + dist2, tunnels1.get(valve2, inf))
                tunnels2[valve1] = min(dist1 + dist2, tunnels2.get(valve1, inf))
            tunnels1.pop(broken['valve'])
        valves.pop(broken['valve'])

    return valves


def day(part):
    total_minutes = 30 if part == 1 else 26
    if part == 1:
        flowed = get_best_flow_recursive('AA', total_minutes, tuple([k for k, v in valves.items() if v['flow'] > 0]))
    else:
        flowed = try_all_splits('AA', total_minutes)

    return flowed


def main():
    global valves

    data = read_data()
    for line in data:
        valve, line = line.removeprefix('Valve ').split(' ', 1)
        flow, line = line.removeprefix('has flow rate=').split(';', 1)
        line = line.removeprefix(' tunnels lead to valves ').removeprefix(' tunnel leads to valve ')
        tunnels = {t: 1 for t in line.split(', ')}
        valves[valve] = {'valve': valve,
                         'flow': int(flow),
                         'tunnels': tunnels,
                         }
    valves = reduce_map(valves)

    answer1 = day(part=1)
    answer2 = day(part=2)
    return answer1, answer2


expected_answers = 1751, 2207
