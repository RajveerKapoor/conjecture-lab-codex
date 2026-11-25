"""Independently check sample graphs in the counterexample family."""

from collections import deque


def construct(s):
    block_count = 3 * s - 2
    block_size = 4 * s - 3
    blocks = [
        range(block_count + i * block_size, block_count + (i + 1) * block_size)
        for i in range(block_count)
    ]
    outgoing = []
    for i in range(block_count):
        outgoing.append([
            vertex
            for step in (1, 2, 3)
            for vertex in blocks[(i + step) % block_count]
        ])
    for i, block in enumerate(blocks):
        outgoing.extend([i] for _ in block)
    return outgoing


def check(s):
    outgoing = construct(s)
    order = len(outgoing)
    r = 6 * s - 4
    girth = order + 1
    for start, neighbors in enumerate(outgoing):
        assert neighbors and len(set(neighbors)) == len(neighbors)
        for neighbor in neighbors:
            assert start != neighbor and start not in outgoing[neighbor]
            assert len(neighbors) + len(outgoing[neighbor]) == 2 * r

        distances = {start: 0}
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            next_distance = distances[vertex] + 1
            for neighbor in outgoing[vertex]:
                if neighbor == start:
                    girth = min(girth, next_distance)
                if neighbor not in distances:
                    distances[neighbor] = next_distance
                    queue.append(neighbor)
        assert len(distances) == order

    bound = (order + r - 1) // r
    assert girth == 2 * s and bound == 2 * s - 1
    print(f"s={s} n={order} r={r} girth={girth} conjectured bound={bound}")


if __name__ == "__main__":
    for s in range(2, 9):
        check(s)
