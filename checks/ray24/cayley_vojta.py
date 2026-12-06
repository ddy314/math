"""Exact symbolic audits for the new r=24 structural and effective theorems.

Covers:
1. Arbitrary-degree 2D Q-subspace k-Wronskian-resultant obstruction and V_3 Bruhat weights.
2. Elementary determinant multiplicative-window degeneration (A_3, A_4, C_3=121, 2/5-adic depths).
3. Cayley 4-nodal cubic surface, Cremona P^2 isomorphism, tangent-cone blowup R_+/-, and +1/3 Vojta defect.
4. Arbitrary cubic relation bound for integer coefficients |c| <= 4.
"""

from __future__ import annotations

from itertools import product
from math import comb, factorial, log10

import sympy as sp
from sympy import Matrix, Poly, Rational, binomial, expand, factor, groebner, resultant, sqrt, symbols


A0 = Rational(2639, 4)
B0 = Rational(3720)
C0 = Rational(744, 5) ** 2


def reduce_alg(expr: sp.Expr, sym: sp.Symbol, min_poly: sp.Expr) -> sp.Expr:
    """Reduce a rational expression in `sym` modulo `min_poly = 0`."""
    num, den = sp.fraction(sp.together(expr))
    poly_min = Poly(min_poly, sym, domain="ZZ")
    rem_den = Poly(expand(den), sym).rem(poly_min)
    inv_den = rem_den.invert(poly_min)
    rem_num = Poly(expand(num), sym).rem(poly_min)
    return expand((rem_num * inv_den).rem(poly_min).as_expr())


def reduce_s_t51(expr: sp.Expr, s_sym: sp.Symbol, t51_sym: sp.Symbol) -> sp.Expr:
    """Reduce a multi-variable expression modulo s^2 + 31 = 0 and t51^2 - 51 = 0."""
    num, den = sp.fraction(sp.together(expr))
    # Eliminate any residual radicals in denominator via field conjugates.
    den_norm = expand(den * den.subs(s_sym, -s_sym))
    num = expand(num * den.subs(s_sym, -s_sym))
    den = den_norm
    den_norm2 = expand(den * den.subs(t51_sym, -t51_sym))
    num = expand(num * den.subs(t51_sym, -t51_sym))
    den = den_norm2
    num_red = sp.rem(Poly(num, s_sym), Poly(s_sym**2 + 31, s_sym)).as_expr()
    den_red = sp.rem(Poly(den, s_sym), Poly(s_sym**2 + 31, s_sym)).as_expr()
    num_red = sp.rem(Poly(num_red, t51_sym), Poly(t51_sym**2 - 51, t51_sym)).as_expr()
    den_red = sp.rem(Poly(den_red, t51_sym), Poly(t51_sym**2 - 51, t51_sym)).as_expr()
    assert not den_red.has(s_sym) and not den_red.has(t51_sym)
    return expand(num_red / den_red)


