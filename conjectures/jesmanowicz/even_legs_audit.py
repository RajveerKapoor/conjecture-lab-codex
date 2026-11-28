"""Cross-check the CRT rule with exhaustive residues and the rank rule with exact powers."""

from math import gcd, isqrt, prod

from even_legs import alternate_root, candidate, factors, rotation_order, valuation


def normalize(signs):
    return tuple(x * signs[0] for x in signs)


def direct_alternatives(a, b, c):
    primes = tuple(factors(c))
    modulus = prod(primes)
    t = b * pow(a, -1, modulus) % modulus
    patterns = set()
    g = 1
    while True:
        for j in range(4):
            signs = g * pow(t, -j, modulus) % modulus
            if signs * signs % modulus == 1:
                patterns.add(normalize([1 if signs % p == 1 else -1 for p in primes]))
        g = a * g % modulus
        if g == 1:
            break
    patterns.remove((1,) * len(primes))
    roots = set()
    for u in range(1, isqrt(c) + 1, 2):
        v = isqrt(c - u*u)
        if v == 0 or u*u + v*v != c or gcd(u, v) != 1:
            continue
        pattern = normalize([1 if (b*u - a*v) % p == 0 else -1 for p in primes])
        if pattern in patterns:
            roots.add((u, v))
    assert len(roots) == len(patterns)
    return roots


def audit_roots():
    triples = alternatives = 0
    for m in range(2, 33):
        for n in range(1, m):
            if (m-n) % 2 == 0 or gcd(m, n) != 1:
                continue
            a, b, c = m*m-n*n, 2*m*n, m*m+n*n
            root = alternate_root(a, b, c)
            assert direct_alternatives(a, b, c) == ({root} if root else set())
            assert candidate(a, b, c) is None
            triples += 1
            alternatives += root is not None
    return triples, alternatives


def audit_powers():
    checks = 0
    for u, v, limit in [(1, 2, 21), (3, 2, 12), (1, 4, 12), (5, 2, 12)]:
        x, y = 1, 0
        powers = []
        for _ in range(2 * limit):
            x, y = u*x - v*y, v*x + u*y
            powers.append((x, y))
        for z in range(4, limit + 1):
            real, imag = powers[z-1]
            primes = factors(abs(real))
            ranks = []
            for p in primes:
                # Direct multiplication through exponent 2z, independent of order reduction.
                first = next(j for j, (_, yj) in enumerate(powers[:2*z], 1) if yj % p == 0)
                assert first == rotation_order((u, v), p)
                ranks.append(first)
            assert max(ranks) == 2*z
            assert valuation(imag, 2) == valuation(v, 2) + valuation(z, 2)
            if z >= 5:
                odd_primes = [q for q in factors(abs(imag)) if q != 2]
                odd_part = z >> valuation(z, 2)
                assert any((q - (1 if q % 4 == 1 else -1)) % odd_part == 0
                           for q in odd_primes)
                if z != 6:
                    assert max(rotation_order((u, v), q) for q in odd_primes) == z
            checks += 1
    return checks


if __name__ == "__main__":
    triples, alternatives = audit_roots()
    print(f"Verified the orientation rule on {triples} primitive triples, including {alternatives} alternative roots.")
    print(f"Recovered the index and checked the two-adic valuation on {audit_powers()} exact Gaussian powers.")
