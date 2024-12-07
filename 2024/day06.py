#!/usr/bin/env python3

import itertools
from pprint import pprint

def complex_components(z: complex) -> tuple[int, int]:
    """Return components of a complex number. Assumes each component is an integer"""
    return int(z.real), int(z.imag)

class Lab:
    def __init__(self, arena: list[str]) -> None:
        self._arena = [*map(list, arena)]
        self._guard_direction = 1j

        self._guard_loc = -1 + 0j
        for y, row in enumerate(arena):
            for x, c in enumerate(row):
                if c == '^':
                    self._guard_loc = x - y*1j # lab lives in quadrant IV

        if self._guard_loc == -1 + 0j:
            raise ValueError('No guard found in lab map')

    @property
    def nvisited(self) -> int:
        return sum(1 for c in itertools.chain(*self._arena) if c == 'X')

    def _obstruction_ahead(self) -> bool:
        """Check if an obstruction is directly in front of guard"""
        test_loc = self._guard_loc + self._guard_direction
        x, y = complex_components(test_loc)

        return self._loc_in_bounds(test_loc) and self._arena[-y][x] == '#'

    def _step_guard(self) -> None:
        """Advance guard by one step or turn away from obstruction"""
        if self._obstruction_ahead():
            # turn 90 degrees right
            self._guard_direction *= -1j

        self._guard_loc += self._guard_direction

    def _loc_in_bounds(self, loc: complex) -> bool:
        """Check if the given location is inside the lab"""
        l, h = len(self._arena[0]), len(self._arena)
        x, y = complex_components(loc)
        return -h < y <= 0 and 0 <= x < l

    def simulate(self) -> None:
        """Track guard movements until they leave the lab"""
        while self._loc_in_bounds(self._guard_loc):
            x, y = complex_components(self._guard_loc)
            self._arena[-y][x] = 'X'
            self._step_guard()

    def display_lab(self) -> None:
        pprint([*map(''.join, self._arena)])


if __name__ == '__main__':
    #with open('inputs/example06.txt') as fptr:
    with open('inputs/input06.txt') as fptr:
        arena = [*map(str.strip, fptr)]

    lab = Lab(arena)
    lab.simulate()
    print(lab.nvisited)
