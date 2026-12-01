from aoc_input import aoc_input

# with open("input1-1.txt", "r") as file:
#    a = file.read().splitlines()


def count_most(list):
    data = {}
    for element in list:
        if element in data:
            data[element] += 1
        else:
            data[element] = 1

    data_list = []
    for key, value in data.items():
        data_list.append((value, key))

    data_list = sorted(data_list, reverse=True)
    print(int(data_list[0][1]) * int(data_list[1][1]) * int(data_list[2][1]))

    print(int(data_list[-1][1]) * int(data_list[-2][1]) * int(data_list[-3][1]))


if __name__ == "__main__":
    a = aoc_input(2026, 1).splitlines()
    count_most(a)
