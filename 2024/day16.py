#!/usr/bin/env python3

type mstate = tuple[complex, complex]

DIRECTIONS = (1, 1j, -1, -1j)

ANGLES = {z: 90*n for n, z in enumerate(DIRECTIONS)}

def traverse_maze(maze: list[str], start: complex, end: complex) -> tuple[int, int]:
    dists: dict[mstate, int] = {
        (x + y*1j, direction): -1
        for y, row in enumerate(maze)
        for x, c in enumerate(row)
        for direction in DIRECTIONS
        if c != '#'
    }
    dists[(start, 1)] = 0 # start facing east

    # track all shortest paths along the graph
    paths: dict[mstate, list[mstate]] = {}

    vertices = {*dists}

    while vertices:
        vertex = (-1, -1)
        dist = -1
        for curr_vertex in vertices:
            curr_dist = dists[curr_vertex]
            if dist == -1 or -1 < curr_dist < dist:
                dist = curr_dist
                vertex = curr_vertex

        if vertex == (-1, -1):
            raise ValueError('Inconsistent logic: no minimum distance vertex found')

        vertices.remove(vertex)

        vpos, vdir = vertex
        for dir in DIRECTIONS:
            if (neighbor := (vpos + dir, dir)) in vertices:
                edge = 1
                if dir != vdir:
                    angdiff = abs(ANGLES[dir] - ANGLES[vdir]) // 90
                    turns = 1 if angdiff == 3 else angdiff
                    edge += 1000 * turns

                curr_dist = dists[vertex] + edge
                if dists[neighbor] == -1 or curr_dist < dists[neighbor]:
                    dists[neighbor] = curr_dist
                    # new shortest path found, previous path is now invalid
                    paths[neighbor] = [vertex]
                elif dists[neighbor] != -1 and curr_dist == dists[neighbor]:
                    # a new path through `neighbor` with same current shortest distance
                    paths[neighbor].append(vertex)

    min_dist = min(
        dist for dir in DIRECTIONS
        if (dist := dists[(end, dir)]) != -1
    )

    unique_tiles: set[complex] = set([end, start])

    # backwards walk from `end` to count tiles on shortest paths
    queue = [state for dir in DIRECTIONS if dists[state := (end, dir)] == min_dist]
    while queue:
        curr = queue.pop(0)
        if curr[0] != start:
            unique_tiles.add(curr[0])
            neighbors = [state for state in paths[curr]]
            queue.extend(neighbors)

    return min_dist, len(unique_tiles)

if __name__ == '__main__':
    #with open('inputs/example16.txt') as fptr:
    #with open('inputs/example16_2.txt') as fptr:
    #with open('inputs/example16_extra.txt') as fptr:
    with open('inputs/input16.txt') as fptr:
        maze = [line.strip() for line in fptr]

    start = end = None
    for y, row in enumerate(maze):
        for x, c in enumerate(row):
            if c == 'S':
                start = x + y*1j
            elif c == 'E':
                end = x + y*1j

    if start is None or end is None:
        raise ValueError('No start or end to maze found')

    # ----- part 1 and 2 -----
    print(*traverse_maze(maze, start=start, end=end), sep='\n')
