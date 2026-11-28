"""Exact audits for A2-G25 on the r=24 decimal ray.

Covers:
1. E=13 Gaussian descent, primality certificates, and rank-1 genus failure mod 1069
   across all 16 oriented representations.
2. Symbolic verification of the B_377 and B_6 quaternion algebra lifts, norm forms,
   and Groebner ideal identities.
3. Full audit of all 480 constant templates in ray24_lift_constants.csv (norms,
   2/5 valuations, 3/17 quadratic characters, 2-adic Hilbert symbol leaving 240 rows).
4. Shared-sigma_G period-432 local admissibility check (20 templates per compatible
   quartic-reciprocity triple) and E=3 shared-sigma_G local witness.
5. Exact E=3 global unbounded positive coprime integer solution witness (failing only
   the archimedean upper bound), ruling out purely algebraic/local closures.
6. Independent fixed-determinant positive-definite Gram matrix M = e Q^T Q scan for
   E=3..100 and B_377 lattice LLL successive minima verification.
"""

from collections import Counter, defaultdict
from csv import DictReader
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

from gmpy2 import gcdext, invert, mpz
from gmpy2 import isqrt as gmpy_isqrt
from sympy import QQ, Rational, expand, factorint, groebner, legendre_symbol, symbols

CSV_PATH = Path(__file__).with_name("ray24_lift_constants.csv")

# Exact PARI qfbsolve(Qfb(10106,-27505,2394), 74400000, 1)[2] coordinates for E=3.
E3_ORBIT2_A0 = -127231548661474749580067916473921022783861896483131931599226692474322907861467730344007825203064179398368508738894318568401162255006822942517133005852417929928654249927827369985639254098542678749288088863554193743095798876650774647538080230368759699115660816094468478320899799959646466278126468876350797266164037906599613743813829684482026629766836180582067286727848355973933172715861752337195829189500921310400869232669582447860753877243121097421392590720886081608495265971474031688482925523593051942185011245889388255661119514279738933761664624395145478186061227706903242217171147097788163083699857088358828829289948918539012021278297002377937836145120915384126154314836506216185963931109116366417064062176514492582938
E3_ORBIT2_B0 = -1413434047234348787867572487643471750755479095028137729035461975834916391329531266134928567516073359227741383955237501937739172963032380985395723375846885446865696671955725582803718766650994293770975274095765397814773902270491087138588893416756850138668271808683056867399930318991874418105011623561918791342600700786346784034802485246264878572344352127133698464074751708764836836059077940542186655473018119839607733385057369312790100260631054156455524432919065325233924565278746153961400100461543093022483661849537898574030749540710293387254298016657084917539820956211161255847342090753159401313767493667303133643572770426476578945787589789864921395780359235957805296799069199284584906077442319740438155069406014123317917


def trial_prime(value: int) -> bool:
    return value >= 2 and all(value % d for d in range(2, isqrt(value) + 1))


