from aoc_input import aoc_input

"""chati helped me with the zip(*all_intervals) to check all memebers of a column simultaniously"""


def find_instruction_code_len(barcode: str) -> int:

    for i in range(len(barcode) + 1):
        all_intervals = split_in_interval(barcode, i + 1)
        counter = 0

        for column in zip(*all_intervals):
            clean_column = set(column) - {"?"}
            if len(clean_column) > 1:
                break
            counter += 1
        if counter == i + 1:
            return i + 1
    return 0


"""not used"""


def replace_at_index(input: str, index: int, replace_with: str) -> str:
    return input[:index] + replace_with + input[index + 1 :]


"""to split a string in desired chunks of text. if the last chunk is not the same lenght as the others, it gets filled up with '?'"""


def split_in_interval(barcode: str, index: int) -> list[str]:
    start_index = 0
    distance = index
    all_intervals = []
    while index <= len(barcode) + distance - 1:
        all_intervals.append(barcode[start_index:index])
        start_index += distance
        index += distance
    last_interval_len = len(all_intervals[-1])
    if last_interval_len != distance:
        last_interval = all_intervals.pop() + ((distance - last_interval_len) * "?")
        all_intervals.append(last_interval)
    return all_intervals


"""Bruteforce for part 1"""


def find_subinstruction_length(barcode: str, min_subinstruction_size: int) -> int:
    subinstruction = barcode[0]
    for i in range(1, len(barcode[1:]) + 2):
        subinstruction_size = len(subinstruction)
        subslice = len(barcode) // subinstruction_size
        if (subinstruction * subslice) + subinstruction[
            : len(barcode) % len(subinstruction)
        ] == barcode:
            if min_subinstruction_size != 0:
                min_subinstruction_size = min(
                    len(subinstruction), min_subinstruction_size
                )
            if min_subinstruction_size == 0:
                min_subinstruction_size = len(subinstruction)
        subinstruction = barcode[0 : i + 1]
    return min_subinstruction_size


def get_permutations(barcode: str) -> list[str]:
    instruction_set = set([c for c in barcode.replace("?", "")])
    if len(instruction_set) == 0:
        return [str(barcode.replace("?", "a"))]
    if len(instruction_set) == 1:
        return [str(barcode.replace("?", instruction_set.pop()))]

    permutations = []

    backtrack(barcode, instruction_set, permutations)

    return permutations


def backtrack(barcode: str, instruction_set: set, permutations: list) -> None:
    if "?" not in barcode:
        permutations.append(barcode)
    for i, instruction in enumerate(barcode):
        if instruction == "?":
            for choice in instruction_set:
                barcode = barcode[:i] + choice + barcode[i + 1 :]
                backtrack(barcode, instruction_set, permutations)
                barcode = barcode[:i] + "?" + barcode[i + 1 :]


if __name__ == "__main__":
    #   barcodes = aoc_input(2026, 4).splitlines()
    #   # barcodes = [aoc_input(2026, 4).replace("\n", "")]
    #   test_input = "o??v???y"
    #   test_input2 = "o?o"
    #   all_permutations = []
    #   total = 0
    #   for code in barcodes:
    #       permutations = get_permutations(code)
    #       all_permutations.append(permutations)
    #       print(permutations)
    #   for permutations in all_permutations:
    #       min_size = 0
    #       for permutation in permutations:
    #           subinstruction_length = find_subinstruction_length(permutation, 0)
    #           if min_size == 0:
    #               min_size = subinstruction_length
    #           else:
    #               min_size = min(min_size, subinstruction_length)
    #       # print(min_size)
    #       total += min_size
    #   print(total)
    barcode = aoc_input(2026, 4).replace("\n", "")
    print(find_instruction_code_len(barcode))
    print(barcode[: find_instruction_code_len(barcode) - 1])