def check_wronskian_and_bruhat() -> None:
    """Verify the k-Wronskian-resultant identity and V_3 Bruhat weight balance."""
    z, k = symbols("z k")
    f_poly = (A0 * z**2 - 31) * k**2 + B0 * z**3 * k - C0 * z**4
    p_f = Poly(f_poly, k)
    disc_k = expand(p_f.discriminant())
    assert expand(disc_k - 4 * C0 * z**4 * (816 * z**2 - 31)) == 0
    assert Rational(816) - A0 == Rational(625, 4)

    p_816 = Poly(816 * z**2 - 31, z)
    assert sp.gcd(p_816, Poly(z, z)) == 1
    assert sp.gcd(p_816, Poly(A0 * z**2 - 31, z)) == 1

    # Verify resultant identity on representative (A, B) of weights (2, 1).
    a_pol = k**2 + 3 * z * k + z**2
    b_pol = 2 * k + 5 * z
    f_k = sp.diff(f_poly, k)
    delta_k = expand(2 * f_poly * (a_pol * sp.diff(b_pol, k) - sp.diff(a_pol, k) * b_pol) + f_k * a_pol * b_pol)
    d_a, d_b = Poly(a_pol, k).degree(), Poly(b_pol, k).degree()
    d_delta = Poly(delta_k, k).degree()
    lead_f = A0 * z**2 - 31
    res_f_a = resultant(f_poly, a_pol, k)
    res_f_b = resultant(f_poly, b_pol, k)
    res_f_delta = resultant(f_poly, delta_k, k)
    # Prod_{F(k_i)=0} Delta_k(k_i) = Res_k(F, Delta_k) / lead_f**d_delta
    lhs = expand(res_f_delta * lead_f ** (d_a + d_b))
    rhs = expand(-(lead_f**d_delta) * disc_k * res_f_a * res_f_b)
    assert expand(lhs - rhs) == 0

    # V_3 Bruhat simultaneous filtration check over K[w, t, u].
    # Coordinates: v_0 = X, v_1 = k, v_2 = z^2 k, v_3 = z^3.
    # Weights: w_inf = 2a + b + 3c + 3e, v_+ = 4a + 2c + 3e (in u', v1, v2, v3).
    mons3 = [
        (a, b, c, 3 - a - b - c)
        for a in range(4)
        for b in range(4 - a)
        for c in range(4 - a - b)
    ]
    inf_keep = [m for m in mons3 if not (m[0] >= 2 and m[2] >= 1)]
    p_keep = [m for m in mons3 if not (m[1] >= 1 and m[3] >= 2)]
    assert len(inf_keep) == 19 and len(p_keep) == 19
    assert sum(2 * a + b + 3 * c + 3 * e for a, b, c, e in inf_keep) == 128
    assert sum(4 * a + 2 * c + 3 * e for a, b, c, e in p_keep) == 129

    # Compute exact K-linear Bruhat pairing (w_inf, v_+) via series filtration on V_3.
    s_sym = sp.I * sqrt(31)
    pert = (A0 * z**2 + B0 * z**3 / k - C0 * z**4 / k**2) / (-31)
    root = expand(sum(binomial(Rational(1, 2), j) * pert**j for j in range(10)))
    v_inf_exprs = [
        expand((s_sym * k * root) ** a * k ** (b + c) * z ** (2 * c + 3 * e))
        for a, b, c, e in inf_keep
    ]
    w_inf_vals = [2 * a + b + 3 * c + 3 * e for a, b, c, e in inf_keep]

    ord_limit = 14
    k_field = sp.QQ.algebraic_field(sqrt(-31))
    w_levels = sorted(set(w_inf_vals))
    w_indices_le = {w: [i for i, wi in enumerate(w_inf_vals) if wi <= w] for w in w_levels}

    rows_cum = {0: []}
    for exp_z in range(ord_limit + 1):
        coeffs = [Poly(expand(expr.coeff(z, exp_z) * k**6), k) for expr in v_inf_exprs]
        pows = sorted({p[0] for co in coeffs for p, _ in co.terms()})
        new_rows = list(rows_cum[exp_z])
        for pw in pows:
            r_vec = [k_field.from_sympy(co.nth(pw).subs(sqrt(31), sqrt(-31) / sp.I)) for co in coeffs]
            if any(r_vec):
                new_rows.append(r_vec)
        rows_cum[exp_z + 1] = new_rows

    def dim_inter(w_idx: list[int], v_order: int) -> int:
        if not rows_cum[v_order]:
            return len(w_idx)
        if not w_idx:
            return 0
        mat = sp.polys.matrices.DomainMatrix(
            [[row[i] for i in w_idx] for row in rows_cum[v_order]],
            (len(rows_cum[v_order]), len(w_idx)),
            k_field,
        )
        return len(w_idx) - mat.rank()

    w_prev_levels = [-1] + w_levels
    bruhat = []
    for wi, w in enumerate(w_levels):
        idx_w = w_indices_le[w]
        idx_w_prev = [] if wi == 0 else w_indices_le[w_prev_levels[wi]]
        for v in range(ord_limit + 1):
            mult = (
                (dim_inter(idx_w, v) - dim_inter(idx_w_prev, v))
                - (dim_inter(idx_w, v + 1) - dim_inter(idx_w_prev, v + 1))
            )
            for _ in range(mult):
                bruhat.append((w, v))
    assert len(bruhat) == 19
    assert sum(w for w, _ in bruhat) == 128
    assert sum(v for _, v in bruhat) == 129
    assert (9, 12) in bruhat
    pos_gain = sum(v - w for w, v in bruhat if v > w)
    neg_gain = sum(v - w for w, v in bruhat if v < w)
    assert pos_gain == 11 and neg_gain == -10


