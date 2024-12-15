#!/usr/bin/env python3

import itertools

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

def count_sides(region: set[tuple[int, int]]) -> int:
    """Return number of sides in the given region"""

    # Note that just counting how many top and bottom
    # sides there are in the region tells us how many
    # total sides there are. This is because each
    # top/bottom pair must be accompanied by a left/right
    # pair. Otherwise we would have an open region
    horiz_sides = 0
    for x, y in region:
        # the leftmost uncovered position in a contiguous
        # block on a given row defines the top/bottom side

        offsets = (-1, 1) # (<top offset>, <bottom offset>)
        for offset in offsets:
            uncovered = (x, y + offset) not in region
            no_uncovered_left_neighbor = (x - 1, y) not in region or (x - 1, y + offset) in region
            if uncovered and no_uncovered_left_neighbor:
                horiz_sides += 1

    return 2 * horiz_sides

if __name__ == '__main__':
    #with open('inputs/example12.txt') as fptr:
    with open('inputs/input12.txt') as fptr:
        garden = [line.strip() for line in fptr]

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
    print(sum(map(lambda t: t[0]*t[1], attrs)))

    # ----- part 2 -----
    discount_attrs = {
        plant: [
            (len(region), count_sides(region))
            for region in regions
        ]
        for plant, regions
        in visited.items()
    }

    discount_prices = map(lambda t: t[0]*t[1], itertools.chain(*discount_attrs.values()))
    print(sum(discount_prices))
