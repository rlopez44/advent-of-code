#!/usr/bin/env python3

import re
from typing import Self

class Computer:
    def __init__(self, a: int, b: int, c: int, program: list[int]) -> None:
        self.a = a
        self.b = b
        self.c = c
        self.pc = 0
        self.program = program
        self.halted = False
        self.output = []

    @classmethod
    def from_spec(cls, spec: list[str]) -> Self:
        registers = {}
        for l in spec[:3]:
            name, value = re.findall(r'[A-C]|\d+', l)
            registers[name.lower()] = int(value)

        program = [int(val) for val in re.findall(r'\d', spec[-1])]
        return cls(**registers, program=program)

    def flush_output(self) -> str:
        return ','.join(map(str, self.output))

    def get_combo(self, operand: int) -> int:
        match operand:
            case 0 | 1 | 2 | 3:
                return operand
            case 4:
                return self.a
            case 5:
                return self.b
            case 6:
                return self.c
            case _:
                raise ValueError(f'Invalid combo operand: {operand}')

    def fetch(self) -> tuple[int, int]:
        inst, operand = self.program[self.pc:self.pc+2]
        self.pc += 2
        return inst, operand

    def step(self) -> None:
        if self.pc > len(self.program) - 1:
            self.halted = True
            return

        inst, operand = self.fetch()
        match inst:
            case 0: # adv
                self.a = self.a // 2**self.get_combo(operand)

            case 1: # bxl
                self.b ^= operand

            case 2: # bst
                self.b = self.get_combo(operand) & 0x7

            case 3: # jnz
                if self.a:
                    self.pc = operand

            case 4: # bxc
                self.b ^= self.c

            case 5: # out
                out = self.get_combo(operand) & 0x7
                self.output.append(out)

            case 6: # bdv
                self.b = self.a // 2**self.get_combo(operand)

            case 7: # cdv
                self.c = self.a // 2**self.get_combo(operand)


if __name__ == '__main__':
    #with open('./inputs/example17.txt') as fptr:
    with open('./inputs/input17.txt') as fptr:
        spec = [l.strip() for l in fptr]

    vm = Computer.from_spec(spec)
    while not vm.halted:
        vm.step()
    print(vm.flush_output())
