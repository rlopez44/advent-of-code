#!/usr/bin/env python3

def calc_steps(report: list[int]) -> list[int]:
    pairs = zip(report, report[1:])
    return [y - x for x, y in pairs]

def is_monotonic(steps: list[int]) -> bool:
    return (
        all(map(lambda n: n > 0, steps))
        or all(map(lambda n: n < 0, steps))
    )

def is_safe(report: list[int]) -> bool:
    steps = calc_steps(report)
    monotonic = is_monotonic(steps)
    gradual = all(map(lambda n: abs(n) <= 3, steps))

    return monotonic and gradual

def apply_dampener(unsafe_report: list[int]) -> bool:
    nlevels = len(unsafe_report)
    for currlevel in range(nlevels):
        subrep = [r for n, r in enumerate(unsafe_report) if n != currlevel]

        if is_safe(subrep):
            return True

    return False

if __name__ == '__main__':
    #with open('inputs/example02.txt') as fptr:
    with open('inputs/input02.txt') as fptr:
        reports: list[int] = [
            [*map(int, line.strip().split())]
            for line in fptr
        ]

    # part 1
    safes = [*map(is_safe, reports)]
    nsafe = sum(safes)
    print(nsafe)

    # part 2
    unsafe_reports = [report[:] for report, safe in zip(reports, safes) if not safe]
    safes_wdampener = map(apply_dampener, unsafe_reports)
    print(nsafe + sum(safes_wdampener))
