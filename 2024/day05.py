#!/usr/bin/env python3

def bubble_sort(update: list[int], ordering_rules: dict[int, list[int]]) -> None:
    end = len(update)
    swapped = True
    while swapped:
        swapped = False
        for n in range(0, end - 1):
            a, b = update[n:n+2]

            # a has pages that must come before it and b is one of them
            if a in ordering_rules and b in ordering_rules[a]:
                update[n+1] = a
                update[n] = b
                swapped = True

        end -= 1

def check_ordering(update: list[int], ordering_rules: dict[int, list[int]]) -> bool:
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

    valid_updates = []
    invalid_updates = []
    for update in updates:
        if check_ordering(update, ordering_rules):
            valid_updates.append(update)
        else:
            invalid_updates.append(update)

    update_sum = lambda ls: sum(l[len(l) // 2] for l in ls)

    # ----- part 1 -----
    res = update_sum(valid_updates)
    print(res)

    # ----- part 2 -----
    for update in invalid_updates:
        bubble_sort(update, ordering_rules)

    res = update_sum(invalid_updates)
    print(res)
