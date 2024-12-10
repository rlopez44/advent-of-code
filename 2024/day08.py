#!/usr/bin/env python3

import itertools

def get_antinodes(
    antennas: list[complex],
    bounds: tuple[int, int],
    full_spectrum: bool=False
) -> list[complex]:
    w, l = bounds
    locs = []

    # antinodes are at multiples of the distance between an antenna
    # pair relative to each antenna in direction opposite its partner
    #
    # "primary" antinodes: 1x
    # full spectrum of antinodes: {0, 1, 2, ...}x
    for a, b in itertools.combinations(antennas, r=2):
        ordered_pairs = [(a, b), (b, a)]
        for ref, partner in ordered_pairs:
            mults = itertools.count() if full_spectrum else [1]
            for mult in mults:
                diff = ref - partner
                z = ref + mult*diff
                if 0 <= z.real < w and 0 <= z.imag < l:
                    locs.append(z)
                else:
                    break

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

    # ----- part 1 -----
    antinode_locs = {
        freq: get_antinodes(l, bounds=bounds)
        for freq, l in antennas.items()
    }

    unique_antinode_locs = {
        *itertools.chain(*antinode_locs.values())
    }

    print(len(unique_antinode_locs))

    # ----- part 2 -----
    antinode_locs = {
        freq: get_antinodes(l, bounds=bounds, full_spectrum=True)
        for freq, l in antennas.items()
    }

    unique_antinode_locs = {
        *itertools.chain(*antinode_locs.values())
    }

    print(len(unique_antinode_locs))
