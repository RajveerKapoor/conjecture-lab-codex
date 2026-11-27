"""Construct the optimal odd-prism labeling and check its finite residue proof."""

from math import gcd
from closed_ladders import cyclic_columns, orient


def exceptional_column(columns, largest):
    if largest % 3:
        i = columns.index((3, 4))
        a = columns[i - 1]
        b = columns[(i + 1) % len(columns)]
        assert {a, b} == {(9, 10), (7, 8)}
        return i, a == (9, 10)

    assert columns[0] == (1, 2)
    a, b = columns[-1], columns[1]
    if gcd(largest, a[0] * b[1]) == 1:
        return 0, True
    assert gcd(largest, b[0] * a[1]) == 1
    return 0, False


def nonbipartite_columns(width):
    if width == 3:
        return [(1, 5), (2, 7), (3, 4)]
    columns = cyclic_columns(width)
    largest = 2 * width + 1
    i, forward = exceptional_column(columns, largest)
    # Traverse from B to A along the long path and finish at column X.
    step = 1 if forward else -1
    sequence = [columns[(i + j * step) % width] for j in range(1, width + 1)]
    sequence[-1] = (sequence[-1][0], largest)
    return orient(sequence)


def verify(width):
    rows = nonbipartite_columns(width)
    labels = [v for pair in rows for v in pair]
    assert len(set(labels)) == 2 * width and min(labels) == 1 and max(labels) == 2 * width + 1
    for i, (a, b) in enumerate(rows):
        c, d = rows[i - 1]
        if i == 0 and width % 2 == 0:
            c, d = d, c
        assert gcd(a, b) == gcd(a, c) == gcd(b, d) == 1


def audit_residues():
    checked = set()
    for width in range(4, 1365):
        largest = 2 * width + 1
        if largest % 3:
            continue
        columns = cyclic_columns(width)
        assert columns[0] == (1, 2)
        a, b = columns[-1], columns[1]
        offsets = tuple(largest - x for x in a + b)
        assert all(1 <= d <= 8 for d in offsets)
        assert gcd(largest, a[0] * b[1]) == 1 or gcd(largest, a[1] * b[0]) == 1
        if 2 * width >= 420:
            checked.add((2 * width) % 2310)
    assert checked == set(range(2, 2310, 6))
    return len(checked)


if __name__ == "__main__":
    print(f"Checked {audit_residues()} boundary residue classes")
    for n in range(3, 2501):
        verify(n)
    print("Checked every edge for all widths from 3 through 2500")
