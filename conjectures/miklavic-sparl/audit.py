"""Check mixed diametral pairs using BFS in the original cubic graphs."""

from collections import deque


def distances(graph, source):
    result = [-1] * len(graph)
    queue = deque([source])
    result[source] = 0
    while queue:
        vertex = queue.popleft()
        for neighbor in graph[vertex]:
            if result[neighbor] == -1:
                result[neighbor] = result[vertex] + 1
                queue.append(neighbor)
    return result


def audit(n, k):
    graph = [[] for _ in range(2 * n)]

    def connect(a, b):
        graph[a].append(b)
        graph[b].append(a)

    for i in range(n):
        connect(i, (i + 1) % n)
        connect(i + n, (i + k) % n + n)
        connect(i, i + n)

    # Simultaneous rotations act transitively on each layer.
    outer = distances(graph, 0)
    inner = distances(graph, n)
    diameter = max(max(outer), max(inner))
    mixed_maximum = max(outer[n:])
    is_exception = (n, k) in {(5, 2), (7, 2), (7, 3)} or (
        n >= 12 and n % 4 == 0 and k == n // 2 - 1
    )
    assert (mixed_maximum == diameter) == is_exception, (n, k, diameter)

    circulant = [[(i + step) % n for step in (1, -1, k, -k)] for i in range(n)]
    contracted = distances(circulant, 0)
    d = max(contracted)
    assert outer[n:] == [h + 1 for h in contracted], (n, k)
    assert diameter in (d + 1, d + 2), (n, k)
    return d, is_exception


if __name__ == "__main__":
    # A radius-nine ball in the square grid contains 181 integer points.
    limit = 1 + 2 * 9 * (9 + 1)
    total = small_diameter = mixed = 0
    for n in range(5, limit + 1):
        for k in range(2, (n - 1) // 2 + 1):
            d, is_exception = audit(n, k)
            total += 1
            small_diameter += d <= 9
            mixed += is_exception
    print(f"Verified {total} graphs through n={limit}, with {small_diameter} "
          f"of contracted diameter at most nine and {mixed} having a mixed diametral pair.")
