#!/usr/bin/env python3

import itertools

def get_antinodes(antennas: list[complex], bounds: tuple[int, int]) -> list[complex]:
    w, l = bounds
    locs = []

    for a, b in itertools.combinations(antennas, r=2):
        # two antinodes, one at a + (a-b) and b + (b-a)
        z = 2*a - b
        for z in (2*a - b, 2*b - a):
            if 0 <= z.real < w and 0 <= z.imag < l:
                locs.append(z)

    return locs

if __name__ == '__main__':
    #with open('./inputs/example08.txt') as fptr:
    with open('./inputs/input08.txt') as fptr:
        city_map = [line.strip() for line in fptr]

    bounds = len(city_map[0]), len(city_map)

    antennas = {}
    for y, row in enumerate(city_map):
        for x, c in enumerate(row):
            if c != '.':
                vec = x + y*1j

                if c in antennas:
                    antennas[c].append(vec)
                else:
                    antennas[c] = [vec]

    antinode_locs = {
        freq: get_antinodes(l, bounds=bounds)
        for freq, l in antennas.items()
    }

    unique_antinode_locs = {
        *itertools.chain(*antinode_locs.values())
    }

    print(len(unique_antinode_locs))
