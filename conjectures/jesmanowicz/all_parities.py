"""Recover the one possible exceptional leg-exponent pair on a primitive triple."""

from argparse import ArgumentParser
from dataclasses import dataclass
from math import gcd, isqrt, lcm, prod

from even_legs import factors, reduce_order, valuation


@dataclass(frozen=True, order=True)
class Branch:
    odd_leg_parity: int
    even_leg_parity: int
    discriminant_part: int  # squarefree D with field Q(sqrt(-D))
    root: int  # sqrt(-D) modulo c, up to simultaneous conjugation


def branches(a, b, c):
    if min(a, b) <= 1 or a % 2 == 0 or b % 2 or gcd(a, b) != 1 or a*a + b*b != c*c:
        raise ValueError("Expected a primitive Pythagorean triple with odd first leg")
    phi = prod((p - 1) * p ** (e - 1) for p, e in factors(c).items())
    period = reduce_order(phi, lambda j: pow(a, j, c) == 1)
    t = b * pow(a, -1, c) % c
    step = period // gcd(period, 4)
    fourth_roots = {pow(a, i, c): i for i in range(0, period, step)}
    divisor = gcd(2, period)
    reduced_period = period // divisor
    inv = pow(2 // divisor, -1, reduced_period)
    found = set()
    for eps in (0, 1):
        for tau in (0, 1):
            base = a**eps * b**tau
            d = prod(p for p, exponent in factors(base).items() if exponent % 2)
            square_part = isqrt(base // d)
            for k in (0, 1):  # t^(k+2) differs only by the global sign
                i = fourth_roots.get(pow(t, tau + 2 - 2*k, c))
                if i is None or (i + tau - eps) % divisor:
                    continue
                j0 = (i + tau - eps) // divisor * inv % reduced_period
                for j in range(j0, period, reduced_period):
                    g = pow(a, j, c) * pow(t, k, c) % c
                    r = -a**eps * g * pow(square_part, -1, c) % c
                    found.add(Branch(eps, tau, d, min(r, c-r)))
    return sorted(found)


def shortest_vector(modulus, root, d):
    """Shortest (u,w) with u+2*root*w = 0 mod modulus, norm u²+4Dw²."""
    def dot(first, second):
        return first[0]*second[0] + 4*d*first[1]*second[1]

    first, second = (modulus, 0), (-2*root % modulus, 1)
    while True:
        if dot(second, second) < dot(first, first):
            first, second = second, first
        norm = dot(first, first)
        cross = dot(first, second)
        if 2*abs(cross) <= norm:
            return first
        multiple = (2*cross + norm) // (2*norm)
        second = (second[0] - multiple*first[0], second[1] - multiple*first[1])


def first_generator(c, d, root):
    """First oriented ideal power generated in Z[2 sqrt(-D)]."""
    inverse = pow(2*root, -1, c)
    modulus = c
    e = 1
    while True:
        u, w = shortest_vector(modulus, root, d)
        if u*u + 4*d*w*w == modulus:
            return e, (u, w)
        correction = -((root*root + d) // modulus) * inverse % c
        root += modulus * correction
        modulus *= c
        e += 1


def ring_power(eta, n, d, modulus):
    """Power in the basis (1, 2 sqrt(-D)), reduced at every step."""
    def multiply(left, right):
        u, v = left
        s, t = right
        return (u*s - 4*d*v*t) % modulus, (u*t + v*s) % modulus

    result = (1, 0)
    while n:
        if n % 2:
            result = multiply(result, eta)
        eta = multiply(eta, eta)
        n //= 2
    return result


def support_return(c, branch, primes):
    """Return j, eta, n with the first supported generator equal to eta^n."""
    d = branch.discriminant_part
    e, eta = first_generator(c, d, branch.root)
    multiplier = 1
    for p in primes:
        if d % p == 0:
            continue
        if p == 2:
            bound = 2
        else:
            residue = pow(-d, (p-1)//2, p)
            bound = p - (1 if residue == 1 else -1)
        rank = reduce_order(bound, lambda k: ring_power(eta, k, d, p)[1] == 0)
        multiplier = lcm(multiplier, rank)
    ideal_exponent = lcm(2, e*multiplier)
    return ideal_exponent // 2, eta, ideal_exponent // e


def coefficient_valuation(eta, n, d, p):
    modulus = p
    while True:
        coefficient = ring_power(eta, n, d, modulus)[1]
        if coefficient:
            return valuation(coefficient, p)
        modulus *= modulus


def leg_exponents(a, b, c, branch):
    odd_primes, even_primes = factors(a), factors(b)
    j, eta, n = support_return(c, branch, odd_primes.keys() | even_primes.keys())
    p = next((q for q in odd_primes if q != 3), 3)
    d = branch.discriminant_part
    exponents = []
    for q, multiplicity, parity in ((p, odd_primes[p], branch.odd_leg_parity),
                                     (2, even_primes[2], branch.even_leg_parity)):
        total = int(d % q == 0) + 2*coefficient_valuation(eta, n, d, q)
        exponent, remainder = divmod(total, multiplicity)
        if remainder or exponent < 1 or exponent % 2 != parity:
            return j, None
        exponents.append(exponent)
    return j, tuple(exponents)


def exceptional_solution(a, b, c):
    known = -a * pow(b, -1, c) % c
    ordinary = Branch(0, 0, 1, min(known, c-known))
    options = branches(a, b, c)
    assert len(options) == 2 and ordinary in options
    other, = (option for option in options if option != ordinary)
    # The canonical root of c-b=(m-n)^2 rules out this entire branch.
    if (other.odd_leg_parity, other.even_leg_parity) == (0, 1):
        square_part = isqrt(b // other.discriminant_part)
        root = isqrt(c-b) * pow(square_part, -1, c) % c
        if other.root == min(root, c-root):
            return None
    j, pair = leg_exponents(a, b, c, other)
    if pair is None or pair == (2, 2):
        return None
    x, y = pair
    if (pow(a, x, c) + pow(b, y, c)) % c:
        return None
    total = a**x + b**y
    for z in (j, 3*j):
        # Both sides of the bit-length bound are exact integer quantities.
        if z*(c.bit_length()-1) < total.bit_length() and c**z == total:
            return x, y, z
    return None


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    for name in ("a", "b", "c"):
        parser.add_argument(name, type=int)
    args = parser.parse_args()
    extra = exceptional_solution(args.a, args.b, args.c)
    print("Solutions:", [(2, 2, 2)] + ([extra] if extra else []))
