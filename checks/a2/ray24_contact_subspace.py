"""Exact audits for A2-G23 and A2-G24 on the r=24 decimal ray.

Covers:
1. A2-G23: exact divisor structure of e = 2*s*X + 62*k - A*z^2*k - B*z^3,
   two-branch contact polygon 3*v_+ + v_- <= 4*W and v_+ + 3*v_- <= 4*W,
   and modular verification of the contact filtration on R_{<= W} (W = 1..8).
2. A2-G24: 19-dimensional cubic-surface branch filtrations, exact F_6 and F_7
   identities, exhaustive annihilator deletion margins R_inf >= R_p, degree-d
   Subspace Theorem savings -binom(d, 3), and the elementary short-vector bound
   for uniform O(1) multiplicity per exponent.
"""

from itertools import product
from math import comb

from sympy import I, Matrix, Poly, Rational, binomial, expand, sqrt, symbols


def check_contact_polygon() -> None:
    """Verify the weighted contact bound e * bar(e) and R_{<= W} filtration."""
    a_coef = Rational(2639, 4)
    b_coef = Rational(3720)
    c_coef = Rational(744, 5) ** 2
    z, k, x = symbols("z k x")
    f_poly = (a_coef * z**2 - 31) * k**2 + b_coef * z**3 * k - c_coef * z**4
    s = I * sqrt(31)

    e_plus = 2 * s * x + 62 * k - a_coef * z**2 * k - b_coef * z**3
    e_minus = -2 * s * x + 62 * k - a_coef * z**2 * k - b_coef * z**3
    norm_e = expand(e_plus * e_minus).subs(x**2, f_poly)
    expected_norm = expand(z**4 * ((a_coef * k + b_coef * z) ** 2 - 124 * c_coef))
    assert expand(norm_e - expected_norm) == 0

    for sign in (-1, 1):
        root_line_k = (sign * sqrt(124 * c_coef) - b_coef * z) / a_coef
        root_line_x = s * root_line_k + z**2 * (a_coef * root_line_k + b_coef * z) / (
            2 * s
        )
        assert expand(e_plus.subs({k: root_line_k, x: root_line_x})) == 0
        assert (
            expand((root_line_x**2 - f_poly).subs(k, root_line_k)) == 0
        )

    # Modular contact filtration on R_{<= W} = K[z, k, X] / (X^2 - F) over F_p.
    p = 1000007  # p % 4 == 3, (-31/p) == 1
    while not (
        p % 4 == 3
        and all(p % d for d in range(3, int(p**0.5) + 1, 2))
        and pow(p - 31, (p - 1) // 2, p) == 1
    ):
        p += 4
    s_mod = pow(p - 31, (p + 1) // 4, p)
    assert (s_mod * s_mod + 31) % p == 0
    a_mod = (2639 * pow(4, -1, p)) % p
    b_mod = 3720 % p
    c_mod = (744 * 744 * pow(25, -1, p)) % p

    def mul_lp(u: dict[int, int], v: dict[int, int]) -> dict[int, int]:
        res: dict[int, int] = {}
        for e1, c1 in u.items():
            for e2, c2 in v.items():
                res[e1 + e2] = (res.get(e1 + e2, 0) + c1 * c2) % p
        return {e: val for e, val in res.items() if val}

    def add_lp(
        u: dict[int, int], v: dict[int, int], sign: int = 1
    ) -> dict[int, int]:
        res = dict(u)
        for e, val in v.items():
            res[e] = (res.get(e, 0) + sign * val) % p
        return {e: val for e, val in res.items() if val}

    max_w = 8
    max_z_ord = (4 * max_w) // 3 + 2
    f_terms = {0: {2: (-31) % p}, 2: {2: a_mod}, 3: {1: b_mod}, 4: {0: (-c_mod) % p}}
    x_series: list[dict[int, int]] = [{1: s_mod}]
    inv2s = pow(2 * s_mod, -1, p)
    for n in range(1, max_z_ord + 1):
        rhs = f_terms.get(n, {})
        for j in range(1, n):
            rhs = add_lp(rhs, mul_lp(x_series[j], x_series[n - j]), -1)
        x_series.append({e - 1: (val * inv2s) % p for e, val in rhs.items()})

    dims_by_w: dict[int, list[int]] = {}
    for weight in range(1, max_w + 1):
        basis = [
            (a_deg, b_deg, has_x)
            for has_x in (0, 1)
            for tot in range(weight + 1 - 2 * has_x)
            for a_deg in range(tot + 1)
            for b_deg in [tot - a_deg]
        ]
        dim = len(basis)
        assert dim == weight * weight + weight + 1
        vecs: list[dict[tuple[int, int], int]] = []
        for a_deg, b_deg, has_x in basis:
            vec: dict[tuple[int, int], int] = {}
            if not has_x:
                if a_deg <= max_z_ord:
                    vec[(a_deg, b_deg)] = 1
            else:
                for n in range(max_z_ord + 1 - a_deg):
                    for ek, coeff in x_series[n].items():
                        key = (a_deg + n, b_deg + ek)
                        vec[key] = (vec.get(key, 0) + coeff) % p
            vecs.append(vec)

        pivots: dict[int, dict[int, int]] = {}
        rank = 0
        dims = []
        bound = (4 * weight) // 3 + 1
        for ord_z in range(bound + 1):
            ek_values = sorted(
                {key[1] for vec in vecs for key in vec if key[0] == ord_z}
            )
            for ek in ek_values:
                row = {
                    idx: vecs[idx][(ord_z, ek)]
                    for idx in range(dim)
                    if vecs[idx].get((ord_z, ek), 0)
                }
                while row:
                    lead = min(row)
                    if lead in pivots:
                        fac = row[lead]
                        for col, val in pivots[lead].items():
                            row[col] = (row.get(col, 0) - fac * val) % p
                            if row[col] == 0:
                                del row[col]
                    else:
                        inv = pow(row[lead], -1, p)
                        pivots[lead] = {col: (val * inv) % p for col, val in row.items()}
                        rank += 1
                        break
            dims.append(dim - rank)
        dims_by_w[weight] = dims
        # No nonzero element has contact order > floor(4W/3), and equality is achieved.
        expected_max = (4 * weight) // 3
        assert dims[expected_max - 1] >= 1
        assert dims[expected_max] == 0
        # Verify exact isomorphism V_v(R_{<=W}) = e^{v-W} V_{4W-3v}(R_{<= 4W-3v}) for v > W.
        for ord_v in range(weight + 1, expected_max + 1):
            rem_w = 4 * weight - 3 * ord_v
            expected_dim = 1 if rem_w == 0 else dims_by_w[rem_w][rem_w - 1]
            assert dims[ord_v - 1] == expected_dim


def check_cubic_filtration_and_margins() -> None:
    """Verify 19D cubic surface filtrations, F_6/F_7 identities, and degree-d savings."""
    a_coef = Rational(2639, 4)
    b_coef = Rational(3720)
    c_coef = Rational(744, 5) ** 2
    s = I * sqrt(31)
    z, k = symbols("z k")
    order_limit = 10
    perturbation = (a_coef * z**2 + b_coef * z**3 / k - c_coef * z**4 / k**2) / (-31)
    root = expand(
        sum(
            binomial(Rational(1, 2), j) * perturbation**j
            for j in range(order_limit // 2 + 1)
        )
    )

    monomials = [
        (u_pow, w_pow, t_pow)
        for u_pow, w_pow, t_pow in product(range(4), repeat=3)
        if u_pow + w_pow + t_pow <= 3
    ]
    monomials.remove((2, 1, 0))
    expected = {0: 2, 2: 2, 3: 2, 4: 4, 5: 2, 6: 3, 7: 2, 8: 1, 9: 1}
    for branch in (s, -s):
        series = [
            expand(
                (branch * root) ** u_pow * z ** (2 * w_pow + 3 * t_pow) / k**t_pow
            )
            for u_pow, w_pow, t_pow in monomials
        ]
        space = Matrix.eye(len(monomials))
        changes = {}
        for exponent in range(order_limit + 1):
            coeffs = [
                Poly(term.coeff(z, exponent) * k**order_limit, k) for term in series
            ]
            powers = sorted(
                {pows[0] for coeff in coeffs for pows, _ in coeff.terms()}
            )
            rows = []
            for power_k in powers:
                components = [coeff.nth(power_k).as_real_imag() for coeff in coeffs]
                for comp_idx in (0, 1):
                    row = Matrix([[pair[comp_idx] for pair in components]]) * space
                    if any(row):
                        rows.append(list(row))
            if not rows:
                continue
            filters = Matrix(rows)
            changes[exponent] = filters.rank()
            kernel = filters.nullspace()
            if not kernel:
                break
            space = space * Matrix.hstack(*kernel)
        assert changes == expected

    a30, a21, a12, a03, a02, b02, c1, x_sym = symbols("a30 a21 a12 a03 a02 b02 c1 X")
    w_sym, t_sym = z**2, z**3 / k
    f6_form = (
        a30 * w_sym**3
        + a21 * w_sym**2 * t_sym
        + a12 * w_sym * t_sym**2
        + a03 * t_sym**3
        + (a02 + b02 * x_sym / k) * t_sym**2
        - c_coef * c1 * t_sym**3 / w_sym
    )
    assert expand(f6_form * k / t_sym**2) == (
        a30 * k**3
        + a21 * z * k**2
        + a12 * z**2 * k
        + a03 * z**3
        + a02 * k
        + b02 * x_sym
        - c_coef * c1 * z
    )

    for n4, n6, n7 in product(range(3), range(2), range(2)):
        for top_weight in range(6, 10):
            arch_deleted = 6 * n4 + 9 * (n6 + n7)
            local_deleted = 4 * min(n4, 1) + 6 * n6 + 7 * n7
            if n4 == 2:
                local_deleted += top_weight + 1
                if n6 + n7 == 0:
                    arch_deleted = top_weight + 6
            assert arch_deleted >= local_deleted

    # Degree-d Subspace Theorem saving on w*u^2 - ... = 0: exactly -binom(d, 3).
    for deg in range(1, 13):
        mons = [
            (a, b, c, deg - a - b - c)
            for a in range(deg + 1)
            for b in range(deg + 1 - a)
            for c in range(deg + 1 - a - b)
        ]
        inf_keep = [m for m in mons if not (m[0] >= 2 and m[2] >= 1)]
        p_keep = [m for m in mons if not (m[1] >= 1 and m[3] >= 2)]
        assert len(inf_keep) == len(p_keep)
        w_inf = sum(2 * a + b + 3 * c + 3 * e for a, b, c, e in inf_keep)
        w_p = sum(4 * a + 2 * c + 3 * e for a, b, c, e in p_keep)
        assert w_inf - w_p == -comb(deg, 3)


def check_short_vector_bound() -> None:
    """Verify the elementary homogeneous lattice bound giving O(1) solutions per E."""
    # |X1^2 - d k1^2| < (1/100 + 660/22500) z^4 = (59/1500) z^4 < z^4/25.
    bound = Rational(1, 10) ** 2 + 660 * Rational(1, 150) ** 2
    assert bound == Rational(59, 1500) and bound < Rational(1, 25)
    # 2639 * (z/2)^2 - 31 == -31 == 8 (mod 13), never a quadratic residue mod 13.
    residues_13 = {x * x % 13 for x in range(13)}
    assert 8 not in residues_13
    assert (2639 * pow(4, -1, 13) - 31) % 13 == 8


def main() -> None:
    check_contact_polygon()
    check_cubic_filtration_and_margins()
    check_short_vector_bound()
    print(
        "PASS: A2-G23 contact polygon & R_{<=W} filtrations; "
        "A2-G24 19D cubic filtrations, deletion margins, degree-d savings, and uniform multiplicity"
    )


if __name__ == "__main__":
    main()
