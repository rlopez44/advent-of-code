#!/usr/bin/env python3

WORD = 'XMAS'

def rotate_right90(puzzle: list[str]) -> list[str]:
    return [*map(''.join, zip(*reversed(puzzle)))]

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

def count_xmasses(puzzle: list[str], center_locs: list[tuple[int, int]]) -> int:
    # we only need to match one pattern of X-MAS if we use rotations
    pat = ['MS', 'MS']

    # NOTE: we don't actually care about the middle row and column
    # because the cross is determined by the four corners
    nmatches = 0
    for (x, y) in center_locs:
        sub_puzzle = [
            s[x-1:x+2:2]
            for n, s in enumerate(puzzle)
            if abs(n - y) == 1
        ]

        for _ in range(4):
            if pat == sub_puzzle:
                nmatches += 1
                break
            sub_puzzle = rotate_right90(sub_puzzle)

    return nmatches

if __name__ == '__main__':
    #with open('inputs/example04.txt') as fptr:
    with open('inputs/input04.txt') as fptr:
        wordsearch = [line.strip() for line in fptr]

    # ----- part 1 -----
    # use 90 degree rotations to scan all eight possible
    # directions with one set of horizontal and diag logic
    curr_puzzle = wordsearch
    match_tot = 0
    for _ in range(4):
        match_tot += scan_horiz_forward(curr_puzzle)
        match_tot += scan_diag_down(curr_puzzle)
        curr_puzzle = rotate_right90(curr_puzzle)

    print(match_tot)

    # ----- part 2 -----
    # we'll build 3x3 submatrices centered
    # at each 'A' that allows a 3x3 slice
    nrows, ncols = len(wordsearch), len(wordsearch[0])

    center_locs = [
        (x, y)
        for y, row in enumerate(wordsearch)
        for x, c in enumerate(row)
        if c == 'A'
        and 0 < y < nrows - 1
        and 0 < x < ncols - 1
    ]

    n_xmasses = count_xmasses(wordsearch, center_locs)
    print(n_xmasses)
