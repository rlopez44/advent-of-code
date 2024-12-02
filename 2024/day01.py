#!/usr/bin/env python3

from functools import reduce

if __name__ == '__main__':
    #with open('./inputs/example01.txt', 'r') as fptr:
    with open('./inputs/input01.txt', 'r') as fptr:
        inputs = [
            [*map(int, line.strip().split())]
            for line in fptr
        ]


    lines = [sorted(line) for line in zip(*inputs)]

    # part 1
    sol = reduce(
        lambda x, y: x + y,
        map(lambda p: abs(p[0] - p[1]), zip(*lines))
    )

    print(sol)

    # part 2
    leftln, rightln = lines
    appearances = {n: 0 for n in leftln}

    for n in rightln:
        if n in appearances:
            appearances[n] += 1

    tot = 0
    for n in leftln:
        tot += n * appearances[n]

    print(tot)
