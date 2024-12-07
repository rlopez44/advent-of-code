#!/usr/bin/env python3

import itertools
from enum import Enum
from pprint import pprint

class Direction(Enum):
    NORTH = 1
    EAST  = 2
    SOUTH = 3
    WEST  = 4

class Lab:
    def __init__(self, arena: list[str]) -> None:
        self._arena = [*map(list, arena)]
        self._guard_direction: Direction = Direction.NORTH

        self._guard_loc = [-1, -1]
        for y, row in enumerate(arena):
            for x, c in enumerate(row):
                if c == '^':
                    self._guard_loc = [x, y]

        if self._guard_loc == [-1, -1]:
            raise ValueError('No guard found in lab map')

    @property
    def nvisited(self) -> int:
        return sum(1 for c in itertools.chain(*self._arena) if c == 'X')

    def _turn_guard(self) -> None:
        """Turn the guard 90 degrees right"""
        match self._guard_direction:
            case Direction.NORTH:
                self._guard_direction = Direction.EAST

            case Direction.EAST:
                self._guard_direction = Direction.SOUTH

            case Direction.SOUTH:
                self._guard_direction = Direction.WEST

            case Direction.WEST:
                self._guard_direction = Direction.NORTH

    def _obstruction_ahead(self) -> bool:
        """Check if an obstruction is directly in front of guard"""
        x, y = self._guard_loc
        match self._guard_direction:
            case Direction.NORTH:
                y -= 1

            case Direction.EAST:
                x += 1

            case Direction.SOUTH:
                y += 1

            case Direction.WEST:
                x -= 1

        return self._loc_in_bounds([x, y]) and self._arena[y][x] == '#'

    def _step_guard(self) -> None:
        """Advance guard by one step or turn away from obstruction"""
        if self._obstruction_ahead():
            self._turn_guard()

        match self._guard_direction:
            case Direction.NORTH:
                self._guard_loc[1] -= 1

            case Direction.EAST:
                self._guard_loc[0] += 1

            case Direction.SOUTH:
                self._guard_loc[1] += 1

            case Direction.WEST:
                self._guard_loc[0] -= 1

    def _loc_in_bounds(self, loc: list[int]) -> bool:
        """Check if the given location is inside the lab"""
        l, h = len(self._arena[0]), len(self._arena)
        return 0 <= loc[1] < h and 0 <= loc[0] < l

    def simulate(self) -> None:
        """Track guard movements until they leave the lab"""
        while self._loc_in_bounds(self._guard_loc):
            x, y = self._guard_loc
            self._arena[y][x] = 'X'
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
