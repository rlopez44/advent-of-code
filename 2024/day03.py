#!/usr/bin/env python3

import itertools, re
from typing import Iterator

def find_mul_args(memory: list[str], use_conds=False) -> Iterator[int]:
    regex = re.compile(
        r"""
        mul\(
            [1-9][0-9]{0,2},
            [1-9][0-9]{0,2}
        \)
        | do\(\)
        | don't\(\)
        """,
        re.VERBOSE
    )

    matches = (regex.findall(line) for line in memory)

    enabled = True
    for curr_inst in itertools.chain(*matches):
        match curr_inst:
            case "do()":
                enabled = True
            case "don't()":
                enabled = False
            case _:
                if not use_conds or enabled:
                    args = curr_inst.strip('mul()').split(',')
                    yield tuple(map(int, args))

if __name__ == '__main__':
    #with open('./inputs/example03.txt') as fptr:
    #with open('./inputs/example03p2.txt') as fptr:
    with open('./inputs/input03.txt') as fptr:
        memory = [line.strip() for line in fptr]

    mult = lambda t: t[0] * t[1]

    # part 1
    matches = find_mul_args(memory)
    res = sum(map(mult, matches))
    print(res)

    # part 2
    cond_matches = find_mul_args(memory, use_conds=True)
    res = sum(map(mult, cond_matches))
    print(res)