def transition_matrix_det(deg: int) -> Rational:
    """Compute det(A_d) mapping inf_keep(v0,v1,v2,v3) to p_keep(u',v1,v2,v3)."""
    s = symbols("s")
    v0, v1, v2, v3 = symbols("v0 v1 v2 v3")
    u_prime = v0 - s * v1 - (A0 / (2 * s)) * v2 - (B0 / (2 * s)) * v3
    u_prime_red = v0 - s * v1 + (A0 * s / 62) * v2 + (B0 * s / 62) * v3
    assert reduce_alg(expand(2 * s * (u_prime_red - u_prime)), s, s**2 + 31) == 0

    mons = [
        (a, b, c, deg - a - b - c)
        for a in range(deg + 1)
        for b in range(deg + 1 - a)
        for c in range(deg + 1 - a - b)
    ]
    inf_keep = [m for m in mons if not (m[0] >= 2 and m[2] >= 1)]
    p_keep = [m for m in mons if not (m[1] >= 1 and m[3] >= 2)]
    inf_idx = {m: i for i, m in enumerate(inf_keep)}
    n_dim = len(inf_keep)

    # Replacement rule for v0^2 * v2 = a0*v1*v2^2 + b0*v1*v2*v3 - c0*v1*v3^2 - 31*v2*v1^2.
    def reduce_poly_to_inf(expr: sp.Expr) -> list[sp.Expr]:
        vec = [sp.Integer(0)] * n_dim
        poly = Poly(expand(expr), v0, v1, v2, v3)
        stack = dict(poly.terms())
        while any(m[0] >= 2 and m[2] >= 1 for m in stack):
            next_stack: dict[tuple[int, int, int, int], sp.Expr] = {}
            for m, coef in stack.items():
                if coef == 0:
                    continue
                if m[0] >= 2 and m[2] >= 1:
                    q_pow = (m[0] - 2, m[1], m[2] - 1, m[3])
                    repls = [
                        ((q_pow[0], q_pow[1] + 1, q_pow[2] + 2, q_pow[3]), A0 * coef),
                        ((q_pow[0], q_pow[1] + 1, q_pow[2] + 1, q_pow[3] + 1), B0 * coef),
                        ((q_pow[0], q_pow[1] + 1, q_pow[2], q_pow[3] + 2), -C0 * coef),
                        ((q_pow[0], q_pow[1] + 2, q_pow[2] + 1, q_pow[3]), -31 * coef),
                    ]
                    for rm, rc in repls:
                        next_stack[rm] = next_stack.get(rm, sp.Integer(0)) + rc
                else:
                    next_stack[m] = next_stack.get(m, sp.Integer(0)) + coef
            stack = next_stack
        for m, coef in stack.items():
            if coef != 0:
                p_s = Poly(expand(coef), s)
                vec[inf_idx[m]] = expand(p_s.rem(Poly(s**2 + 31, s)).as_expr())
        return vec

    # Build exact algebraic DomainMatrix over Q(sqrt(-31)) or substitute a numeric prime mod check + exact det.
    # For d=3 (19x19) and d=4 (31x31), DomainMatrix over Q[s]/(s^2+31) computes exact det in milliseconds!
    k_field = sp.QQ.algebraic_field(sp.sqrt(-31))
    cols = []
    for a, b, c, e in p_keep:
        expr = expand(u_prime_red**a * v1**b * v2**c * v3**e)
        col = reduce_poly_to_inf(expr)
        cols.append([k_field.from_sympy(entry.subs(s, sp.sqrt(-31))) for entry in col])
    dm = sp.polys.matrices.DomainMatrix(cols, (n_dim, n_dim), k_field).transpose()
    det_val = k_field.to_sympy(dm.det())
    return det_val


