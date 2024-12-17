#!/usr/bin/env python3

import itertools
from typing import Iterable

def follow_moves(
    robot: complex,
    obstacles: dict[str, list[complex]],
    moves: Iterable[str]
) -> complex:
    for move in moves:
        step = 0
        match move:
            case '>':
                step = 1
            case 'v':
                step = 1j
            case '<':
                step = -1
            case '^':
                step = -1j

        store = []
        free_space_found = False
        curr = robot + step
        while True:
            if curr in obstacles['#']:
                break
            elif curr in (lst := obstacles['O']):
                store.append(lst.index(curr))
                curr += step
            else:
                free_space_found = True
                break

        if free_space_found:
            for i in store:
                obstacles['O'][i] += step

            robot += step

    return robot

if __name__ == '__main__':
    #with open('inputs/example15.txt') as fptr:
    with open('inputs/input15.txt') as fptr:
        obstacles: dict[str, list[complex]] = {'#': [], 'O': []}

        robot = -1
        for y, line in enumerate(fptr):
            line = line.strip()
            if not line:
                break

            for x, c in enumerate(line):
                match c:
                    case '#' | 'O':
                        obstacles[c].append(x + y*1j)
                    case '@':
                        robot = x + y*1j

        if robot == -1:
            raise ValueError('Robot not in warehouse')

        moves = [*itertools.chain(*(line.strip() for line in fptr))]

    # ----- part 1 -----
    robot = follow_moves(robot, obstacles, moves)
    print(int(sum(z.real + 100*z.imag for z in obstacles['O'])))
