"""Check the witness directly from closed neighborhoods and vertex swaps."""

from itertools import combinations


NONNEIGHBORS = (
    (2, 4, 5, 8, 10),
    (3, 5, 8, 9),
    (0, 3, 4, 8, 11),
    (1, 2, 5, 9),
    (0, 2, 6, 7),
    (0, 1, 3, 6, 11),
    (4, 5, 10),
    (4, 8, 10),
    (0, 1, 2, 7),
    (1, 3, 11),
    (0, 6, 7, 11),
    (2, 5, 9, 10),
)

CYCLE = (
    (0, 1, 2),
    (0, 2, 4),
    (0, 2, 8),
    (2, 8, 9),
    (8, 9, 10),
    (5, 8, 10),
    (4, 5, 8),
    (3, 4, 5),
    (1, 3, 5),
    (1, 3, 9),
    (0, 1, 3),
    (0, 1, 11),
    (1, 7, 11),
    (1, 6, 7),
    (1, 2, 6),
)


def verify():
    vertices = set(range(len(NONNEIGHBORS)))
    for v, row in enumerate(NONNEIGHBORS):
        assert v not in row and len(set(row)) == len(row)
        assert set(row) <= vertices
        assert all(v in NONNEIGHBORS[u] for u in row)
    closed = [vertices.difference(row) for row in NONNEIGHBORS]
    assert sum(len(row) - 1 for row in closed) == 2 * 42

    def irredundant(selected):
        for v in selected:
            covered_by_others = set()
            for u in selected:
                if u != v:
                    covered_by_others.update(closed[u])
            if not closed[v].difference(covered_by_others):
                return False
        return True

    max_sets = set()
    for size in range(len(vertices) + 1):
        at_size = {
            selected
            for selected in combinations(sorted(vertices), size)
            if irredundant(selected)
        }
        if at_size:
            max_sets = at_size

    assert len(CYCLE) == len(set(CYCLE)) == 15
    assert max_sets == set(CYCLE)
    for (i, source), (j, target) in combinations(enumerate(CYCLE), 2):
        changed = set(source).symmetric_difference(target)
        adjacent = False
        if len(changed) == 2:
            old, new = changed
            adjacent = new in closed[old]
        assert adjacent == (j == i + 1 or (i == 0 and j == len(CYCLE) - 1))

    print("12 host vertices, 42 edges, 15 maximum irredundant triples, exactly C15.")


if __name__ == "__main__":
    verify()
