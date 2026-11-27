"""Audit the affine incidence lemmas and the rational group bounds with exact arithmetic."""

from collections import Counter
from itertools import combinations_with_replacement
from math import factorial, isqrt


def span(vectors):
    result = {0}
    for vector in vectors:
        if vector not in result:
            result.update([x ^ vector for x in result])
    return frozenset(result)


def binary_flats(dimension):
    ambient = range(1 << dimension)
    spaces = {frozenset({0})}
    for vector in ambient:
        spaces.update([span((*space, vector)) for space in spaces])
    return sorted(
        {(frozenset(x ^ t for x in space), space) for space in spaces for t in ambient},
        key=lambda pair: tuple(sorted(pair[0])),
    )


def check_families(dimension, max_count):
    flats = binary_flats(dimension)
    totals = Counter()
    for count in range(1, max_count + 1):
        for family in combinations_with_replacement(flats, count):
            sites, directions = zip(*family)
            if any(sites[i].isdisjoint(sites[j]) for i in range(count) for j in range(i)):
                continue
            rank = len(span(v for space in directions for v in space)).bit_length() - 1
            defect = sum(len(space).bit_length() - 1 for space in directions) - rank
            if frozenset.intersection(*sites):
                bad = sum(any(i != j and len(space & other) > 1
                              for j, other in enumerate(directions))
                          for i, space in enumerate(directions))
                assert bad <= 2 * defect, (family, defect)
                totals["common"] += 1
            else:
                assert count <= defect + 2, (family, defect)
                totals["no common"] += 1
                if count == defect + 2:
                    totals["equality"] += 1
    return totals


def minkowski(b):
    result = 1
    for p in range(2, b + 2):
        if any(p % i == 0 for i in range(2, isqrt(p) + 1)):
            continue
        divisor = p - 1
        while divisor <= b:
            result *= p ** (b // divisor)
            divisor *= p
    return result


if __name__ == "__main__":
    for dimension, length in [(2, 6), (3, 4)]:
        totals = check_families(dimension, length)
        assert totals["common"] and totals["equality"]
        print(f"F_2^{dimension}, up to {length} flats: {dict(totals)}")
    assert [minkowski(b) for b in range(1, 9)] == [
        2, 24, 48, 5760, 11520, 2903040, 5806080, 1393459200
    ]
    assert all(factorial(2 * b) % minkowski(b) == 0 for b in range(65))
    print("Minkowski values agree through dimension 8 and divide (2b)! through 64.")
