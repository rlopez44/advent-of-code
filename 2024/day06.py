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
        self._inserted_obstruction_loc = None
        self._guard_cycles = False

        # track position of turns so we can detect cycles
        self._guard_turns: set[tuple[complex, complex]] = set()

        for y, row in enumerate(arena):
            for x, c in enumerate(row):
                if c == '^':
                    self._guard_loc = x - y*1j # lab lives in quadrant IV

        if self._guard_loc == -1 + 0j:
            raise ValueError('No guard found in lab map')

        self._guard_start_loc = self._guard_loc

    @property
    def nvisited(self) -> int:
        return sum(1 for c in itertools.chain(*self._arena) if c == 'X')

    @property
    def guard_cycled(self) -> bool:
        return self._guard_cycles

    def _obstruction_ahead(self) -> bool:
        """Check if an obstruction is directly in front of guard"""
        test_loc = self._guard_loc + self._guard_direction
        x, y = complex_components(test_loc)

        return self._loc_in_bounds(test_loc) and self._arena[-y][x] == '#'

    def _step_guard(self) -> None:
        """Advance guard by one step or turn away from obstruction"""
        while self._obstruction_ahead():
            # turn 90 degrees right
            self._guard_direction *= -1j

            turn_state = (self._guard_loc, self._guard_direction)
            if turn_state in self._guard_turns:
                self._guard_cycles = True
            else:
                self._guard_turns.add(turn_state)

        self._guard_loc += self._guard_direction

    def _loc_in_bounds(self, loc: complex) -> bool:
        """Check if the given location is inside the lab"""
        l, h = len(self._arena[0]), len(self._arena)
        x, y = complex_components(loc)
        return -h < y <= 0 and 0 <= x < l

    def simulate(self) -> None:
        """Track guard movements until they leave the lab"""
        while self._loc_in_bounds(self._guard_loc) and not self._guard_cycles:
            x, y = complex_components(self._guard_loc)
            self._arena[-y][x] = 'X'
            self._step_guard()

    def insert_obstruction(self, loc: tuple[int, int]) -> None:
        """Insert a new obstruction at the given location"""
        x, y = loc
        try:
            self._arena[y][x] = '#'
            self._inserted_obstruction_loc = (x, y)
        except IndexError:
            raise ValueError(f'Location {loc} is not inside the lab')

    def get_visited_locs(self) -> list[tuple[int, int]]:
        """Get all locations visited by the guard, excluding the starting location"""
        return [
            (x, y) for y, row in enumerate(self._arena)
            for x, c in enumerate(row)
            if c == 'X'
            and x - y*1j != self._guard_start_loc
        ]

    def display_lab(self) -> None:
        pprint([*map(''.join, self._arena)])

    def display_guard_turns(self) -> None:
        pprint(self._guard_turns)

    def reset(self) -> None:
        """ Reset the lab to its initial state"""
        self._guard_loc = self._guard_start_loc
        self._guard_direction = 1j
        self._guard_cycles = False
        self._guard_turns.clear()

        if (loc := self._inserted_obstruction_loc) is not None:
            x, y = loc
            self._arena[y][x] = '.'
            self._inserted_obstruction_loc = None

        for row in self._arena:
            for n, c in enumerate(row):
                if c == 'X':
                    row[n] = '.'

        x, y = complex_components(self._guard_loc)
        self._arena[-y][x] = '^'


if __name__ == '__main__':
    #with open('inputs/example06.txt') as fptr:
    with open('inputs/input06.txt') as fptr:
        arena = [*map(str.strip, fptr)]

    # ----- part 1 -----
    lab = Lab(arena)
    lab.simulate()
    print(lab.nvisited)

    # ----- part 2 -----
    visited = lab.get_visited_locs()
    lab.reset()

    num_times_cycled = 0
    for loc in visited:
        lab.insert_obstruction(loc)
        lab.simulate()
        num_times_cycled += lab.guard_cycled
        lab.reset()

    print(num_times_cycled)
