#!/usr/bin/env python3

import itertools
from pprint import pprint

type location = tuple[int, int]

type garden_region_tracker = dict[
    str, # plant name
    list[set[location]] # list of regions
]

DIRECTIONS = [(0, 1), (1, 0), (-1, 0), (0, -1)]

def count_attrs(
    garden: list[str],
    start: location,
    visited: set[location],
) -> tuple[int, int]:
    x, y = start
    l, w = len(garden), len(garden[0])
    plant = garden[y][x]
    visited.add(start)

    area = 1
    perim = 4
    for i, j in DIRECTIONS:
        comp = compx, compy = x + i, y + j
        if 0 <= compx < w and 0 <= compy < l and garden[compy][compx] == plant:
            perim -= 1

            if comp not in visited:
                attrs = count_attrs(garden,
                                    start=(compx, compy),
                                    visited=visited)

                area += attrs[0]
                perim += attrs[1]

    return (area, perim)

if __name__ == '__main__':
    #with open('inputs/example12.txt') as fptr:
    with open('inputs/input12.txt') as fptr:
        garden = [line.strip() for line in fptr]

    # ----- part 1 -----
    visited: garden_region_tracker = {}
    attrs = []
    for y, l in enumerate(garden):
        for x, plant in enumerate(l):
            loc = x, y
            if plant not in visited:
                visited[plant] = []

            if loc not in itertools.chain(*visited[plant]):
                curr_region = set()
                attrs.append(count_attrs(garden, start=loc, visited=curr_region))
                visited[plant].append(curr_region)

    # ----- part 1 -----
    pprint(sum(map(lambda t: t[0]*t[1], attrs)))
