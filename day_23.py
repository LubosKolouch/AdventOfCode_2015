#!/bin/env python
""" Day 23 Year 2015 """


def parse(lines):
    """Parse instruction lines into (opcode, register, offset) tuples.

    Register is None for jmp, offset is None for hlf, tpl and inc.
    """
    program = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        opcode, rest = line.split(None, 1)
        if opcode == "jmp":
            program.append((opcode, None, int(rest)))
        elif opcode in ("jie", "jio"):
            register, offset = rest.split(",")
            program.append((opcode, register.strip(), int(offset)))
        else:
            program.append((opcode, rest.strip(), None))
    return program


def run(program, a=0, b=0):
    """Execute the program and return the final (a, b) registers.

    Execution stops when the instruction pointer moves outside the
    program. Jump offsets are relative to the current instruction.
    """
    registers = {"a": a, "b": b}
    pc = 0
    while 0 <= pc < len(program):
        opcode, register, offset = program[pc]
        if opcode == "hlf":
            registers[register] //= 2
            pc += 1
        elif opcode == "tpl":
            registers[register] *= 3
            pc += 1
        elif opcode == "inc":
            registers[register] += 1
            pc += 1
        elif opcode == "jmp":
            pc += offset
        elif opcode == "jie":
            pc += offset if registers[register] % 2 == 0 else 1
        elif opcode == "jio":
            pc += offset if registers[register] == 1 else 1
        else:
            raise ValueError(f"unknown instruction: {opcode}")
    return registers["a"], registers["b"]


def main():
    with open("input23", encoding="utf-8") as input_file:
        program = parse(input_file)
    print(f"Part 1: {run(program)[1]}")
    print(f"Part 2: {run(program, a=1)[1]}")


if __name__ == "__main__":
    main()
