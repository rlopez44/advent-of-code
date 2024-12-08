#!/usr/bin/env python3

from decimal import Decimal

def check_validity(res: Decimal, operands: list[Decimal], allow_concat: bool=False) -> bool:
    """Check if any combo of '+' and '*' operators makes the equation valid"""

    # NOTE: all intermediate values must be positive integers
    if res < 1:
        return False
    elif len(operands) == 1:
        return res == operands[0]

    # undo a hypothetical '*'
    res1 = res / operands[-1]

    # undo a hypothetical '+'
    res2 = res - operands[-1]

    subops = operands[:-1]

    validity = (
        check_validity(res1, subops, allow_concat=allow_concat)
        or check_validity(res2, subops, allow_concat=allow_concat)
    )

    if allow_concat:
        # res = (remaining operations) || concatted
        concatted = str(operands[-1])
        strres = str(res)

        # Note edge case: able to remove concatted, but we run out of digits as a result
        if (res3 := strres.removesuffix(concatted)) != strres and res3:
            validity = validity or check_validity(Decimal(res3), subops, allow_concat=True)

    return validity

if __name__ == '__main__':
    #with open('inputs/example07.txt') as fptr:
    with open('inputs/input07.txt') as fptr:
        lines = [line.strip().split(': ') for line in fptr]


    equations = {
        Decimal(res): [*map(Decimal, operands.split())]
        for res, operands in lines
    }

    # ----- part 1 -----
    valid_test_vals = [
        res for res, operands in equations.items()
        if check_validity(res, operands)
    ]

    print(sum(valid_test_vals))

    # ----- part 2 -----
    valid_test_vals = [
        res for res, operands in equations.items()
        if check_validity(res, operands, allow_concat=True)
    ]
    print(sum(valid_test_vals))
