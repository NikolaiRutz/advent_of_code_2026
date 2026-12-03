from aoc_input import aoc_input


def find_squares(forest: list[str]) -> int:
    count = 0
    for x, line in enumerate(forest[:-1]):
        for y, plot in enumerate(line[:-1]):
            distance = 1
            if plot == "#":
                while x + distance < len(forest) and y + distance < len(forest[x]):
                    if (
                        forest[x + distance][y] == "#"
                        and forest[x][y + distance] == "#"
                        and forest[x + distance][y + distance] == "#"
                    ):
                        count += 1
                    distance += 1
    return count


"""
#...# (0,0) (0,4)
.....
.....
.....
#...# (4,0) (4,4)

.#... (0,1) 
....#       (1,4)
.....
#.... (3,0)
...#.       (4,3)

..#..       (0,3)
.....
#...# (2,0)         (2,4)
.....
..#..       (4,3)
"""


def find_rotated_squares(forest: list[str]) -> int:
    seen = set()
    count = 0
    for x, line in enumerate(forest):
        for y, plot in enumerate(line):
            if plot == "#":
                for i, iline in enumerate(forest):
                    for j, jplot in enumerate(iline):
                        if jplot == "#" and (i, j) != (x, y):
                            new_x1 = x + (j - y)
                            new_y1 = y - (i - x)
                            new_x2 = i + (j - y)
                            new_y2 = j - (i - x)

                            if (
                                0 <= new_x1 < len(forest)
                                and 0 <= new_x2 < len(forest)
                                and 0 <= new_y1 < len(forest[x])
                                and 0 <= new_y2 < len(forest[x])
                                and (new_x1, new_y1) != (x, y)
                                and (new_x1, new_y1) != (i, j)
                                and (new_x2, new_y2) != (x, y)
                                and (new_x2, new_y2) != (i, j)
                            ):
                                if (
                                    forest[new_x1][new_y1] == "#"
                                    and forest[new_x2][new_y2] == "#"
                                ):
                                    if (
                                        tuple(
                                            sorted(
                                                [
                                                    (x, y),
                                                    (i, j),
                                                    (new_x1, new_y1),
                                                    (new_x2, new_y2),
                                                ]
                                            )
                                        )
                                        not in seen
                                    ):
                                        count += 1
                                        seen.add(
                                            tuple(
                                                sorted(
                                                    [
                                                        (x, y),
                                                        (i, j),
                                                        (new_x1, new_y1),
                                                        (new_x2, new_y2),
                                                    ]
                                                )
                                            )
                                        )

                                        print(f"x: {x}, y: {y}")
                                        print(f"i: {i}, j: {j}")

                                        print(f"x1: {new_x1}, y1: {new_y1}")
                                        print(f"x2: {new_x2}, y2: {new_y2}\n")

    return count


if __name__ == "__main__":
    test_forest = "#...#\n.....\n.....\n.....\n#...#".splitlines()
    test_forest2 = (
        "#######\n#######\n#######\n#######\n#######\n#######\n#######".splitlines()
    )
    forest = aoc_input(2026, 3).splitlines()
    print(find_rotated_squares(forest=test_forest2))
    print(find_rotated_squares(forest=forest))