def gaussian_mul(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    a, b = left
    c, d = right
    return a * c - b * d, a * d + b * c


def gaussian_pow_mod(
    base: tuple[int, int], exponent: int, modulus: int
) -> tuple[int, int]:
    result = (1, 0)
    while exponent:
        if exponent & 1:
            result = (
                (result[0] * base[0] - result[1] * base[1]) % modulus,
                (result[0] * base[1] + result[1] * base[0]) % modulus,
            )
        base = (
            (base[0] * base[0] - base[1] * base[1]) % modulus,
            (2 * base[0] * base[1]) % modulus,
        )
        exponent >>= 1
    return result


def check_e13_gaussian_genus() -> None:
    """Certify E=13 exclusion via rank-1 genus test mod 1069 on all 16 sigmas."""
    certified = {1069, 2777, 22549, 26734063}
    assert all(map(trial_prime, certified))
    for p, q in (
        (3528896317, 26734063),
        (1504050899268571, 3528896317),
        (1303127747737081137253, 1504050899268571),
    ):
        assert q in certified and q * q > p and (p - 1) % q == 0
        assert pow(2, p - 1, p) == 1 and gcd(pow(2, (p - 1) // q, p) - 1, p) == 1
        certified.add(p)

    z = 10**13
    g_primes = [(44, 29), (150, 7), (28865132657, 21677911902)]
    norms = [a * a + b * b for a, b in g_primes]
    assert all(p in certified for p in norms)
    assert prod(norms) == 816 * z * z - 31
    p = 1069
    assert (2639 * (z // 2) ** 2 - 31) % p == 0
    c_mod = 744 * pow(5, -1, p) % p
    h_val = 25 * z // 2
    reps = set()
    for signs in product((-1, 1), repeat=len(g_primes)):
        a, b = 1, 0
        for (u, v), sgn in zip(g_primes, signs, strict=True):
            a, b = gaussian_mul((a, b), (u, sgn * v))
        if a % 2:
            a, b = -b, a
        for unit in (-1, 1):
            re, im = unit * a, unit * b
            assert re % 2 == 0 and im % 2 == 1
            assert re * re + im * im == 816 * z * z - 31
            coeff = (h_val + re) % p or (h_val - re) % p
            assert coeff and pow(c_mod * coeff, (p - 1) // 2, p) == p - 1
            reps.add((re, im))
    assert len(reps) == 16


def check_quaternion_identities() -> None:
    """Verify symbolic B_377, B_6, and Groebner simultaneous norm identities."""
    a, a_bar, b, b_bar, m, n, d_sym = symbols("a a_bar b b_bar m n d")
    x0, x1 = m * a + 51 * n * b, n * a + m * b
    y0, y1 = a_bar, -b_bar
    det = x0 * y1 - x1 * y0
    quad = n * (a * a_bar + 51 * b * b_bar) + m * (a * b_bar + a_bar * b)
    assert expand(det + quad) == 0
    completed = n * (
        (a + m * b / n) * (a_bar + m * b_bar / n) - (m**2 - 51 * n**2) * b * b_bar / n**2
    )
    assert expand(completed - quad) == 0
    assert (
        expand(
            (x0 * y0 - 51 * x1 * y1 + d_sym * (x1 * y0 - x0 * y1))
            - (x0 * y0 - 51 * x1 * y1 + d_sym * (x0 * y1 - x1 * y0))
            + 2 * d_sym * det
        )
        == 0
    )

    a_rat = Rational(2639, 4)
    s, z, k, x_sym, d_plus = symbols("s z k X d_plus")
    delta, delta_bar = x_sym - s * k, x_sym + s * k
    assert (
        expand(a_rat * k + d_plus * z - a_rat * delta_bar / (2 * s) - (d_plus * z - a_rat * delta / (2 * s)))
        == 0
    )
    assert factorint(2639) == {7: 1, 13: 1, 29: 1}
    assert {p: legendre_symbol(-31, p) for p in (7, 13, 29)} == {7: 1, 13: -1, 29: -1}
    assert (2639 * pow(4, -1, 31)) % 31 == 1

    # B_6 Groebner ideal checks.
    ga, x_g, k_g, b_g, i_g, ell, s_g = symbols("ga X k b i ell S")
    v_g = ga + i_g * x_g
    v_bar = ga - i_g * x_g
    ell_bar = 62 - ell
    ideal = groebner(
        [i_g**2 + 1, b_g**2 - 31, v_g * v_bar - s_g * k_g**2, ell * ell_bar + 31 * s_g],
        s_g,
        ga,
        x_g,
        k_g,
        b_g,
        ell,
        i_g,
        domain=QQ,
    )
    recip = b_g / 31
    num = v_g + ell * k_g * recip
    assert ideal.reduce(expand(num * (v_g + ell_bar * k_g * recip) - 2 * v_g * (i_g * x_g + b_g * k_g)))[1] == 0
    assert (
        ideal.reduce(
            expand(num * (v_bar - ell * k_g * recip) + 2 * ell * k_g * (i_g * x_g + b_g * k_g) * recip)
        )[1]
        == 0
    )
    t_m = ((62 - ell) * v_g + ell * v_bar) / 62
    assert ideal.reduce(expand(ell_bar * (v_g**2 - ell**2 * k_g**2 / 31) - 62 * v_g * t_m))[1] == 0

    alpha, beta, lam, eta, s_q, r_q = symbols("alpha beta lam eta s_q r_q")
    a_k = alpha + beta * s_q
    a_conj = alpha - beta * s_q
    f_side = lam + eta * r_q
    f_conj = lam - eta * r_q
    lin_fac = i_g * a_k + f_side
    coeff_ideal = groebner(
        [i_g**2 + 1, s_q**2 + 31, r_q**2 - 51, f_side * f_conj + a_k * a_conj],
        lam,
        alpha,
        beta,
        eta,
        r_q,
        s_q,
        i_g,
    )
    assert coeff_ideal.reduce(expand(lin_fac * (i_g * a_k + f_conj) - 2 * i_g * a_k * (lam + i_g * alpha)))[1] == 0
    assert (
        coeff_ideal.reduce(
            expand(lin_fac * (-i_g * a_k + f_conj) * s_q - 2 * a_k * (-31 * beta - i_g * s_q * r_q * eta))
        )[1]
        == 0
    )


def valuation(n: int, prime: int) -> int:
    exponent = 0
    while n % prime == 0:
        n //= prime
        exponent += 1
    return exponent


def val_unit(value: Fraction, prime: int, unit_modulus: int) -> tuple[int, int]:
    num_ord = valuation(value.numerator, prime)
    den_ord = valuation(value.denominator, prime)
    num = value.numerator // prime**num_ord
    den = value.denominator // prime**den_ord
    return num_ord - den_ord, (num * pow(den, -1, unit_modulus)) % unit_modulus


def check_template_table_and_shared_sigma() -> None:
    """Verify all 480 rows in CSV, 240 admitted rows, period-432 quartic reciprocity, and E=3 local."""
    x2 = 0
    for n in range(1, 128):
        if (2 * x2 * x2 + x2 + 4) % (1 << (n + 1)):
            x2 += 1 << n
    s_2 = 1 + 4 * x2
    assert (s_2 * s_2 + 31) % (1 << 128) == 0

    s_5 = 2
    for n in range(1, 120):
        step = 5**n
        s_5 = next(
            s_5 + j * step for j in range(5) if ((s_5 + j * step) ** 2 + 31) % (5 * step) == 0
        )
    assert (s_5 * s_5 + 31) % 5**120 == 0

    with CSV_PATH.open() as f:
        rows = list(DictReader(f))
    assert len(rows) == 480

    all_counts: Counter[tuple[int, int, int]] = Counter()
    admitted: list[dict[str, str]] = []
    admitted_counts: Counter[tuple[int, int, int]] = Counter()
    for row in rows:
        r, high2, high5, a_val, b_val = (
            int(row[k]) for k in ("r", "high2", "high5", "a", "b")
        )
        f0, f1, t0, t1 = (Fraction(row[k]) for k in ("f0", "f1", "t0", "t1"))
        n_t = t0 * t0 + 31 * t1 * t1
        n_f = f0 * f0 - 51 * f1 * f1
        assert f0 > 0 and n_f > 0
        assert n_f == Fraction(4, 2639) * 2 ** (r + 3) * 5**r * n_t
        d_flag = int(r > 0)
        assert (n_t.numerator * pow(n_t.denominator, -1, 3)) % 3 == 1
        assert (
            pow((n_t.numerator * pow(n_t.denominator, -1, 17)) % 17, 8, 17)
            == (-1) ** r % 17
        )

        s = -s_2 if high2 else s_2
        v_minus, _ = val_unit(t0 - t1 * s, 2, 4)
        v_plus, _ = val_unit(t0 + t1 * s, 2, 4)
        assert min(v_minus + 1, v_plus + r) >= 0 and v_minus + 1 + v_plus + r == b_val

        s = s_5 if high5 else -s_5
        v_p5, _ = val_unit(t0 + t1 * s, 5, 5)
        v_m5, _ = val_unit(t0 - t1 * s, 5, 5)
        assert min(v_p5 + r, v_m5) >= 0 and v_p5 + r + v_m5 == a_val + 2 * d_flag

        s = -s_2 if high2 else s_2
        exp2, unit2 = val_unit(2 * s * (t0 - t1 * s) * (-1) ** r, 2, 4)
        kind = (r, high2, high5)
        all_counts[kind] += 1
        if (exp2 + (unit2 - 1) // 2) % 2 == 0:
            admitted_counts[kind] += 1
            admitted.append(row)

    assert len(admitted) == 240
    assert all(admitted_counts[k] == 20 and all_counts[k] == 40 for k in all_counts)

    # Shared sigma_G period-432 check across all 432 classes.
    def k_mul(a: tuple[int, int], b: tuple[int, int], p: int) -> tuple[int, int]:
        return (a[0] * b[0] - 31 * a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p

    def k_pow(a: tuple[int, int], exp: int, p: int) -> tuple[int, int]:
        out = (1, 0)
        while exp:
            if exp & 1:
                out = k_mul(out, a, p)
            a = k_mul(a, a, p)
            exp >>= 1
        return out

    def char(val: int, p: int) -> int:
        return 0 if val % p == 0 else (1 if pow(val % p, (p - 1) // 2, p) == 1 else -1)

    def res(val: str, p: int) -> int:
        frac = Fraction(val)
        return (frac.numerator * pow(frac.denominator, -1, p)) % p

    def norm_data(row: dict[str, str], exp: int, p: int) -> tuple[int, tuple[int, int]]:
        t = (res(row["t0"], p), res(row["t1"], p))
        m2, m5 = (2 * exp - 3) // 3, (2 * exp) // 3
        p2 = (pow(2, -1, p), (1 if int(row["high2"]) else -1) * pow(2, -1, p))
        p5 = (1, 2 if int(row["high5"]) else -2)
        gam = k_mul(k_pow(p2, m2, p), k_pow(p5, m5, p), p)
        return res(row["f0"], p), k_mul(t, k_pow(gam, p * p - 2, p), p)

    def conic_pts(exp: int) -> list[tuple[int, int, int, int, int]]:
        z_mod = pow(10, exp, 17)
        h_mod, c_mod = 4 * z_mod, 6 * z_mod * z_mod
        d_mod = (3 + z_mod * z_mod) % 17
        pts = []
        for k in range(17):
            l_val = (k + 7 * z_mod) % 17
            if not l_val:
                continue
            for x in range(17):
                if (x * x - d_mod * k * k - 2 * h_mod * c_mod * k + c_mod * c_mod) % 17:
                    continue
                plus = char(c_mod - h_mod * k + 4 * x, 17)
                minus = char(c_mod - h_mod * k - 4 * x, 17)
                pts.append((k, x, l_val, plus, minus))
        return pts

    def alts(
        exp: int, row: dict[str, str], pts: list[tuple[int, int, int, int, int]]
    ) -> tuple[int, set[int], int]:
        f_val, t_val = norm_data(row, exp, 3)
        x_prod = k_mul(k_pow(t_val, 2, 3), (0, 1), 3)
        assert x_prod[1] == 0 and x_prod[0]
        x3 = (x_prod[0] * pow(2 * f_val, -1, 3)) % 3
        f_val, t_val = norm_data(row, exp, 17)
        allowed = set()
        for k, x, l_val, c_plus, c_minus in pts:
            beta = k_mul(t_val, (x, -k), 17)
            if k_pow(beta, 9, 17) != (f_val * l_val % 17, 0):
                continue
            allowed.add(c_plus if c_plus else -c_minus)
        f31 = (res(row["f0"], 31) + 12 * res(row["f1"], 31)) % 31
        return x3, allowed, char(f31, 31)

    by_res: dict[int, list[dict[str, str]]] = defaultdict(list)
    for row in admitted:
        by_res[int(row["r"])].append(row)
    phases = {(1, -1, -1): 20, (1, 1, 1): 20, (2, -1, 1): 20, (2, 1, -1): 20}
    for exp in range(3, 435):
        pts = conic_pts(exp)
        dist: Counter[tuple[int, int, int]] = Counter()
        for row in by_res[(2 * exp) % 3]:
            k3, allowed, k31 = alts(exp, row, pts)
            for k17 in allowed:
                dist[(k3, k17, k31)] += 1
        assert dict(dist) == phases

    # E=3 local shared-sigma_G witness.
    m0, n0 = 7712, 27505
    z3 = 1000
    s_3 = 816 * z3 * z3 - 31
    assert m0 * m0 + n0 * n0 == s_3
    assert 89 * 7412921 == 2639 * (z3 // 2) ** 2 - 31
    for p_fac in (89, 7412921):
        assert trial_prime(p_fac)
        diag = ((25 * z3 // 2 + m0) % p_fac) or ((25 * z3 // 2 - m0) % p_fac)
        assert char((744 * z3 * z3 // 5) * diag, p_fac) == 1
    assert gaussian_pow_mod((3, 1), 240, 31) == (30, 0)
    s_inv = pow(s_3, -1, 31)
    ratio = (
        (3 * z3 * m0 * s_inv + z3 * n0 * s_inv) % 31,
        (z3 * m0 * s_inv - 3 * z3 * n0 * s_inv) % 31,
    )
    chi31 = gaussian_pow_mod(ratio, 16, 31)
    assert chi31 in ((1, 0), (30, 0))
    assert char(m0 * n0 % 3, 3) * char(m0 + 4 * n0, 17) * (1 if chi31[0] == 1 else -1) == 1


def check_e3_global_unbounded_witness() -> None:
    """Verify exact positive coprime global integer solution at E=3 failing only k < 174z/31."""
    z = 1000
    m_block = 12 * z * z // 5
    b_block = 4 * z * z * z // 5
    a0, b0 = E3_ORBIT2_A0, E3_ORBIT2_B0
    m_sig, n_sig = 7712, 27505
    k = a0 * a0 + b0 * b0
    # Verify Q_sigma(a0, b0) = C = 744 * z^2 / 5.
    h = 25 * z // 2
    c_val = 744 * z * z // 5
    assert (h + m_sig) * a0 * a0 - 2 * n_sig * a0 * b0 + (h - m_sig) * b0 * b0 == c_val

    x_val = -(m_sig * (2 * a0 * b0) + n_sig * (a0 * a0 - b0 * b0))
    assert (x_val + 30 * z * k) % 31 == 0
    n_num = (x_val + 30 * z * k) // 31
    l_val = 120 * z**3 + 60 * n_num * z - (1 + 31 * z * z // 2) * k
    assert l_val % 93 == 0
    a_num = l_val // 93

    assert n_num > 0 and a_num > 0 and k > 0 and x_val > 0
    assert gcd(n_num, m_block) == 1 and gcd(a_num, b_block) == 1 and gcd(k, 310) == 1
    assert 31 * n_num * n_num - 60 * z * n_num * k + (1 + 31 * z * z // 4) * k * k - 120 * z**3 * k + 17856 * z**4 // 25 == 0

    # Original word/sphere equations with H = 3a + z^2 * k / 2.
    h_rad = 3 * a_num + z * z * k // 2
    alpha = (20 * z**2 + 10 * n_num) * z**3 + a_num
    beta = (10 * z**2 + m_block) * z**3 + b_block
    q_rad = 3 * b_block
    assert beta * h_rad == q_rad * alpha
    assert h_rad * h_rad * m_block * m_block == (2 * q_rad * m_block) ** 2 + (q_rad * n_num) ** 2 + (3 * a_num * m_block) ** 2

    # Note: fails only the archimedean upper window (log10(k) == 1440 > 3).
    assert k > 6 * z and gcd(x_val, (62 - 2639 * z * z // 4) * k - 3720 * z**3) == 1


def check_gram_matrix_and_b377_minima() -> None:
    """Verify fixed-determinant Gram matrix M=e Q^T Q scan (E=3..100) and B_377 LLL minima."""
    # Fixed-determinant positive-definite Gram matrix scan for E=3..100.
    scales = (2000, 400, 20)

    def dot2(u: tuple[int, int], v: tuple[int, int]) -> int:
        return u[0] * v[0] + u[1] * v[1]

    def dot3(u: tuple[int, int, int], v: tuple[int, int, int]) -> int:
        return u[0] * v[0] + u[1] * v[1] + u[2] * v[2]

    def plus3(u: tuple[int, int, int], v: tuple[int, int, int]) -> tuple[int, int, int]:
        return u[0] + v[0], u[1] + v[1], u[2] + v[2]

    def times3(c: int, u: tuple[int, int, int]) -> tuple[int, int, int]:
        return c * u[0], c * u[1], c * u[2]

    def gauss(u, v, inner):
        uu, uv, vv = inner(u, u), inner(u, v), inner(v, v)
        while True:
            if vv < uu:
                u, v = v, u
                uu, vv = vv, uu
            mult = (2 * uv + uu) // (2 * uu)
            if not mult:
                return u, v, uu, vv
            v = tuple(b - mult * a for a, b in zip(u, v, strict=True))
            vv += mult * (mult * uu - 2 * uv)
            uv -= mult * uu

    def cf_basis(a: int, b: int, limit: int) -> tuple[tuple[int, int], tuple[int, int]]:
        swapped = abs(a) < abs(b)
        if swapped:
            a, b = b, a
        if a < 0:
            a, b = -a, -b
        left, right = (mpz(1), mpz(0)), (mpz(0), mpz(1))
        while a:
            q, rem = divmod(b, a)
            cand = (left[0] + q * right[0], left[1] + q * right[1])
            if cand[0] > limit:
                cnt = (limit - left[0]) // right[0]
                left = (left[0] + cnt * right[0], left[1] + cnt * right[1])
                break
            left, right = right, cand
            b, a = a, rem
        return (right[::-1], left[::-1]) if swapped else (right, left)

    def plane_basis(a: int, b: int, c: int, target: int):
        if not a and not b:
            if target % c:
                return None
            return (mpz(0), mpz(0), target // c), (mpz(1), mpz(0), mpz(0)), (mpz(0), mpz(1), mpz(0))
        g, x, y = gcdext(a, b)
        h = gcd(g, c)
        if target % h:
            return None
        modulus = g // h
        k0 = 0 if modulus == 1 else ((target // h) * invert(c // h, modulus)) % modulus
        lhs = (target - c * k0) // g
        return (x * lhs, y * lhs, k0), (b // g, -a // g, mpz(0)), (-x * (c // h), -y * (c // h), modulus)

    def kmul(p: tuple[int, int], q: tuple[int, int]) -> tuple[int, int]:
        return (p[0] * q[0] - 31 * p[1] * q[1]) // 2, (p[0] * q[1] + p[1] * q[0]) // 2

    def kpow(v: tuple[int, int], n: int) -> tuple[int, int]:
        out = (mpz(2), mpz(0))
        while n:
            if n & 1:
                out = kmul(out, v)
            n >>= 1
            v = kmul(v, v)
        return out

    checked_rays = 0
    checked_matrices = 0
    for exp in range(3, 101):
        z = mpz(10) ** exp
        scale = scales[exp % 3]
        det = (2 * scale * 744 // 5) ** 2
        for sign2, sign5 in product((-1, 1), repeat=2):
            a, b = kmul(
                kpow((mpz(1), mpz(sign2)), (4 * exp - 6) // 6),
                kpow((mpz(2), mpz(4 * sign5)), (4 * exp - 2) // 6),
            )
            p_norm = a * a + 31 * b * b

            def inner(u, v, a=a, b=b, z=z):
                cu = (a * u[0] + 31 * b * u[1], z * (a * u[1] - b * u[0]))
                cv = (a * v[0] + 31 * b * v[1], z * (a * v[1] - b * v[0]))
                return 696 * cu[0] * cv[0] + 930000 * cu[1] * cv[1]

            u, v = cf_basis(a, b, gmpy_isqrt(z))
            if scale * inner(u, u) < 31 * p_norm * z:
                continue
            u, v, nu, nv = gauss(u, v, inner)
            t1, t2 = scale * nu // (31 * p_norm * z), scale * nv // (31 * p_norm * z)
            if not t1 or t1 * t2 < det:
                continue
            checked_rays += 1
            sgn = u[0] * v[1] - u[1] * v[0]
            assert abs(sgn) == 1
            r_vec, s_vec = (sgn * v[1], -sgn * v[0]), (-sgn * u[1], sgn * u[0])
            f_val, g_val = dot2(r_vec, (a, b)), dot2(s_vec, (a, b))
            num, den = 2639 * z * z, 4 * p_norm
            div_g = gcd(num, den)
            num, den = num // div_g, den // div_g

            def c_form(rr, ss, i_val, j_val, den=den, num=num):
                return den * (31 * rr[0] * ss[0] + rr[1] * ss[1]) - num * i_val * j_val

            coeffs = (
                c_form(r_vec, r_vec, f_val, f_val),
                2 * c_form(r_vec, s_vec, f_val, g_val),
                c_form(s_vec, s_vec, g_val, g_val),
            )
            rhs = 2 * scale * 3720 * z * den
            pts = plane_basis(*coeffs, rhs)
            if pts is None:
                continue
            pt0, pu, pv = pts
            pu, pv, puu, pvv = gauss(pu, pv, dot3)
            puv = dot3(pu, pv)
            disc = puu * pvv - puv * puv
            t0 = gmpy_isqrt(t1 * t2 - det)
            lo, hi = (1, -t0, 1), (t1, t0, t2)
            c1 = plus3(times3(pvv, pu), times3(-puv, pv))
            c2 = plus3(times3(puu, pv), times3(-puv, pu))

            def interval(vec, lo=lo, hi=hi, pt0=pt0, disc=disc):
                s_lo = sum(vv * (l_b if vv >= 0 else h_b) for vv, l_b, h_b in zip(vec, lo, hi, strict=True)) - dot3(vec, pt0)
                s_hi = sum(vv * (h_b if vv >= 0 else l_b) for vv, l_b, h_b in zip(vec, lo, hi, strict=True)) - dot3(vec, pt0)
                return -(-s_lo // disc), s_hi // disc

            low1, high1 = interval(c1)
            low2, high2 = interval(c2)
            if high2 - low2 < high1 - low1:
                pu, pv = pv, pu
                low1, high1, low2, high2 = low2, high2, low1, high1
            if high2 < low2:
                continue
            lead = pv[0] * pv[2] - pv[1] * pv[1]
            for i_idx in range(int(low1), int(high1) + 1):
                base = plus3(pt0, times3(i_idx, pu))
                b_pol = base[0] * pv[2] + base[2] * pv[0] - 2 * base[1] * pv[1]
                c_pol = base[0] * base[2] - base[1] * base[1] - det
                if lead:
                    d_pol = b_pol * b_pol - 4 * lead * c_pol
                    if d_pol < 0:
                        continue
                    rt = gmpy_isqrt(d_pol)
                    if rt * rt != d_pol:
                        continue
                    roots_j = {t // (2 * lead) for t in (-b_pol - rt, -b_pol + rt) if t % (2 * lead) == 0}
                elif b_pol and c_pol % b_pol == 0:
                    roots_j = {-c_pol // b_pol}
                else:
                    roots_j = ()
                for j_idx in roots_j:
                    if not (low2 <= j_idx <= high2):
                        continue
                    m_val, n_val, p_val = plus3(base, times3(j_idx, pv))
                    if not all(l_b <= v <= h_b for l_b, v, h_b in zip(lo, (m_val, n_val, p_val), hi, strict=True)):
                        continue
                    checked_matrices += 1
                    eval_q = m_val * f_val * f_val + 2 * n_val * f_val * g_val + p_val * g_val * g_val
                    k_cand, rem = divmod(eval_q * z * z, 2 * scale * p_norm)
                    if rem or not (5 * z < k_cand and 31 * k_cand < 174 * z) or gcd(k_cand, 310) != 1:
                        continue
                    rr, ss = (r_vec[0], s_vec[0]), (r_vec[1], s_vec[1])
                    x11 = m_val * rr[0] * rr[0] + 2 * n_val * rr[0] * rr[1] + p_val * rr[1] * rr[1]
                    x12 = m_val * rr[0] * ss[0] + n_val * (rr[0] * ss[1] + rr[1] * ss[0]) + p_val * rr[1] * ss[1]
                    x22 = m_val * ss[0] * ss[0] + 2 * n_val * ss[0] * ss[1] + p_val * ss[1] * ss[1]
                    u_num, rem_u = divmod(31 * x11 - x22, 2)
                    if rem_u:
                        continue
                    x_cand, rem_x = divmod(
                        z * z * ((a * a - 31 * b * b) * (-x12) + 2 * a * b * u_num), 2 * scale * p_norm
                    )
                    if rem_x:
                        continue
                    n_cand, rem_n = divmod(x_cand + 30 * z * k_cand, 31)
                    if rem_n or gcd(n_cand, 30) != 1 or not (24 * z * z < 25 * n_cand < 25 * z * z):
                        continue
                    l_cand = 120 * z**3 + 60 * n_cand * z - (1 + 31 * z * z // 2) * k_cand
                    assert l_cand < 93 * z**3 or 20 * l_cand >= 1953 * z**3 or l_cand % 93 != 0
    assert checked_rays == 392 and checked_matrices == 0

    # B_377 lattice Lambda_E LLL successive-minima verification for E = 3, 6, 9, 12, 15.
    x2 = 0
    for n in range(1, 90):
        if (2 * x2 * x2 + x2 + 4) % (1 << (n + 1)):
            x2 += 1 << n
    s2 = -(1 + 4 * x2)
    s5 = 2
    for n in range(1, 45):
        step = 5**n
        s5 = next(s5 + j * step for j in range(5) if ((s5 + j * step) ** 2 + 31) % (5 * step) == 0)
    s5 = -s5

    weights = (1, 31, 51, 1581)

    def dot4(u: list[int] | list[Fraction], v: list[int] | list[Fraction]) -> Fraction | int:
        return sum(weights[i] * u[i] * v[i] for i in range(4))

    def lll4(mat: list[list[int]]) -> list[list[int]]:
        def gs():
            ortho, mu, norms = [], [[Fraction(0)] * 4 for _ in range(4)], [Fraction(0)] * 4
            for i in range(4):
                vec = [Fraction(x) for x in mat[i]]
                for j in range(i):
                    mu[i][j] = dot4(mat[i], ortho[j]) / norms[j]
                    vec = [vec[idx] - mu[i][j] * ortho[j][idx] for idx in range(4)]
                ortho.append(vec)
                norms[i] = dot4(vec, vec)
            return mu, norms

        mu, norms = gs()
        idx = 1
        while idx < 4:
            for j in range(idx - 1, -1, -1):
                q = round(mu[idx][j])
                if q:
                    mat[idx] = [mat[idx][c] - q * mat[j][c] for c in range(4)]
                    mu, norms = gs()
            if norms[idx] >= (Fraction(3, 4) - mu[idx][idx - 1] ** 2) * norms[idx - 1]:
                idx += 1
            else:
                mat[idx], mat[idx - 1] = mat[idx - 1], mat[idx]
                mu, norms = gs()
                idx = max(idx - 1, 1)
        return mat

    for exp in (3, 6, 9, 12, 15):
        n_div = exp // 3
        q2, q5 = 1 << (exp + 3), 5**exp
        mod_m = q2 * q5
        s2m, s5m = s2 % q2, s5 % q5
        bg2 = (pow(((1 - s2m) // 2) % q2, 2 * n_div - 1, q2) * pow((1 + 2 * s2m) % q2, 2 * n_div, q2)) % q2
        bg5 = (pow((1 - s5m) * pow(2, -1, q5) % q5, 2 * n_div - 1, q5) * pow((1 + 2 * s5m) % q5, 2 * n_div, q5)) % q5
        l2 = (2639 * bg2 * pow(s2m, -1, q2)) % q2
        l5 = (2639 * bg5 * pow(s5m, -1, q5)) % q5

        def solve_mod(s_val: int, l_val: int, modulus: int) -> tuple[int, int, int, int]:
            c11, c12 = (233 - l_val) % modulus, (-1581) % modulus
            c21, c22 = (-31) % modulus, (233 + l_val) % modulus
            inv_det = pow((c11 * c22 - c12 * c21) % modulus, -1, modulus)
            r11, r12 = (-(233 + l_val) * s_val) % modulus, (1581 * s_val) % modulus
            r21, r22 = (31 * s_val) % modulus, (-(233 - l_val) * s_val) % modulus
            return (
                ((c22 * r11 - c12 * r21) * inv_det) % modulus,
                ((c22 * r12 - c12 * r22) * inv_det) % modulus,
                ((-c21 * r11 + c11 * r21) * inv_det) % modulus,
                ((-c21 * r12 + c11 * r22) * inv_det) % modulus,
            )

        sol2, sol5 = solve_mod(s2m, l2, q2), solve_mod(s5m, l5, q5)
        inv2 = pow(q2, -1, q5)
        a11, a12, a21, a22 = [
            (x2_v + q2 * (((x5_v - x2_v) * inv2) % q5)) % mod_m
            for x2_v, x5_v in zip(sol2, sol5, strict=True)
        ]
        red = lll4([[mod_m, 0, 0, 0], [0, 0, mod_m, 0], [a11, 1, a21, 0], [a12, 0, a22, 1]])
        z_int = 10**exp
        for vec in red:
            assert dot4(vec, vec) < 1000 * z_int
            na = vec[0] * vec[0] + 31 * vec[1] * vec[1]
            nb = vec[2] * vec[2] + 31 * vec[3] * vec[3]
            ab = vec[0] * vec[2] + 31 * vec[1] * vec[3]
            q_val = Fraction(-31 * (na + 51 * nb) + 466 * ab, 8) / Fraction(2976, 5) / z_int
            assert q_val != 0 and (1488 % q_val.denominator == 0)


def main() -> None:
    check_e13_gaussian_genus()
    check_quaternion_identities()
    check_template_table_and_shared_sigma()
    check_e3_global_unbounded_witness()
    check_gram_matrix_and_b377_minima()
    print(
        "PASS: A2-G25 E=13 genus, B_377/B_6 quaternion lifts, 480->240 templates, "
        "period-432 quartic reciprocity, E=3 local+global witness, Gram matrices (E=3..100), "
        "and B_377 LLL successive minima"
    )


if __name__ == "__main__":
    main()
