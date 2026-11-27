"""Verify the two lattice boundary tables with integer linear arithmetic (z3-solver)."""

from itertools import product

from z3 import If, Ints, SolverFor, simplify, unsat


def minimum(a, b):
    return If(a <= b, a, b)


def maximum(a, b):
    return If(a >= b, a, b)


def threshold(diagonal_points, shift, level, cutoff):
    sx, sy = shift
    answer = cutoff
    for a, b in diagonal_points:
        a = a - (sx + sy)
        b = b - (sx - sy)
        first = maximum(0, (maximum(a, b) + level + 1) / 2)
        answer = If(minimum(a, b) >= level, minimum(answer, first), answer)
    return simplify(answer)


def verify_row(name, constraints, points, cutoff, expected):
    solver = SolverFor("QF_LIA")
    solver.add(*constraints)
    origin = (0, 0)
    start = threshold(points, origin, 1, cutoff)
    end = threshold(points, origin, 2, cutoff)
    values = [start, end]
    for shift in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        a, b, c = [threshold(points, shift, level, cutoff) for level in range(3)]
        values.append(simplify(minimum(b, start) - a + minimum(c, end) - start))
    for value, target in zip(values, expected, strict=True):
        solver.push()
        solver.add(value != target)
        result = solver.check()
        if result != unsat:
            raise AssertionError((name, result, solver.model() if str(result) == "sat" else ""))
        solver.pop()
    print(f"{name}: all six identities verified", flush=True)


def main():
    # In diagonal coordinates a lattice point is called (a,b).
    p, q = Ints("p q")
    rect = [(i * p, j * q) for i, j in [(0, 0), (0, 2), (2, 0), (2, 2), (1, 1)]]
    start = (q + 1) / 2
    verify_row("reflection", [p >= 3, q >= p + 2, p % 2 == 1, q % 2 == 1],
               rect, start + 1, [start, start + 1, 1, 1, 1, 1])

    s, t = Ints("s t")
    rotated = []
    for i, j in product(range(-1, 2), repeat=2):
        x, y = i*s + j*t, i*t - j*s
        rotated.append((x + y, x - y))
    start = (s + t + 1) / 2
    domain = [s >= 7, t >= 1, s > t, (s + t) % 2 == 1]
    for gap, condition, counts in [
        ("unit gap", s == t + 1, [2, 1, 1, 2]),
        ("larger gap", s >= t + 3, [1, 1, 1, 1]),
    ]:
        verify_row("rotation, " + gap, domain + [condition], rotated, start + 1,
                   [start, start + 1, *counts])


if __name__ == "__main__":
    main()
