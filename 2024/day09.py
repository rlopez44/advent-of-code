#!/usr/bin/env python3

from typing import Iterable

def decompress_disk(stream: Iterable[str]) -> list[int]:
    data = []

    block_id = 0
    for n, val in enumerate(map(int, stream)):
        decomp_val = -1 if n & 1 else block_id
        data.extend(decomp_val for _ in range(val))

        if not n & 1:
            block_id += 1

    return data

def disk_checksum(data: Iterable[int]) -> int:
    checksum = 0
    for n, val in enumerate(data):
        if val != -1:
            checksum += n*val

    return checksum

def compact_disk(data: list[int]) -> None:
    left, right = 0, len(data) - 1
    while left < right:
        if data[left] != -1:
            left += 1
        elif data[right] == -1:
            right -= 1
        else:
            data[left], data[right] = data[right], data[left]

def get_block_size(data: list[int], end: int) -> int:
    """Get the size of the file block with endpoint `end`"""
    size = 0
    blk_id = data[end]
    while data[end] == blk_id:
        size += 1
        end -= 1

    return size

def find_free_space_block(data: list[int], end: int, size: int) -> int | None:
    """
    Get the index of the first free space block left
    of `end` and with minimum length of `size`, if any
    """
    left = 0
    while True:
        try:
            left = data.index(-1, left, end)
        except ValueError:
            # no free space block at all before current file block
            return None

        right = left
        while data[right] == -1:
            right += 1

        if right - left >= size:
            return left

        left = right

def compact_disk_nofrag(data: list[int]) -> None:
    right = len(data) - 1
    while right >= 0:
        if data[right] == -1:
            right -= 1
        else:
            block_id = data[right]
            block_size = get_block_size(data, end=right)
            free_start = find_free_space_block(
                data=data,
                end=right - block_size + 1,
                size=block_size
            )

            if free_start is not None:
                data[free_start:free_start + block_size] = block_size*[block_id]
                data[right - block_size + 1:right + 1] = block_size*[-1]

            right -= block_size

if __name__ == '__main__':
    #with open('inputs/example09.txt') as fptr:
    with open('inputs/input09.txt') as fptr:
        disk_data = decompress_disk(fptr.readline().strip())

    # ----- part 1 -----
    data = disk_data[:]
    compact_disk(data)
    checksum = disk_checksum(data)
    print(checksum)

    # ----- part 2 -----
    compact_disk_nofrag(disk_data)
    checksum = disk_checksum(disk_data)
    print(checksum)
