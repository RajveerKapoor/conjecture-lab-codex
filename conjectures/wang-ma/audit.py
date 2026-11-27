"""Compare distances and signed counts with BFS on the original Petersen graph."""

from collections import deque


def distances(graph, source):
    result = [-1] * len(graph)
    result[source] = 0
    queue = deque([source])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if result[v] == -1:
                result[v] = result[u] + 1
                queue.append(v)
    return result


def verify(n, k):
    graph = [[(i-1) % n, (i+1) % n, n+i] for i in range(n)]
    graph += [[n+(i-k) % n, n+(i+k) % n, i] for i in range(n)]
    # Rotations take any starting vertex to one of these two.
    for u in (0, n):
        du = distances(graph, u)
        for v in range(2*n):
            if du[v] == 2:
                dv = distances(graph, v)
                assert sum(a < b for a, b in zip(du, dv)) == sum(
                    b < a for a, b in zip(du, dv)), (n, k, u, v)
    if k*k % n not in (1, n-1):
        return
    quotient = [[(i+s) % n for s in (1, -1, k, -k)] for i in range(n)]
    h = distances(quotient, 0)
    f = [min(i, n-i, x+2) for i, x in enumerate(h)]
    outer, inner = distances(graph, 0), distances(graph, n)
    for i in range(n):
        assert outer[i] == f[i] and outer[n+i] == h[i]+1
        assert inner[n+i] == f[k*i % n] and inner[i] == h[i]+1


if __name__ == "__main__":
    cases = [(n, k) for n in range(3, 251) for k in range(1, (n+1)//2)
             if k*k % n in (1, n-1) or (n, k) == (10, 2)]
    for pair in cases:
        verify(*pair)
    print(f"Verified all mixed and same-layer distance-two pairs in {len(cases)} graphs.")
