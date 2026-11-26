#!/usr/bin/env python3
"""Construct and verify both partitions for cubic graphs given in graph6 form."""

from argparse import ArgumentParser
from collections import defaultdict
from functools import lru_cache
from itertools import combinations
import sys


def edge(u, v):
    return min(u, v), max(u, v)


def neighbors(edges):
    adjacency = defaultdict(set)
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    return adjacency


def components(adjacency):
    remaining = set(adjacency)
    while remaining:
        start = min(remaining)
        remaining.remove(start)
        seen = {start}
        stack = [start]
        while stack:
            for v in adjacency[stack.pop()]:
                if v in remaining:
                    remaining.remove(v)
                    seen.add(v)
                    stack.append(v)
        yield seen


def walk_edges(adjacency, vertices):
    start = min(vertices, key=lambda v: (len(adjacency[v]), v))
    previous, current = None, start
    result = []
    while candidates := adjacency[current] - {previous}:
        successor = min(candidates)
        result.append(edge(current, successor))
        if successor == start:
            break
        previous, current = current, successor
    return result


def two_color(adjacency):
    colors = {}
    for members in components(adjacency):
        start = min(members)
        colors[start] = 0
        stack = [start]
        while stack:
            u = stack.pop()
            for v in adjacency[u]:
                if v not in colors:
                    colors[v] = 1 - colors[u]
                    stack.append(v)
                else:
                    assert colors[v] != colors[u]
    return colors


def match_cover(edges):
    adjacency = neighbors(edges)
    required = {v for v in adjacency if len(adjacency[v]) == 3}

    @lru_cache(maxsize=None)
    def find(available):
        needed = available & required
        if not needed:
            return ()
        u = min(needed, key=lambda v: len(adjacency[v] & available))
        for v in sorted(adjacency[u] & available):
            rest = find(available - {u, v})
            if rest is not None:
                return (edge(u, v),) + rest
        return None

    matching = find(frozenset(adjacency))
    assert matching is not None
    return set(matching)


def perfect_matchings(adjacency, available):
    if not available:
        yield set()
        return
    u = min(available, key=lambda v: len(adjacency[v] & available))
    for v in sorted(adjacency[u] & available):
        for rest in perfect_matchings(adjacency, available - {u, v}):
            yield {edge(u, v)} | rest


def cycles(edges):
    adjacency = neighbors(edges)
    for members in components(adjacency):
        if all(len(adjacency[v]) == 2 for v in members):
            yield walk_edges(adjacency, members)


def color_piece(edges, matching):
    factor = edges - matching
    special = {min(cycle) for cycle in cycles(factor) if len(cycle) % 2}
    marked = set(neighbors(special))
    labels = two_color(neighbors(special | {e for e in matching if set(e) <= marked}))

    first = neighbors(factor - special)
    coloring = {}
    for members in components(first):
        path = walk_edges(first, members)
        start_color = 0
        for index, pair in enumerate(path):
            for v in pair:
                if v in labels:
                    start_color = labels[v] ^ (index % 2)
                    break
        for index, pair in enumerate(path):
            coloring[pair] = start_color ^ (index % 2)
            for v in pair:
                assert v not in labels or coloring[pair] == labels[v]

    other = neighbors(matching | special)
    group = {v: min(members) for members in components(other) for v in members}
    constraints = {value: set() for value in group.values()}
    for color in (0, 1):
        mixed = matching | {e for e, assigned in coloring.items() if assigned == color}
        used = set()
        for cycle in cycles(mixed):
            variables = [group[u] for u, v in cycle if (u, v) in matching]
            assert len(variables) >= 2 and len(set(variables)) == len(variables)
            assert not used.intersection(variables)
            used.update(variables)
            for a, b in zip(variables[::2], variables[1::2]):
                constraints[a].add(b)
                constraints[b].add(a)

    chosen = two_color(constraints)
    coloring.update({e: 2 + chosen[group[e[0]]] for e in matching})
    coloring.update({e: 3 - chosen[group[e[0]]] for e in special})
    return coloring


