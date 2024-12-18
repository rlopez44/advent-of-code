#!/usr/bin/env python3

import itertools
from typing import Iterable
from pprint import pprint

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

def get_gps_tot(boxes: list[obstacle], extended: bool=False) -> int:
    boxiter = boxes if not extended else map(lambda b: b[0], boxes)
    return int(sum(
           z.real + 100*z.imag     # pyright: ignore [reportAttributeAccessIssue]
           for z in boxiter
        ))

def print_map(robot: complex, obstacles: obstacle_container, extended: bool) -> None:
    if extended: # part 2
        pprint([
            ''.join(['#' if x+y*1j in obstacles['#']
             else '[' if x+y*1j in map(lambda b: b[0], obstacles['O'])
             else ']' if x+y*1j in map(lambda b: b[1], obstacles['O'])
             else '@' if x+y*1j == robot
             else '.'
             for x in range(20)
            ])
             for y in range(10)
        ])
    else:
        pprint([
            ''.join(['#' if x+y*1j in obstacles['#']
             else 'O' if x+y*1j in obstacles['O']
             else '@' if x+y*1j == robot
             else '.'
             for x in range(10)
            ])
             for y in range(10)
        ])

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
    # want to preserve original state of warehouse for part 2
    obstacles_p1 = {key: [complex(z) for z in lst] for key, lst in obstacles.items()}
    follow_moves(robot, obstacles_p1, moves)
    print(get_gps_tot(obstacles_p1['O']))
