#!/usr/bin/env python3

import re, math

type vec2 = tuple[int, int]
type matrix = tuple[vec2, vec2]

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

        a = (px*by - py*bx) / det_a
        b = (py*ax - px*ay) / det_a

        if not (math.isclose(a, int(a)) or math.isclose(b, int(b))):
            return None

        return int(a), int(b)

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

    tot_cost = 0
    for machine in machines:
        sol = machine.solve_system()
        if sol is not None:
            a, b = sol
            tot_cost += a*3 + b

    print(tot_cost)
