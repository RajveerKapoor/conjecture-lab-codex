"""Independent finite checks of the roots, shortest generators and valuation recovery."""

from math import gcd, isqrt, prod

from all_parities import (
    Branch, branches, coefficient_valuation, exceptional_solution, first_generator,
    leg_exponents, shortest_vector, support_return,
)
from even_legs import factors, valuation


def direct_labels(a, b, c):
    subgroup = {1}
    todo = [1]
    while todo:
        h = todo.pop()
        for base in (a, b):
            g = h*base % c
            if g not in subgroup:
                subgroup.add(g)
                todo.append(g)
    labels = set()
    for eps in (0, 1):
        for tau in (0, 1):
            base = a**eps * b**tau
            d = prod(p for p, e in factors(base).items() if e % 2)
            square_part = isqrt(base // d)
            for g in subgroup:
                if (a**eps*g*g + b**tau) % c:
                    continue
                r = -a**eps * g * pow(square_part, -1, c) % c
                labels.add(Branch(eps, tau, d, min(r, c-r)))
    return labels


def direct_generators(modulus, root, d):
    found = set()
    for w in range(1, isqrt(modulus // (4*d)) + 1):
        remainder = modulus - 4*d*w*w
        u = isqrt(remainder)
        for sign in (-1, 1):
            if u*u == remainder and (sign*u + 2*root*w) % modulus == 0:
                found.add((sign*u, w))
    return found


def direct_power(eta, n, d):
    u, w = 1, 0
    a, b = eta
    for _ in range(n):
        u, w = u*a - 4*d*w*b, u*b + w*a
    return u, w


def main():
    triples = 0
    generator_checks = 0
    support_checks = 0
    recovered = 0
    canonical = 0
    parities = set()
    for m in range(2, 33):
        for n in range(1, m):
            if gcd(m, n) > 1 or (m-n) % 2 == 0:
                continue
            a, b, c = m*m-n*n, 2*m*n, m*m+n*n
            options = branches(a, b, c)
            assert len(options) == 2 and set(options) == direct_labels(a, b, c)
            r = -a * pow(b, -1, c) % c
            known = Branch(0, 0, 1, min(r, c-r))
            assert leg_exponents(a, b, c, known) == (2, (2, 2))
            other, = set(options) - {known}
            parities.add((other.odd_leg_parity, other.even_leg_parity))
            t = b * pow(a, -1, c) % c
            cycle = {1}
            value = a % c
            while value not in cycle:
                cycle.add(value)
                value = value*a % c
            subgroup = {h*pow(t, k, c) % c for h in cycle for k in range(4)}
            d = prod(p for p, e in factors(b).items() if e % 2)
            rho = (m-n)*pow(isqrt(b//d), -1, c) % c
            is_canonical = other == Branch(0, 1, d, min(rho, c-rho))
            assert is_canonical == (m-n in subgroup)
            phi = prod((p-1)*p**(e-1) for p,e in factors(c).items())
            odd_part = phi // (phi & -phi)
            assert is_canonical == (pow(m-n, odd_part, c) in {1,c-1,t,c-t})
            canonical += is_canonical
            assert exceptional_solution(a, b, c) is None
            primes = set(factors(a*b))
            for branch in options:
                d, root = branch.discriminant_part, branch.root
                # Check several successive ideal powers by coordinate enumeration.
                modulus = c
                while modulus <= 150000:
                    shortest = shortest_vector(modulus, root, d)
                    found = direct_generators(modulus, root, d)
                    assert (shortest[0]**2 + 4*d*shortest[1]**2 == modulus) == bool(found)
                    if found:
                        u, w = shortest
                        assert ((u, w) if w > 0 else (-u, -w)) in found
                    generator_checks += 1
                    root += modulus * (-((root*root+d)//modulus)*pow(2*root,-1,c) % c)
                    modulus *= c
                e, eta = first_generator(c, d, branch.root)
                j, _, index = support_return(c, branch, primes)
                q = prod(p for p in primes if d % p)
                # Iterate in the quotient ring without using local order bounds.
                u, w = 1, 0
                for i in range(1, index + 1):
                    u, w = (u*eta[0]-4*d*w*eta[1]) % q, (u*eta[1]+w*eta[0]) % q
                    if e*i % 2 == 0 and w == 0:
                        assert i == index and e*i == 2*j
                        break
                else:
                    raise AssertionError("No return at the predicted index")
                support_checks += 1
                if index <= 45:
                    u, w = direct_power(eta, index, d)
                    assert u*u + 4*d*w*w == c**(2*j)
                    for p in primes:
                        assert valuation(w, p) == coefficient_valuation(eta, index, d, p)
                    recovered += 1
            triples += 1
    assert len(parities) == 4
    # Check the valuation step used in the canonical branch directly, for odd z.
    for m in range(3, 24):
        for n in range(1, m):
            if gcd(m, n) != 1 or (m-n) % 2 == 0:
                continue
            a0, b = m-n, 2*m*n
            real, imag = 1, 0
            for z in range(1, 20):
                real, imag = a0*real - b*imag, real + a0*imag
                assert valuation(imag, 2) == valuation(z, 2)
                if z % 2:
                    for p in factors(a0):
                        assert valuation(real, p) == valuation(a0, p) + valuation(z, p)
    a, b, c = 2031911, 1401000, 2468089
    assert factors(c) == {13: 1, 189853: 1}
    assert pow(1033, 142389, c) == b*pow(a, -1, c) % c == 1146839
    assert exceptional_solution(a, b, c) is None
    # Genuine exceptional support pairs from Scott and Styer, including 3+10 and 3^7+10.
    for nu in range(3, 18, 2):
        small = 3*(3**(nu-1)-1)//8
        unchanged = (3**(nu+1)-1)//8
        total = small + unchanged
        d = prod(p for p, e in factors(small*unchanged).items() if e % 2)
        w = isqrt(small*unchanged//d)
        u = small-unchanged
        real, cubed = direct_power((u,w), 3, d)
        terms = {(total**3 - real)//2, (total**3 + real)//2}
        assert terms == {3**(2*nu)*small, unchanged}
        for p in factors(small*unchanged):
            if p != 3:
                assert valuation(w,p) == valuation(cubed,p)
        if nu == 3:
            assert (small, unchanged) == (3, 10) and valuation(cubed,3) > valuation(w,3)
    print(f"{triples} triples, {generator_checks} enumerated norm lattices, "
          f"{support_checks} direct support returns, {recovered} exact power checks, "
          f"all four alternative parities, eight published cubic-family instances, {canonical} subgroup exclusions")


if __name__ == "__main__":
    main()
