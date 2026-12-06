# Common Reductions and Global Necessary Conditions

This document establishes the foundational reduction of the three-block decimal concatenation Exact Lift problem and the shared cross-branch necessary conditions. Positive weighted averaging partitions all possible candidates exhaustively into three anomalous chambers (**A2**, **DD**, and **A1**). Joint recovery on the integer sphere and the concatenated linear equation, full prime-power complement divisibility, the decimal Gaussian norm, and modulo $9$ congruence obstructions place all subsequent branches on a single canonical spine and yield a uniform effective height bound once the last two denominator digit lengths $(m_2, m_3)$ are fixed.

---

<a id="c01"></a>
## C01. Original Problem, Carriers, and Three Exhaustive Branches

Every triple of reduced positive rational blocks reduces cleanly to the three anomalous branches A2, DD, and A1 via the positive weighted average of the carrier coordinates.

### Basic Data

For $i = 1, 2, 3$, let

$$
r_i = \frac{a_i}{b_i} > 0, \qquad \gcd(a_i, b_i) = 1,
$$

where $a_i, b_i \in \mathbb{Z}_{>0}$ have no leading zeros in base $10$. Write

$$
n_i = \operatorname{digits}(a_i), \qquad m_i = \operatorname{digits}(b_i),
$$

for their decimal digit lengths, and define the digit-length excesses

$$
\boxed{s_i = n_i - m_i.}
$$

The decimal concatenations of the numerators and denominators are

$$
\boxed{
\alpha = a_1 \cdot 10^{n_2+n_3} + a_2 \cdot 10^{n_3} + a_3,
}
$$

$$
\boxed{
\beta = b_1 \cdot 10^{m_2+m_3} + b_2 \cdot 10^{m_3} + b_3.
}
$$

The target theorem is

$$
\boxed{
\text{No triple of reduced positive rationals satisfies }
\frac{\alpha}{\beta} = \sqrt{r_1^2 + r_2^2 + r_3^2}.
}
$$

Throughout the proofs we denote the Euclidean norm on the right-hand side by

$$
\boxed{
\mathcal{R} := \sqrt{r_1^2 + r_2^2 + r_3^2}.
}
$$

---

### Decimal Weights and Carrier Amplification Factors

Define the three denominator positional weights

$$
B_1 = 10^{m_2+m_3}, \qquad B_2 = 10^{m_3}, \qquad B_3 = 1,
$$

together with the positive weights $w_i = B_i b_i$. Define the decimal amplification factors

$$
\Lambda_1 = 10^{s_2+s_3}, \qquad \Lambda_2 = 10^{s_3}, \qquad \Lambda_3 = 1.
$$

Then the concatenated words expand identically as

$$
\alpha = \sum_{i=1}^3 w_i \Lambda_i r_i, \qquad \beta = \sum_{i=1}^3 w_i.
$$

Hence the exact lift equation is equivalent to

$$
\boxed{
\mathcal{R} = \frac{w_1 \Lambda_1 r_1 + w_2 \Lambda_2 r_2 + w_3 r_3}{w_1 + w_2 + w_3}.
}
$$

The right-hand side is a strictly positive weighted average of $\Lambda_1 r_1$, $\Lambda_2 r_2$, and $r_3$.

Since $\mathcal{R} > r_i$ holds for every $i \in \lbrace 1, 2, 3 \rbrace$, the third term $\Lambda_3 r_3 = r_3$ can never reach $\mathcal{R}$. Therefore, whenever an exact lift exists, at least one of the first two coordinates must satisfy

$$
\Lambda_i r_i \ge \mathcal{R}.
$$

This carrier principle governs the entire branch decomposition.

---

### Carrier Geometry and the Three Anomalous Branches

If both $s_3 \le 0$ and $s_2 + s_3 \le 0$, then $\Lambda_1 \le 1$ and $\Lambda_2 \le 1$, so

$$
\Lambda_1 r_1 < \mathcal{R}, \qquad \Lambda_2 r_2 < \mathcal{R}, \qquad r_3 < \mathcal{R}.
$$

All three terms in the positive weighted average fall strictly below $\mathcal{R}$, a contradiction. Thus the normal digit-excess region is completely excluded, and every candidate lies in one of three anomalous chambers:

| Branch | Digit-excess condition | Possible carrier coordinates |
|---|---|---|
| $A_2$-only | $s_3 > 0,\quad s_2 + s_3 \le 0$ | Second coordinate |
| Double-deficit (DD) | $s_3 > 0,\quad s_2 + s_3 > 0$ | First and second coordinates |
| $A_1$-only | $s_3 \le 0,\quad s_2 + s_3 > 0$ | First coordinate |

Accordingly, the main problem reduces to proving that each of $A_2$-only, DD, and $A_1$-only is empty.

---

<a id="c02"></a>
## C02. The Integer Sphere and Coordinate-Wise Unique Recovery

