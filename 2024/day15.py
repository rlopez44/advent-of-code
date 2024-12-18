#!/usr/bin/env python3

import itertools
from typing import Iterable

type obstacle = complex | list[complex]
type obstacle_container = dict[str, list[obstacle]]

def try_move(loc: complex, step: complex, obstacles: obstacle_container) -> bool:
    new = loc + step
    if new in obstacles['#']:
        return False

    possible = True
    new_is_box = new in obstacles['O']
    if new_is_box and try_move(new, step, obstacles):
        idx = obstacles['O'].index(new)
        obstacles['O'][idx] += step
    elif new_is_box:
        possible = False

    return possible

def follow_moves(
    robot: complex,
    obstacles: obstacle_container,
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

        if try_move(loc=robot, step=step, obstacles=obstacles):
            robot += step

    return robot

def double_obstacle_dims(obstacles: obstacle_container) -> None:
    new_walls = []
    for n, wall in enumerate(lst := obstacles['#']):
        lst[n] += wall.real # pyright: ignore [reportAttributeAccessIssue, reportOperatorIssue]
        new_walls.append(lst[n] + 1) # pyright: ignore [reportOperatorIssue]

    obstacles['#'].extend(new_walls)

    for n, box in enumerate(lst := obstacles['O']):
        box_l = box + box.real # pyright: ignore [reportAttributeAccessIssue, reportOperatorIssue]
        box_r = box_l + 1
        lst[n] = [box_l, box_r]

if __name__ == '__main__':
    obstacles: obstacle_container = {'#': [], 'O': []}

    #with open('inputs/example15.txt') as fptr:
    with open('inputs/input15.txt') as fptr:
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
