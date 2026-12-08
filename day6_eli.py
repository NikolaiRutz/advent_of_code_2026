def prune_the_leaves(nodes: list[str]) -> list[str]:
    while True:
        nodes_and_degree = {}
        for node in nodes:
            left, right = node.split("-")
            right = right.split(",")
            if left in nodes_and_degree:
                nodes_and_degree[left] += len(right)
            else:
                nodes_and_degree[left] = len(right)

            for right_node in right:
                if right_node in nodes_and_degree:
                    nodes_and_degree[right_node] += 1
                else:
                    nodes_and_degree[right_node] = 1

        if len(nodes_and_degree) <= 2:
            return list(nodes_and_degree)

        leaves_to_prune = {
            node for node, degree in nodes_and_degree.items() if degree < 4
        }

        survivors = [node for node in nodes_and_degree if node not in leaves_to_prune]
        if len(survivors) <= 2 or not leaves_to_prune:
            return survivors

        new_nodes = []

        for node in nodes:
            left, right = node.split("-")
            if left not in leaves_to_prune:
                new_right = remove_all(right, leaves_to_prune)
                if len(new_right) > 0:
                    new_node = left + "-" + new_right
                    new_nodes.append(new_node)
        nodes = new_nodes


def remove_all(text: str, parts: list[str]) -> str:
    new_text = ""
    for part in text.split(","):
        if part not in parts:
            new_text += part + ","
    if len(new_text) == 0:
        return ""
    elif new_text[-1] == ",":
        return new_text[:-1]

    return new_text


if __name__ == "__main__":
    from aoc_input import aoc_input

    graph = aoc_input(2026, 6).splitlines()

    test_input = "7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3".splitlines()
    print(prune_the_leaves(graph))