def color_cubic(edges):
    bridges = {pair for pair in edges if not any(
        set(pair) <= part for part in components(neighbors(edges - {pair}))
    )}
    adjacency = neighbors(edges - bridges)
    for u, v in edges:
        adjacency[u]
        adjacency[v]
    parts = list(components(adjacency))
    part_of = {v: index for index, members in enumerate(parts) for v in members}
    local = []
    for members in parts:
        inside = {pair for pair in edges - bridges if set(pair) <= members}
        local.append(color_piece(inside, match_cover(inside)))

    tree = defaultdict(list)
    for u, v in bridges:
        tree[part_of[u]].append((u, v))
        tree[part_of[v]].append((v, u))

    seen = set()
    bridge_colors = {}
    for root in range(len(parts)):
        if root in seen:
            continue
        seen.add(root)
        stack = [root]
        while stack:
            parent = stack.pop()
            for u, v in tree[parent]:
                child = part_of[v]
                if child in seen:
                    continue
                seen.add(child)
                stack.append(child)
                parent_colors = {c for e, c in local[parent].items() if u in e}
                parent_colors.update(c for e, c in bridge_colors.items() if u in e)
                child_colors = {c for e, c in local[child].items() if v in e}
                target = min(set(range(4)) - parent_colors)
                source = min(set(range(4)) - child_colors)
                # These colours label the two diagonal pairs {0,1} and {2,3}.
                # XOR by any two-bit constant preserves the forbidden pairs.
                delta = source ^ target
                local[child] = {e: c ^ delta for e, c in local[child].items()}
                bridge_colors[edge(u, v)] = target

    return bridge_colors | {e: c for part in local for e, c in part.items()}


def check(edges, colors, odd=False):
    assert colors.keys() == edges
    for v, adj in neighbors(edges).items():
        assert len(adj) == 3
        assert len({colors[edge(v, u)] for u in adj}) == len(adj)
    partitions = (((0, 2), (1, 3)), ((0, 3), (1, 2)))
    minorities = []
    for partition in partitions:
        by_vertex = defaultdict(list)
        for pair in partition:
            forest = {e for e in edges if colors[e] in pair}
            adjacency = neighbors(forest)
            for members in components(adjacency):
                size = sum(len(adjacency[v]) for v in members) // 2
                assert size == len(members) - 1
                assert all(len(adjacency[v]) <= 2 for v in members)
                assert not odd or size % 2 == 1
            for v, adj in adjacency.items():
                if len(adj) == 1:
                    by_vertex[v].append(edge(v, next(iter(adj))))
        minorities.append(by_vertex)
    for v in neighbors(edges):
        assert len(minorities[0][v]) == len(minorities[1][v]) == 1
        assert minorities[0][v] != minorities[1][v]


def graph6(record):
    fields = [ord(c) - 63 for c in record.strip()]
    n = fields[0]
    assert 0 < n < 63 and len(fields) == 1 + (n * (n - 1) // 2 + 5) // 6
    pairs = ((u, v) for v in range(n) for u in range(v))
    return {pair for i, pair in enumerate(pairs) if fields[1 + i // 6] & (32 >> (i % 6))}


def examples():
    yield set(combinations(range(4), 2))
    yield {edge(i, (i + 1) % 5) for i in range(5)} | {
        edge(i + 5, (i + 2) % 5 + 5) for i in range(5)
    } | {(i, i + 5) for i in range(5)}
    # Three copies of K4 with one edge subdivided, joined by bridges to a hub.
    # This cubic graph has no perfect matching since all three bridges are forced.
    graph = set()
    for offset in (0, 5, 10):
        graph.update((a + offset, b + offset) for a, b in combinations(range(4), 2)
                     if (a, b) != (0, 1))
        graph.update({(offset, offset + 4), (offset + 1, offset + 4), (offset + 4, 15)})
    assert next(perfect_matchings(neighbors(graph), set(range(16))), None) is None
    yield graph


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--stdin", action="store_true", help="Read simple cubic graph6 records")
    args = parser.parse_args()
    graphs = (graph6(line) for line in sys.stdin if line.strip()) if args.stdin else examples()
    quantity = eligible = 0
    for edges in graphs:
        check(edges, color_cubic(edges))
        adjacency = neighbors(edges)
        for matching in perfect_matchings(adjacency, set(adjacency)):
            if all(len(cycle) % 2 == 0 for cycle in cycles(edges - matching)):
                check(edges, color_piece(edges, matching), odd=True)
                eligible += 1
                break
        quantity += 1
    print(f"Verified compatible partitions for {quantity} graphs and odd partitions for {eligible}.")


if __name__ == "__main__":
    main()
