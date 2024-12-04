#!/usr/bin/env python3

import itertools, re

def find_mul_args(memory: list[str]) -> list[tuple[int, int]]:
    regex = re.compile(r'mul\(([1-9][0-9]{0,2}),([1-9][0-9]{0,2})\)')
    matches = (regex.findall(line) for line in memory)
    matches_flat = [tuple(map(int, t)) for t in itertools.chain(*matches)]

    return matches_flat

if __name__ == '__main__':
    #with open('./inputs/example03.txt') as fptr:
    with open('./inputs/input03.txt') as fptr:
        memory = [line.strip() for line in fptr]

    matches = find_mul_args(memory)
    res = sum(map(lambda t: t[0] * t[1], matches))
    print(res)
