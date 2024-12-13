#!/usr/bin/env python3

from pprint import pprint

DIRECTIONS = [(0, 1), (1, 0), (-1, 0), (0, -1)]

def count_attrs(
        garden: list[str],
        start: tuple[int, int],
        visited: set[tuple[int, int]],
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
    visited = set()
    attrs = [
        count_attrs(garden, start=loc, visited=visited)
        for y, l in enumerate(garden)
        for x, _ in enumerate(l)
        if (loc:= (x, y)) not in visited
    ]

    # ----- part 1 -----
    pprint(sum(map(lambda t: t[0]*t[1], attrs)))
