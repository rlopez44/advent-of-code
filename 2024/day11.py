#!/usr/bin/env python3

import functools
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

@functools.cache
def blink(stone: str, times: int) -> int:
    if not times:
        return 1

    tot = 0
    for res in apply_ruleset(stone):
        tot += blink(stone=res, times=times - 1)

    return tot

if __name__ == '__main__':
    #with open('inputs/example11.txt') as fptr:
    with open('inputs/input11.txt') as fptr:
        stones = fptr.readline().strip().split()

    # ----- part 1 -----
    tot = 0
    for stone in stones:
        tot += blink(stone, times=25)
    print(tot)

    ## ----- part 2 -----
    tot = 0
    for stone in stones:
        tot += blink(stone, times=75)
    print(tot)
