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

if __name__ == '__main__':
    #with open('inputs/example09.txt') as fptr:
    with open('inputs/input09.txt') as fptr:
        disk_data = decompress_disk(fptr.readline().strip())

    compact_disk(disk_data)
    checksum = disk_checksum(disk_data)
    print(checksum)
