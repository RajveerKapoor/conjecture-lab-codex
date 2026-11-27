"""Construct Ghorbani–Kamali prime ladders, arXiv:1610.08849v3, §§2.1–2.2."""

from math import gcd


def shifted_column(k):
    return (k % 5 == 2 and k % 7 == 6) or (k % 5 == 0 and k % 7 == 4)


def first_arm(k):
    return (
        k % 5 == 4
        or (k % 5 == 2 and k % 7 != 6)
        or (k % 7 == 4 and k % 5 not in (0, 3))
    )


def arms(limit):
    positive, negative = [], []
    for k in range(1, limit // 6 + 3):
        positive.append(6 * k - 3)
        negative.append(-(6 * k))
        if shifted_column(k):
            positive.append(6 * k - 5)
        if k > 1 and not shifted_column(k + 1):
            if first_arm(k):
                positive.append(6 * k + 1)
            else:
                negative.append(-(6 * k + 2))
    return (
        [x for x in reversed(negative) if -x <= limit]
        + [7]
        + [x for x in positive if x + 1 <= limit]
    )


def prime_ladder(width):
    """Return columns (upper, lower) of a prime labeling of the two-row grid."""
    if width < 1:
        raise ValueError("A ladder must have at least one column")
    if width <= 3:
        return [(i + 1, 2 * width - i) for i in range(width)]

    limit = 2 * width
    bases = arms(limit)
    edits = {}
    used_unit = False

    def replace(old, new):
        for x in old:
            assert x not in edits
            edits[x] = []
        edits[old[0]] = new

    def ordinary(x):
        return (x, x + 1)

    def bridge(m):
        nonlocal used_unit
        assert not used_unit
        used_unit = True
        return (1, 2) if m > 0 else (-2, -1)

    for m in (*range(105, limit, 210), *range(-210, -limit - 1, -210)):
        if m % 11 == 0:
            if -m == limit:
                replace([m], [ordinary(m), bridge(m)])
            else:
                replace([m - 2, m], [(m - 2, m + 1)])
            continue

        chain = []
        multiple = 11 * m
        while abs(multiple) < limit:
            chain.append((multiple, multiple - 1))
            multiple *= 11

        if not chain:
            if m > 0 and m + 11 > limit:
                if m + 7 <= limit:
                    replace([m], [ordinary(m), bridge(m)])
            else:
                replace([m + 6, m + 10], [(m + 6, m + 11), (m + 10, m + 7)])
        elif (m - 1) % 11:
            replace(
                [m, m + 6, m + 10],
                chain + [(m, m + 11), (m + 6, m + 1), (m + 10, m + 7)],
            )
        else:
            replace(
                [m - 2, m, m + 6, m + 10],
                [(m + 6, m - 1), (m, m + 11)]
                + chain[::-1]
                + [(m - 2, m + 1), (m + 10, m + 7)],
            )

    columns = []
    for x in bases:
        for a, b in edits.get(x, [ordinary(x)]):
            columns.append((a, b) if a > 0 else (-b, -a))
    if not used_unit:
        columns.insert(0, (1, 2))
    return [pair if i % 2 == 0 else pair[::-1] for i, pair in enumerate(columns)]


def verify_ladder(columns, width):
    labels = [value for pair in columns for value in pair]
    assert len(columns) == width and sorted(labels) == list(range(1, 2 * width + 1))
    for i, (a, b) in enumerate(columns):
        assert gcd(a, b) == 1, (width, i, a, b)
        if i:
            c, d = columns[i - 1]
            assert gcd(a, c) == gcd(b, d) == 1, (width, i, (a, b), (c, d))


if __name__ == "__main__":
    widths = list(range(1, 1251))
    for scale in (105, 210, 105 * 11, 210 * 11, 105 * 121, 210 * 121, 105 * 1331):
        widths.extend(range(scale // 2 - 7, scale // 2 + 10))
    for n in sorted(set(widths)):
        verify_ladder(prime_ladder(n), n)
    print(f"Verified every vertex and edge for {len(set(widths))} ladder widths")
