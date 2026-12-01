list = [57, 57, 55, 57, 76, 78, 57, 45, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]

# with open("input1-1.txt", "r") as file:
#    a = file.read().splitlines()

from aoc_input import aoc_input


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


a = aoc_input(2026, 1).splitlines()
count_most(a)
