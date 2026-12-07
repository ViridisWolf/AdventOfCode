#!/usr/bin/env python
from collections import defaultdict
from collections import deque
from pprint import pprint

from AdventOfCode import read_data


def get_path(start, ends, nodes):
    """
    Find the shortest path in `nodes` from `start` to `end`.

    Args:
        start: The current/starting node ID.
        ends: The set of possible ending node IDs.
        nodes: The dictionary of all possible middle nodes between start and end.

    Returns:
        The path, including the start and end.
    """
    visited = {}
    # Stack element format: current, (path)
    fifo = deque([(start, ())])
    while fifo:
        current, path = fifo.popleft()
        # if current in ends:
        #     return path + (current,)
        if current in visited and len(path) >= len(visited[current]):
            continue
        visited[current] = path + (current,)
        if current in nodes:
            next_path = path + (current,)
            for next_node in nodes[current]:
                fifo.append((next_node, next_path))

    assert any([end in visited] for end in ends)
    path = sorted([visited[end] for end in ends if end in visited], key=len)[0]
    return path
    # raise AssertionError("Didn't find a path!")


def get_path(start, ends, nodes):
    """
    Find the shortest path in `nodes` from `start` to `end`.

    Args:
        start: The current/starting node ID.
        ends: The set of possible ending node IDs.
        nodes: The dictionary of all possible middle nodes between start and end.

    Returns:
        The path, including the start and end.
    """
    visited = {}
    # Stack element format: current, (path)
    fifo = deque([(start, ())])
    while fifo:
        current, path = fifo.popleft()
        if current in ends:
            return path + (current,)
        if current in visited:
            continue
        visited[current] = path
        if current in nodes:
            next_path = path + (current,)
            for next_node in nodes[current]:
                fifo.append((next_node, next_path))

    # assert any([end in visited] for end in ends)
    # path = sorted([visited[end] for end in ends if end in visited], key=len)[0]
    # return path
    raise AssertionError("Didn't find a path!")


def build_grid(lights):
    """
    Construct an x, y grid from the lights dictionary.

    Args:
        lights: A dictionary of node IDs.

    Returns:
        A dictionary of (x, y) coordinates to node IDs.
    """
    # Find the corners, edges, and inside nodes.
    corners = {k:v for k,v in lights.items() if len(v)==2}
    edges = {k:v for k,v in lights.items() if len(v)<=3}

    # Make the grid outline by adding connecting the corners through the edges.
    corner_list = list(corners.keys())
    start = corner_list.pop()
    grid = {(0,0): start}
    # Define the first edge to be going right.
    path = get_path(start, corner_list, edges)
    for x, node in enumerate(path):
        grid[(x, 0)] = node
    corner_list.remove(node)
    max_x = x
    # Next, the left-edge going down.
    path = get_path(start, corner_list, edges)
    for y, node in enumerate(path):
        grid[(0, y)] = node
    corner_list.remove(node)
    max_y = y

    # All the middle, built up one column at a time.
    remaining = set(lights.keys()) - set(grid.values())
    for x in range(1, max_x+1):
        for y in range(1, max_y+1):
            options1 = lights[grid[(x, y-1)]]
            options2 = lights[grid[(x-1, y)]]
            nodes = options1 & options2 & remaining
            assert len(nodes) == 1
            node = nodes.pop()
            remaining.remove(node)
            grid[(x, y)] = node
    return grid


def solve_both(lines):
    """
    Untangle a grid of lights

    Part1: Find the middle light ID.
    Part2: Find the coordinates of light ID 2026.
    """
    lights = defaultdict(set)
    for line in lines:
        base, others = line.split('-')
        others = others.split(',')
        lights[base].update(others)
        for other in others:
            lights[other].add(base)

    grid = build_grid(lights)
    middle_loc = sorted(grid.keys())[len(grid)//2]
    middle = int(grid[middle_loc])

    # Trim the grid to only the 4 points we care about.
    grid = {k:v for k,v in grid.items() if v in ['1', '2', '3', '2026']}
    def dirg(name):
        tmp = {v:k for k,v in grid.items()}
        return tmp[name]

    p1 = 47, 30
    p2 = 29, 59
    p3 = 56, 35
    # Rotate until ID 3 has higher x and y.
    while dirg('3')[0] < dirg('1')[0] or dirg('3')[1] < dirg('1')[1]:
        grid = rotated(grid)
    # If p2 is at the wrong angle, flip and rotate again.
    if not (dirg('2')[0] < dirg('1')[0] and dirg('2')[1] > dirg('1')[1]):
        grid = flipped(grid)
        while dirg('3')[0] < dirg('1')[0] or dirg('3')[1] < dirg('1')[1]:
            grid = rotated(grid)
    assert dirg('2')[0] < dirg('1')[0] and dirg('2')[1] > dirg('1')[1]
    translation = p1[0] - dirg('1')[0], p1[1] - dirg('1')[1]
    answer2 = dirg('2026')[0]+translation[0], dirg('2026')[1]+translation[1]

    return middle, answer2


def rotated(grid):
    """Return the grid rotated 90 degrees."""
    max_x = max(k[0] for k in grid.keys())
    new_grid = {(max_x - k[1], k[0]):v for k,v in grid.items()}
    return new_grid


def flipped(grid):
    """Return the grid flipped left-right."""
    max_x = max(k[0] for k in grid.keys())
    new_grid = {(max_x - k[0], k[1]):v for k,v in grid.items()}
    return new_grid


def main():
    lines = read_data()
    return solve_both(lines)


expected_answers = 787, (32, 50)
