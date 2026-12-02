from aoc_input import aoc_input


def calc_distance(sequence: dict, programm: str, starting_position: str = "r") -> int:
    current_position = starting_position
    distance = 0

    for next_position in programm:
        steps = sequence[next_position] - sequence[current_position]
        if steps <= 0:
            steps += len(sequence)
        distance += steps
        current_position = next_position

    return distance


def arrange_programm(
    sequence: dict, programm: str, starting_position: str = "r"
) -> str:
    starting_color_prefix = programm.count(starting_position) * starting_position
    programm = "".join(
        sorted(
            programm.replace(starting_position, ""),
            key=lambda color: sequence[color],
            reverse=True,
        ),
    )

    return starting_color_prefix + programm


if __name__ == "__main__":
    SEQUENCE = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
    input = aoc_input(2026, 2).splitlines()[0]
    test_input = "vrvbvg"
    print(calc_distance(sequence=SEQUENCE, programm=input))
    print(
        calc_distance(
            sequence=SEQUENCE,
            programm=arrange_programm(sequence=SEQUENCE, programm=input),
        )
    )
