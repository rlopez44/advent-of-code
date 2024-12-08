#!/usr/bin/env python3

from decimal import Decimal

def check_validity(res: Decimal, operands: list[Decimal]) -> bool:
    """Check if any combo of '+' and '*' operators makes the equation valid"""
    if len(operands) == 1:
        return res == operands[0]

    # undo a hypothetical '*'
    res1 = res / operands[-1]

    # undo a hypothetical '+'
    res2 = res - operands[-1]

    subops = operands[:-1]
    return check_validity(res1, subops) or check_validity(res2, subops)

if __name__ == '__main__':
    #with open('inputs/example07.txt') as fptr:
    with open('inputs/input07.txt') as fptr:
        lines = [line.strip().split(': ') for line in fptr]


    equations = {
        Decimal(res): [*map(Decimal, operands.split())]
        for res, operands in lines
    }

    valid_test_vals = [
        res for res, operands in equations.items()
        if check_validity(res, operands)
    ]

    print(sum(valid_test_vals))
