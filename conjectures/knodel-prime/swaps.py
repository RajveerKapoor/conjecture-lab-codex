"""Construct a labeling from disjoint swaps and check the original graph."""

from argparse import ArgumentParser
from math import gcd


def neighbor_product(position):
    x = 2 * position
    return (x - 5) * (x - 1) * (x + 1)


def prime_labeling(half_order):
    if half_order < 4:
        raise ValueError("The cubic Knödel graph requires at least eight vertices.")
    even = [2 * j for j in range(half_order + 1)]
    for divisible_by_three in (True, False):
        bad = [r for r in range(5, half_order + 1, 5)
               if (r % 3 == 0) == divisible_by_three]
        donors = [j for j in range(3, half_order + 1)
                  if j % 5 in (1, 4) and (j % 3 == 0) == divisible_by_three]
        products = {j: neighbor_product(j) for j in donors}
        rows = {}
        for r in bad:
            product_r = neighbor_product(r)
            rows[r] = [j for j in donors if gcd(r, products[j]) == 1
                       and gcd(j, product_r) == 1]
        used = set()
        for r in sorted(bad, key=lambda x: len(rows[x])):
            j = next((j for j in rows[r] if j not in used), None)
            if j is None:
                return None
            used.add(j)
            even[j], even[r] = even[r], even[j]
    # In the graph both sides use residues 0 through m-1.
    return [2 * i + 1 for i in range(half_order)], [even[-1], *even[1:-1]]


def verify(half_order, labeling):
    odd, even = labeling
    assert sorted(odd + even) == list(range(1, 2 * half_order + 1))
    for i, a in enumerate(odd):
        for step in (0, 1, 3):
            b = even[(i + step) % half_order]
            assert gcd(a, b) == 1, (i, step, a, b)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("half_orders", type=int, nargs="*",
                        default=[128, 240, 511, 1000, 2048, 5000])
    for m in parser.parse_args().half_orders:
        labeling = prime_labeling(m)
        if labeling is None:
            print(f"n={2*m}: greedy construction did not find a labeling")
        else:
            verify(m, labeling)
            print(f"n={2*m}: verified all {3*m} edges")
