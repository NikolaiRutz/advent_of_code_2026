def part2(instruction_set: list[str]) -> int:
    seen = {0}
    pending = [0]

    while pending:
        current = pending.pop()
        for choice in instruction_set:
            value = parse_instruction([choice], start=current)
            if value < 10000 and value not in seen:
                seen.add(value)
                pending.append(value)
    return sum(seen)


def get_all_instructions(
    instruction_set: list[str], instruction_len: int
) -> list[list[str]]:
    instructions = []
    instruction = []
    backtracking(instructions, instruction_set, instruction_len, instruction)
    return instructions


def backtracking(
    instructions: list,
    instruction_set: list[str],
    instruction_len: int,
    instruction: list[str],
):
    if len(instruction) < instruction_len:
        print(instruction)
        instructions.append(instruction.copy())
    if len(instruction) == instruction_len:
        print(instruction)
        instructions.append(instruction.copy())
        return

    for choice in instruction_set:
        instruction.append(choice)
        backtracking(instructions, instruction_set, instruction_len, instruction)
        instruction.pop()


def parse_instruction(instruction: list[str], start: int = 0) -> int:
    for step in instruction:
        if step.isdigit():
            start = int(str(start) + step)
        elif "->" in step:
            old, new = step.split("->")
            start = int(str(start).replace(old, new))
        elif "*" in step:
            step = step.replace("*", "")
            start *= int(step)
        elif "/" in step:
            step = step.replace("/", "")
            start //= int(step)
        elif step == "oct":
            start = int(oct(start)[2:])
        elif step == "bksp":
            if len(str(start)) == 1:
                start = 0
            else:
                start = int(str(start)[:-1])
    return start


if __name__ == "__main__":
    from aoc_input import aoc_input

    instruction_set = aoc_input(2026, 5).strip().split()
    # instruction_set = "[9] [*9] [/2] [1->9] [oct] [bksp]".split()
    instruction_set = [
        instruction.replace("[", "").replace("]", "") for instruction in instruction_set
    ]
    all_instructions = get_all_instructions(instruction_set, 3)
    all_numbers = set()
    for instruction in all_instructions:
        all_numbers.add(parse_instruction(instruction))
    count = 0
    for number in all_numbers:
        count += number

    print(count)

    print(part2(instruction_set))
