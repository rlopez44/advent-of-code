#!/usr/bin/env python3

DIRECTIONS = [(0, 1), (1, 0), (-1, 0), (0, -1)]

def count_paths(
        topo_map: list[list[int]],
        start: tuple[int, int],
        visited: set[tuple[int, int]] | None=None,
        count_all_paths: bool=False,
) -> int:
    if visited is None:
        visited = set()

    x, y = start
    val = topo_map[y][x]
    if val == 9:
        return 1

    l, w = len(topo_map), len(topo_map[0])

    num_paths = 0
    for i, j in DIRECTIONS:
        comp = compx, compy = x + i, y + j
        if (
            0 <= compx < w
            and 0 <= compy < l
            and topo_map[compy][compx] == val + 1
            and (count_all_paths or comp not in visited)
        ):
            visited.add(comp)
            num_paths += count_paths(topo_map,
                                     start=(compx, compy),
                                     visited=visited,
                                     count_all_paths=count_all_paths)

    return num_paths

if __name__ == '__main__':
    #with open('inputs/example10.txt') as fptr:
    with open('inputs/input10.txt') as fptr:
        topo_map = [[*map(int ,line.strip())] for line in fptr]

    zero_locs = [
        (x, y)
        for y, row in enumerate(topo_map)
        for x, n in enumerate(row)
        if not n
    ]

    # ----- part 1 -----
    scores = (count_paths(topo_map, loc) for loc in zero_locs)
    print(sum(scores))

    # ----- part 2 -----
    scores = (count_paths(topo_map, loc, count_all_paths=True) for loc in zero_locs)
    print(sum(scores))
