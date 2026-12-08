test = [[1, 2], [3, 4], [5, 6]]

with open("input3-1.txt", encoding="utf-8") as file:
    input = [list(line.rstrip("\n")) for line in file]

print(input[1][0])

test2 = [
    ["#", ".", "#", "#", "#"],
    [".", "#", "#", ".", "#"],
    ["#", "#", ".", "#", "#"],
    [".", "#", ".", "#", "."],
    [".", "#", "#", ".", "#"],
]


test = [
    [
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
    ],
    [
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
    ],
    [
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
    ],
    [
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
    ],
    [
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
    ],
    [
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
    ],
    [
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
        "#",
    ],
]


def calc_tree_squares(input_list):
    dis = 1
    squares = 0

    for row in range(len(input_list)):
        for column in range(len(input_list[row])):
            if input_list[row][column] == "#":
                while row + dis <= len(input_list) and column + dis <= len(input_list):
                    # print(f"Outer Row: {row} Column: {column}")
                    # if (
                    #    input_list[row][column + dis] == "#"
                    #    and input_list[row + dis][column] == "#"
                    #    and input_list[row + dis][column + dis] == "#"
                    # ):
                    for x in range(1, dis):
                        if (
                            input_list[row + x][column + dis - x] == "#"
                            and input_list[row + dis - x][column + x] == "#"
                            and input_list[(row + dis) % len(input_list)][
                                (column + dis) % len(input_list)
                            ]
                            == "#"
                        ):
                            print(
                                f"in SQUARES: {squares} ¦ Column: {column} ¦ Row: {row} \n First: {row + x}¦{column + dis - x} Second: {row + dis -x}¦{column+x} Third: {row+dis}¦{column + x}"
                            )
                            squares += 1
                    # print(f"SQUARES: {squares} ¦ Column: {column} ¦ Row: {row}")
                    # squares += 1
                    dis += 1
                dis = 1
    return squares


print(calc_tree_squares(test))