Dependencies: [C01](#c01).

For three reduced positive rationals $r_i = a_i / b_i$ with $\gcd(a_i, b_i) = 1$, set

$$
\boxed{q = \operatorname{lcm}(b_1, b_2, b_3),} \qquad \boxed{y_i = \frac{q a_i}{b_i}.}
$$

If an exact lift holds, there exists a positive integer $H$ such that

$$
\boxed{y_1^2 + y_2^2 + y_3^2 = H^2,} \qquad \boxed{q \alpha = H \beta,}
$$

where $\alpha$ and $\beta$ are the full decimal concatenation words.

Because $\gcd(a_i, b_i) = 1$, each coordinate satisfies the exact recovery identity

$$
\boxed{\gcd(q, y_i) = \frac{q}{b_i}.}
$$

Writing $d_i = \gcd(q, y_i)$, the six blocks are uniquely recovered via

$$
\boxed{a_i = \frac{y_i}{d_i}, \qquad b_i = \frac{q}{d_i}.}
$$

Thus every candidate sits on the canonical spine

$$
\boxed{(y_1, y_2, y_3, q).}
$$

Once this spine is fixed, $H$, all six reduced blocks $(a_i, b_i)$, their digit lengths, their valuations, and all subsequent exact-lift coefficient data are deterministic projections of the spine.

Note that $q = \operatorname{lcm}(b_i)$ does not automatically ensure that $(y_1, y_2, y_3, H)$ is globally primitive; whenever a primitive sphere tuple is needed, one explicitly divides by $\gcd(y_1, y_2, y_3, H)$.

---

<a id="c03"></a>
## C03. Common Prefix, Gap, and Tail Necessary Systems

Dependencies: [C02](#c02), [C04](#c04). For the specialized $A_2$ coefficients and sharp relative bounds, see [A2-G01](a2-reduction.md#a2-g01).

Define universally

$$
\boxed{Q = b_1 \cdot 10^{m_2} + b_2,} \qquad \boxed{G = b_1 b_2,}
$$

$$
\boxed{\mathcal{N}_{12} = (a_1 b_2)^2 + (a_2 b_1)^2 = G^2 (r_1^2 + r_2^2).}
$$

All three anomalous branches share a unified coefficient pair $(C, D)$:

$$
(C, D) =
\begin{cases}
\left(a_1 \cdot 10^{m_2} + 10 a_2,\; Q\right), & A_2, \\
\left(10^{m_2+k_{12}} a_1 + 10^{d_3} a_2,\; Q\right), & \mathrm{DD}, \\
\left(10^{g+k_{12}+m_2} a_1 + a_2,\; 10^g Q\right), & A_1,
\end{cases}
$$

where $d_3 = s_3 > 0$, $k_{12} = s_2 + s_3 > 0$ in DD, and $g = -s_3 \ge 0$, $k_{12} = s_2 + s_3 \ge 1$ in $A_1$. (In $A_2$, the parameters specialize via [A2-G01](a2-reduction.md#a2-g01) to $s_2 = -1$ and $s_3 = 1$.) In every case,

$$
\alpha = C \cdot 10^{\ell} + a_3, \qquad \beta = D \cdot 10^{\ell} + b_3, \qquad \ell = \min(n_3, m_3).
$$

---

### Third-Tail Normalization and Denominator–Decimal Trace

Define the effective tail length

$$
\ell =
\begin{cases}
m_3, & A_2,\;\mathrm{DD}, \\
m_3 - g, & A_1,
\end{cases}
$$

and set

$$
\boxed{\delta_3 = \gcd(10^{\ell}, b_3),} \qquad \boxed{L = \frac{10^{\ell}}{\delta_3},} \qquad \boxed{\tau = \frac{b_3}{\delta_3},}
$$

so that $\gcd(L, \tau) = 1$. The denominator parameters can be reconstructed identically from either of the two traces

$$
\boxed{T_{\mathrm{blk}} = (b_1, b_2, b_3, 10^{\ell})} \qquad \text{or} \qquad \boxed{T_{\mathrm{word}} = (\beta, 10^{m_2}, 10^{m_3}, 10^{\ell}),}
$$

which uniquely determine $q, Q, G, \delta_3, L$, and $\tau$.

---

### Unified Three-Branch Tail Weight $\kappa$

The tail weight across all three branches collapses to a single branch-free identity:

$$
\boxed{\kappa = \frac{10^{m_3} Q G}{b_3} \in \mathbb{Z}_{>0}.}
$$

By [C04](#c04), $b_3 \mid \operatorname{lcm}(b_1, b_2, Q \cdot 10^{m_3})$, hence $b_3 \mid Q G \cdot 10^{m_3}$. Substituting the chamber formulas ($L/\tau = 10^{m_3}/b_3$ in $A_2/\mathrm{DD}$ since $\ell = m_3$, and $10^g L/\tau = 10^{m_3}/b_3$ in $A_1$ since $\ell = m_3 - g$) shows that the chamber-specific expressions

$$
\kappa = \frac{L Q G}{\tau} \quad (A_2,\;\mathrm{DD}), \qquad \kappa = \frac{10^g L Q G}{\tau} \quad (A_1)
$$

are specializations of the same quantity. Across all branches, $b_3 \in [10^{m_3-1}, 10^{m_3})$ yields the uniform window

$$
\boxed{Q G < \kappa \le 10 Q G.}
$$

---

### Gap Quadratic and Discriminant Square

Introduce the normalized rational gap parameter

$$
G(\mathcal{R} - r_3) = \frac{\mu}{\nu}, \qquad \gcd(\mu, \nu) = 1,
$$

and set $x = \mu/\nu$. The concatenation equation gives $\mathcal{R} = C/D - x/\kappa$, hence

$$
\mathcal{R} + r_3 = \frac{2C}{D} - \left(\frac{1}{G} + \frac{2}{\kappa}\right) x.
$$

Substituting into $(\mathcal{R} - r_3)(\mathcal{R} + r_3) = \mathcal{N}_{12} / G^2$ clears denominators to yield the gap quadratic:

$$
\boxed{
D(\kappa + 2G)\mu^2 - 2 G \kappa C \mu \nu + \kappa D \mathcal{N}_{12} \nu^2 = 0.
}
$$

Because $\gcd(\mu, \nu) = 1$, necessary divisibilities hold:

$$
\boxed{\nu \mid D(\kappa + 2G),} \qquad \boxed{\mu \mid \kappa D \mathcal{N}_{12}.}
$$

Define

$$
\boxed{K_{C,D} = G^2 C^2 - D^2 \mathcal{N}_{12}.}
$$

Existence of a rational root $\mu/\nu$ requires the discriminant condition

$$
\boxed{\kappa\bigl(\kappa K_{C,D} - 2 G D^2 \mathcal{N}_{12}\bigr) = W^2}
$$

for some integer $W$.

These quadratic and discriminant constraints are deterministic projections of any exact candidate; once exact reconstruction from the canonical spine holds on a given branch, they follow automatically.

Define also

$$
G_0 = \gcd(\mathcal{N}_{12} \nu^2 - \mu^2, 2 G \mu \nu).
$$

Since $\gcd(\mathcal{N}\sb{12}\nu^2 - \mu^2, \mu\nu) = \gcd(\mathcal{N}\sb{12}, \mu)$, scaling the second argument by $2G$ gives

$$
\boxed{G_0 \mid 2 G \mathcal{N}_{12}.}
$$

---

### Tail Quadratic and Denominator–Tail Certificate

Across all three branches,

$$
\boxed{10^{\ell} \mid \kappa^2(\kappa + 2G).}
$$

*Proof.* Write $T = 10^{\ell}$. By definition, $b_3 = T D G / \kappa$. Substituting $r_3 = a_3 / b_3$ into $\alpha^2 = \beta^2(r_1^2 + r_2^2 + r_3^2)$ with $\alpha = C T + a_3$ and $\beta = D T + b_3$ and clearing denominators yields

$$
\begin{aligned}
0 ={} & \kappa^3(\kappa + 2G) a_3^2 - 2 G^2 \kappa^2 T C a_3 \\
& + T^2\bigl((\kappa + G)^2 D^2 \mathcal{N}_{12} - G^2 \kappa^2 C^2\bigr).
\end{aligned}
$$

For $p \in \lbrace 2, 5 \rbrace$, put $t = v_p(T)$ and $u = v_p(\kappa)$. If $u \ge t$, then $p^t \mid \kappa^2(\kappa + 2G)$ holds trivially. If $u < t$, then $v_p(b_3) = t + v_p(DG) - u > 0$, so $p \mid b_3$ and by coprimality $a_3$ is a $p$-adic unit. The last two terms each have $p$-adic valuation at least $t + u$ because $2u + t \ge t + u$ and $2t > t + u$. Hence the leading term satisfies $3u + v_p(\kappa + 2G) \ge t + u$, i.e., $2u + v_p(\kappa + 2G) \ge t$, proving $T \mid \kappa^2(\kappa + 2G)$. $\square$

This certificate depends solely on the denominator trace $(b_1, b_2, b_3, 10^{\ell})$. Setting

$$
S_{12} = m_1 + m_2,
$$

we have $Q, G < 10^{S_{12}}$ and $\kappa \le 10 Q G < 10^{2S_{12}+1}$, which forces the general tail-length cone

$$
\boxed{\ell \le 6 S_{12} + 3.}
$$

In particular, $m_3 \le 6 S_{12} + 3$ in $A_2$ and $\mathrm{DD}$, while $m_3 - g \le 6 S_{12} + 3$ in $A_1$.

For $A_2$ specifically, put $T_2 = 10^{m_2}$, $B = b_1$, and $x = b_2 / T_2$. From [A2-G01](a2-reduction.md#a2-g01), $(2B + x)(1 + 100 x^2) < 100 x$ implies $x < 1/(2B)$, hence $G < T_2 / 2$. If $B = 1$, then $Q < 3 T_2 / 2$ and $b_3 > 10^{m_3}/2$; if $B = 2$, then $Q < 9 T_2 / 4$ and $b_3 > 5 \cdot 10^{m_3}/6$. In both cases $\kappa < 3 T_2^2 / 2$, and since $T_2 \ge 100$, we have $\kappa + 2G < 151 T_2^2 / 100$. Thus $10^{m_3} \le \kappa^2(\kappa + 2G) < 10 T_2^6$, tightening $A_2$ to

$$
\boxed{m_3 \le 6 m_2.}
$$

---

<a id="c04"></a>
## C04. Full Prime-Power Denominator Complement

Dependencies: [C02](#c02).

### Full Prime-Power Divisibility for Denominator Recovery

Define the three pairwise-complement denominator expressions

$$
C_1 = b_2 \cdot 10^{m_3} + b_3, \qquad C_2 = b_1 \cdot 10^{m_2+m_3} + b_3, \qquad C_3 = (b_1 \cdot 10^{m_2} + b_2) \cdot 10^{m_3}.
$$

Every original exact lift satisfies the full prime-power divisibility constraints

$$
\boxed{
b_i \mid \operatorname{lcm}(b_j, b_k, C_i) \qquad (\lbrace i, j, k \rbrace = \lbrace 1, 2, 3 \rbrace).
}
$$

*Proof.* Fix any prime $p$ and write $e_i = v_p(b_i)$. If $e_i \le \max(e_j, e_k)$, the divisibility at $p$ holds immediately. Suppose instead that $e_i > \max(e_j, e_k)$. Then coordinate $i$ uniquely attains the maximum $p$-adic denominator depth among the three blocks. By coprimality $\gcd(a_i, b_i) = 1$, $y_i = q a_i / b_i$ is a $p$-adic unit while $p \mid y_j$ and $p \mid y_k$. Hence on the integer sphere $H^2 = y_1^2 + y_2^2 + y_3^2 \equiv y_i^2 \not\equiv 0 \pmod{p}$, so $H$ is a $p$-adic unit. The word equation $q \alpha = H \beta$ then gives

$$
v_p(\beta) = v_p(q) + v_p(\alpha) - v_p(H) \ge e_i.
$$

On the other hand, $\beta - C_i$ equals $b_i$ multiplied by a decimal integer weight, so $v_p(\beta - C_i) \ge e_i$. Consequently $v_p(C_i) \ge e_i$, establishing the prime-power divisibility at $p$. $\square$

In particular, specializing to $i = 1$ yields

$$
\boxed{b_1 \mid \operatorname{lcm}\bigl(b_2, b_3, b_2 \cdot 10^{m_3} + b_3\bigr).}
$$

Because the right-hand side depends only on $(b_2, b_3)$, fixing the last two denominators reduces $b_1$ to an explicit finite set of divisors; for $1 \le b_2, b_3 \le 9$, the coarse bound is $b_1 \le 9 \cdot 9 \cdot 99 = 8019$. Notice that $C_2$ and $C_3$ depend on $m_2$ and $m_3$ respectively, so this finite determination of $b_1$ from $(b_2, b_3)$ does not directly give a parameter-free global bound across all three denominators simultaneously. For primes $p \nmid 10$, the $i = 3$ condition isolates the non-decimal tail depth bound

$$
v_p(b_3) \le \max\bigl(v_p(b_1), v_p(b_2), v_p(Q)\bigr).
$$

---

<a id="c05"></a>
## C05. Norm of the Denominator Plane and Dyadic Denominator Conditions

Dependencies: [C02](#c02).

For any prime $p$, let $e_i = v_p(b_i)$ and $E = \max(e_1, e_2, e_3)$. The coordinate recovery relation

$$
v_p\bigl(\gcd(q, y_i)\bigr) = E - e_i
$$

transfers the denominator valuation pattern directly onto the integer sphere.

For an odd prime $p \notin \lbrace 2, 5 \rbrace$, if the maximum $E$ is attained by a unique block, the complement divisibility [C04](#c04) forces relationships between $p$-adic depths of $C_i$ and the remaining blocks; when two blocks attain the maximum $E$ and $p \equiv 3 \pmod{4}$, the binary-sum-of-squares condition on the sphere restricts $E - e_k$ via parity. Any finer unique-max or pair-max closure requires the corresponding branch-specific lemma.

For $p = 2$, write $E_2 = \max_i v_2(b_i)$, distinguishing $E_2 > 0$ from all-odd denominators ($E_2 = 0$). Whenever $E_2 > 0$, coprimality ensures $a_i$ is odd at any index achieving $E_2$, so at least one $y_i$ is odd. Reducing $y_1^2 + y_2^2 + y_3^2 = H^2$ modulo $4$ implies $H$ is odd and exactly one $y_i$ is odd, forcing the maximum dyadic depth to be attained uniquely:

$$
\boxed{E_2 > 0 \Longrightarrow \max_i v_2(b_i) \text{ is attained at a unique index.}}
$$

When $E_2 = 0$, $H$ need not be odd (an all-even triple $(y_1, y_2, y_3)$ is consistent modulo $4$); all-odd denominators in DD are closed separately in [dd.md#dd-08](dd.md#dd-08).

When $E_2 \ge 2$, modulo $8$ sphere arithmetic gives a denominator-only parity condition: among the other two blocks, the number of denominators of exact dyadic valuation $E_2 - 1$ must be even ($0$ or $2$). Indeed, each such denominator has positive $2$-adic depth, so its coprime numerator is odd and contributes $y_j^2 \equiv 4 \pmod{8}$, shallower denominators contribute $0 \pmod{8}$, and both the unique maximum coordinate and $H$ have odd square $1 \pmod{8}$. Having a single block at depth $E_2 - 1$ would force $1 \equiv 1 + 4 \pmod{8}$, a contradiction. When $E_2 = 1$, parities of the shallower numerators are unrestricted by the denominators alone; the DD one-digit even-tail closure uses additional numerator data in [dd.md#dd-10](dd.md#dd-10).

The word equation $q \alpha = H \beta$ yields one further immediate dyadic rule: if $b_3$ is odd, then $\beta = Q \cdot 10^{m_3} + b_3$ is odd. Should $E_2 > 0$ hold simultaneously, the sphere forces $H$ odd while $q$ is even, making $q \alpha$ even and $H \beta$ odd, a contradiction. Hence

$$
\boxed{b_3 \text{ odd} \Longrightarrow b_1, b_2, b_3 \text{ are all odd.}}
$$

---

### Norm Obstruction on the Original Denominator Plane

This subsection applies uniformly for arbitrary $3$-adic valuations and shared content across the three denominators. Using the six original decimal blocks, define

$$
(t_1, t_2, t_3) = \bigl(b_1 \cdot 10^{n_2+n_3},\; b_2 \cdot 10^{n_3},\; b_3\bigr), \qquad D = \beta,
$$

and form the decimal norm discriminant

$$
\boxed{\Delta_{\mathrm{dec}} = t_1^2 + t_2^2 + t_3^2 - D^2.}
$$

Notice that $\Delta_{\mathrm{dec}}$ depends only on the denominators $b_i$ and the six block digit lengths $(n_i, m_i)$, not on the numeric values of the numerators. Whenever an exact lift exists,

$$
\boxed{\Delta_{\mathrm{dec}} \ge 0, \qquad \Delta_{\mathrm{dec}} \text{ is a sum of two rational squares.}}
\tag{D-norm}
$$

In particular, if $\Delta_{\mathrm{dec}} \neq 0$, then $v_p(\Delta_{\mathrm{dec}})$ is even for every prime $p \equiv 3 \pmod{4}$.

### Exact Gaussian Identity

By [C02](#c02), $q \alpha = H \beta$ writes cleanly as

$$
D H = t_1 y_1 + t_2 y_2 + t_3 y_3.
$$

Put $s = H + y_3 > 0$ and define the Gaussian integer

$$
G_{\mathrm{dec}} = (D + t_3)(y_1 + i y_2) - (t_1 + i t_2) s.
$$

Direct algebraic expansion yields the exact identity

$$
\begin{aligned}
N(G_{\mathrm{dec}}) - \Delta_{\mathrm{dec}} s^2 ={} & -(D + t_3)^2(H^2 - y_1^2 - y_2^2 - y_3^2) \\
& + 2(D + t_3)s(D H - t_1 y_1 - t_2 y_2 - t_3 y_3).
\end{aligned}
\tag{D-norm-identity}
$$

Both parentheses on the right vanish by the sphere equation and the concatenated linear identity. Hence $\Delta_{\mathrm{dec}} = N(G_{\mathrm{dec}} / s)$, proving [(D-norm)](#c05) (including the degenerate case $\Delta_{\mathrm{dec}} = 0$). For any prime $p \equiv 3 \pmod{4}$, a sum of two integer squares divisible by $p$ has both summands divisible by $p$, so clearing common $p$-content leaves valuation $0$; dividing out the rational denominator $s^2$ shifts valuations by an even integer, so $v_p(\Delta_{\mathrm{dec}})$ is necessarily even whenever $\Delta_{\mathrm{dec}} \neq 0$.

---

### Modulo $9$ Exclusion Under Arbitrary Common $3$-Adic Content

Set $j = \min_i v_3(b_i)$ and $c_i = b_i / 3^j$, so at least one $c_i$ is a $3$-adic unit. Every power of $10$ satisfies $10^k \equiv 1 \pmod{9}$, giving

$$
\frac{\Delta_{\mathrm{dec}}}{3^{2j}} \equiv \sum_{i=1}^3 c_i^2 - \left(\sum_{i=1}^3 c_i\right)^2 = -2(c_1 c_2 + c_1 c_3 + c_2 c_3) \pmod{9}.
$$

If $c_1 c_2 + c_1 c_3 + c_2 c_3 \equiv 3 \text{ or } 6 \pmod{9}$, the right-hand side is divisible by $3$ but not by $9$, giving $v_3(\Delta_{\mathrm{dec}}) = 2j + 1$, contradicting [(D-norm)](#c05). Thus we obtain the unbounded exclusion rule

$$
\boxed{c_1 c_2 + c_1 c_3 + c_2 c_3 \equiv 3 \text{ or } 6 \pmod{9} \Longrightarrow \varnothing.}
\tag{D9-general}
$$

This applies for arbitrary numerators, arbitrary digit lengths, and arbitrary $3$-adic valuation gaps among the denominators (for instance, $(c_1, c_2, c_3) \equiv (1, 3, 3) \pmod{9}$ is already impossible). When all $c_i$ are units in the same residue class modulo $3$, we have $\sum c_i \equiv 0 \pmod{3}$, reducing [(D9-general)](#c05) to [(D9)](#c06), while triples such as $(1, 1, 4) \pmod{9}$ remain admissible modulo $9$. Among the $702$ triples in $(\mathbb{Z}/9\mathbb{Z})^3$ with at least one unit, [(D9-general)](#c05) eliminates $144$ classes outright and leaves $558$ admissible modulo $9$ classes for branch-level elimination.

---

<a id="c06"></a>
## C06. Modulo $9$ Unbounded Exclusion and Power-of-Ten Corollaries

Dependencies: [C05](#c05).

### Modulo $9$ Obstruction for Equal $3$-Adic Valuations

Suppose the denominators share a common $3$-adic valuation and common sign modulo $3$:

$$
v_3(b_1) = v_3(b_2) = v_3(b_3) = E \ge 0, \qquad c_i := \frac{b_i}{3^E} \equiv c \pmod{3} \quad (i = 1, 2, 3),
$$

with $c \in \lbrace 1, -1 \rbrace$. Every original exact lift must satisfy

$$
\boxed{c_1^2 + c_2^2 + c_3^2 \equiv 0 \pmod{9},} \qquad \boxed{c_1 + c_2 + c_3 \equiv 6c \pmod{9}.}
\tag{D9}
$$

Under $c_i \equiv c \pmod{3}$, these two congruences are equivalent. Any denominator subdomain violating [(D9)](#c06) is empty across all numerators and digit lengths.

### $3$-Adic Normalization at Fixed Decimal Weights

Start from [C02](#c02) and write $q = 3^E q'$, where $q' = \operatorname{lcm}(c_1, c_2, c_3)$ and $y_i = q' a_i / c_i$. Dividing $q \alpha = H \beta$ by $3^E$ preserves every decimal weight:

$$
\sum_{i=1}^3 c_i X_i y_i = H \sum_{i=1}^3 c_i Y_i,
$$

with $(X_1, X_2, X_3) = (10^{n_2+n_3}, 10^{n_3}, 1)$ and $(Y_1, Y_2, Y_3) = (10^{m_2+m_3}, 10^{m_3}, 1)$.

Let $t = \min\bigl(v_3(y_1), v_3(y_2), v_3(y_3), v_3(H)\bigr)$ and set $z_i = y_i / 3^t$, $h = H / 3^t$. Dividing both the sphere equation and the fixed-weight linear equation by $3^{2t}$ and $3^t$ respectively produces a $3$-adically primitive tuple $(z_1, z_2, z_3, h)$ satisfying $X_i \equiv Y_i \equiv 1 \pmod{9}$, hence

$$
\sum_{i=1}^3 z_i^2 = h^2, \qquad \sum_{i=1}^3 c_i z_i \equiv h \sum_{i=1}^3 c_i \pmod{9}.
\tag{D9-spine}
$$

If $3 \nmid h$, then $\sum z_i^2 = h^2 \not\equiv 0 \pmod{3}$ implies exactly one $z_i$ is a $3$-adic unit, whereas the linear congruence modulo $3$ with $c_i \equiv c \pmod{3}$ forces $\sum z_i \equiv 0 \pmod{3}$, a contradiction. Hence $3 \mid h$. Then $\sum z_i^2 \equiv 0 \pmod{3}$ together with $3$-adic primitivity implies every $z_i$ is a $3$-adic unit, and $\sum z_i \equiv 0 \pmod{3}$ forces all three $z_i$ to share a common residue $\sigma \in \lbrace 1, -1 \rbrace \pmod{3}$.

Write $z_i = \sigma + 3 t_i$ and $c_i = c + 3 u_i$. The sphere modulo $9$ yields

$$
3 + 6 \sigma \sum_{i=1}^3 t_i \equiv 0 \pmod{9} \implies \sum_{i=1}^3 t_i \equiv \sigma \pmod{3}.
$$

Because $3 \mid h$ and $3 \mid \sum c_i$, the right-hand side of [(D9-spine)](#c06) vanishes modulo $9$. Expanding the left-hand side modulo $9$ and dividing by $3$ gives

$$
c \sigma + c \sum_{i=1}^3 t_i + \sigma \sum_{i=1}^3 u_i \equiv 0 \pmod{3} \implies \sum_{i=1}^3 u_i \equiv c \pmod{3}.
$$

Consequently $\sum c_i \equiv 3c + 3c \equiv 6c \pmod{9}$ and $\sum c_i^2 \equiv 3 + 6c \sum u_i \equiv 9 \equiv 0 \pmod{9}$, proving [(D9)](#c06).

**Corollary (Denominators with equal $3$-adic residue and powers of $10$).** Whenever $c_1 \equiv c_2 \equiv c_3 \pmod{9}$ (in particular when $c_1 = c_2 = c_3$), we have $\sum c_i^2 \equiv 3 c_1^2 \not\equiv 0 \pmod{9}$. Thus every equal-denominator family $(b_1 = b_2 = b_3)$ is empty, and more generally every decimal denominator ray

$$
(b_1, b_2, b_3) = (b \cdot 10^{e_1},\; b \cdot 10^{e_2},\; b \cdot 10^{e_3}) \qquad (b \ge 1,\ e_1, e_2, e_3 \ge 0)
$$

is unconditionally excluded across all branches and numerator heights. In particular, no triple of pure powers of $10$ can admit an exact lift.

Among the $54$ ordered denominator residue triples modulo $9$ having $3$-adic unit coordinates in a shared residue class modulo $3$, condition [(D9)](#c06) eliminates $36$ classes outright and leaves $18$ classes to branch-level arguments.

---

<a id="c07"></a>
## C07. Complete Exclusion of Unit-Prefix, One-Digit-Tail Denominators

Dependencies: [C05](#c05), [C04](#c04).

### Exhaustive Proof for $(b_1, b_2) = (1, 1)$ and $1 \le b_3 \le 9$

Suppose

$$
\boxed{b_1 = b_2 = 1, \qquad 1 \le b_3 \le 9.}
$$

Then no triple of positive reduced numerators $(a_1, a_2, a_3)$ of any digit lengths satisfies the exact lift equation.

*Proof.* By [C02](#c02), $q = b_3$, so $(y_1, y_2, y_3) = (b_3 a_1, b_3 a_2, a_3)$, the integer sphere is $H^2 = y_1^2 + y_2^2 + y_3^2$, and the word equation becomes

$$
b_3 \alpha = H(110 + b_3),
$$

with $\gcd(a_3, b_3) = 1$. Consider all nine values of $b_3$ exhaustively:

1. **$b_3 = 1$.** All three denominators equal $1$, excluded by [C06](#c06).
2. **$b_3 \in \lbrace 3, 6, 9 \rbrace$ ($p = 3$) or $b_3 = 7$ ($p = 7$).** The sphere modulo $p$ gives $H^2 \equiv a_3^2 \not\equiv 0 \pmod{p}$, so $p \nmid H$. Likewise $p \nmid (110 + b_3)$, contradicting $p \mid b_3 \alpha = H(110 + b_3)$.
3. **$b_3 \in \lbrace 2, 4, 6, 8 \rbrace$.** Coprimality forces $a_3$ odd, so the sphere gives $H$ odd and the concatenation word $\alpha = (a_1 \cdot 10^{n_2} + a_2) \cdot 10^{n_3} + a_3$ is also odd. When $v_2(b_3) = 1$, $4 \mid (110 + b_3)$ while $v_2(b_3 \alpha) = 1$; when $v_2(b_3) \ge 2$, $v_2(110 + b_3) = 1$ while $v_2(b_3 \alpha) \ge 2$. In both cases the two sides of $b_3 \alpha = H(110 + b_3)$ have unequal $2$-adic valuations.
4. **$b_3 = 5$.** Here $110 + 5 = 115 = 5 \cdot 23$, so the word equation simplifies to $H = \alpha / 23$. Because $23 \equiv 3 \pmod{5}$ has inverse $2 \pmod{5}$ and $\alpha \equiv a_3 \pmod{5}$, we get $H \equiv 2 a_3 \pmod{5}$, whence $H^2 \equiv 4 a_3^2 \pmod{5}$. Yet the sphere gives $H^2 \equiv a_3^2 \pmod{5}$, forcing $3 a_3^2 \equiv 0 \pmod{5}$, contradicting $5 \nmid a_3$. $\square$

In particular, the unit-prefix DD slice ($m_3 = 1$, $n_3 > 1$) is an immediate corollary (see [dd.md](dd.md)).

---

<a id="c08"></a>
## C08. Prefix Divisibility for One-Digit Tail Denominators

Dependencies: [C04](#c04).

### Unbounded Prefix Divisibility $b_3 \mid 10 Q$

Let $Q = b_1 \cdot 10^{m_2} + b_2$. For arbitrary numerator digit lengths, arbitrary prefix denominators $(b_1, b_2)$, and any branch, every exact lift with $1 \le b_3 \le 9$ satisfies

$$
\boxed{b_3 \mid 10 Q.}
$$

*Proof.* Assume by way of contradiction that some prime $p$ satisfies $e_3 = v_p(b_3) > t = v_p(10 Q)$. Since $\beta = 10 Q + b_3$ and $1 \le b_3 \le 9$, we have $v_p(\beta) = v_p(Q \cdot 10 + b_3)$. Careful prime-by-prime analysis excludes all $p \mid b_3$:

- **$p = 5$.** Since $1 \le b_3 \le 9$, $v_5(b_3) \le 1 \le v_5(10 Q)$, impossible.
- **$p = 2$.** By [C05](#c05), since $E_2 = \max_i v_2(b_i) \ge e_3 > 0$, the maximum dyadic depth $E_2$ is attained by a unique block, forcing $H$ odd. Then $q \alpha = H \beta$ gives $v_2(\beta) = v_2(q) + v_2(\alpha) \ge E_2 \ge e_3 > t = v_2(10Q)$, which contradicts $\beta = 10Q + b_3$ having $v_2(\beta) = \min(v_2(10Q), e_3)$ unless $t = v_2(10Q) \ge e_3$, impossible. (Equivalently, $v_2(\mathcal{R}) = v_2(H) - v_2(q) = -E_2 \le -e_3 < -t$, whereas $v_2(\beta) = \min(v_2(10Q), e_3) \le t$ gives $v_2(\alpha/\beta) \ge -t$.)
- **$p \in \lbrace 3, 7 \rbrace$.** Put $E = \max_i v_p(b_i) \ge e_3$. Because $v_p(Q) \le t < e_3 \le E$, it is impossible for $p^E$ to divide all three denominators simultaneously (if it did, $e_3 = E$ and both $b_1, b_2$ would be divisible by $p^E$, forcing $v_p(Q) \ge E > t$). Hence among the three coordinates $y_1, y_2, y_3$ on the integer sphere, either one or two are $p$-adic units and the rest vanish modulo $p$. Because $p \equiv 3 \pmod{4}$ is inert in $\mathbb{Z}[i]$, neither a single nonzero square nor a sum of two nonzero squares is divisible by $p$. Thus $p \nmid H$, so $v_p(\mathcal{R}) = -E \le -e_3$, while $v_p(\beta) \le v_p(10Q) = t < e_3$ forces $v_p(\alpha/\beta) \ge -t > -e_3$, again a contradiction. $\square$

In DD with $m_3 = 1$, $b_3 \mid 10 Q$ is equivalent to $v = b_3 / \gcd(10 Q, b_3) = 1$; its role in canonical recovery is detailed in [dd.md#dd-06](dd.md#dd-06).

---

<a id="c09"></a>
## C09. Closure of the One-Digit Last-Two-Denominator Subdomain

Combining [C04](#c04), [C05](#c05), [C08](#c08), and the uniform height bound [C11](#c11), the entire subdomain where the last two denominators are one-digit integers ($1 \le b_2, b_3 \le 9$, which includes all one-digit denominator triples) reduces via [C04](#c04) to $994$ initial denominator triples $(b_1, b_2, b_3)$. Applying $b_3 \mid 10 Q$, the dyadic parity condition, the modulo $9$ filter, and modulo $5$ arithmetic cuts these to $19$ triples, and exhaustive testing of all $3{,}804{,}494$ induced quadratic discriminant candidates verifies zero exact solutions.

---

<a id="c11"></a>
## C11. Uniform Effective Height Bound for Fixed Last Two Denominators

Dependencies: [C01](#c01), [C02](#c02), [C04](#c04).

This bound holds unconditionally across all three anomalous branches and all positive reduced triples. Let $M = \max(m_1, m_2, m_3)$; then every original solution satisfies $n_i \le 6M + 4$. Furthermore, fixing only $(m_2, m_3)$ yields explicit bounds on all six blocks.

*Proof.* Choose $i \in \lbrace 1, 2, 3 \rbrace$ maximizing $s_i = n_i - m_i$, and let $j, k$ denote the remaining two indices. Since $\alpha$ and $\beta$ have decimal digit lengths $n_1 + n_2 + n_3$ and $m_1 + m_2 + m_3$ respectively,

$$
10^{s_1 + s_2 + s_3 - 1} < \frac{\alpha}{\beta} = \mathcal{R} < \sqrt{3}\cdot 10^{s_i + 1} < 10^{s_i + 2}.
$$

Comparing exponents gives $s_j + s_k \le 2$, i.e., $n_j + n_k \le m_j + m_k + 2$. In particular, $n_j, n_k \le m_j + m_k + 1$, and $r_j < 10^{s_j+1} \le 10^{m_k+2}$, $r_k < 10^{s_k+1} \le 10^{m_j+2}$ (since $n_k \ge 1$ and $s_j + s_k \le 2$ give $s_j \le m_k + 1$, and symmetrically for $s_k$).

On the integer sphere [C02](#c02), $H - y_i$ is a positive integer, so

$$
q^2(r_j^2 + r_k^2) = H^2 - y_i^2 = (H - y_i)(H + y_i) > 2 y_i = \frac{2 q a_i}{b_i}.
$$

Rearranging gives

$$
a_i < \frac{q b_i}{2}(r_j^2 + r_k^2) < \frac{10^{4M}}{2} \cdot 2 \cdot 10^{2M + 4} = 10^{6M + 4},
$$

using $q \le b_1 b_2 b_3 < 10^{3M}$ and $b_i < 10^M$. Together with $n_j, n_k \le m_j + m_k + 1 \le 2M + 1 \le 6M + 4$, this proves $n_1, n_2, n_3 \le 6M + 4$.

Finally, [C04](#c04) gives $b_1 \mid \operatorname{lcm}(b_2, b_3, b_2 \cdot 10^{m_3} + b_3)$. Setting $S = m_2 + m_3$, we have $b_2 b_3 < 10^S$ and $b_2 \cdot 10^{m_3} + b_3 < 10^S$, so the right-hand side is strictly less than $10^{2S}$. Hence

$$
m_1 \le 2(m_2 + m_3), \qquad n_i \le 12(m_2 + m_3) + 4 \quad (i = 1, 2, 3).
$$

For any fixed $(m_2, m_3)$, enumerating $b_2, b_3$, the divisors $b_1$ of $\operatorname{lcm}(b_2, b_3, b_2 \cdot 10^{m_3} + b_3)$, and the bounded numerators $a_1, a_2, a_3$, subject to digit lengths, blockwise coprimality, and the integer equations of [C02](#c02), decides that subdomain in finite time. $\square$