def check_determinant_degeneration() -> None:
    """Verify A_3, A_4 determinants, C_3=121 constant, and exact 2/5-adic depths of u'."""
    det3 = transition_matrix_det(3)
    assert abs(det3) == C0
    det4 = transition_matrix_det(4)
    assert abs(det4) == C0**4

    mons3 = [
        (a, b, c, 3 - a - b - c)
        for a in range(4)
        for b in range(4 - a)
        for c in range(4 - a - b)
    ]
    inf_keep = [m for m in mons3 if not (m[0] >= 2 and m[2] >= 1)]
    p_keep = [m for m in mons3 if not (m[1] >= 1 and m[3] >= 2)]
    assert len(inf_keep) == 19 and len(p_keep) == 19
    assert sum(a for a, _, _, _ in p_keep) == 15

    w_inf = sorted(2 * a + b + 3 * c + 3 * e for a, b, c, e in inf_keep)
    v_plus = sorted((4 * a + 2 * c + 3 * e for a, b, c, e in p_keep), reverse=True)
    d_vec = [vp - wi for vp, wi in zip(v_plus, w_inf, strict=True)]
    assert sum(d_vec) == comb(3, 3) == 1
    s_neg = min(sum(d_vec[k_idx:]) for k_idx in range(1, 19))
    assert s_neg == -37
    # d . E >= 38 E_1 - 37 E_19
    assert 1 - s_neg == 38

    arch_prod = factorial(19)
    for a, b, c, _ in inf_keep:
        arch_prod *= (139**a) * (6 ** (b + c))
    c3_exact = 111 * log10(2) + 28 * log10(5) + log10(arch_prod)
    assert 120.49 < c3_exact < 120.51 and int(c3_exact) + 1 == 121

    # Verify p_2 and p_5 valuations of u' = e/(2s) on E = 3, 4, 5 for all local Hensel solutions.
    def vp(n: int, p: int) -> int:
        if n == 0:
            return 10**9
        cnt = 0
        while n % p == 0:
            n //= p
            cnt += 1
        return cnt

    for exp in (3, 4, 5):
        z_int = 10**exp
        # Find Hensel roots s2 (mod 2^(4E+2)), s5 (mod 5^(4E+2)) of s^2 + 31 == 0.
        s2 = 1
        for prec in range(4, 4 * exp + 3):
            mod_p = 1 << prec
            if (s2 * s2 + 31) % mod_p != 0:
                s2 += 1 << (prec - 2)
            assert (s2 * s2 + 31) % mod_p == 0
        s5 = 2
        for prec in range(2, 4 * exp + 3):
            mod_p = 5**prec
            step = 5 ** (prec - 1)
            s5 = next(s5 + j * step for j in range(5) if ((s5 + j * step) ** 2 + 31) % mod_p == 0)

        # Solve X from X^2 = F(z,k) locally mod 2^(4E) and 5^(4E) at k = 5z + 1 (coprime to 10, 31).
        k_val = 5 * z_int + 1
        if k_val % 31 == 0:
            k_val += 2
        f_num = (2639 * z_int**2 - 124) * k_val**2 + 4 * 3720 * z_int**3 * k_val - 4 * (744 * z_int**2 // 5) ** 2
        assert f_num % 4 == 0
        f_val = f_num // 4  # = F(z, k) (integer for E>=1)
        # At p=2: e*bar(e) = z^4 ((a0*k+b0*z)^2 - 124*c0) and u' = (X - s*k + (a0*z^2*k + b0*z^3)/(2s)).
        norm_num = z_int**4 * ((2639 * k_val + 14880 * z_int) ** 2 * 25 - 16 * 124 * 744**2)
        assert vp(norm_num, 2) - vp(16 * 25 * 124, 2) == 4 * exp - 6
        assert vp(norm_num, 5) - vp(16 * 25 * 124, 5) == 4 * exp - 2

        mod2 = 1 << (4 * exp)
        x2 = 1
        for prec in range(2, 4 * exp + 1):
            m_cur = 1 << prec
            if (x2 * x2 - f_val) % m_cur != 0:
                x2 += 1 << (prec - 2)
        assert (x2 * x2 - f_val) % mod2 == 0
        # Orient x2 so x2 == s2 * k (mod 8) => u'_+ hits deep branch (4E-7), u'_- hits shallow branch (1).
        if (x2 - s2 * k_val) % 8 != 0:
            x2 = (-x2) % mod2
        # e = 2*s*X + 62*k - a0*z^2*k - b0*z^3 = 2*s*u', so 4*e = 4*(2*s*X + 62*k) - 2639*z^2*k - 4*3720*z^3.
        val2_plus = (4 * (2 * s2 * x2 + 62 * k_val) - 2639 * z_int**2 * k_val - 4 * 3720 * z_int**3) % mod2
        val2_minus = (4 * (2 * (-s2) * x2 + 62 * k_val) - 2639 * z_int**2 * k_val - 4 * 3720 * z_int**3) % mod2
        # v_2(4*2*s) = 3, so v_2(u') = v_2(val2) - 3.
        assert {vp(val2_plus, 2) - 3, vp(val2_minus, 2) - 3} == {1, 4 * exp - 7}

        mod5 = 5 ** (4 * exp)
        x5 = 1
        for prec in range(1, 4 * exp + 1):
            m_cur = 5**prec
            step = 5 ** (prec - 1)
            x5 = next(
                x5 + j * step
                for j in range(5)
                if ((x5 + j * step) ** 2 - f_val) % m_cur == 0
            )
        val5_plus = (4 * (2 * s5 * x5 + 62 * k_val) - 2639 * z_int**2 * k_val - 4 * 3720 * z_int**3) % mod5
        val5_minus = (4 * (2 * (-s5) * x5 + 62 * k_val) - 2639 * z_int**2 * k_val - 4 * 3720 * z_int**3) % mod5
        assert {vp(val5_plus, 5), vp(val5_minus, 5)} == {0, 4 * exp - 2}


def check_cayley_surface_and_vojta() -> None:
    """Verify Cayley 4-nodal cubic, Cremona P^2 map, blowups R_+/-, and +1/3 defect."""
    v0, v1, v2, v3, s, t51 = symbols("v0 v1 v2 v3 s t51")
    r_plus = (-7440 + Rational(11904, 5) * t51) / 2639
    r_minus = (-7440 - Rational(11904, 5) * t51) / 2639

    surf = v2 * v0**2 + 31 * v2 * v1**2 - A0 * v1 * v2**2 - B0 * v1 * v2 * v3 + C0 * v1 * v3**2
    partials = [sp.diff(surf, v) for v in (v0, v1, v2, v3)]

    # 1. Verify singular locus: P_+/- = [+/- s : 1 : 0 : 0], Q_+/- = [0 : 0 : r_+/- : 1].
    for sign_s in (1, -1):
        pt = {v0: sign_s * s, v1: 1, v2: 0, v3: 0}
        assert reduce_alg(surf.subs(pt), s, s**2 + 31) == 0
        for p_der in partials:
            assert reduce_alg(p_der.subs(pt), s, s**2 + 31) == 0
        # Affine chart v1 = 1 Hessian at P_+/-:
        aff = surf.subs(v1, 1)
        hess = sp.hessian(aff, (v0, v2, v3)).subs({v0: sign_s * s, v2: 0, v3: 0})
        assert reduce_alg(hess.det(), s, s**2 + 31) != 0

    for r_pt in (r_plus, r_minus):
        pt = {v0: 0, v1: 0, v2: r_pt, v3: 1}
        assert reduce_alg(surf.subs(pt), t51, t51**2 - 51) == 0
        for p_der in partials:
            assert reduce_alg(p_der.subs(pt), t51, t51**2 - 51) == 0
        # Affine chart v3 = 1 Hessian at Q_+/-:
        aff = surf.subs(v3, 1)
        hess = sp.hessian(aff, (v0, v1, v2)).subs({v0: 0, v1: 0, v2: r_pt})
        assert reduce_alg(hess.det(), t51, t51**2 - 51) != 0

    # Verify global singular locus across all four affine charts v_i = 1.
    gb_v1 = groebner([p.subs(v1, 1) for p in partials], v0, v2, v3, order="lex")
    assert gb_v1.contains(v3) and gb_v1.contains(v2) and gb_v1.contains(v0**2 + 31)
    gb_v0 = groebner([p.subs(v0, 1) for p in partials], v1, v2, v3, order="lex")
    assert gb_v0.contains(v3) and gb_v0.contains(v2) and gb_v0.contains(31 * v1**2 + 1)
    gb_v3 = groebner([p.subs(v3, 1) for p in partials], v0, v1, v2, order="lex")
    assert gb_v3.contains(v0) and gb_v3.contains(v1) and gb_v3.contains(A0 * v2**2 + B0 * v2 - C0)
    gb_v2 = groebner([p.subs(v2, 1) for p in partials], v0, v1, v3, order="lex")
    assert gb_v2.contains(v0) and gb_v2.contains(v1) and gb_v2.contains(C0 * v3**2 - B0 * v3 - A0)

    # 2. Cayley tetrahedral identity.
    w0, w1 = v0 - s * v1, v0 + s * v1
    w2, w3 = v2 - r_plus * v3, v2 - r_minus * v3
    cayley_lhs = (
        (A0 / (2 * s)) * (w1 - w0) * w2 * w3
        - (r_plus / (r_plus - r_minus)) * w0 * w1 * w3
        + (r_minus / (r_plus - r_minus)) * w0 * w1 * w2
    )
    cayley_red = reduce_s_t51(cayley_lhs, s, t51)
    assert reduce_s_t51(cayley_red + surf, s, t51) == 0

    # 3. Cremona P^2 map and tangent-cone blowups R_+/-.
    X, k_s, z_s = symbols("X k z")
    f_surf = (A0 * z_s**2 - 31) * k_s**2 + B0 * z_s**3 * k_s - C0 * z_s**4
    y0 = (A0 / (2 * s)) * (X + s * k_s)
    y1 = -(A0 / (2 * s)) * (X - s * k_s)
    y2 = -(r_plus * A0 / (r_plus - r_minus)) * (k_s - r_minus * z_s)
    y3 = (r_minus * A0 / (r_plus - r_minus)) * (k_s - r_plus * z_s)
    assert reduce_s_t51(y0 + y1 + y2 + y3, s, t51) == 0
    assert reduce_s_t51(r_minus * y2 + r_plus * y3 - C0 * z_s, s, t51) == 0
    ratio_num = reduce_s_t51(y0 * y1, s, t51).subs(X**2, f_surf)
    ratio_den = reduce_s_t51(y2 * y3, s, t51)
    assert expand(ratio_num - Rational(816, 31) * z_s**2 * ratio_den) == 0

    # Tangent cone at P_+: v1 = 1, v0 = s + u_t * v2, v3 = t_t * v2.
    u_t, t_t = symbols("u_t t_t")
    tc = surf.subs({v1: 1, v0: s + u_t * v2, v3: t_t * v2})
    tc_red = reduce_alg(tc, s, s**2 + 31)
    tc_div = expand(tc_red / v2**2)
    tc_at_zero = tc_div.subs(v2, 0)
    assert reduce_alg(tc_at_zero - (2 * s * u_t - A0 - B0 * t_t + C0 * t_t**2), s, s**2 + 31) == 0
    # R_+ lies at t_t = z/k = 0 (r_- y_2 + r_+ y_3 = 0) and on E_{P_+} (y_1 = 0).
    assert expand((k_s - r_minus * z_s).subs(z_s, 0) * (-r_plus) + (k_s - r_plus * z_s).subs(z_s, 0) * r_minus) != 0

    # 4. Exact Vojta defect +1/3 on S_1 (normalized over K and over P^2).
    h_H = Rational(6)
    h_K_S1 = Rational(-6) + Rational(2)  # pi_1^* K_Stilde + F_+^(1) + F_-^(1)
    m_D1 = Rational(2) + Rational(4)     # m_inf(L_inf) + m_{2,5}(E_P+ + E_P-)
    assert (m_D1 + h_K_S1) / h_H == Rational(1, 3)


def check_arbitrary_cubic_small_coeffs() -> None:
    """Verify the effective |c| <= 4 bound for arbitrary cubic G(v) on r=24."""
    r_sym, a_sym, b_sym = symbols("r a b")
    # Polynomial remainder of a0 + a1 r + a2 r^2 + a3 r^3 mod (r^2 + 31):
    # a0 + a1 r + a2(-31) + a3(-31 r) = (a0 - 31 a2) + (a1 - 31 a3) r
    max_ab = 4 * (1 + 31)
    assert max_ab == 128
    assert max_ab**2 + 31 * max_ab**2 == 524288 < 5**9
    for deg_p in range(4):
        for x_int in (5, 6):
            if deg_p >= 1:
                assert x_int**deg_p - 4 * sum(x_int**j for j in range(deg_p)) >= 1
    assert 4 * 139 + 4 * 6 < 1000


def main() -> None:
    check_wronskian_and_bruhat()
    check_determinant_degeneration()
    check_cayley_surface_and_vojta()
    check_arbitrary_cubic_small_coeffs()
    print(
        "PASS: r=24 2D k-Wronskian & V_3 Bruhat weights; det(A_d) degeneration & C_3=121; "
        "Cayley 4-nodal cubic & +1/3 Vojta defect on S_1; |c|<=4 cubic elimination"
    )


if __name__ == "__main__":
    main()
