#!/usr/bin/env python3

type mstate = tuple[complex, complex]

DIRECTIONS = (1, 1j, -1, -1j)

ANGLES = {z: 90*n for n, z in enumerate(DIRECTIONS)}

def traverse_maze(maze: list[str], start: complex, end: complex) -> int:
    dists: dict[mstate, int] = {
        (x + y*1j, direction): -1
        for y, row in enumerate(maze)
        for x, c in enumerate(row)
        for direction in DIRECTIONS
        if c != '#'
    }
    dists[(start, 1)] = 0 # start facing east

    vertices = {*dists}

    min_dist = -1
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

        if vertex[0] == end:
            min_dist = dist
            break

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

    return min_dist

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

    print(traverse_maze(maze, start=start, end=end))
