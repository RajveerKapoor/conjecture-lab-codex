"""Construct and test the exceptional even-leg exponent candidate for a primitive triple."""

from argparse import ArgumentParser
from math import gcd, lcm, prod


def factors(n):
    """Trial division suffices for reproducing the examples and audit."""
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        result[n] = 1
    return result


def multiply(z, w):
    x, y = z
    u, v = w
    return x * u - y * v, x * v + y * u


def power(z, n, modulus=None):
    result = (1, 0)
    while n:
        if n & 1:
            result = multiply(result, z)
            if modulus:
                result = tuple(t % modulus for t in result)
        z = multiply(z, z)
        if modulus:
            z = tuple(t % modulus for t in z)
        n //= 2
    return result


def gaussian_gcd(z, w):
    while w != (0, 0):
        x, y = multiply(z, (w[0], -w[1]))
        norm = w[0] ** 2 + w[1] ** 2
        q = tuple((2 * t + norm) // (2 * norm) for t in (x, y))
        qx, qy = multiply(q, w)
        z, w = w, (z[0] - qx, z[1] - qy)
    x, y = z
    return (abs(x), abs(y)) if x % 2 else (abs(y), abs(x))


def reduce_order(multiple, is_identity):
    for prime in factors(multiple):
        while multiple % prime == 0 and is_identity(multiple // prime):
            multiple //= prime
    return multiple


def alternate_root(a, b, c):
    if min(a, b, c) <= 0 or a % 2 != 1 or b % 2 or gcd(a, b) != 1 or a*a + b*b != c*c:
        raise ValueError("Expected a primitive Pythagorean triple with odd first leg")
    primes = factors(c)
    modulus = prod(primes)
    period = lcm(*(reduce_order(p - 1, lambda j: pow(a, j, p) == 1) for p in primes))
    if period % 2:
        return None
    mask = pow(a, period // 2, modulus)
    if mask == modulus - 1:
        if period % 4:
            return None
        mask = pow(a, period // 4, modulus) * a * pow(b, -1, modulus) % modulus
    if mask in (1, modulus - 1):
        return None
    assert mask * mask % modulus == 1
    positive = prod(p ** e for p, e in primes.items() if mask % p == 1)
    negative = c // positive
    # root equals -a/b on positive, +a/b on negative, modulo full prime powers.
    base = -a * pow(b, -1, c) % c
    root = (base + positive * ((-2 * base * pow(positive, -1, negative)) % negative)) % c
    eta = gaussian_gcd((c, 0), (-root, 1))
    assert sum(t*t for t in eta) == c
    return eta


def rotation_order(eta, p):
    u, v = eta
    norm_inverse = pow(u*u + v*v, -1, p)
    ratio = tuple(t * norm_inverse % p for t in multiply(eta, eta))
    bound = p - 1 if p % 4 == 1 else p + 1
    return reduce_order(bound, lambda j: power(ratio, j, p) == (1, 0))


def valuation(n, p):
    if n == 0:
        raise ValueError("valuation requires a nonzero integer")
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


def candidate(a, b, c):
    eta = alternate_root(a, b, c)
    if eta is None:
        return None
    primes = factors(a)
    orders = {p: rotation_order(eta, p) for p in primes}
    witness = max(orders, key=orders.get)
    largest = orders[witness]
    z = largest // 2
    if largest % 2 or z < 4 or any(2*z % r or z % r == 0 for r in orders.values()):
        return None
    y, remainder = divmod(valuation(eta[1], 2) + valuation(z, 2), valuation(b, 2))
    if remainder or y == 0:
        return None
    # At a maximal-rank prime the valuation of Re(eta^z) gives the half-exponent.
    real, imag = power(eta, z)
    x, remainder = divmod(valuation(real, witness), primes[witness])
    if remainder or x == 0:
        return None
    if abs(real) == a ** x and abs(imag) == b ** y:
        return 2*x, 2*y, z
    return None


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("a", type=int)
    parser.add_argument("b", type=int)
    parser.add_argument("c", type=int)
    args = parser.parse_args()
    extra = candidate(args.a, args.b, args.c)
    print("Solutions with even leg exponents:", [(2, 2, 2)] + ([extra] if extra else []))
