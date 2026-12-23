#!/usr/bin/env python3
"""Check dephasing from phase masks, diagonal dual bounds and complex amplitudes."""

from cmath import exp
from fractions import Fraction as Q
from math import cos, prod, sin, sqrt
from random import Random


def probabilities(n, q):
    return [q ** x.bit_count() * (1 - q) ** (n - x.bit_count())
            for x in range(2**n)]


def payoff(n, support):
    """Average the conjugated test projector over all underlying flip masks."""
    m = len(support)
    result = [[Q(0)] * m for _ in range(m)]
    for mask, probability in enumerate(probabilities(n, Q(1, 10))):
        signs = [(-1) ** ((x & mask).bit_count()) for x in support]
        for i in range(m):
            for j in range(m):
                result[i][j] += probability * signs[i] * signs[j] / m
    return result


def positive_definite(matrix):
    """Exact elimination with positive pivots for a real symmetric matrix."""
    while matrix:
        a = matrix[0][0]
        if a <= 0:
            return False
        matrix = [[v - row[0] * w / a for v, w in zip(row[1:], matrix[0][1:])]
                  for row in matrix[1:]]
    return True


def three_links():
    p = probabilities(3, Q(2, 5))
    target = Q("0.75275")
    pairs = [(x, x ^ 7) for x in range(8) if x.bit_count() <= 1]
    sectors = [tuple(x for x in range(8) if x.bit_count() % 2 == i)
               for i in (0, 1)]
    small = {y for _, y in pairs}
    s = sum(p[y] for y in small)
    assert s == Q("0.352")

    # LP: use a dual price per unit of smaller-side population and a
    # nonnegative multiplier on the excess yield J - target * P.
    price = Q(32, 15)
    multiplier = Q(800, 39)
    optimum = Q(1408, 1875)
    assert price * s == optimum
    masses = {sectors[1]: optimum / 8, sectors[0]: Q(0)}
    spent = [masses[sectors[x.bit_count() % 2]] / 4 for x in range(8)]
    for x, y in pairs:
        z = p[y] - spent[y]
        masses[x, y] = 2 * z
        spent[x] += z
        spent[y] += z
    assert all(0 <= t <= cap for t, cap in zip(spent, p))
    assert min(masses.values()) >= 0 and sum(masses.values()) == optimum
    total = Q(0)
    for block, mass in masses.items():
        f = sum(map(sum, payoff(3, block))) / len(block)
        cost = price * len(small.intersection(block)) / len(block)
        assert cost >= 1 + multiplier * (f - target)
        total += mass * f
    assert total == optimum * target

    # SDP: derive the polynomial for an unnormalized pair (r, 1).
    # Its larger root lies inside the rational interval below.
    lo, hi = Q("1.173"), Q("1.174")
    h_min, l_min = Q("0.718"), Q("0.800")
    for x, y in pairs:
        ((a, b), (c, d)) = payoff(3, (x, y))
        assert a == d == Q(1, 2) and b == c == Q("0.256")
        assert (a - target, b + c, d - target) == (
            -Q(1011, 4000), Q(2048, 4000), -Q(1011, 4000))
        assert 1011 * lo**2 - 2048 * lo + 1011 < 0
        assert 1011 * hi**2 - 2048 * hi + 1011 > 0
        assert hi**2 * p[y] <= p[x]
        # The pair slack is b times the rank-one matrix with rows
        # (1/r, -1), (-1, r), annihilating the proposed pair.
        assert h_min < a + b / hi and a + b / lo < target
        assert l_min < d + b * lo
    for block in sectors:
        slack = payoff(3, block)
        for i, x in enumerate(block):
            slack[i][i] -= l_min if x in small else h_min
        assert positive_definite([[-v for v in row] for row in slack])

    assert 1024**2 - 1011**2 == 26455
    r = (1024 + sqrt(26455)) / 1011
    print(f"Three links: noiselessly exact {optimum}, approximate {float(s)*(1+r*r):.10f}")


def four_links():
    p = probabilities(4, Q(1, 3))
    mass = overlap = budget = Q(0)
    # A common multiplier on accepted mass, plus nonnegative
    # surcharges only on exhausted string capacities.
    base = Q(1, 2) + Q(4, 5)**4 / 6
    for i in range(8):
        x, y = sorted([i, i ^ 15], key=p.__getitem__, reverse=True)
        r = {0: 3, 1: 2, 2: 1}[x.bit_count()]
        high, low = r*r*p[y], p[y]
        assert high <= p[x]
        ((a, b), (c, d)) = payoff(4, (x, y))
        h, l = a + b/r, d + c*r
        assert b == c > 0 and (h-a)*(l-d) == b*c
        assert min(h, l) >= base and (h-base)*(p[x]-high) == 0
        budget += (h-base)*p[x] + (l-base)*p[y]
        mass += high + low
        overlap += low * (a*r*r + (b+c)*r + d)
    assert mass == Q(74, 81)
    assert overlap == mass/2 + Q(4, 5)**4 * Q(31, 81)
    assert overlap == base*mass + budget
    print("Four links: exact mask average and diagonal bound agree")


def complex_trials():
    rng = Random(35172)
    tolerance = 1e-12
    for n in (3, 4):
        size = 2**n
        for _ in range(24):
            # Make the test ket from independent SU(2) columns.
            columns = []
            for _ in range(n):
                t = rng.uniform(0.05, 1.52)
                a, b = cos(t), sin(t)*exp(6j*rng.random())
                columns.append(((a, b), (-b.conjugate(), a)))
            ket = [sum(prod(u[j][(x >> i) & 1] for i, u in enumerate(columns))
                       for j in (0, 1)) / sqrt(2) for x in range(size)]
            pop = [abs(z)**2 for z in ket]
            assert abs(sum(pop)-1) < tolerance
            # A subnormalized input and a correlated diagonal unitary.
            psi = [rng.random()*exp(6j*rng.random())/sqrt(size) for _ in ket]
            phase = [exp(6j*rng.random()) for _ in ket]
            original = abs(sum(k.conjugate()*u*z for k, u, z in zip(ket, phase, psi)))**2
            blocks = []
            for x in range(size//2):
                y = x ^ (size-1)
                blocks.append(((x, y), min(pop[x], pop[y])))
            if n % 2:
                parity = int(pop[0] < pop[-1])
                support = [x for x in range(size) if x.bit_count() % 2 == parity]
                blocks.append((support, abs(pop[0]-pop[-1])))
            used = [0.0]*size
            split = 0.0
            for block, share in blocks:
                v = {x: psi[x]*ket[x].conjugate()*sqrt(share)/pop[x] for x in block}
                for x, z in v.items():
                    used[x] += abs(z)**2
                direct = abs(sum(phase[x]*v[x] for x in block))**2 / len(block)
                # Tr[(S R^T S) vv*] for the same physical phase unitary.
                trace = sum(phase[y]*phase[x].conjugate()*v[y]*v[x].conjugate()
                            for x in block for y in block) / len(block)
                assert abs(trace-direct) < tolerance
                split += direct
            assert max(abs(t-abs(z)**2) for t, z in zip(used, psi)) < tolerance
            assert split + tolerance >= original
    print("48 complex phase trials: population conservation and overlap bound verified")


if __name__ == "__main__":
    three_links()
    four_links()
    complex_trials()
