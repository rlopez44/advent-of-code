#!/usr/bin/env python3

import functools, re

type vec2 = tuple[int, int]

BOUNDS = 101, 103

class Robot:
    def __init__(self, s0: vec2, v_t: vec2) -> None:
        self.s0 = s0
        self.v_t = v_t

    @classmethod
    def from_spec(cls, spec: str):
        params = re.findall(r'-?\d+,-?\d+', spec)
        s0, v_t = params
        s0 = tuple(int(i) for i in s0.split(','))
        v_t = tuple(int(i) for i in v_t.split(','))

        return cls(s0=s0, v_t=v_t) # pyright: ignore [reportArgumentType]

    def s_t(self, t: int) -> vec2:
        x0, y0 = self.s0
        vx, vy = self.v_t
        return ((x0 + vx*t) % BOUNDS[0], (y0 + vy*t) % BOUNDS[1])

    def __repr__(self) -> str:
        return f's(t) = ({self.s0[0]}{self.v_t[0]:+}t, {self.s0[1]}{self.v_t[1]:+}t)'


def count_quadrants(robots: list[Robot], t: int) -> tuple[int, int, int, int]:
    midx, midy = BOUNDS[0] // 2, BOUNDS[1] // 2
    q1 = q2 = q3 = q4 = 0
    for robot in robots:
        x, y = robot.s_t(t)
        if x < midx and y < midy:
            q1 += 1
        elif x > midx and y < midy:
            q2 += 1
        elif x < midx and y > midy:
            q3 += 1
        elif x > midx and y > midy:
            q4 += 1

    return q1, q2, q3, q4

if __name__ == '__main__':
    #with open('inputs/example14.txt') as fptr:
    with open('inputs/input14.txt') as fptr:
        robots = [Robot.from_spec(line) for line in fptr]

    # ----- part 1 -----
    qcounts = count_quadrants(robots, t=100)
    print(functools.reduce(lambda x, y: x*y, qcounts))
