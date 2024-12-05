#!/usr/bin/env python3

WORD = 'XMAS'

def scan_diag_down(puzzle: list[str]) -> int:
    nrows, ncols = len(puzzle), len(puzzle[0])

    match_tot = 0
    for y, row in enumerate(puzzle):
        for x, c in enumerate(row):
            if c == 'X':
                diag_str = ''.join(
                    puzzle[k][j]
                    for i in range(4)
                    if (k := y + i) < nrows
                    and (j := x + i) < ncols
                )

                match_tot += diag_str == WORD

    return match_tot

def scan_horiz_forward(puzzle: list[str]) -> int:
    match_tot = 0
    for y, row in enumerate(puzzle):
        for x, c in enumerate(row):
            if c == 'X':
                if row[x:x+4] == WORD:
                    match_tot += 1

    return match_tot

if __name__ == '__main__':
    #with open('inputs/example04.txt') as fptr:
    with open('inputs/input04.txt') as fptr:
        wordsearch = [line.strip() for line in fptr]

    # use 90 degree rotations to scan all eight possible
    # directions with one set of horizontal and diag logic
    match_tot = 0
    for _ in range(4):
        match_tot += scan_horiz_forward(wordsearch)
        match_tot += scan_diag_down(wordsearch)
        wordsearch = [*map(''.join, zip(*reversed(wordsearch)))]

    print(match_tot)
