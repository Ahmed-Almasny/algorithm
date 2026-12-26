from collections import deque


def is_bipartite(graph):
    colors = [-1] * len(graph)

    for start in range(len(graph)):
        if colors[start] != -1:
            continue

        colors[start] = 0
        queue = deque([start])

        while queue:
            node = queue.popleft()

            for neighbor in graph[node]:
                if colors[neighbor] == colors[node]:
                    return False

                if colors[neighbor] == -1:
                    colors[neighbor] = 1 - colors[node]
                    queue.append(neighbor)

    return True


graph = [
    [1, 3],
    [0, 2],
    [1, 3],
    [0, 2],
]

print(is_bipartite(graph))
