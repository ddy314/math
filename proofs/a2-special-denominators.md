# Special Second Denominators and Fixed-Head Finiteness in A2

This document treats the unbounded $A_2$ subdomains in which the second denominator carries a fixed decimal head $b_2 = r \cdot 10^t$: closing $b_2 \mid b_1 \cdot 10^{m_2}$ and every $1$-digit significand head; reducing all $2$-digit heads to the unique double-minus ray $r = 24$; establishing the rational-plane sum-of-squares criterion together with the two-variable integer recovery system for $r = 24$; and proving finiteness for every fixed head $r$ via a $19$-dimensional $p$-adic Subspace argument on a cubic threefold combined with Siegel's theorem. Deep effective bounds, the Cayley four-node blowup, and barrier analyses for the surviving ray $r = 24$ appear in [a2-ray24.md](a2-ray24.md).

---

<a id="a2-g12"></a>
## A2-G12. Complete Closure When $b_2 \mid b_1 \cdot 10^{m_2}$

Dependencies: [A2-G01](a2-reduction.md#a2-g01), [A2-G04](a2-reduction.md#a2-g04), [A2-G05](a2-reduction.md#a2-g05), [C02](common.md#c02), [C04](common.md#c04), [C05](common.md#c05), together with the $m_2 \in \lbrace 2, 3, 4 \rbrace$ exhaustive finite certificates.

Verification script: [decimal_divisor.py](../checks/a2/decimal_divisor.py) (six denominator shapes, rational logarithmic bounds, and modulo $2^{27}$ periodicity certificate).

### Six Denominator Shapes and Common Integer Radius

Write $B = b_1$, $A = a_1$, $N = a_2$, $M = b_2$, $n = m_2$, $T = 10^n$, $m = m_3$, $U = 10^m$, $a = a_3$, and $b = b_3$. The exhaustive finite certificates for $m_2 \in \lbrace 2, 3, 4 \rbrace$ close $n \le 4$, so assume $n \ge 5$. Set

$$
K = \frac{B T}{M} \in \mathbb{Z}_{>0}, \qquad x = \frac{M}{T} = \frac{B}{K}.
$$

By [A2-G01](a2-reduction.md#a2-g01), $B \in \lbrace 1, 2 \rbrace$, $x \ge 1/10$, and $f_B(x) = 1/\bigl(x(2B + x)\bigr) - 1/(100 x^2) > 1$ decreases strictly. Since $f_1(2/5) = 47/48 < 1$ and $f_2(1/5) = 79/84 < 1$, we have $K > 5/2$ when $B = 1$, $K > 10$ when $B = 2$, and always $K \le 10 B$. Because $K \mid B T$, $K$ is $\lbrace 2, 5 \rbrace$-smooth, restricting $(B, K)$ to the six shapes below, writing $f = v_2(M)$, $F = v_5(M)$, $r_p = v_p(K + 1)$, and $W = (K + 1) / (2^{r_2} 5^{r_5})$:

| $B$ | $K$ | $M / T$ | $f$ | $F$ | $r_2$ | $r_5$ | $W$ |
|---|---|---|---:|---:|---:|---:|---:|
| $1$ | $4$ | $1/4$ | $n - 2$ | $n$ | $0$ | $1$ | $1$ |
| $1$ | $5$ | $1/5$ | $n$ | $n - 1$ | $1$ | $0$ | $3$ |
| $1$ | $8$ | $1/8$ | $n - 3$ | $n$ | $0$ | $0$ | $9$ |
| $1$ | $10$ | $1/10$ | $n - 1$ | $n - 1$ | $0$ | $0$ | $11$ |
| $2$ | $16$ | $1/8$ | $n - 3$ | $n$ | $0$ | $0$ | $17$ |
| $2$ | $20$ | $1/10$ | $n - 1$ | $n - 1$ | $0$ | $0$ | $21$ |

In every row $f > v_2(B)$ and $F > 0$. Odd tails are excluded by [C05](common.md#c05), and second-denominator $2$-adic dominance by [A2-G04](a2-reduction.md#a2-g04) (which requires $f \ge v_2(B) + n + m + 2$, impossible since $f \le n$). Thus the tail denominator dominates $2$-adically. Put

$$
g = v_2(b) = f + D, \qquad J = v_5(b) = F + E.
$$

Modulo $8$ arithmetic in [C05](common.md#c05) forces $D \ge 2$, and [A2-G05](a2-reduction.md#a2-g05) forces $E \ge 1$. Because $M$ is $\lbrace 2, 5 \rbrace$-smooth, $M \mid b$, yielding $q = \operatorname{lcm}(B, M, b) = b$ and $m \ge n \ge 5$, while [C04](common.md#c04) restricts the non-decimal factor of $b$ to divide the non-decimal part $W$ of $Q = B T + M = M(K + 1)$:

$$
b = M \cdot 2^D 5^E C, \qquad C \mid W.
$$

On [C02](common.md#c02), the sphere radius is $H = b \mathcal{R}$ and $y_3 = a$. Since [A2-G01](a2-reduction.md#a2-g01) implies $\mathcal{R} < 9$ and $a/b < 2$,

$$
0 < H + a < 11 b < 11 \cdot 10^m.
\tag{A2-divisor-radius}
$$

---

### Exclusion of the $5$-Adic Plus-Gap and Minus–Minus Combination

Set $C_0 = A T + 10 N$. Since $n \ge 5$ and $\gcd(N, 10) = 1$, we have $v_2(C_0) = v_5(C_0) = 1$. In the gap equation

$$
\beta(H - a) = U(b C_0 - Q a), \qquad \beta = Q U + b,
$$

$H$ and $a$ are units at $2$ and $5$, so $v_2(\beta) = g$ and $v_5(\beta) = J$. Because $g + 1 > f + r_2$ and $J + 1 > F + r_5$, the term $Q a$ strictly dominates $b C_0$ at both primes, giving

$$
v_2(H - a) = m + r_2 - D, \qquad v_5(H - a) = m + r_5 - E.
$$

Meanwhile $y_1 = A b / B$ and $y_2 = N b / M$ satisfy $v_2(y_1^2 + y_2^2) = 2 D$ and $v_5(y_1^2 + y_2^2) = 2 E$.

If $v_5(H - a) = 0$, then $E = m + r_5 \ge m$ and $5^{2m} \mid (H + a)$, contradicting [(A2-divisor-radius)](#a2-g12) since $(5/2)^m \ge (5/2)^5 > 11$. Hence $5$ lies in the minus-gap:

$$
m = 3 E - r_5.
\tag{A2-divisor-five}
$$

At $p = 2$, the two regimes are:

$$
\begin{array}{ll}
v_2(H - a) \ge 2: & m = 3 D - r_2 - 1, \qquad v_2(H + a) = 1; \\
v_2(H - a) = 1: & D = m + r_2 - 1, \qquad v_2(H + a) = 2 D - 1.
\end{array}
$$

Combining the dyadic minus-gap with [(A2-divisor-five)](#a2-g12) requires $3(D - E) = r_2 + 1 - r_5$. Across all six rows of the table, only $(B, K) = (1, 4)$ allows this relation, forcing $D = E$ and $C = 1$. Then $b = M \cdot 10^E$ and $m = 3 E - 1$, so $1/2 < b/U < 1$ requires $2 < 10^{n + 1 - 2 E} < 4$, impossible for a power of $10$. Thus all six shapes enter the dyadic plus-gap.

---

### Plus-Gap Congruence Lock

Set $d = W / C$. Substituting $D = m + r_2 - 1$ and [(A2-divisor-five)](#a2-g12) into $\beta / b$ gives

$$
L := \frac{\beta}{b} = 1 + 2 d \cdot 25^E, \qquad L(H + a) = C_0 U + 2(1 + d \cdot 25^E)a.
\tag{A2-divisor-plus-word}
$$

Here $L$ is odd, $v_2(C_0 U) = m + 1$, and for $m \ge 5$ we have $v_2(H + a) = 2D - 1 = 2m + 2 r_2 - 3 > m + 1$. Exact cancellation on the right-hand side forces

$$
\boxed{v_2(1 + d \cdot 25^E) = m.}
\tag{A2-divisor-exponent-lock}
$$

Every possible $d = W / C$ lies in $\lbrace 1, 3, 7, 9, 11, 17, 21 \rbrace$. Since $25^E \equiv 1 \pmod{8}$, we have $v_2(1 + d \cdot 25^E) = 1$ for $d \in \lbrace 1, 9, 17, 21 \rbrace$ and $v_2(1 + d \cdot 25^E) = 2$ for $d \in \lbrace 3, 11 \rbrace$, all contradicting $m \ge 5$. Only $(B, K, C, d) = (2, 20, 3, 7)$ remains, where $r_5 = 0$, $m = 3 E$ with $E \ge 2$, requiring $v_2(7 \cdot 25^E + 1) = 3 E$.

---

### Explicit Logarithmic Bound and Modulo $2^{27}$ Certificate

We prove that for every integer $E \ge 2$,

$$
\boxed{v_2(7 \cdot 25^E + 1) < 3 E.}
\tag{A2-divisor-exponent-lemma}
$$

*Proof.* Apply [Bugeaud (2002), Theorem 2, p. 140](https://doi.org/10.1023/A:1015825809661) with parameters $m_{\mathrm{thm}} = 8$, $g = 1$, $\mu = 4$, $(x_1 / y_1, x_2 / y_2) = (25, -1/7)$, $(b_1, b_2) = (E, 1)$, and $(A_1, A_2) = (25, 8)$. Both numbers are $2$-adic units satisfying $v_2(25 - 1) = v_2(-1/7 - 1) = 3$, $\gcd(8, E, 1) = 1$, and $\Lambda = 25^E + 1/7 \neq 0$. Using the constant $c_1(4) = 66.8$ (which requires no multiplicative independence), Bugeaud's theorem gives

$$
v_8(\Lambda) \le \frac{66.8 \log 25 \log 8}{(\log 8)^4} \left(\max\left\lbrace \log\left(\frac{E}{\log 8} + \frac{1}{\log 25}\right) + \log\log 8 + 0.64,\; 4 \log 8 \right\rbrace\right)^2.
$$

Since $v_8(\Lambda) = \lfloor v_2(7 \cdot 25^E + 1)/3 \rfloor$ and $2 < \log 8 < 3$, $1 < \log 25 < 4$, $\log\log 8 < 2$, this simplifies conservatively to

$$
v_2(7 \cdot 25^E + 1) < 128 \max\lbrace \log(E + 1) + 3,\; 12 \rbrace^2 + 3.
$$

If $v_2(7 \cdot 25^E + 1) \ge 3 E$, then $E < 10^6$: at $E = 10^6$, $9 < \log(E + 1) < 14$ keeps the right-hand side below $128 \cdot 17^2 + 3 = 36995 < 3 \cdot 10^6$, and for $E > 10^6$ the ratio of the upper bound to $E$ decreases strictly.

On the other hand, since $v_2(25^{2^s} - 1) = s + 3$, the multiplicative order of $25$ modulo $2^{27}$ is exactly $2^{24}$. Solving $7 \cdot 25^E + 1 \equiv 0 \pmod{2^{27}}$ yields the unique residue class $E \equiv 11278491 \pmod{2^{24}}$, whose smallest nonnegative representative exceeds $10^6$. For $E \in \lbrace 2, 3, \dots, 8 \rbrace$, direct evaluation gives $v_2(7 \cdot 25^E + 1) \in \lbrace 3, 6, 3, 4, 3, 5, 3 \rbrace$, all strictly less than $3 E$. $\square$

This completes the proof that no $A_2$ candidate satisfies $b_2 \mid b_1 \cdot 10^{m_2}$.

---

<a id="a2-g13"></a>
## A2-G13. Complete Closure of One-Digit-Significand Second Denominators

Dependencies: [A2-G01](a2-reduction.md#a2-g01), [A2-G04](a2-reduction.md#a2-g04), [A2-G05](a2-reduction.md#a2-g05), [A2-G11](a2-reduction.md#a2-g11), [A2-G12](#a2-g12), [C02](common.md#c02), [C05](common.md#c05), together with the $m_2 \in \lbrace 2, 3, 4 \rbrace$ finite certificates.

Verification script: [decimal_rays.py](../checks/a2/decimal_rays.py).

Every $A_2$ candidate with $b_2 = r \cdot 10^t$ ($1 \le r \le 9$, $t \ge 0$) is ruled out unconditionally. Indeed, the $m_2 \in \lbrace 2, 3, 4 \rbrace$ certificates give $n = t + 1 \ge 5$, so $t \ge 4$. From [A2-G01](a2-reduction.md#a2-g01), $M / T < 2/5$ ($B = 1$) and $M / T < 1/5$ ($B = 2$) allow only $(B, r) \in \lbrace (1, 1), (1, 2), (1, 3), (2, 1) \rbrace$, three of which satisfy $b_2 \mid B \cdot 10^n$ and are closed by [A2-G12](#a2-g12). Only $(B, r) = (1, 3)$ remains:

$$
B = 1, \qquad M = 3 \cdot 10^t, \qquad Q = T + M = 13 \cdot 10^t, \qquad t \ge 4.
$$

Again [C05](common.md#c05) and [A2-G04](a2-reduction.md#a2-g04) force tail $2$-adic dominance, [A2-G05](a2-reduction.md#a2-g05) forces tail $5$-adic dominance, and [A2-G11](a2-reduction.md#a2-g11) excludes the common prime $3$ from $b_3$ while forcing the non-decimal part $C$ of $b_3$ to divide $13$. Writing $v_2(b) = t + D$ ($D \ge 2$) and $v_5(b) = t + E$ ($E \ge 1$) yields

$$
b = 10^t \cdot 2^D 5^E C, \qquad C \in \lbrace 1, 13 \rbrace, \qquad q = 3 b, \qquad H = q \mathcal{R}, \qquad y_3 = 3 a, \qquad m \ge 5.
$$

With $C_0 = A T + 10 N$ (note $v_2(C_0) = v_5(C_0) = 1$), $\beta(H - 3a) = 3 U (b C_0 - Q a)$ gives $v_2(H - 3a) = m - D$ and $v_5(H - 3a) = m - E$, while $v_2(y_1^2 + y_2^2) = 2D$ and $v_5(y_1^2 + y_2^2) = 2E$. The $5$-adic plus-gap ($E = m$ with $25^m \mid (H + 3a)$ holds) contradicts $0 < H + 3a < 33 b < 33 \cdot 10^m$ and $(5/2)^5 > 33$, forcing $m = 3 E$. The dyadic minus-gap requires $m = 3 D - 1$, conflicting with $m = 3 E$, forcing the dyadic plus-gap $D = m - 1$ and $v_2(H + 3a) = 2 m - 3$.

Putting $d = 13 / C \in \lbrace 1, 13 \rbrace$, the plus-gap word reads

$$
L(H + 3a) = 3 C_0 U + 6(1 + d \cdot 25^E) a, \qquad L = \frac{\beta}{b} = 1 + 2 d \cdot 25^E.
$$

Because $d \equiv 1 \pmod{4}$ and $a$ is odd, the two right-hand terms have exact $2$-adic valuations $m + 1 \ge 6$ and $2$, forcing $v_2(L(H + 3a)) = 2$, whereas the left-hand side has valuation $2m - 3 \ge 7$, a contradiction. $\square$

---

<a id="a2-g14"></a>
## A2-G14. Unique Surviving Ray $r = 24$ for Two-Digit-Significand Second Denominators

Dependencies: [A2-G01](a2-reduction.md#a2-g01), [A2-G04](a2-reduction.md#a2-g04), [A2-G05](a2-reduction.md#a2-g05), [A2-G11](a2-reduction.md#a2-g11), [A2-G12](#a2-g12), [C02](common.md#c02), [C05](common.md#c05), together with the $m_3 \in \lbrace 1, 2 \rbrace$ finite certificates, the $m_3 \in \lbrace 3, 4, 5, 6 \rbrace$ even-tail bounded dyadic certificate, and the $m_2 \in \lbrace 2, 3, 4 \rbrace$ finite certificates.

Verification script: [decimal_rays.py](../checks/a2/decimal_rays.py) (complete head table, rational windows, $16$ fixed-coefficient modulo $2^{27}$ certificates, $r = 12$ unit obstructions, and $r = 24$ identities).

Any $A_2$ solution with $b_2 = r \cdot 10^t$ ($10 \le r \le 99$, $10 \nmid r$, $t \ge 0$) must lie on the single infinite parameter family indexed by integers $E \ge 3$:

| $b_1$ | $a_1$ | $b_2$ | $b_3$ | $(m_2, m_3)$ |
|---|---|---|---|---|
| $1$ | $2$ | $24 \cdot 10^{2E - 1}$ | $(4/5) \cdot 10^{3E}$ | $(2E + 1, 3E)$ |

In particular, every two-digit head with $b_1 = 2$, or with $b_1 = 1$ and $(a_1, r) \neq (2, 24)$, has zero $A_2$ solutions.

---

### Fixed Heads and Integer Gaps

By the $m_2 \in \lbrace 2, 3, 4 \rbrace$ and $m_3 \in \lbrace 1, 2 \rbrace$ finite certificates, $n = t + 2 \ge 5$ ($t \ge 3$) and $m \ge 3$. Put

$$
u = v_2(r), \qquad v = v_5(r), \qquad r_0 = \frac{r}{2^u 5^v}, \qquad Q_{\ast} = 100 B + r, \qquad R_p = v_p(Q_{\ast}) - v_p(r), \qquad W = \frac{Q_{\ast}}{2^{v_2(Q_{\ast})} 5^{v_5(Q_{\ast})}}.
$$

By [A2-G01](a2-reduction.md#a2-g01), $r \in \lbrace 11, \dots, 39 \rbrace$ when $B = 1$, and $r \in \lbrace 11, \dots, 18 \rbrace$ when $B = 2$ (always $10 \nmid r$, with $r = 19, B = 2$ excluded by $f_2(19/100) < 1$). Across all $35$ admissible heads, $-3 \le R_2 \le 5$, $R_5 \in \lbrace 0, 1 \rbrace$ with $R_5 = 1$ solely at $(1, 25)$, and $R_2 > 2$ solely at $(1, 28)$ where $R_2 = 5$.

Setting $f = t + u$, $F = t + v$, and $e = v_2(B)$, odd tails are excluded by [C05](common.md#c05), and second-denominator $2$-adic dominance by [A2-G04](a2-reduction.md#a2-g04) (forcing $m \le u - e - 4 \le 1$, impossible since $m \ge 3$). Hence $g = v_2(b) = f + D$ with $D \ge 2$ and $J = v_5(b) = F + E$ with $E \ge 1$. By [A2-G11](a2-reduction.md#a2-g11),

$$
b = 10^t \cdot 2^{u + D} 5^{v + E} C_M C_Q, \qquad C_M \mid r_0, \quad \gcd(C_M, r_0 / C_M) = 1, \quad \bigl(p \mid C_M \implies p \equiv 1 \pmod{4}\bigr), \quad C_Q \mid W.
$$

With $V = r_0 / C_M$, $\gcd(r_0, W) = 1$ gives $q = V b$, $H = q \mathcal{R}$, and $y_3 = V a$, with

$$
b \ge 20 \cdot 10^t, \qquad m \ge t + 2 \ge 5, \qquad 0 < H + y_3 < 11 V b < 429 \cdot 10^m.
\tag{A2-rays-height}
$$

Since $v_2(C_0) = v_5(C_0) = 1$ and $E + 1 > R_5$, $\beta(H - y_3) = V U(b C_0 - Q a)$ yields $v_5(H - y_3) = m + R_5 - E$ while $v_5(y_1^2 + y_2^2) = 2 E$. A $5$-adic plus-gap forces $E = m + R_5 \ge m$ and $25^m \mid (H + y_3)$; for $m \ge 7$ this contradicts [(A2-rays-height)](#a2-g14) since $(5/2)^7 > 429$, while for $m \le 6$ the bound $4 \cdot 10^t 5^m \le b < 10^m$ forces $2^m > 4 \cdot 10^t \ge 4000$, impossible. Hence

$$
m = 3 E - R_5.
\tag{A2-rays-five}
$$

At $p = 2$, $D + 1 \le R_2$ can occur only at $(B, r) = (1, 28)$ ($D \le 4$, $f = n$), where [A2-G04](a2-reduction.md#a2-g04) gives $m \le 5$, excluded by the $m_3 \in \lbrace 3, 4, 5, 6 \rbrace$ even-tail bounded dyadic certificate. Otherwise $D + 1 > R_2$, giving $v_2(H - y_3) = m + R_2 - D$ and $v_2(y_1^2 + y_2^2) = 2 D$. The dyadic minus-gap satisfies $m = 3 D - R_2 - 1$, and the dyadic plus-gap satisfies $D = m + R_2 - 1$ and $v_2(H + y_3) = 2 D - 1$.

---

### Head Classification and Unit Obstructions in the Double-Minus Branch

Double-minus requires $3(D - E) = R_2 + 1 - R_5$. Across all $35$ heads, only five satisfy $3 \mid (R_2 + 1 - R_5)$, and each forces $C_M = 1$. Writing $z = (R_2 + 1 - R_5)/3$, we obtain $b / U = \kappa \cdot 10^{t - 2E + R_5}$ with $\kappa = 2^{u + z} 5^v C_Q$:

| $(B, r)$ | $(R_2, R_5)$ | $C_Q$ candidates | $\kappa$ values | Ratios in $(1/2, 1)$ |
|---|---|---|---|---|
| $(1, 12)$ | $(2, 0)$ | $1, 7$ | $8, 56$ | $4/5, 14/25$ |
| $(1, 24)$ | $(-1, 0)$ | $1, 31$ | $8, 248$ | $4/5$ |
| $(1, 25)$ | $(0, 1)$ | $1$ | $25$ | None |
| $(1, 28)$ | $(5, 0)$ | $1$ | $16$ | None |
| $(2, 16)$ | $(-1, 0)$ | $1, 3, 9, 27$ | $16, 48, 144, 432$ | None |

The three surviving ratios $4/5$ (at $r = 12$), $14/25$ (at $r = 12$), and $4/5$ (at $r = 24$) fix $t = 2E - 1$, $t = 2E - 2$, and $t = 2E - 1$, respectively. Testing $(b/U)^{-2} < F(A, r/100, 1)$ from [A2-G01](a2-reduction.md#a2-g01) restricts $A$ to $\lbrace 2, \dots, 6 \rbrace$, $\lbrace 4 \rbrace$, and $\lbrace 2 \rbrace$ respectively. Moreover $t \ge 3$ excludes $E \le 1$ (and $E = 2$ for the second case), while $E = 2$ in the first and third cases gives $m = 6$ with $f \ge n$, ruled out by the $m_3 \in \lbrace 3, 4, 5, 6 \rbrace$ even-tail bounded dyadic certificate. Thus all three double-minus families require $E \ge 3$.

The two $r = 12$ families fail unit congruences on the sphere/word pair (writing $z = 10^E$):
1. **$b = (4/5) z^3$, $M = (6/5) z^2$, $q = 3 b$.** Writing $H - 3 a = 2 z^2 k$ with $\gcd(k, 10) = 1$, the word and sphere equations give $(14 z^2 + 1)k = 15 A z^3 + 15 N z - 21 a$ and $k(H + 3 a) = (72/25) A^2 z^4 + 2 N^2$. Modulo $5$, $k \equiv -a$ and $H + 3 a \equiv a$, forcing $-a^2 \equiv 2 N^2 \pmod{5}$, impossible for units $a, N$.
2. **$b = (14/25) z^3$, $M = (3/25) z^2$, $q = 3 b$.** Writing $H - 3 a = 2 z^2 k$ with $\gcd(k, 10) = 1$, the equations become $(1 + 2 z^2) k = (3/2) A z^3 + 15 N z - 3 a$ and $k(3a + z^2 k) = (441/625) A^2 z^4 + 49 N^2$. Modulo $8$ (since $E \ge 3$), $k \equiv -3 a$ and $3 k a \equiv N^2$, yielding $-9 a^2 \equiv 7 \equiv 1 \pmod{8}$, impossible for odd $a, N$.

Thus only the $r = 24$, $A = 2$ ray survives the double-minus analysis.

---

### Unified Word Lock and Elimination of the Dyadic Plus-Gap

Now examine the dyadic plus-gap across all $35$ heads. Put $d = W / C_Q$. Using [(A2-rays-five)](#a2-g14), $L = C_M + 2 d \cdot 25^E = C_M \beta / b$ satisfies $L H = r_0 \alpha$, giving

$$
L(H + V a) = r_0 C_0 U + 2 V(C_M + d \cdot 25^E) a.
\tag{A2-rays-plus}
$$

When $m \ge 7$, $v_2(r_0 C_0 U) = m + 1$ while $v_2\bigl(L(H + V a)\bigr) = 2 m + 2 R_2 - 3$. Unless $C_M + d \equiv 0 \pmod{8}$, the second term on the right has valuation at most $3 < m + 1$, contradiction. Across the entire $35$-head divisor table, exactly $16$ pairs $(C_M, d)$ satisfy $C_M + d \equiv 0 \pmod{8}$, and all $16$ have $R_5 = 0$ and $R_2 \ge -1$, so $2m + 2 R_2 - 3 > m + 1$ forces exact cancellation:

$$
v_2(C_M + d \cdot 25^E) = m = 3 E, \qquad E \ge 3.
\tag{A2-rays-exponent-lock}
$$

Here are the $16$ pairs together with the unique modulo $2^{24}$ congruence roots $R$ solving $C_M + d \cdot 25^R \equiv 0 \pmod{2^{27}}$:

| $C_M$ | $d$ | $R$ | $C_M$ | $d$ | $R$ |
|---:|---:|---:|---:|---:|---:|
| $1$ | $7$ | $11278491$ | $1$ | $111$ | $4080162$ |
| $1$ | $23$ | $9812409$ | $1$ | $39$ | $9107639$ |
| $17$ | $39$ | $9988485$ | $1$ | $119$ | $10397645$ |
| $1$ | $31$ | $7123260$ | $1$ | $63$ | $6779384$ |
| $13$ | $3$ | $3170470$ | $1$ | $127$ | $6463984$ |
| $29$ | $43$ | $1037599$ | $29$ | $3$ | $10147948$ |
| $13$ | $139$ | $8546749$ | $1$ | $71$ | $5210195$ |
| $17$ | $31$ | $8004106$ | $17$ | $7$ | $12159337$ |

Applying [Bugeaud (2002), Theorem 2](https://doi.org/10.1023/A:1015825809661) as in [A2-G12](#a2-g12) with $(\alpha_1, \alpha_2) = (25, -C_M / d)$, $(b_1, b_2) = (E, 1)$, $A_1 = 25$, $A_2 = \max\lbrace 8, C_M, d \rbrace < 148$ ($\log A_2 < 5$), $m_{\mathrm{thm}} = 8$, $g = 1$, $\mu = 4$ gives

$$
v_2(C_M + d \cdot 25^E) < 256 \max\lbrace \log(E + 1) + 3,\; 12 \rbrace^2 + 3.
$$

Requiring $v_2(C_M + d \cdot 25^E) \ge 3 E$ forces $E < 10^6$ (since $256 \cdot 17^2 + 3 = 73987 < 3 \cdot 10^6$). Yet all $16$ representatives $R$ exceed $10^6$ (so no $E \ge 9$ lies below $10^6$), and all small cases $3 \le E \le 8$ yield valuation strictly below $3 E$.

Finally, consider $m \le 6$ in the dyadic plus-gap. By the $m_3 \in \lbrace 3, 4, 5, 6 \rbrace$ bounded dyadic certificate, $f < e + n$, so every surviving head has $R_2 = 0$; since $(1, 25)$ is already closed by [A2-G12](#a2-g12), $R_5 = 0$ as well, forcing $m = 6$, $E = 2$, $D = 5$, and $b = 800 \cdot 10^t 2^u 5^v C_M C_Q < 10^6$, which requires $t = 3$, $u = v = 0$, $C_M = C_Q = 1$, and $d = 100 B + r \in [111, 139] \cup [211, 218]$ odd. Then [(A2-rays-plus)](#a2-g14) forces $v_2(1 + 625 d) = 6$, equivalent to $d \equiv 47 \pmod{128}$, a class missed by both intervals. $\square$

---

<a id="a2-g15"></a>
## A2-G15. Sum-of-Squares Obstruction and Exact Integer Recovery Windows for $r = 24$

Dependencies: [A2-G01](a2-reduction.md#a2-g01), [A2-G14](#a2-g14), [C02](common.md#c02).

Verification scripts: [decimal_rays.py](../checks/a2/decimal_rays.py), [rational_recovery.py](../checks/a2/rational_recovery.py).

For the unique surviving two-digit head $r = 24$ ($E \ge 3$, $z = 10^E$), any exact candidate forces

$$
S_E = 816 \cdot 100^E - 31
$$

to be a sum of two rational squares (in particular $v_p(S_E) \equiv 0 \pmod{2}$ for every prime $p \equiv 3 \pmod{4}$), and confines the integer gap parameter $k$ (whose prime divisors all satisfy $p \equiv 1 \pmod{4}$) to $5 z < k < (174/31) z$.

### Exact Recovery System and Windows

Specializing [A2-G14](#a2-g14) puts $A = 2$, $B = 1$, $T = 10 z^2$, $M = (12/5) z^2$, $U = z^3$, $b = (4/5) z^3$, $q = 3 b$, with numerators $N = a_2$ and $a = a_3$ satisfying $z^2/10 \le N < z^2$, $U \le a < 2 b$, and $\gcd(N, M) = \gcd(a, b) = 1$. Since $v_2(H - 3a) = 2E - 1$ and $v_5(H - 3a) = 2E$, put

$$
H - 3 a = \frac{z^2}{2} k, \qquad k \in \mathbb{Z}_{>0}, \quad \gcd(k, 10) = 1.
$$

Substituting into the word and sphere equations gives

$$
\left(1 + \frac{31}{2} z^2\right) k = 120 z^3 + 60 N z - 93 a,
\tag{A2-ray24-word}
$$

$$
k\left(3 a + \frac{z^2}{4} k\right) = \frac{576}{25} z^4 + N^2.
\tag{A2-ray24-sphere}
$$

Conversely, any integers $(N, a, k)$ in the original digit and coprimality ranges satisfying both equations reconstruct $H = 3 a + z^2 k / 2$ solving the exact lift. Setting $s = N / z^2$, [A2-G01](a2-reduction.md#a2-g01) gives

$$
\left(\frac{a}{b}\right)^2 < F(s) := \frac{625(2 + s)^2}{961} - 4 - \frac{25 s^2}{144},
$$

with $F'(s) = 2500/961 + (65975/69192) s > 0$ and $F(24/25) = 36956/24025 < 25/16$, so $a/b \ge 5/4$ forces $N > (24/25) z^2$. Likewise $(a/U)^2 < (16/25) F(1) = 232439/216225 < 441/400$ gives $a < (21/20) U$. If $k \le 5 z$, then $k\bigl(3a + z^2 k / 4\bigr) < 5 z \bigl((63/20) z^3 + (5/4) z^3\bigr) = 22 z^4 < (576/25) z^4 + N^2$, contradicting [(A2-ray24-sphere)](#a2-g15). Similarly $N < z^2$ and $a \ge z^3$ in [(A2-ray24-word)](#a2-g15) give $(1 + 31 z^2 / 2) k < 87 z^3$, establishing

$$
\boxed{\frac{24}{25} z^2 < N < z^2, \qquad z^3 \le a < \frac{21}{20} z^3, \qquad 5 z < k < \frac{174}{31} z.}
\tag{A2-ray24-window}
$$

Because $N^2 + (24 z^2 / 5)^2$ in [(A2-ray24-sphere)](#a2-g15) has coprime summands ($\gcd(N, 2M) = 1$), no prime $p \equiv 3 \pmod{4}$ can divide $k$; hence every prime divisor of $k$ satisfies $p \equiv 1 \pmod{4}$, and in particular $k \equiv 1 \pmod{4}$.

---

### Exponent-Only Sum-of-Squares Norm Identity

Eliminating $a$ produces the quadratic relation

$$
P(N, k, z) := 31 N^2 - 60 z N k + \left(1 + \frac{31}{4} z^2\right) k^2 - 120 z^3 k + \frac{17856}{25} z^4 = 0.
$$

Define the integers

$$
\Delta = 2639 z^2 - 124, \qquad S = 816 z^2 - 31, \qquad X = 31 N - 30 z k, \qquad Y = \Delta k + 7440 z^3, \qquad V = \frac{2976}{5} z^2.
$$

Completing the square yields $Y^2 - 4 \Delta X^2 = V^2 S$, and substituting $\Delta = 4 S - 625 z^2$ transforms this identically into

$$
\boxed{Y^2 + (50 z X)^2 = S \bigl(V^2 + (4 X)^2\bigr).}
\tag{A2-ray24-norm}
$$

Since $V > 0$, $S = \left\lvert \frac{Y + 50 z X i}{V + 4 X i} \right\rvert^2$ is a sum of two rational squares. Because any nonzero sum of two integer squares has even $p$-adic valuation at every $p \equiv 3 \pmod{4}$, taking $p$-adic valuations across [(A2-ray24-norm)](#a2-g15) forces $v_p(S)$ to be even.

---

### Four Unbounded Exponential Periodicity Exclusions

For each prime $p \equiv 3 \pmod{4}$ below, $d_p$ and $d_{p^2}$ denote the multiplicative orders of $100$ modulo $p$ and $p^2$, while $r_p$ and $r_{p^2}$ are the unique solutions to $816 \cdot 100^E \equiv 31 \pmod{p, p^2}$:

| $p$ | $d_p$ | $r_p$ | $d_{p^2}$ | $r_{p^2}$ |
|---:|---:|---:|---:|---:|
| $19$ | $9$ | $6$ | $171$ | $96$ |
| $71$ | $35$ | $9$ | $2485$ | $1549$ |
| $79$ | $13$ | $9$ | $1027$ | $815$ |
| $139$ | $23$ | $5$ | $3197$ | $189$ |

Whenever $E \equiv r_p \pmod{d_p}$ and $E \not\equiv r_{p^2} \pmod{d_{p^2}}$, we obtain $v_p(S_E) = 1$, unconditionally eliminating that infinite arithmetic progression of exponents $E$. Remaining exponents satisfying the sum-of-squares condition (such as $E = 13$, where $816 \cdot 100^{13} - 31 = 83674539967313^2 + 273127390353400^2$) pass to the $2$-dimensional lattice scan for $3 \le E \le 200000$ in [a2-ray24.md#a2-f13](a2-ray24.md#a2-f13).

---

<a id="a2-g16"></a>
## A2-G16. Rational-Plane Norm Equivalence and Two-Variable Integer System for $r = 24$

Dependencies: [C01](common.md#c01), [C02](common.md#c02), [C05](common.md#c05), [A2-G01](a2-reduction.md#a2-g01), [A2-G14](#a2-g14), [A2-G15](#a2-g15).

Verification script: [rational_recovery.py](../checks/a2/rational_recovery.py) ($E = 13$ exact rational witness, sign identities, and real-arc bounds).

### Unified Rational Circle on the Denominator Plane

Fix rational coefficients $(t_1, t_2, t_3, \beta)$ with $C := \beta + t_3 > 0$, put $\Delta = t_1^2 + t_2^2 + t_3^2 - \beta^2$, and consider the homogeneous system

$$
R^2 = r_1^2 + r_2^2 + r_3^2, \qquad \beta R = t_1 r_1 + t_2 r_2 + t_3 r_3.
\tag{A2-rat-plane}
$$

Any nonzero solution has $R + r_3 \neq 0$ (otherwise $r_1 = r_2 = 0$, and $C > 0$ forces all variables to vanish). Setting $x = r_1 / (R + r_3)$ and $y = r_2 / (R + r_3)$, the sphere gives $(R - r_3)/(R + r_3) = x^2 + y^2$, and the linear plane transforms identically into the circle

$$
\boxed{(C x - t_1)^2 + (C y - t_2)^2 = \Delta.}
\tag{A2-rat-circle}
$$

Conversely, any rational solution $(\rho, \sigma)$ to $\rho^2 + \sigma^2 = \Delta$ produces $x = (t_1 + \rho)/C$, $y = (t_2 + \sigma)/C$, and the exact rational solution $r_{1,0} = x$, $r_{2,0} = y$, $r_{3,0} = (1 - x^2 - y^2)/2$, $R_0 = (1 + x^2 + y^2)/2$ (rescaled by $A / (B x)$ when $r_1 = A / B$ is prescribed on $x > 0$). Once a single rational point $(\rho_0, \sigma_0)$ exists, rational stereographic parametrization

$$
\rho(t) = \frac{\rho_0(1 - t^2) - 2 \sigma_0 t}{1 + t^2}, \qquad \sigma(t) = \frac{\sigma_0(1 - t^2) + 2 \rho_0 t}{1 + t^2} \qquad (t \in \mathbb{Q})
$$

is dense on the real circle. Hence, whenever a prescribed open first-coordinate arc on the sphere–plane intersection is nonempty, rational solutions exist on that arc if and only if $\Delta$ is a sum of two rational squares.

In $A_2$, $(t_1, t_2, t_3) = (B T U, 10 M U, b)$ and $\beta = (B T + M) U + b$. Cauchy–Schwarz rules out $\Delta < 0$, while $\Delta = 0$ forces proportionality $r_3 = A b / (B^2 T U) < A / (B^2 T) \le 8/100 < 1$, contradicting $r_3 > 1$. Thus every $A_2$ configuration lies in the strictly positive circle regime $\Delta > 0$, showing that rational elimination alone cannot surpass the [C05](common.md#c05) norm criterion whenever a nonempty open real arc exists.

---

### Strict Open Real Arc Across All Exponents $E \ge 3$ of $r = 24$

For $E \ge 3$ and $z = 10^E$ on the $r = 24$ ray, [C05](common.md#c05) gives

$$
\boxed{\Delta_{\mathrm{dec}} = \frac{16}{25} z^8 (816 z^2 - 31) = \left(\frac{4}{5} z^4\right)^2 S_z, \qquad S_z = 816 z^2 - 31,}
\tag{A2-ray24-den-norm}
$$

showing direct equivalence with the sum-of-squares condition of [A2-G15](#a2-g15).

To establish a nonempty open real arc inside [(A2-ray24-window)](#a2-g15), fix $N = (49/50) z^2$ and set $a = v z^3$, so the concatenation ratio is $R_z(v) = \frac{5\bigl((20 + 49/5) z^2 + v\bigr)}{2(31 z^2 + 2)}$. Putting $F_z(v) = R_z(v)^2 - 4 - (49/120)^2 - (5 v / 4)^2$, direct rational evaluation gives

$$
F_z(1) = \frac{640139 z^4 - 4866124 z^2 - 240004}{14400(31 z^2 + 2)^2} > 0, \qquad F_z(21/20) = -\frac{6304669 z^4 + 19535596 z^2 + 960016}{57600(31 z^2 + 2)^2} < 0,
$$

with $F_z'(v) = -\frac{5 z^2(4805 v z^2 + 620 v - 596)}{8(31 z^2 + 2)^2} < 0$ for all $z \ge 1000$ and $1 \le v \le 21/20$. Thus every $E \ge 3$ admits a unique real root $v \in (1, 21/20)$ where $k / z = (120 + 60 \cdot 49/50 - 93 v)/(31/2 + 1/z^2) \in (5, 174/31)$ strictly interior to [(A2-ray24-window)](#a2-g15). Consequently, rational relaxations $(N, a, k) \in \mathbb{Q}^3$ inside the strict interior of [(A2-ray24-window)](#a2-g15) exist for $E \ge 3$ if and only if

$$
\boxed{816 \cdot 100^E - 31 \text{ is a sum of two rational squares.}}
\tag{A2-ray24-rational-iff}
$$

---

### Exact Non-Integral Witness at $E = 13$

Using $816 \cdot 100^{13} - 31 = 83674539967313^2 + 273127390353400^2$ and setting $t = -4/9$ in the rational circle parametrization recovers $(\rho, \sigma)$ and

$$
D = 2639 z^2 - 124, \qquad V = \frac{2976}{5} z^2, \qquad X = \frac{\sigma V}{50 z - 4 \rho}, \qquad Y = \rho V - 4 \sigma X,
$$

$$
k = \frac{Y - 7440 z^3}{D}, \qquad N = \frac{X + 30 z k}{31}, \qquad a = \frac{120 z^3 + 60 N z - (1 + 31 z^2 / 2) k}{93}.
$$

Verified in exact rational arithmetic by [rational_recovery.py](../checks/a2/rational_recovery.py), this yields $N / z^2 \approx 0.9677704730727729$, $k / z \approx 5.482219320744378$, and $a / z^3 \approx 1.0009874076648226$, all strictly inside the [A2-G15](#a2-g15) windows while solving the rational word and sphere equations—failing only integrality.

---

### Bidirectional Integer Recovery System in Two Unknowns

Put $P(N, k, z) = 31 N^2 - 60 z N k + (1 + 31 z^2 / 4) k^2 - 120 z^3 k + (17856/25) z^4$ and $L = 120 z^3 + 60 N z - (1 + 31 z^2 / 2) k$. An exact integer candidate exists on the $r = 24$ ray ($E \ge 3$, $z = 10^E$) if and only if there exist integers $N, k \in \mathbb{Z}$ satisfying

$$
\boxed{
\begin{gathered}
P(N, k, z) = 0, \qquad \gcd(N, 30) = 1, \qquad \gcd(k, 310) = 1, \\
\frac{24}{25} z^2 < N < z^2, \qquad 5 z < k < \frac{174}{31} z, \qquad 93 z^3 \le L < \frac{1953}{20} z^3.
\end{gathered}
}
\tag{A2-ray24-integer-iff}
$$

*Proof.* Necessity follows directly from [A2-G15](#a2-g15), $\gcd(N, M) = 1 \iff \gcd(N, 30) = 1$, and $31 \nmid k$ (since $p = 31 \equiv 3 \pmod{4}$ cannot divide the primitive sum of squares $N^2 + (24 z^2 / 5)^2$). For sufficiency, $z \equiv 1 \pmod{3}$ gives $1 + 31 z^2 / 2 \equiv 0 \pmod{3}$ so $3 \mid L$; clearing fixed denominators modulo $31$ gives $P \equiv k(k + 2 z N + 4 z^3) \pmod{31}$ and $L \equiv -(k + 2 z N + 4 z^3) \pmod{31}$, so $P = 0$ and $31 \nmid k$ force $31 \mid L$. Thus $93 \mid L$ and $a = L / 93 \in \mathbb{Z}$. Modulo $2$ and $5$, $L \equiv -k$ makes $\gcd(a, 10) = 1$, whence $\gcd(a, b) = 1$, while $\gcd(N, 30) = 1$ gives $\gcd(N, M) = 1$. The box constraints ensure $\operatorname{digits}(N) = 2E$, $\operatorname{digits}(M) = 2E + 1$, $\operatorname{digits}(a) = 3E + 1$, $\operatorname{digits}(b) = 3E$. Finally, the identity

$$
k\left(3 \frac{L}{93} + \frac{z^2}{4} k\right) - \frac{576}{25} z^4 - N^2 = -\frac{P(N, k, z)}{31}
$$

recovers the sphere equation and $H = 3 a + z^2 k / 2 > 0$, restoring the full exact lift. $\square$

---

<a id="a2-g18"></a>
## A2-G18. Effective Dichotomy and Double-Minus Shape for Any Fixed Second-Denominator Head

Dependencies: [A2-G01](a2-reduction.md#a2-g01), [A2-G04](a2-reduction.md#a2-g04), [A2-G05](a2-reduction.md#a2-g05), [A2-G11](a2-reduction.md#a2-g11), [A2-G12](#a2-g12), [C02](common.md#c02), [C03](common.md#c03), [C05](common.md#c05), and [Bugeaud (2002), Theorem 2](https://doi.org/10.1023/A:1015825809661).

Write any second denominator as $M = r \cdot 10^t$ with $10 \nmid r$, and set $l = 1 + \operatorname{digits}(r)$. Whenever $\max(t, m_3) > 2 \cdot 10^8 l^2$, both the $2$-adic and $5$-adic minus-gaps must dominate simultaneously, forcing single-exponent parametrizations and explicit congruence unit-square constraints.

### Valuations and Support Induced by a Fixed Head

Retain $(A, B, N, M, a, b) = (a_1, b_1, a_2, b_2, a_3, b_3)$, $T = 10^{m_2}$, $U = 10^m$, $m = m_3$, $Q = B T + M$, $C_0 = A T + 10 N$, and put

$$
\begin{aligned}
s &= \operatorname{digits}(r), & m_2 &= s + t, & Q_{\ast} &= B \cdot 10^s + r, \\
u &= v_2(r), & v &= v_5(r), & r_0 &= \frac{r}{2^u 5^v}, \\
R_2 &= v_2(Q_{\ast}) - u, & R_5 &= v_5(Q_{\ast}) - v, & W &= \frac{Q_{\ast}}{2^{v_2(Q_{\ast})} 5^{v_5(Q_{\ast})}}.
\end{aligned}
$$

Since $r < 10^s$ and $Q_* < 3 \cdot 10^s < 10^l$, we have $\lvert R_2 \rvert < 4 l$ and $\lvert R_5 \rvert < 2 l$. If $t \le 1$, [C03](common.md#c03) gives $m \le 6 m_2 \le 6(s + 1) \le 6 l$. Assume $t \ge 2$, so $v_2(C_0) = v_5(C_0) = 1$, odd tails are excluded by [C05](common.md#c05), and second-denominator $2$-adic dominance by [A2-G04](a2-reduction.md#a2-g04) implies $m \le u - v_2(B) - s - 2 < 4 l$ and hence $t < 3 m < 12 l$. Thus the tail denominator dominates $2$-adically.

Put $v_2(b) = t + u + D$ ($D \ge 2$ via [C05](common.md#c05)) and $v_5(b) = t + v + E$ ($E \ge 1$ via [A2-G05](a2-reduction.md#a2-g05)). By [A2-G11](a2-reduction.md#a2-g11),

$$
b = 10^t \cdot 2^{u + D} 5^{v + E} C_M C_Q, \qquad C_M \mid r_0, \quad C_Q \mid W,
$$

with $C_M$ unitary in $r_0$ supported on primes $p \equiv 1 \pmod{4}$ and $\gcd(r_0, W) = 1$. Setting $V = r_0 / C_M$ and $d = W / C_Q$ yields $q = V b$, $H = q \mathcal{R}$, $y_3 = V a$, and $m \ge t + 2$. In $\beta(H - V a) = V U(b C_0 - Q a)$, if $D + 1 \le R_2$ then $v_2(H - V a) \ge m + 1$ forces $m \le 2 D - 2 \le 2 R_2 - 4$, while if $E + 1 \le R_5$ then $v_5(H - V a) \ge m + 1$ forces $m \le 2 R_5 - 3$. Outside these bounded regimes,

$$
v_2(H - V a) = m + R_2 - D, \qquad v_5(H - V a) = m + R_5 - E,
$$

with $v_2(y_1^2 + y_2^2) = 2 D$ and $v_5(y_1^2 + y_2^2) = 2 E$.

---

### Effective Bounds on All Plus-Gap Branches

If the $5$-adic minus-gap vanishes ($E = m + R_5$), then $5^{2E} \mid (H + V a) < 11 r_0 \cdot 10^m$ gives $(5/2)^m < 11 r_0 \cdot 5^{-2 R_5}$, forcing $m < 12 l$ (since $(5/2)^{8l} > 5^{4l}$ and $(5/2)^{4l} > 11 r_0$). Otherwise $m = 3 E - R_5$.

Now suppose the dyadic minus-gap has valuation $1$ ($D = m + R_2 - 1$). Putting $J = C_M + 2 d \cdot 25^E = C_M \beta / b$ gives

$$
J(H + V a) = r_0 U C_0 + 2 V(C_M + d \cdot 25^E) a.
$$

For $m > \max(2, 4 - 2 R_2)$, $v_2\bigl(J(H + V a)\bigr) = 2 m + 2 R_2 - 3 > m + 1 = v_2(r_0 U C_0)$, forcing $v_2(C_M + d \cdot 25^E) = m$ and hence $C_M + d \equiv 0 \pmod{8}$. Applying [Bugeaud (2002), Theorem 2](https://doi.org/10.1023/A:1015825809661) to $(25, -C_M / d)$ and $(E, 1)$ with $m_{\mathrm{thm}} = 8$, $g = 1$, $\mu = 4$, $A_1 = 25$, and $A_2 = \max(8, C_M, d) < 10^l$ gives

$$
m < 51 \log(A_2) \max\lbrace \log(E + 1) + 3,\; 12 \rbrace^2 + 3.
$$

Using $A_2 < 10^l$ and $\log(E + 1) + 3 \le 12 E^{1/4}$ ($E \ge 1$) yields $m < 22032 l \sqrt{E} + 3$; combining with $3 E = m + R_5$ and $\lvert R_5 \rvert < 2 l$ forces $\sqrt{E} < 8000 l$ and $m < 2 \cdot 10^8 l^2$ (whence $t \le m - 2 < 2 \cdot 10^8 l^2$).

---

### Large-Exponent Double-Minus Family and Unit-Square Congruences

For $\max(t, m) > 2 \cdot 10^8 l^2$, both minus-gaps hold, forcing

$$
m = 3 E - R_5, \qquad D = E + e_0, \qquad e_0 = \frac{R_2 + 1 - R_5}{3} \in \mathbb{Z}.
$$

Integrality of $e_0$ excludes $R_2 = R_5 = 0$, so either $2^{s + v_2(B)} \mid r$ or $5^s \mid r$. For each fixed $(B, r, C_M, C_Q)$, the strict tail window $b / U \in (1/2, 1)$ (or $(5/6, 1)$ when $B = 2$) determines at most one integer $j$ satisfying

$$
\frac{b}{U} = 2^{u + e_0} 5^v C_M C_Q \cdot 10^j, \qquad t = 2 E + j - R_5,
$$

expressing $M = M_* z^2$ and $b = b_* z^3$ in terms of $z = 10^E$ with fixed rationals $M_* = r \cdot 10^{j - R_5}$ and $b_* = 2^{u + e_0} 5^v C_M C_Q \cdot 10^{j - R_5}$. Putting $\lambda = 2^{2 e_0 - 1}$ and writing $H - V a = \lambda z^2 k$ ($\gcd(k, 10) = 1$), $\beta / b = 1 + \lambda(d / C_M) z^2$, the word and sphere equations become

$$
\begin{aligned}
\frac{\beta}{b} k &= \frac{V U C_0}{\lambda z^2} - \frac{V d}{C_M} a, \\
V k a + 2^{2 e_0 - 2} z^2 k^2 &= C_Q^2 \left(\left(\frac{M A}{B}\right)^2 + N^2\right).
\end{aligned}
$$

Whenever $m > 2 \cdot 10^8 l^2$, $E = (m + R_5)/3$ exceeds $\max(R_5 + 2 e_0 + 1, 3 - e_0, R_5, 1)$ and $t \ge 3$ (since $\lvert j \rvert \le 3 l + 1$). Reducing modulo $8$ and modulo $5$ eliminates the $z$-divisible terms, leaving $k \equiv -(V d / C_M) a$ and $V k a \equiv C_Q^2 N^2$, hence the unit-square constraints

$$
C_M d \equiv 7 \pmod{8}, \qquad C_M d \equiv 1 \text{ or } 4 \pmod{5}.
$$

---

<a id="a2-g19"></a>
## A2-G19. Finiteness of All $A_2$ Solutions Along Any Fixed Significand Head

Dependencies: [A2-G18](#a2-g18), [C11](common.md#c11), the [p-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf), and [Siegel's S-integer theorem](https://annals.math.princeton.edu/2004/160-2/p09).

For every positive integer $r$ with $10 \nmid r$, there exist only finitely many $A_2$ solutions satisfying $b_2 = r \cdot 10^t$ ($t \ge 0$), including on the surviving double-minus ray $r = 24$.

### Quadric Surface of a Double-Minus Family

By [A2-G18](#a2-g18), exponents below $2 \cdot 10^8 l^2$ fall into a finite box decidable by [C11](common.md#c11), leaving finitely many fixed-coefficient double-minus families. Fix one such family and a first block $(A, B)$ among the $13$ admissible choices, writing $M = M_* z^2$, $T = T_* z^2$, $U = U_* z^3$ with $z = 10^E$. Using $w_0 = \lambda d / C_M$, $L_1 = V U_* A T_* / \lambda$, $L_2 = 10 V U_* / \lambda$, $L_3 = V d / C_M$, the word and sphere equations write as

$$
\begin{aligned}
(1 + w_0 z^2) k &= L_1 z^3 + L_2 z N - L_3 a, \\
V k a + \frac{\lambda}{2} z^2 k^2 &= C_Q^2 \left(N^2 + \frac{M_{\ast}^2 A^2}{B^2} z^4\right).
\end{aligned}
$$

Eliminating $a$ and completing the square via $X = C_Q^2 N - (V L_2 / (2 L_3)) z k$ yields the rational quadric

$$
X^2 = c_0 k^2 + c_2 z^2 k^2 + c_3 z^3 k + c_4 z^4, \qquad c_0 = -\frac{C_Q^2 V}{L_3} < 0, \qquad c_4 = -\frac{C_Q^4 M_{\ast}^2 A^2}{B^2} < 0,
\tag{A2-fixed-head-quadric}
$$

where $c_2 = (V L_2 / L_3)^2 / 4 - C_Q^2 \lambda / 2$ and $c_3 = C_Q^2 V L_1 / L_3$. From $H - V a = \lambda z^2 k$, $\mathcal{R} < 9$, and $b \asymp z^3$ we have $k = O(z)$ and $X = O(z^2)$; moreover $\gcd(k, 10) = 1$ and $X$ has bounded denominator.

---

### Proper Zariski-Closed Subsets via $19$ Linear Forms on a Cubic Threefold

Put $(u, v, w, t) = (X, k, z^2 k, z^3)$, so [(A2-fixed-head-quadric)](#a2-g19) becomes the homogeneous cubic threefold

$$
F = w u^2 - c_0 w v^2 - c_2 v w^2 - c_3 v w t - c_4 v t^2 = 0.
\tag{A2-fixed-head-cubic}
$$

On the affine chart $v = 1$, $w \neq 0$, the equation $u^2 = c_0 + c_2 w + c_3 t + c_4 t^2 / w$ has a simple pole at $w = 0$ and is therefore not a square in $\overline{\mathbb{Q}}(w, t)$; since $F$ has no $v$ or $w$ factor, $F = 0$ is geometrically irreducible, so the $20$ cubic monomials satisfy only the single linear relation $F = 0$.

- **At $v = \infty$.** Omit the monomial $w u^2$ and keep the other $19$ linearly independent cubic monomials. Since $(u, v, w, t)$ grow like $(z^2, z, z^3, z^3)$, all $20$ cubic monomials have total weight $135$, and removing $w u^2$ (weight $7$) leaves a product of $O(z^{128})$ and maximum coordinate $O(z^9)$.
- **At $p \in \lbrace 2, 5 \rbrace$.** Because $k$ is a unit at $2$ and $5$, if $c_0$ is a non-square in $\mathbb{Q}_p$, dividing [(A2-fixed-head-quadric)](#a2-g19) by $k^2$ gives a limit $c_0 \neq 0$ as $z \to 0$ $p$-adically, leaving only finitely many $E$. Otherwise pick $\alpha_p \in \mathbb{Q}_p$ with $\alpha_p^2 = c_0$ matching the sign sequence (passing to a subsequence) for which $v_p(X - \alpha_p k) \ge 2E - O(1)$. Subtracting the higher-order terms defines

$$
u' = u - \alpha_p v - \frac{c_2}{2 \alpha_p} w - \frac{c_3}{2 \alpha_p} t, \qquad v_p(u') \ge 4 E - O(1),
$$

since $2 \alpha_p k u' = c_4 z^4 - (X - \alpha_p k)^2$. Thus $(u', v, w, t)$ have $p$-adic valuation weights $(4, 0, 2, 3)$ up to $O(1)$. Omitting $v t^2$ (whose coefficient in the transformed cubic is $-c_4 \neq 0$) leaves $19$ linearly independent cubic forms in $(u', v, w, t)$ of total weight at least $135 - 6 = 129$, whose normalized $p$-adic product is $O(z^{-129})$ at each $p \in \lbrace 2, 5 \rbrace$ (and in fact $O(z^{-129})$ combined over $\lbrace 2, 5 \rbrace$ using $z = 10^E$ normalized at both $2$ and $5$ simultaneously!).

Clearing fixed denominators from the $19$ monomials yields primitive integer $19$-tuples of height $O(z^9)$—their common content divides a fixed multiple of $\gcd(k^3, z^9) = O(1)$—whose product over $S = \lbrace \infty, 2, 5 \rbrace$ is $O(z^{128 - 129}) = O(z^{-1})$. For sufficiently large $z$, the [p-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf) forces all solution images into finitely many proper linear subspaces, pulling back under $(u, v, w, t) = (X, k, z^2 k, z^3)$ (which recovers $z^2 = w/v$, $k = z^3 / (t/v)$, and $X = (u/v) k$ with at most two square-root branches on $v w t \neq 0$) to a proper Zariski-closed union of finitely many curves and points on [(A2-fixed-head-quadric)](#a2-g19).

---

### Finiteness Along Every Curve via Siegel's Theorem

Any curve carrying infinitely many original candidates has unbounded $E$ (by the finite numerator boxes at fixed $E$), and restricting to a $\mathbb{Q}$-irreducible component invariant under Galois (otherwise rational points lie in a finite conjugate intersection) produces a smooth projective curve $\widetilde{C}$ over $\mathbb{Q}$ on which $z, z^{-1}, k, X$ are $S$-integers for a finite set of places $S$. Removing all poles of $z, z^{-1}, k, X$, [Siegel's S-integer theorem](https://annals.math.princeton.edu/2004/160-2/p09) forces $\widetilde{C}$ to have genus $0$ and at most two punctured geometric points. Since nonconstant $z$ has at least one zero and one pole, those two points are uniquely the zero and pole of $z$, both $\mathbb{Q}$-rational. Choosing a rational parameter $s$ placing them at $0, \infty$ gives $z = \gamma s^d$ ($d \ge 1$, $\gamma \in \mathbb{Q}^*$) and makes $k(s), X(s)$ Laurent polynomials.

Along the infinite $A_2$ sequence, $v_2(s) = (E - v_2(\gamma))/d \to \infty$, while $k$ and $X$ have bounded $2$-adic denominators, forbidding poles at $s = 0$. Evaluating [(A2-fixed-head-quadric)](#a2-g19) at $s = 0$ gives $X(0)^2 = c_0 k(0)^2$ in $\mathbb{Q}$. Because $c_0 < 0$, this forces $k(0) = X(0) = 0$, making $v_2(k) \to \infty$ along the sequence, contradicting $\gcd(k, 10) = 1$. Hence each curve contains finitely many candidates, proving finiteness across every fixed head $r$. $\square$

---

<a id="a2-g20"></a>
## A2-G20. Local $\mathbb{Z}_p$ Feasibility of $r = 24$ Integer Recovery

Dependencies: [A2-G15](#a2-g15), [A2-G16](#a2-g16).

For any $E \ge 3$, the two-variable integer system [(A2-ray24-integer-iff)](#a2-g16) (including the coprimality conditions $\gcd(N, 30) = \gcd(k, 310) = 1$) admits local solutions in $\mathbb{Z}_p$ for every prime $p$ simultaneously (with independent coordinates per prime) if and only if $S = 816 \cdot 100^E - 31$ is a sum of two rational squares.

*Proof.* Put $z = 10^E$, $d = 2639 z^2 / 4 - 31$, $c = (744 z^2 / 5)^2$, and $J = 3720 z^3$. Completing the square puts $P(N, k, z) = 0$ in the form

$$
X^2 = d k^2 + J k - c, \qquad X = 31 N - 30 z k.
$$

- **Primes $p \notin \lbrace 2, 3, 5, 31 \rbrace$.** Coprimality is vacuous and $N \leftrightarrow X$ is invertible in $\mathbb{Z}\sb p$. If $p \mid d$, then $p \nmid J$; choosing any $X \in \mathbb{Z}\sb p$ leaves a linear Hensel lift in $k$. If $p \nmid d$, completing the square again gives $Y^2 - d Z^2 = 4 c S$ with $Y = 2 d k + J$ and $Z = 2 X$. If $d$ is a square in $\mathbb{Z}\sb p$, factoring $(Y - \sqrt{d} Z)(Y + \sqrt{d} Z) = 4 c S$ admits an immediate unit lift $(1, 4 c S)$. If $d$ is a non-square unit, $Y^2 - d Z^2$ is the norm form of the unramified quadratic extension $\mathbb{Z}\sb{p^2} / \mathbb{Z}\sb p$, taking all nonzero values of even $p$-adic valuation via Hensel lifting from $\mathbb{F}\sb{p^2}^* \to \mathbb{F}\sb p^*$. Since $4 d = 4 S - 625 z^2$, any $p \mid S$ has $p \nmid d$, and $d$ is non-square modulo $p$ precisely when $p \equiv 3 \pmod{4}$. Thus $\mathbb{Z}\sb p$-solvability holds if and only if $v_p(S)$ is even for every $p \equiv 3 \pmod{4}$.
- **Primes $p \in \lbrace 2, 3, 5, 31 \rbrace$.** Taking $k = 1$ gives $d + J - c \equiv 1 \pmod{8}$ and $\equiv 4 \pmod{5}$, supplying unit square Hensel lifts for $X$ (hence unit $N$) at $p = 2, 5$. At $p = 3$, $z \equiv 1 \pmod{3}$ gives $P \equiv N^2 + 2 k^2 \pmod{3}$, lifting $(k, N) = (1, 1)$ with unit $N$. At $p = 31$, taking $k = 1$ in $P \equiv k(k + 2 z N + 4 z^3) \pmod{31}$ yields a unique non-degenerate root $N \pmod{31}$ that lifts to $\mathbb{Z}_{31}$. $\square$

For example, $E = 13$ satisfies every local $\mathbb{Z}_p$ constraint as well as the strict real arc of [A2-G16](#a2-g16); global exclusion of $3 \le E \le 200000$ uses growing moduli coupled with the integer boxes in [a2-ray24.md#a2-f13](a2-ray24.md#a2-f13).

---

For the $3 \le E \le 200000$ lattice scan, low-genus effective determinant reductions, Cayley four-node blowup and effective Vojta reduction, bi-quaternionic lifts, and six structural barriers on $r = 24$, see [a2-ray24.md](a2-ray24.md).
