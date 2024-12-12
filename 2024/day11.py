#!/usr/bin/env python3

import itertools
from typing import Iterator

def apply_ruleset(stone: str) -> Iterator[str]:
    ndigits = len(stone)

    if stone == '0':
        yield '1'
    elif not ndigits & 1:
        left, right = stone[:ndigits//2], stone[ndigits//2:]
        for val in (left, right):
            val = newval if (newval := val.lstrip('0')) else '0'
            yield val
    else:
        yield str(int(stone) * 2024)

if __name__ == '__main__':
    #with open('inputs/example11.txt') as fptr:
    with open('inputs/input11.txt') as fptr:
        stones = fptr.readline().strip().split()

    for _ in range(25):
        stones = [*itertools.chain(*map(apply_ruleset, stones))]

    print(len(stones))
