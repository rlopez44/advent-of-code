#!/usr/bin/env python3

def check_ordering(update: list[int], ordering_rules: dict[int, int]) -> bool:
    for n, pageno in enumerate(update):
        sublist = update[n+1:]
        for k in sublist:
            if pageno in ordering_rules and k in ordering_rules[pageno]:
                return False

    return True

if __name__ == '__main__':
    # maps each 'after' page in the ordering rules
    # to all the pages that must come before it
    ordering_rules = {}

    #with open('inputs/example05.txt') as fptr:
    with open('inputs/input05.txt') as fptr:
        while line := fptr.readline().strip():
            before, after = map(int, line.split('|'))

            if after in ordering_rules:
                ordering_rules[after].append(before)
            else:
                ordering_rules[after] = [before]

        updates = [
            [*map(int, line.strip().split(','))]
            for line in fptr
        ]

    valid_updates = [
        update for update in updates
        if check_ordering(update, ordering_rules)
    ]

    res = sum(update[len(update) // 2] for update in valid_updates)
    print(res)
