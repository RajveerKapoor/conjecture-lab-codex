"""Close Ghorbani–Kamali prime ladders into prisms and Möbius ladders."""

from math import gcd

from ladder import prime_ladder, verify_ladder


def cyclic_columns(width):
    """List (odd, even) columns, cyclically compatible for every width >= 4."""
    if width < 4:
        raise ValueError("The cyclic construction starts at width four")
    columns = [pair if pair[0] % 2 else pair[::-1] for pair in prime_ladder(width)]
    if columns[0] == (1, 2):
        return columns

    limit = 2 * width
    if limit % 2310 == 0:
        last_pair, unit = columns[:2]
        assert last_pair == (limit - 1, limit) and unit == (1, 2)
        columns = columns[2:]
        columns[-2], columns[-1] = columns[-1], columns[-2]
        h = width
        anchor = (h - 2, h + 1) if h % 2 else (h - 1, h + 2)
        place = columns.index(anchor) + 1
        columns[place:place] = [last_pair, unit]
    elif limit % 210 == 114:
        columns[0], columns[1] = columns[1], columns[0]
    else:
        assert limit % 210 == 112
    return columns


def orient(columns):
    return [pair if i % 2 == 0 else pair[::-1] for i, pair in enumerate(columns)]


def verify_closed(width):
    rows = orient(cyclic_columns(width))
    verify_ladder(rows, width)
    left = rows[0]
    right = rows[-1]
    if width % 2:
        right = right[::-1]
    assert all(gcd(a, b) == 1 for a, b in zip(left, right)), (width, left, right)


if __name__ == "__main__":
    widths = set(range(4, 2501))
    for scale in (105 * 121, 210 * 121, 105 * 1331):
        widths.update(range(scale // 2 - 6, scale // 2 + 10))
    for t in (3, 4, 5, 10, 11, 12, 21, 22, 23, 24, 33, 44):
        widths.add(1155 * t)
    for n in sorted(widths):
        verify_closed(n)
    print(f"Verified the label set, all rungs, both rails and both closing edges at {len(widths)} widths")
