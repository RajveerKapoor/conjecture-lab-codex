"""Audit the character-space obstruction for Stanley switching reconstruction.

Use Python 3.10 or later. A binary integer represents a vector over F_2.
The only graph spectral test here counts the possible odd integer eigenvalues
coming from characters confined to small vertex orbits.
"""

from collections import Counter
from itertools import combinations_with_replacement, product


def orbit_dimensions(n):
    for eights in range(3):
        for singles in range(5):
            for fours in range(n // 4 + 1):
                rest = n - singles - 4 * fours - 8 * eights
                if rest < 0 or rest % 2:
                    continue
                dims = (0,) * singles + (1,) * (rest // 2) + (2,) * fours + (3,) * eights
                if sum(dims) >= n // 2 - 2:
                    yield dims


def block_maps(dimension, defect):
    # Images of two formal basis vectors in a block, up to a change of
    # coordinates in that block. Ignore the second vector in dimension one
    # of the domain. Each of the three rank-one kernels appears separately.
    if dimension == 0 or defect == 0:
        return [(0, 0)]
    if defect == 1:
        return [(0, 0), (1, 0)]
    maps = [(0, 0), (1, 0), (0, 1), (1, 1)]
    if dimension >= 2:
        maps.append((1, 2))
    return maps


def relation_spaces(dims, defect):
    choices = [
        combinations_with_replacement(block_maps(dim, defect), count)
        for dim, count in sorted(Counter(dims).items())
    ]
    for groups in product(*choices):
        maps = [entry for group in groups for entry in group]
        first = second = offset = 0
        for dim, (a, b) in zip(dims, maps):
            first |= a << offset
            second |= b << offset
            offset += dim
        kernel = {0, first, second, first ^ second}
        if len(kernel) == 2 ** defect:
            yield kernel


def character_families(dims, kernel):
    # Least representatives have zeros in the leading positions of a binary
    # echelon basis of the kernel. Their XOR therefore adds quotient vectors.
    directions = []
    offset = 0
    for dim in dims:
        space = frozenset(
            min((v << offset) ^ k for k in kernel) for v in range(2 ** dim)
        )
        if len(space) != 2 ** dim:
            return
        directions.append(space)
        offset += dim

    def extend(chosen):
        if len(chosen) == len(dims):
            yield chosen
            return
        direction = directions[len(chosen)]
        # Translate the first flat to its direction space. Each other flat
        # meets that first flat, which suffices to enumerate its translates.
        shifts = chosen[0] if chosen else (0,)
        seen = set()
        for shift in shifts:
            flat = frozenset(shift ^ v for v in direction)
            if flat in seen:
                continue
            seen.add(flat)
            if all(flat & previous for previous in chosen):
                yield from extend(chosen + (flat,))

    yield from extend(())


def audit(n):
    candidates = survivors = 0
    for dims in orbit_dimensions(n):
        max_defect = sum(dims) - (n // 2 - 2)
        for defect in range(max_defect + 1):
            for kernel in relation_spaces(dims, defect):
                for family in character_families(dims, kernel):
                    candidates += 1
                    count = Counter(char for flat in family for char in flat)
                    unique = [sum(count[char] == 1 for char in flat) for flat in family]
                    if all(
                        sum(u for u, flat in zip(unique, family) if 2 <= len(flat) <= size)
                        <= size
                        for size in (2, 4, 8)
                    ):
                        survivors += 1
    return candidates, survivors


if __name__ == "__main__":
    for n in (12, 16, 20):
        candidates, survivors = audit(n)
        print(f"n={n}: {candidates} normalized choices, {survivors} pass the private-character bounds")
        if n == 12:
            assert survivors > 0  # This obstruction alone does not cover order 12.
        else:
            assert survivors == 0
