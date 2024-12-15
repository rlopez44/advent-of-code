#!/usr/bin/env python3

import re

type vec2 = tuple[int, int]
type matrix = tuple[vec2, vec2]

CONVERSION_OFFSET = 10_000_000_000_000

class Machine:
    def __init__(self, a: vec2, b: vec2, prize: vec2) -> None:
        self.a = a
        self.b = b
        self.prize = prize

    def __repr__(self) -> str:
        return f'Machine(a={self.a}, b={self.b}, prize={self.prize})'

    def solve_system(self) -> vec2 | None:
        """
        Solve for the number of 'a' and 'b' presses,
        if possible, and return their values

        System to solve:
            ax*A + bx*B = px
            ay*A + by*B = py

        Note: I assume the matrix of coefficients is
        invertible, so we can just use Cramer's rule
        to find a unique solution.

        Applying Cramer's rule:
        a = (px*by - py*bx) / (ax*by - ay*bx)
        b = (py*ax - px*ay) / (ax*by - ay*bx)
        """

        ax, ay = self.a
        bx, by = self.b
        px, py = self.prize

        det_a = ax*by - ay*bx
        if not det_a:
            raise ValueError("Can't apply Cramer's rule")

        a = int((px*by - py*bx) / det_a)
        b = int((py*ax - px*ay) / det_a)


        # account for floating point error by verifying
        # the int-ified solution actually solves the system
        solx_valid = ax * a + bx * b == px
        soly_valid = ay * a + by * b == py
        if not (solx_valid and soly_valid):
            return None

        return int(a), int(b)


def total_cost(machines: list[Machine]) -> int:
    """Calculate total token cost to win all possible prizes"""
    tot_cost = 0
    for machine in machines:
        sol = machine.solve_system()
        if sol is not None:
            a, b = sol
            tot_cost += a*3 + b

    return tot_cost

if __name__ == '__main__':
    pat = re.compile(r'\d+')
    #with open('inputs/example13.txt') as fptr:
    with open('inputs/input13.txt') as fptr:
        machines = []
        while True:
            args = [
                tuple(
                    map(int, pat.findall(fptr.readline()))
                )
                for _ in range(3)
            ]

            machines.append(Machine(*args)) # pyright: ignore[reportArgumentType]

            if not fptr.readline():
                break

    # ----- part 1 -----
    print(total_cost(machines))

    # ----- part 2 -----
    for machine in machines:
        machine.prize = tuple(i+CONVERSION_OFFSET for i in machine.prize)

    print(total_cost(machines))
