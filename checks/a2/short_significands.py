"""Complete A2-F11 certificate for three- and four-digit denominator heads."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from math import gcd, isqrt

from sympy import divisors, factorint


def valuation(n, prime):
    depth = 0
    while n % prime == 0:
        depth += 1
        n //= prime
    return depth


@dataclass(frozen=True)
class Head:
    width: int
    B: int
    r: int
    u: int
    v: int
    R2: int
    R5: int
    r0: int
    W: int
    Q: int
    supports: tuple[tuple[int, int], ...]
    caps: tuple[tuple[int, Fraction], ...]


def heads(width):
    scale = 10**width
    for B in (1, 2):
        for r in range(scale // 10, scale):
            if r % 10 == 0:
                continue
            x = Fraction(r, scale)
            if 1 / (x * (2 * B + x)) - 1 / (100 * x**2) <= 1:
                continue
            u, v = valuation(r, 2), valuation(r, 5)
            Q = B * scale + r
            q2, q5 = valuation(Q, 2), valuation(Q, 5)
            r0, W = r // (2**u * 5**v), Q // (2**q2 * 5**q5)
            common = [1]
            for p, power in factorint(r0).items():
                if p % 4 == 1:
                    common.extend(c * p**power for c in list(common))
            supports = tuple((cm, cq) for cm in common for cq in divisors(W))
            values = range(1, 9) if B == 1 else (5, 7, 9, 11, 13)
            caps = tuple(
                (
                    A,
                    (A + 1) ** 2 / (B + x) ** 2
                    - Fraction(A, B) ** 2
                    - 1 / (100 * x**2),
                )
                for A in values
            )
            yield Head(width, B, r, u, v, q2 - u, q5 - v, r0, W, Q, supports, caps)


def root_mod_2_24(cm, d):
    root = 0
    assert (cm + d) % 8 == 0
    for depth in range(3, 24):
        modulus = 1 << (depth + 1)
        if (cm + d * pow(25, root, modulus)) % modulus:
            root += 1 << (depth - 3)
        assert (cm + d * pow(25, root, modulus)) % modulus == 0
    return root


def verify_tail_bound(head, count):
    h = head
    assert h.u - (h.B - 1) - h.width - 2 <= 18
    assert max(2 * h.R2 - 4, 2 * h.R5 - 3, 4 - 2 * h.R2, 2) <= 18
    assert Fraction(5, 2) ** 19 >= 11 * h.r0 * Fraction(5) ** (-2 * h.R5)
    tail_floor = Fraction(1, 2) if h.B == 1 else Fraction(5, 6)
    for cm, cq in h.supports:
        d = h.W // cq
        if (cm + d) % 8 == 0:
            count["plus supports"] += 1
            root = root_mod_2_24(cm, d)
            high = (root,) if 10 <= root < 10**6 else ()
            assert 30 - h.R5 >= 24
            for E in (*range(1, 10), *high):
                m = 3 * E - h.R5
                if m > 18:
                    count["plus high exponent rows"] += 1
                    precision = min(m, 64)
                    modulus = 1 << precision
                    assert (cm + d * pow(25, E, modulus)) % modulus
        z, remainder = divmod(h.R2 + 1 - h.R5, 3)
        if remainder:
            continue
        ratio = Fraction(2) ** (h.u + z) * 5**h.v * cm * cq
        j = 0
        while ratio >= 1:
            ratio /= 10
            j -= 1
        while ratio < Fraction(1, 10):
            ratio *= 10
            j += 1
        if ratio <= tail_floor:
            continue
        allowed_A = sum(1 / ratio**2 < cap for _, cap in h.caps)
        if not allowed_A:
            continue
        count["double minus rays"] += allowed_A
        first_E = max(1, h.R5 + 2 * z + 1, 3 - z, h.R5, (4 - j + h.R5) // 2)
        assert 3 * (first_E - 1) - h.R5 <= 18
        assert cm * d % 8 != 7 or cm * d % 5 not in (1, 4)


def binary_depths(head, m):
    h = head
    e = h.B - 1
    cases = set()
    if m <= h.u - e - h.width - 2:
        cases.add(e + h.width + m)
    if h.B == 2 and h.u == 0 and m == 3:
        cases.add(1)
    for D in range(2, h.R2):
        if m <= 2 * D - 2:
            cases.add(h.u + D)
    D, remainder = divmod(m + h.R2 + 1, 3)
    if remainder == 0 and D >= 2 and D + 1 > h.R2:
        cases.add(h.u + D)
    D = m + h.R2 - 1
    if D >= 2 and D + 1 > h.R2:
        cases.add(h.u + D)
    return sorted(cases)


def five_excesses(head, m):
    h = head
    cases = {E for E in range(1, h.R5) if m <= 2 * E - 1}
    E, remainder = divmod(m + h.R5, 3)
    if remainder == 0 and E >= 1 and E + 1 > h.R5:
        cases.add(E)
    if m + h.R5 >= 1 and Fraction(5, 2) ** m < 11 * h.r0 * Fraction(5) ** (-2 * h.R5):
        cases.add(m + h.R5)
    return sorted(cases)


def gap_valuations_allowed(h, t, m, gextra, E, cm, cq, b, QU):
    f, g = t + h.u, t + gextra
    U = 10**m
    if valuation(QU + b, 2) != max(f, g) or valuation(QU + b, 5) != t + h.v + E:
        return False
    if m <= 6 and (f > g or g > f >= h.B - 1 + h.width + t):
        return False
    if E + 1 > h.R5 and m + h.R5 == E:
        left, first = 2 * E, m + 1
        second = valuation(QU + 2 * b, 5) - (t + h.v + E)
        if left == first and second < left:
            return False
        if left != first and second != min(left, first):
            return False
    if g > f and gextra != 1 and g - f + 1 > h.R2:
        D = g - f
        delta2 = m + h.R2 - D
        if E + 1 > h.R5 and m + h.R5 == 3 * E:
            d = h.W // cq
            if delta2 == 1:
                left, first = 2 * D - 1, m + 1
                second = 1 + valuation(cm + d * 25**E, 2)
                if left == first and second <= left:
                    return False
                if left != first and second != min(left, first):
                    return False
            else:
                e0, remainder = divmod(h.R2 + 1 - h.R5, 3)
                assert remainder == 0
                first_E = max(1, h.R5 + 2 * e0 + 1, 3 - e0, h.R5)
                bad_unit = cm * d % 8 != 7 or cm * d % 5 not in (1, 4)
                if E >= first_E and t >= 3 and bad_unit:
                    return False
    assert U // 2 < b < U
    return True


def denominator_rows(h):
    for m in range(3, 19):
        U = 10**m
        for gextra in binary_depths(h, m):
            for E in five_excesses(h, m):
                for cm, cq in h.supports:
                    b0 = 2**gextra * 5 ** (h.v + E) * cm * cq
                    t, b = 1, 10 * b0
                    while b < U:
                        tail_allowed = 2 * b > U if h.B == 1 else 6 * b > 5 * U
                        special_allowed = gextra != 1 or t == 1
                        QU = h.Q * 10**t * U
                        if (
                            tail_allowed
                            and special_allowed
                            and h.width + t >= 5
                            and gap_valuations_allowed(
                                h, t, m, gextra, E, cm, cq, b, QU
                            )
                        ):
                            As = tuple(
                                A for A, cap in h.caps if Fraction(U, b) ** 2 < cap
                            )
                            if As:
                                yield t, m, b, b0, As
                        t, b = t + 1, b * 10


INERT = tuple(p for p in range(3, 264, 4) if all(p % q for q in range(2, isqrt(p) + 1)))


def denominator_norm_allowed(h, m, b0):
    Q0 = (99 * h.r**2 - 2 * h.B * 10**h.width * h.r) * 10**m - 2 * h.Q * b0
    # U=10^m has binary odd unit 1 mod 4 and is a unit at every tested inert prime.
    if Q0 <= 0 or (Q0 >> valuation(Q0, 2)) % 4 != 1:
        return False
    return all(valuation(Q0, p) % 2 == 0 for p in INERT)


def check_numerators(h, A, t, m, b):
    T, U, M = 10 ** (h.width + t), 10**m, h.r * 10**t
    beta = (h.B * T + M) * U + b
    K, J = h.B * M, beta**2 - b**2
    p2 = (10 * K * U) ** 2 - J * h.B**2
    p1 = 20 * (K * U) ** 2 * A * T
    p0 = (K * U * A * T) ** 2 - J * (A * M) ** 2
    # Exact CRT wheel. Each stage contains every residue giving a square at all
    # moduli so far. The remaining evaluations use an integer square root.
    wheel = [0]
    period = 1
    for modulus in (64, 125, 7, 11, 13, 17, 19):
        squares = {n * n % modulus for n in range(modulus)}
        allowed = [
            n for n in range(modulus) if ((p2 * n + p1) * n + p0) % modulus in squares
        ]
        inverse = pow(period, -1, modulus)
        wheel = [
            x + period * ((y - x) * inverse % modulus) for x in wheel for y in allowed
        ]
        period *= modulus
        if not wheel or period >= T // 10:
            break
    tested = 0
    for residue in wheel:
        minimum = T // 100
        first = minimum + (residue - minimum) % period
        for N in range(first, T // 10, period):
            if gcd(N, M) != 1:
                continue
            tested += 1
            P = (p2 * N + p1) * N + p0
            if P < 0:
                continue
            Y = isqrt(P)
            if Y * Y != P:
                continue
            for sign in (-1, 1):
                a, remainder = divmod(
                    b * (b * K * U * (A * T + 10 * N) + sign * beta * Y), K * J
                )
                if remainder or not U <= a < 10 * U or gcd(a, b) != 1:
                    continue
                alpha = U * (A * T + 10 * N) + a
                assert alpha**2 * (K * b) ** 2 == beta**2 * (
                    (A * M * b) ** 2 + (h.B * N * b) ** 2 + (K * a) ** 2
                )
                raise AssertionError((A, h.B, N, M, a, b))
    return tested


def run(width):
    count = Counter()
    for head in heads(width):
        count["heads"] += 1
        verify_tail_bound(head, count)
        for t, m, b, b0, As in denominator_rows(head):
            count["geometric denominator rows"] += 1
            if not denominator_norm_allowed(head, m, b0):
                continue
            count["denominator rows after norm"] += 1
            count["leading numerator rows"] += len(As)
            for A in As:
                count["original numerator trials"] += check_numerators(head, A, t, m, b)
    print(f"{width}-digit heads: {dict(count)}; 0 exact lifts")
    return count


if __name__ == "__main__":
    assert run(3) == {
        "heads": 339,
        "plus supports": 357,
        "plus high exponent rows": 1283,
        "double minus rays": 17,
        "geometric denominator rows": 3,
    }
    assert run(4) == {
        "heads": 3396,
        "plus supports": 5240,
        "plus high exponent rows": 18563,
        "double minus rays": 131,
        "geometric denominator rows": 107,
        "denominator rows after norm": 42,
        "leading numerator rows": 116,
        "original numerator trials": 2024303,
    }
