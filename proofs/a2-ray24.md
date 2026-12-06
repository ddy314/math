# A2 Open Ray: $r = 24$

Following the reduction of two-digit significand second denominators in [a2-special-denominators.md](a2-special-denominators.md), the sole surviving double-minus family in $A_2$ is

$$
b_1 = 1, \qquad a_1 = 2, \qquad b_2 = 24 \cdot 10^{2E-1}, \qquad b_3 = 8 \cdot 10^{3E-1}, \qquad (m_2, m_3) = (2E + 1, 3E), \qquad E \ge 3.
$$

Two-dimensional lattice reduction together with a self-certified prime-factor norm sieve eliminates every exponent $3 \le E \le 200000$, leaving $E \ge 200001$. Analytically and effectively, this document closes large-GCD candidates $q \ge z^{1-\varepsilon}$, all algebraic curves of geometric genus at most $1$ of any degree on the associated surface, any explicit cubic relation, all small-coefficient cubic relations ($\lvert c \rvert \le 4$), and every multiplicative window $\bigl[E_1, \frac{38}{37} E_1 - 4\bigr]$. Geometrically, the problem is transformed into an exact $+\frac{1}{3}$ Vojta violation on the $8$-point blowup $\mathcal{S}\sb 1$ of the Cayley $4$-nodal cubic surface, making the entire ray decidable under the Effective Vojta Conjecture (and Effective Mordell). Conversely, six standard obstructions—including single auxiliary polynomials, arbitrary-degree $2$-dimensional $\mathbb{Q}$-subspaces, pure congruences, quartic reciprocity, and classical $3$-term $abc$—are proved insufficient to close $r = 24$ unconditionally.

Verification scripts: [cayley_vojta.py](../checks/ray24/cayley_vojta.py), [contact_subspace.py](../checks/ray24/contact_subspace.py), [quaternion_lifts.py](../checks/ray24/quaternion_lifts.py), and [lattice_scan.py](../checks/ray24/lattice_scan.py).

---

## 1. Bidirectional Integer Recovery, Sum-of-Squares Criterion, and $E \le 200000$ Lattice Certificate

Write $z = 10^E$, $M = (12/5) z^2$, $b = (4/5) z^3$, $q = 3 b$, and denote the second and third numerators by $N$ and $a$. The double-minus gap forces $v_2(H - 3 a) = 2E - 1$ and $v_5(H - 3 a) = 2E$, so $H - 3 a = (z^2 / 2) k$ with $k \in \mathbb{Z}\sb{>0}$ and $\gcd(k, 10) = 1$. Substituting into the word and sphere equations gives the equivalent two-variable integer system ([A2-G16](a2-special-denominators.md#a2-g16)):

$$
P(N, k, z) := 31 N^2 - 60 z N k + \left(1 + \frac{31}{4} z^2\right) k^2 - 120 z^3 k + \frac{17856}{25} z^4 = 0,
$$

$$
L := 120 z^3 + 60 N z - \left(1 + \frac{31}{2} z^2\right) k = 93 a, \qquad \gcd(N, 30) = \gcd(k, 310) = 1,
$$

$$
\frac{24}{25} z^2 < N < z^2, \qquad 5 z < k < \frac{174}{31} z, \qquad z^3 \le a < \frac{21}{20} z^3.
$$

Because $N^2 + (24 z^2 / 5)^2$ has coprime summands on the right-hand side of the sphere equation, every prime factor of $k$ satisfies $p \equiv 1 \pmod{4}$. Putting $X = 31 N - 30 z k$, $a_0 = 2639/4$, $b_0 = 3720$, $c_0 = (744/5)^2$, $d = a_0 z^2 - 31$, $J = b_0 z^3$, and $c = c_0 z^4$ transforms the quadratic into

$$
X^2 = d k^2 + J k - c \qquad \bigl(5 z < k < 6 z,\quad -139 z^2 < X < -119 z^2\bigr).
$$

Setting $S_E = 816 \cdot 100^E - 31$, $\Delta = 2639 z^2 - 124$, $Y = \Delta k + 7440 z^3$, and $V = (2976/5) z^2$ produces the sum-of-squares identity

$$
Y^2 + (50 z X)^2 = S_E \bigl(V^2 + (4 X)^2\bigr), \qquad \Delta_{\mathrm{dec}} = \left(\frac{4}{5} z^4\right)^2 S_E.
$$

Consequently:
1. **Rational arc and local equivalence.** For every $E \ge 3$, the strict open real arc centered near $N / z^2 = 49/50$ admits a rational solution if and only if $S_E$ is a sum of two rational squares, if and only if $v_p(S_E) \equiv 0 \pmod{2}$ for all primes $p \equiv 3 \pmod{4}$, if and only if the system (with coprimality) is solvable in $\mathbb{Z}\sb p$ for every prime $p$.
2. **Four infinite arithmetic progressions excluded.** Whenever a prime $p \equiv 3 \pmod{4}$ satisfies $E \equiv r_p \pmod{d_p}$ and $E \not\equiv r\sb{p^2} \pmod{d\sb{p^2}}$, we get $v_p(S_E) = 1$, closing four infinite residue families: $(p; d_p, r_p; d\sb{p^2}, r\sb{p^2}) = (19; 9, 6; 171, 96)$, $(71; 35, 9; 2485, 1549)$, $(79; 13, 9; 1027, 815)$, and $(139; 23, 5; 3197, 189)$.
3. **Exhaustive closure of $3 \le E \le 200000$.** While $S\sb{13} = 83674539967313^2 + 273127390353400^2$ passes all local norm and real-arc checks (admitting rational parameter witnesses such as $t = -4/9$), all integer solutions on $3 \le E \le 12$ are eliminated by odd-prime trial division and window search, and all $13 \le E \le 200000$ are eliminated unconditionally by the lattice scan below.

---

<a id="a2-f13"></a>
## A2-F13. Truncated Fixed-Square-Root Lattice Certificate Through $E = 200000$

Dependencies: [A2-G14](a2-special-denominators.md#a2-g14), [A2-G15](a2-special-denominators.md#a2-g15), [A2-G16](a2-special-denominators.md#a2-g16).

Verification script: [lattice_scan.py](../checks/ray24/lattice_scan.py) wrapping [lattice_scan.cpp](../checks/ray24/lattice_scan.cpp) (UBSan + `-DVERIFY_SLOPE` on $13 \le E \le 2000$ and the $E = 1285$ boundary, and `--full` across $13 \le E \le 200000$).

This finite certificate establishes that the surviving $r = 24$ ray ($b_1 = 1$, $a_1 = 2$, $b_2 = 24 \cdot 10^{2E-1}$, $b_3 = 8 \cdot 10^{3E-1}$) has zero solutions across all $199{,}988$ exponents $13 \le E \le 200000$, pushing the open region to $E \ge 200001$.

### Shared Truncated Square Root and Lattice Box Coverage

Fix one truncated square root $s$ of $-31$ modulo $10^{3E + e_0}$ ($e_0 \ge 0$, $E \ge e_0 + 7$) simultaneously at $2$ and $5$, and set $D = 2639(z^2 / 8) k + 1860 z^3$. From

$$
\left(s k + \frac{D}{s}\right)^2 = d k^2 + 3720 z^3 k - \frac{D^2}{31},
$$

the right-hand side of the [A2-G16](a2-special-denominators.md#a2-g16) quadratic matches $X^2$ modulo $2^{4E-6}$ and $5^{4E-2}$. Because odd roots agree modulo $2$ and differ by $2 \pmod{4}$, any integer $X$ satisfies the congruence

$$
X \equiv \left(s + 2639 \frac{z^2}{8} s^{-1}\right) k + 1860 z^3 s^{-1} \pmod{M}, \qquad M = 10^{3E + e_0},
$$

for one of the $4$ sign choices at $2$ and $5$, preserving $2$-adic depth at least $4E - 7$ and $5$-adic depth $4E - 2$ (with $E \ge e_0 + 7$ guaranteeing $3E + e_0 \le 4E - 7 \le 4E - 2$). Sign flips produce paired opposite slopes and shifted boxes, so a single Newton lift and CRT inversion at $E\sb{\max}$ reuses truncated powers downwards along `RootSequence` without per-exponent inversion.

Dividing slope and intercept modulo $M$ by $z$ writes $r = z a + r_a$, $c = z b + r_b$ ($0 \le r_a, r_b < z$) and $X = \pm\bigl(z(y + b) + r_a k + r_b\bigr)$. On the $2$-dimensional lattice generated by $(1, a)$ and $(0, M/z)$ modulo $M/z = 10^{2E + e_0}$, the box $5 z < k < 6 z$, $-139 z^2 < X < -119 z^2$, and $0 \le r_a k + r_b < 6 z^2 + z$ enlarges conservatively to the integer rectangle

$$
5 z \le k \le 6 z, \qquad
\begin{cases}
-145 z - 1 - b \le y \le -119 z - b & (\text{plus sign}), \\
113 z - 1 - b \le y \le 139 z - b & (\text{minus sign}).
\end{cases}
$$

Using GMP arithmetic, `euclid_batch`, and $2$-dimensional Gauss reduction, all coprime lattice points $(k, y)$ in the reduced parallelogram bounding this rectangle are enumerated via exact determinant inverse bounds and verified against $X^2 = d k^2 + 3720 z^3 k - (744 z^2 / 5)^2$, integrality of $N, a$, coprimality, and all digit windows.

### Self-Certified Norm Sieve and Independent Cross-Checks

For any $E$ in range, whenever a prime $p \le 300000$ ($p \equiv 3 \pmod{4}$) divides $S_E$ to exact power $1$ ($v_p(S_E) = 1$), [A2-G15](a2-special-denominators.md#a2-g15) eliminates $E$. The C++ verifier independently re-checks primality of $p$ by trial division and computes $v_p(S_E) = 1$ via $128$-bit modular exponentiation; all uneliminated exponents undergo the full lattice scan.

At the boundary $E = 1285$, `extra = 0` (modulo $z^3$) still leaves $38$ coarse box points (relaxed points satisfying $N, L/93$, and real windows while missing $1$ valuation layer at $2$ or $5$), whereas `extra >= 4` drops the count to $0$. Moreover:
- `lattice_scan.py` under UBSan and `-DVERIFY_SLOPE` checks $13 \le E \le 18$ (`extra = 6`) and $19 \le E \le 2000$ (`extra = 12`), matching independent high-precision checks at $E \in \lbrace 13, 26, 1000 \rbrace$;
- positive definite $B\sb{377}$ Gram matrices in [quaternion_lifts.py](../checks/ray24/quaternion_lifts.py) independently confirm zero solutions on $3 \le E \le 100$;
- `--full` and partitioned scans cover all $13 \le E \le 200000$ with zero primitive lattice candidates.

---

## 2. Effective Subdomains, Low-Genus Curves, and Elementary Determinant Degeneration

<a id="a2-g24"></a>
## A2-G24. Effective Subdomains, Uniform Multiplicity Bound, and Siegel-Free Cubic Subspace Filtering

Dependencies: [A2-G15](a2-special-denominators.md#a2-g15), [A2-G16](a2-special-denominators.md#a2-g16), [A2-G19](a2-special-denominators.md#a2-g19), [A2-G20](a2-special-denominators.md#a2-g20), [A2-G22](#a2-g22), [A2-G23](#a2-g23); external inputs [Calegari–Dimitrov–Tang Theorem 1.1](https://arxiv.org/abs/2510.04156), [Bérczes–Evertse–Győry Theorem 2.2](https://arxiv.org/pdf/1301.7168), and the [p-adic Subspace Theorem](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf).

Verification script: [contact_subspace.py](../checks/ray24/contact_subspace.py) (verifying $19$-dimensional filtration dimensions, $F_6/F_7$ identities, deletion weight surpluses, higher-degree savings, and short-vector bounds).

Write $z = 10^E$ ($E \ge 3$), $C_z = 62 - (2639/4) z^2$, $T = C_z k - 3720 z^3$, and $q = \gcd(X, T) > 0$. Across all $r = 24$ integer candidates:

1. **Effective closure of the large-GCD subdomain.** Combining the [A2-G22](#a2-g22) height identity with [Calegari–Dimitrov–Tang Theorem 1.1](https://arxiv.org/abs/2510.04156) yields computable constants $C, \varepsilon > 0$ such that every sufficiently large $E$ satisfies $E \le C(1 + h(\rho))$ and $q < z^{1 - \varepsilon}$, effectively closing every unbounded family with $q \ge z^{1 - \varepsilon}$. (Conversely, pigeonhole counting of $\mathcal{O}\sb K$-integers of size $O(z)$ yields $\asymp z$ small-GCD pseudo-points per $E$, blocking linear-form methods alone at small $q$.)
2. **Uniform single-exponent multiplicity bound.** At any fixed $E$, difference vectors on each of the $8$ homogeneous congruence lattices modulo $z^4 / 25$ satisfy $\lambda_1 \gg z^2$, capping total solutions per exponent at $O(1)$.
3. **Siegel-free cubic subspace descent and effective closure of explicit relations.** On the $19$-dimensional cubic quotient space $V$ of [A2-G19](a2-special-denominators.md#a2-g19), the generic contact filtration and double-branch polygon force $R\sb{\infty} \ge R_p$ on every possible annihilating subspace, terminating Subspace descent in at most $5$ proper steps without invoking Siegel's theorem; furthermore, any explicitly given $F_6$ cubic or $F_7$ conic relation admits an effective exponent upper bound.

---

### Moving-Coset Bound and the Small $q$ Pigeonhole Obstruction

With $\rho = \xi / \bar{\xi}$ and $\gamma = (\pi_2 / \bar{\pi}\sb 2)^{m_2} (\pi_5 / \bar{\pi}\sb 5)^{m_5}$ as in [A2-G22](#a2-g22), splitting of $2$ and $5$ in $K = \mathbb{Q}(\sqrt{-31})$ gives $h(\gamma) = \frac{3}{2}(m_2 \log 2 + m_5 \log 5) = 2 \log z + O(1)$. At $\infty$, $\lvert 1 - \rho \gamma \rvert \asymp z^{-1}$, so $\lvert 1 - \rho \gamma \rvert \le H(\gamma)^{-1/3}$ holds for sufficiently large $E$. Applying [Calegari–Dimitrov–Tang Theorem 1.1](https://arxiv.org/abs/2510.04156) across all four sign choices of $2$- and $5$-adic primes yields a common effective constant $C$ such that

$$
\boxed{E \le C\bigl(1 + h(\rho)\bigr), \qquad h(\rho) = \log z - \log q + O(1).}
$$

Hence $q < z^{1 - \varepsilon}$ for an effective constant $\varepsilon > 0$.

Conversely, inside $\mathcal{O}\sb K = \mathbb{Z}[(1 + \sqrt{-31})/2]$, a disk of radius $C_0 z$ contains $\asymp z^2$ lattice integers $\xi$, producing $\asymp z^2$ angles $\xi / \bar{\xi}$ on the unit circle. Partitioning the unit circle into $\asymp z$ arcs of length $z^{-1}$, the pigeonhole principle produces $\asymp z$ lattice elements $\xi$ per exponent $E$ with $q = O(1)$ and $\lvert \gamma(\xi / \bar{\xi}) - 1 \rvert \le z^{-1}$. Thus linear forms and moving-coset bounds alone cannot exclude small $q$ points without using $X^2 = F$.

---

### Uniform Single-Exponent Multiplicity Bound

Fix any $E \ge 3$ and one of the eight square roots $r$ modulo $M = z^4 / 25$. Two lattice solutions $(k, X)$ and $(k', X')$ inside the box $5 z < k < 6 z$, $-139 z^2 < X < -119 z^2$ satisfying $X \equiv r k + c_r \pmod{M}$ have difference $(k_1, X_1) = (k - k', X - X')$ obeying $X_1 \equiv r k_1 \pmod{M}$. If $\lvert k_1 \rvert < z / 150$ and $\lvert X_1 \rvert < z^2 / 10$, then using $0 < d = 2639 z^2 / 4 - 31 < 660 z^2$,

$$
\lvert X_1^2 - d k_1^2 \rvert < \left(\frac{1}{100} + \frac{660}{22500}\right) z^4 = \frac{59}{1500} z^4 < \frac{z^4}{25} = M,
$$

forcing $X_1^2 = d k_1^2$. Since $d \equiv -31 \equiv 8 \pmod{13}$ is never a square modulo $13$, we get $k_1 = X_1 = 0$. Covering the $z \times 20 z^2$ rectangle by cells of size $(z/150) \times (z^2/10)$ bounds solutions on each congruence at $150 \cdot 200$, capping total solutions at a given $E$ uniformly at $O(1)$.

---

### $19$-Dimensional Cubic Quotient Filtration, Termination, and Explicit $F_6, F_7$ Effective Bounds

Using homogeneous coordinates $(X, k, z^2 k, z^3)$, set $(u, w, t) = (X/k, z^2, z^3/k)$ and $q = u^2 + 31 - A w - B t$, so $w q + c t^2 = 0$. Every element of the $19$-dimensional cubic quotient space $V$ writes uniquely as

$$
A_0(w, t) + u B_0(w, t) + q(c_0 + c_1 t + c_2 u), \qquad \deg A_0 \le 3, \quad \deg B_0 \le 2.
$$

Ordering by formal $z$-valuation $j$ along the positive branch $u = s + O(z^2)$, the annihilating subspaces $F_j \subset V$ have graded drops of dimensions $2, 2, 2, 4, 2, 3, 2, 1, 1$ at orders $0, 2, 3, 4, 5, 6, 7, 8, 9$ respectively. Let $A_W \subset V$ be the annihilator of any nonzero subspace $W \subset V^{\ast}$ supporting infinitely many solutions. Compactness at $p \in \lbrace 2, 5 \rbrace$ gives $A_W \subset F_4$, $A_W \cap F_5 = A_W \cap F_6$, and $A_W \cap F_8 = 0$, with graded dimensions at orders $4, 6, 7$ satisfying $n_4 \le 2$, $n_6 \le 1$, $n_7 \le 1$ (so $\dim A_W \le 4$).

With infinity weights $(2, 1, 3, 3)$ deleting $w u^2$ (sum $128$) and $p$-adic weights $(4, 0, 2, 3)$ on $(u', v, w, t)$ deleting $v t^2$ (sum $129$), the greedy deleted weight sums $R\sb{\infty}$ and $R_p$ satisfy:
- for $n_4 \le 1$: $R\sb{\infty} \ge 6 n_4 + 9(n_6 + n_7) \ge R_p$;
- for $n_4 = 2$ and $n_6 + n_7 = 0$ (highest weight $M \in \lbrace 6, 7, 8, 9 \rbrace$ in $A_W$): $R\sb{\infty} \ge M + 6$, while the [A2-G23](#a2-g23) polygon $3 v\sb{\pm}(g) + v\sb{\mp}(g) \le 4 M$ with $v\sb{\mp}(g) \ge 4$ caps the local deleted weights at $\lfloor (4M - 4)/3 \rfloor \le M + 1$, giving $R_p \le M + 5 < R\sb{\infty}$;
- for remaining $n_4 = 2$ cases: $R\sb{\infty} \ge 12 + 9(n_6 + n_7) \ge 14 + 6 n_6 + 7 n_7 \ge R_p$.

Thus every quotient $V / A_W$ retains product $O(z^{-1})$, terminating Subspace descent in at most $5$ proper steps without Siegel's theorem. Moreover, in degree $d$, deleting $w u^2$-divisible vs. $v t^2$-divisible monomials maintains total weight gap $W\sb{\infty}(d) - W_p(d) = -\binom{d}{3}$.

Furthermore, any explicitly known $F_7$ relation $\alpha z^2 + \beta z k + \gamma k^2 = \delta c$ (via $S$-unit equations for $(2 \gamma k + \beta z)^2 - (\beta^2 - 4 \alpha \gamma) z^2 = 4 \gamma \delta c$, or line substitution $k = m z + b$ into $X^2 = F(z)$ via [Bérczes–Evertse–Győry](https://arxiv.org/pdf/1301.7168) and [Calegari–Dimitrov–Tang](https://arxiv.org/abs/2510.04156)) or $F_6$ relation $h X + P_3(z, k) + L_1(z, k) = 0$ (writing $x = k/z, Y = z^2$ to reduce to $V^2 = \Delta(x)$ sorted by squarefree degree of $\Delta$) yields an explicit upper bound on $E$.

---

### Any Explicitly Given Non-Vanishing Cubic Relation Is Effectively Solvable

**Theorem.** Put $\mathbf{v} = (X, k, z^2 k, z^3)$. Given any rational homogeneous cubic $G$ not identically zero on $X^2 = F(z, k)$, all $r = 24$ solutions satisfying $G(\mathbf{v}) = 0$—including a computable bound on $E$—can be found algorithmically.

**Step 1 (Eliminating $X$).** Put $D(z, k) = (a_0 z^2 - 31) k^2 + b_0 z^3 k - c_0 z^4$. Reducing $G(\mathbf{v}) \equiv U(z, k) + X V(z, k) \pmod{X^2 - D}$ and dividing out the highest common power $z^j$ leaves $\deg_k U \le 3$, $\deg_k V \le 2$, with $R = U^2 - D V^2 \neq 0$, since $D$ has nonzero $k$-discriminant over $\mathbb{Q}(z)$. Since $(z, k, X) \mapsto (-z, -k, -X)$ negates $\mathbf{v}$, $R(-z, -k) = R(z, k)$ and $U(0, k)$ and $k V(0, k)$ have identical parity. Because

$$
R(0, k) = U(0, k)^2 + 31\bigl(k V(0, k)\bigr)^2 \neq 0,
$$

if both polynomials are odd then the right-hand side has degree at most $6$ and factor $k^2$, while if both are even their degrees are at most $2$; in both cases $R(0, k)$ has at most $4$ nonzero roots counted with multiplicity.

**Step 2 (Components through $O = [0 : 0 : 1]$ or $I = [0 : 1 : 0]$ in $\mathbb{P}^2\sb{[z : k : t]}$).** Coordinate lines $z k t = 0$ carry no solutions. For any irreducible component of $R = 0$ passing through $B \in \lbrace O, I \rbrace$, construct by Riemann–Roch on its smooth projective normalization a nonconstant rational function $f$ whose poles lie strictly over $B$. Taking two affine coordinate charts at $B$ — $(z, k)$ at $O$ and $(z, t)$ at $I$ — the function $f$ satisfies explicit monic polynomials over the regular rings of both charts. Since at least one chart coordinate is an $S$-integer at infinity ($k/z, 1/z$ bounded) and at every finite prime ($t = 1$ at $I$, or one of $z, k$ a unit at $O$), root bounds give an explicit bound on $\lvert f \rvert$ and the fixed denominator of $f$, allowing finite fiber enumeration; singularities and $\mathbb{Q}$-irreducible but geometrically reducible components are handled by direct intersection.

**Step 3 (Remaining components have total degree $\le 4$).** Let $H(z, k)$ be the product of all remaining distinct $\mathbb{Q}$-irreducible factors avoiding both $O$ and $I$. Then $H(0, 0) \neq 0$ and $\deg H = \deg_k H(0, k) \le 4$ since $H(0, k) \mid R(0, k)$. Symmetry under $(z, k) \mapsto (-z, -k)$ gives

$$
H = h_4(z, k) + h_2(z, k) + h_0, \qquad h_0 \neq 0,
$$

with $h_i$ homogeneous of degree $i$. Putting $x = k/z$ and $y = z^{-2}$ produces $h_0 y^2 + h_2(1, x) y + h_4(1, x) = 0$ ($x \in \mathbb{Z}[1/10]$, $y \in \mathbb{Z}[1/10]^{\times}$) whose discriminant $h_2(1, x)^2 - 4 h_0 h_4(1, x)$ has degree at most $4$, so each geometrically irreducible component has normalization genus at most $1$.

**Step 4 (Solving genus $1$ and genus $0$ components).** Genus $1$ curves have $3$ or $4$ distinct odd-multiplicity roots in the discriminant square, yielding computable $S$-integer bounds via [Bérczes–Evertse–Győry](https://arxiv.org/pdf/1301.7168). For genus $0$, removing all poles of $x, y, 1/y$ either deletes at least $3$ geometric points—reducing over the splitting field via three points at $0, 1, \infty$ to an effective $S'$-unit equation as in [Bilu (2014)](https://msp.org/ant/2014/8-3/ant-v8-n3-p05-s.pdf)—or deletes exactly $2$ rational points (the unique zero and pole of $y$), parametrizing $y = c t^m$ ($m > 0$) and $x \in \mathbb{Q}[t, t^{-1}]$. Writing $E = m n + e$ ($0 \le e < m$, $T = 10^n$) and checking $\beta^m = 10^{-2e}/c$ gives $k = K(T) \in \mathbb{Q}[T, T^{-1}]$; if its lowest term $a_j T^j$ has $j \neq 0$, then $v_2(k) = 0$ bounds $n$ effectively, leaving $K \in \mathbb{Q}[T]$ with $K(0) \neq 0$. Substituting into $X^2 = F(T) := D(10^e T^m, K(T))$ satisfies $F(0) = -31 K(0)^2 < 0$, forcing at least one nonzero odd-multiplicity root (else $F \le 0$ on $\mathbb{R}$, contradicting $X \neq 0$). Putting $n = 3 l + b$ ($0 \le b < 3$) makes $F(10^b W^3)$ have at least $3$ distinct odd-multiplicity roots, closing $W = 10^l$ effectively via hyperelliptic $S$-integer bounds. $\square$

**Explicit coefficient range $\lvert c \rvert \le 4$.** Across the $20$ cubic monomials in $(X, k, z^2 k, z^3)$, no nonzero rational cubic $G$ with integer coefficients of absolute value at most $4$ vanishes at any $r = 24$ solution with $E \ge 9$: setting $r = X / k \in \mathbb{Z}\sb 5$ with $r^2 \equiv -31 \pmod{5^E}$ and expanding $G / k^3$ in powers of $z^2$ and $z^3 / k$ at $z$-orders $0, 2, 3, 4, 5$ yields at each step $p(r) \equiv 0 \pmod{5^E}$ with $\deg p \le 3$ and coefficients in $[-4, 4]$. Reducing $p(T) \equiv a T + b \pmod{T^2 + 31}$ satisfies $\lvert a \rvert, \lvert b \rvert \le 128$ and $5^E \mid (b^2 + 31 a^2) \le 524288 < 5^9$, forcing $a = b = 0$ iteratively so all five $z$-groups vanish identically. The leftover remainder takes the form $z^3 P(k/z) + \lambda X + \mu k = 0$ ($\deg P \le 3$, coefficients $\le 4$ in magnitude); for $k/z > 5$, any nonzero $P$ satisfies $\lvert P(k/z) \rvert \ge 1$ while $\lvert \lambda X + \mu k \rvert \le 556 z^2 + 24 z < z^3$, forcing $P = 0$, hence $\lambda = \mu = 0$ and $G = 0$, a contradiction.

---

### Effective Closure of Algebraic Curves of Any Degree and Genus $\le 1$

**Theorem (Effective low-genus curve closure).** Let $C \subset \mathcal{S}$ be any $\mathbb{Q}$-irreducible algebraic curve of arbitrary degree ($C \not\subset \lbrace v_1 v_2 v_3 = 0 \rbrace$) whose smooth projective normalization $\widetilde{C}$ has geometric genus $g(\widetilde{C}) \le 1$. Then all $r = 24$ solutions on $C$ can be found algorithmically, with a computable bound on $E$.

*Proof.* Geometrically reducible curves over $\overline{\mathbb{Q}}$ confine rational points to finite conjugate intersections, and singular points are solved directly. Assuming $C$ is geometrically irreducible, put $y = v_1 / v_2 = z^{-2} \in \mathbb{Z}[1/10]^{\times}$ and $x = v_2 / v_3 = k / z \in \mathbb{Z}[1/10]$ on $\widetilde{C}$. Constant $y$ immediately fixes $E$. For nonconstant $y$ with divisor support $D_y$ ($\lvert D_y \rvert \ge 2$), $y : \widetilde{C} \setminus D_y \to \mathbb{G}\sb m$ is finite, so $\mathcal{O}(\widetilde{C} \setminus D_y)$ is integral over $\overline{\mathbb{Q}}[y, y^{-1}]$.
- **Genus $1$ ($g(\widetilde{C}) = 1$).** Choosing a point $O \in D_y$ over a computable number field $K_C / \mathbb{Q}$ yields a smooth Weierstrass model $Y^2 = X^3 + A X + B$ regular outside $O$. Since $X, Y \in \mathcal{O}(\widetilde{C} \setminus D_y)$ satisfy explicit monic polynomials over $K_C[y, y^{-1}]$ and $y(P) = 10^{-2E} \in \mathcal{O}\sb{K_C, \lbrace 2, 5 \rbrace}^{\times}$, clearing fixed denominators yields $X(P), Y(P) \in \mathcal{O}\sb{K_C, S'}$ for a computable finite set $S'$, effectively bounded by [Bérczes–Evertse–Győry Theorem 2.2](https://arxiv.org/pdf/1301.7168).
- **Genus $0$ ($g(\widetilde{C}) = 0$).** Putting $D\sb{x, y} = D_y \cup \operatorname{supp}(\operatorname{div}\sb{\infty}(x))$, if $\lvert D\sb{x, y} \rvert \ge 3$ then sending three points to $0, 1, \infty$ gives a coordinate $t$ with $t^{\pm 1}, (1 - t)^{\pm 1} \in \mathcal{O}(\widetilde{C} \setminus D\sb{x, y})$, reducing to an effective $S'$-unit equation $t(P) + (1 - t(P)) = 1$. If $\lvert D\sb{x, y} \rvert = 2$, the two punctured points are uniquely the zero and pole of $y$ (both $\mathbb{Q}$-rational), reducing via $y = c t^m$ and the same parity/hyperelliptic $S$-integer step as above. $\square$

---

### Elementary Determinant Degeneration on Multiplicative Windows

**Theorem (Subspace-free multiplicative-window degeneration).** For any degree $d \ge 3$, let $N_d = \dim V_d = \frac{3 d^2 + 3 d + 2}{2}$. Let $\mathrm{inf\_keep}$ be the monomial basis of $V_d$ omitting $v_2 v_0^2$-multiples, and $\mathrm{p\_keep}$ the $p$-adic normalized basis in $(u', v_1, v_2, v_3)$ omitting $v_1 v_3^2$-multiples, where

$$
u' = v_0 - s v_1 - \frac{a_0}{2 s} v_2 - \frac{b_0}{2 s} v_3 = \frac{e}{2 s}.
$$

Then the change-of-basis matrix $A_d \in \mathrm{GL}\sb{N_d}(K)$ satisfies the exact identity

$$
\det(A_d) = \pm c_0^{\binom{d}{3}} = \pm\left(\frac{744}{5}\right)^{2 \binom{d}{3}} \in \mathbb{Q}^{\times}.
$$

Order the infinity weights $2 a + b + 3 c + 3 e$ on $\mathrm{inf\_keep}$ increasingly as $w\sb{\infty}^{\uparrow}(1) \le \dots \le w\sb{\infty}^{\uparrow}(N_d)$ and the $p$-adic weights $4 a + 2 c + 3 e$ on $\mathrm{p\_keep}$ decreasingly as $v\sb{+}^{\downarrow}(1) \ge \dots \ge v\sb{+}^{\downarrow}(N_d)$, setting $d_i = v\sb{+}^{\downarrow}(i) - w\sb{\infty}^{\uparrow}(i)$ ($\sum\sb{i=1}^{N_d} d_i = \binom{d}{3}$) and $S\sb{\mathrm{neg}}(d) = \min\sb{2 \le k \le N_d} \sum\sb{i=k}^{N_d} d_i < 0$. On any of the four $\lbrace 2, 5 \rbrace$-sign branches $(\epsilon_2, \epsilon_5) \in \lbrace \pm 1 \rbrace^2$, every $N_d$-tuple of solutions $E_1 \le E_2 \le \dots \le E\sb{N_d}$ whose coordinate matrix determinant $\det(M) \neq 0$ satisfies

$$
\sum_{i=1}^{N_d} d_i E_i \le C_d.
$$

In particular, at degree $d = 3$ ($N_3 = 19$):
- $\det(A_3) = -c_0 = -553536 / 25$, $\sum\sb{\mathrm{p\_keep}} a = 15$, $v\sb{\mathfrak{p}\sb 2}(u') = 4E - 7$ and $v\sb{\mathfrak{p}\sb 5}(u') = 4E - 2$ for every $E \ge 3$, giving $2,5$-adic offset $111 \log\sb{10} 2 + 28 \log\sb{10} 5 \approx 52.9855$ and archimedean offset $\log\sb{10}\bigl(19! \prod\sb{\mathrm{inf\_keep}} 139^a 6^{b+c}\bigr) \approx 67.5107$, allowing **$C_3 = 121$** (exact $120.4962\dots$).
- Summation by parts with $S\sb{\mathrm{neg}}(3) = -37$ yields $\sum\sb{i=1}^{19} d_i E_i \ge 38 E_1 - 37 E\sb{19}$. Hence for every $E_1 \ge 3$ (and specifically $E_1 \ge 200001$), all solutions on a given sign branch lying in the multiplicative window $\bigl[E_1,\; \frac{38}{37} E_1 - 4\bigr]$ force $\det(M) = 0$ for every $19$-tuple, trapping all such solutions purely elementarily on at most one nonzero cubic section per sign branch.

The identity $\det(A_d) = \pm c_0^{\binom{d}{3}}$ follows from unitriangular substitution $v_0 \mapsto u'$ together with triangular replacement $v_2 (u')^2 m \leftrightarrow -c_0 v_1 v_3^2 m$ via $F = 0$, while the inequality combines the rearrangement inequality at $\infty$ and $\lbrace 2, 5 \rbrace$. For higher degrees, the window multiplier $\theta_d = 1 + \binom{d}{3}/(-S\sb{\mathrm{neg}}(d))$ grows from $\theta_3 = 38/37 \approx 1.0270$ through $\theta_6 \approx 1.0901$, $\theta\sb{10} \approx 1.1319$, to $\theta\sb{40} \approx 1.1957$. All identities are verified in [cayley_vojta.py](../checks/ray24/cayley_vojta.py).

---

## 3. Cayley Four-Nodal Cubic Surface, Blowups of $\mathbb{P}^2$, and Effective Vojta Reduction

Put $r\sb{\pm} = \frac{-7440 \pm \frac{11904}{5}\sqrt{51}}{2639}$ for the roots of $q_0(x) = a_0 x^2 + b_0 x - c_0 = 0$, and $L = \mathbb{Q}(\sqrt{-31}, \sqrt{51})$.

**Theorem (Cayley $4$-nodal structure and exact $+\frac{1}{3}$ Vojta violation on the $8$-point blowup $\mathcal{S}\sb 1$).**

**1. Cayley $4$-nodal cubic and Cremona model in $\mathbb{P}^2$.** The projective cubic surface $\mathcal{S} : v_2 v_0^2 + 31 v_2 v_1^2 - a_0 v_1 v_2^2 - b_0 v_1 v_2 v_3 + c_0 v_1 v_3^2 = 0 \subset \mathbb{P}^3$ is normal with singular locus consisting strictly of four isolated ordinary double points ($A_1$ nodes):

$$
P_{\pm} = [\pm s : 1 : 0 : 0], \qquad Q_{\pm} = [0 : 0 : r_{\pm} : 1].
$$

Its four tetrahedral face planes $w_0 = v_0 - s v_1$, $w_1 = v_0 + s v_1$, $w_2 = v_2 - r\sb+ v_3$, $w_3 = v_2 - r\sb- v_3$ satisfy the Cayley identity $\frac{a_0}{2 s}\bigl(\frac{1}{w_0} - \frac{1}{w_1}\bigr) - \frac{r\sb+}{r\sb+ - r\sb-} \frac{1}{w_2} + \frac{r\sb-}{r\sb+ - r\sb-} \frac{1}{w_3} = 0$, inducing the Cremona birational isomorphism $\Phi : \mathcal{S} \dashrightarrow \mathbb{P}^2 = \lbrace y_0 + y_1 + y_2 + y_3 = 0 \rbrace$ sending every $r = 24$ solution to

$$
Q = \left[\frac{a_0}{2 s}(X + s k) : -\frac{a_0}{2 s}(X - s k) : -\frac{r_+ a_0}{r_+ - r_-}(k - r_- z) : \frac{r_- a_0}{r_+ - r_-}(k - r_+ z)\right],
$$

with $\frac{y_0 y_1}{y_2 y_3} = \frac{816}{31} z^2$ and $r\sb- y_2 + r\sb+ y_3 = \left(\frac{744}{5}\right)^2 z$.

**2. Critical Vojta balance on the minimal resolution $(\widetilde{\mathcal{S}}, D)$.** Let $\pi : \widetilde{\mathcal{S}} \to \mathcal{S}$ resolve the four $A_1$ singularities (equivalently blowing up $\mathbb{P}^2$ at the six vertices $V\sb{ij} = \lbrace y_i = y_j = 0 \rbrace$ of a complete quadrilateral, so $K\sb{\widetilde{\mathcal{S}}} = -\pi^\ast  H$ and $K\sb{\widetilde{\mathcal{S}}}^2 = 3$), and take the strict normal crossings divisor $D = \widetilde{L}\sb{\infty} + E\sb{P\sb+} + E\sb{P\sb-}$, where $\widetilde{L}\sb{\infty} = E\sb{23}$ is the strict transform of $L\sb{\infty} = \lbrace v_0 = v_1 = 0 \rbrace$ and $E\sb{P\sb+} = \widetilde{L}\sb 1$, $E\sb{P\sb-} = \widetilde{L}\sb 0$. Because $\gcd(X, k) = 1$ prevents hitting $L\sb{\infty}$ at finite primes and $\gcd(z, q) = 1$ at primes $q \nmid 10$ prevents hitting $P\sb{\pm}$, every $r = 24$ solution is strictly $S$-integral ($N_S(D, P) = 0$) for $S = \lbrace \infty_K, \mathfrak{p}\sb 2, \bar{\mathfrak{p}}\sb 2, \mathfrak{p}\sb 5, \bar{\mathfrak{p}}\sb 5 \rbrace$. Using $K$-normalized logarithmic heights ($[K : \mathbb{Q}] = 2$ times absolute Weil height), $h\sb{H, K}(P) = 6 \log z + O(1)$, $h\sb{K\sb{\widetilde{\mathcal{S}}}, K}(P) = -6 \log z + O(1)$, $m\sb{\infty_K}(\widetilde{L}\sb{\infty}, P) = 2 \log z + O(1)$, and $m\sb{2, 5}(E\sb{P\sb+} + E\sb{P\sb-}, P) = 4 \log z + O(1)$, balancing critically:

$$
m_{S, K}(D, P) + h_{K_{\widetilde{\mathcal{S}}}, K}(P) = O(1).
$$

**3. Two-point blowup $\mathcal{S}\sb 1$ ($8$-point blowup of $\mathbb{P}^2$) breaks the balance.** Blowing up the two smooth points $R\sb{\pm}$ along local coordinates $(v_2, z/k)$ on $E\sb{P\sb{\pm}}$ (in $\mathbb{P}^2$, $R\sb+ = \lbrace y_1 = 0 \rbrace \cap \lbrace r\sb- y_2 + r\sb+ y_3 = 0 \rbrace$ and $R\sb- = \lbrace y_0 = 0 \rbrace \cap \lbrace r\sb- y_2 + r\sb+ y_3 = 0 \rbrace$) yields $\pi_1 : \mathcal{S}\sb 1 \to \widetilde{\mathcal{S}}$ ($K\sb{\mathcal{S}\sb 1}^2 = 1$), boundary $D_1 = \pi_1^\ast  D = \widetilde{L}\sb{\infty} + \widetilde{E}\sb{P\sb+} + \widetilde{E}\sb{P\sb-} + F\sb+^{(1)} + F\sb-^{(1)}$, and $K\sb{\mathcal{S}\sb 1} = \pi_1^\ast  K\sb{\widetilde{\mathcal{S}}} + F\sb+^{(1)} + F\sb-^{(1)}$. Solutions remain strictly $S$-integral ($N_S(D_1, P) = 0$), while proximity $\operatorname{dist}\sb p(P, R\sb+) = \max(\lvert z^2 \rvert_p, \lvert z/k \rvert_p) = p^{-E}$ yields $h\sb{F\sb+^{(1)} + F\sb-^{(1)}, K}(P) = 2 \log z + O(1)$, creating an exact $+\frac{1}{3}$ Vojta violation:

$$
m_{S, K}(D_1, P) + h_{K_{\mathcal{S}_1}, K}(P) = h_{K_{\mathcal{S}_1} + D_1, K}(P) = 2 \log z + O(1) = \frac{1}{3} h_{H, K}(P) + O(1).
$$

(Independently on $\mathbb{P}^2$ in absolute heights: $h\sb{\mathbb{P}^2}(Q) = 2 \log z$, $h\sb{E\sb{23}}(Q) = \log z$, $h\sb{E\sb{02} + E\sb{03} + E\sb{12} + E\sb{13}}(Q) = 2 \log z$, $h\sb{E\sb{01}}(Q) = 0$, $h\sb{F\sb+^{(1)} + F\sb-^{(1)}}(Q) = \log z$, while $K\sb{\widetilde{\mathcal{S}}} + D \sim -H\sb{\mathbb{P}^2} - E\sb{01} + 2 E\sb{23}$ contributes $O(1)$, again giving $h\sb{K\sb{\mathcal{S}\sb 1} + D_1}(Q) = \log z + O(1) = \frac{1}{3} h_H(P) + O(1)$.) Deeper infinitely near points hit corners $\widetilde{E}\sb{P\sb{\pm}} \cap F\sb{\pm}^{(1)}$, preserving $K + D\sb{\mathrm{red}}$, so $+\frac{1}{3}$ is optimal.

**4. Log Kodaira dimension and placement.** The open affine surface $U = \operatorname{Spec} \mathbb{Q}[z, z^{-1}, k, X] / (X^2 - F)$ fibers as Pell conics over $\mathbb{G}\sb m$, so $\bar{\kappa}(U) = -\infty$. Moreover, any unit $A(z, k) + X B(z, k) \in \mathcal{O}(U)^{\times}$ satisfies norm $A^2 - F B^2 = \lambda z^m$; because $a_0 z^2 - 31$ is non-square in $\overline{\mathbb{Q}}(z)$, $B = 0$, forcing unit rank $1$ ($\mathcal{O}(U)^{\times} / \overline{\mathbb{Q}}^{\times} = \langle z \rangle \cong \mathbb{Z}$) and precluding nonconstant morphisms to $\mathbb{P}^1 \setminus \lbrace 0, 1, \infty \rbrace$ or hyperbolic curves. This makes $r = 24$ a direct Cayley-surface twin to Silverman's (2005) blowup formulation for effective $\gcd(2^n - 1, 3^n - 1)$.

**Corollary (Conditional effective closure under Effective Vojta).** Assuming the Effective Vojta Main Conjecture on $(\mathcal{S}\sb 1, D_1)$ (with $\varepsilon = 1/6$ against the big divisor $\pi_1^\ast\pi^\ast  H$, yielding a computable exceptional curve locus $Z \subsetneq \mathcal{S}\sb 1$ and constant $C$ such that $m\sb{S, K}(D_1, P) + h\sb{K\sb{\mathcal{S}\sb 1}, K}(P) \le \frac{1}{6} h\sb{H, K}(P) + C$ outside $Z$) and Effective Mordell for curves of genus at least $2$ (implied by Effective Vojta), the $r = 24$ ray is algorithmically decidable: points off $Z$ satisfy $E \le C / \log 10 + O(1)$, genus $\le 1$ components of $Z$ are solved unconditionally above, and genus $\ge 2$ components by Effective Mordell.

All Cayley surface identities, Cremona coordinates, blowup points $R\sb{\pm}$, and the $+\frac{1}{3}$ height defect are symbolically verified in [cayley_vojta.py](../checks/ray24/cayley_vojta.py).

---

## 4. Gaussian Descent and Bi-Quaternionic Division-Algebra Lifts $B\sb{377}, B_6$

<a id="a2-g25"></a>
## A2-G25. Gaussian Descent, Synchronized Quaternion Division-Algebra Lifts, and the Local–Global Boundary

Dependencies: [A2-G15](a2-special-denominators.md#a2-g15), [A2-G16](a2-special-denominators.md#a2-g16), [A2-G20](a2-special-denominators.md#a2-g20), $3 \le E \le 12$ finite certificates; external inputs [Zhi-Hong Sun's quartic reciprocity](https://www.impan.pl/shop/en/publication/transaction/download/product/83324) and [Calegari–Dimitrov–Tang Theorem 1.1](https://arxiv.org/abs/2510.04156).

Verification scripts: [quaternion_lifts.py](../checks/ray24/quaternion_lifts.py) and template table [lift_constants.csv](../checks/ray24/lift_constants.csv).

Write $z = 10^E$ ($E \ge 3$), $d = 2639 z^2 / 4 - 31$, $h = 25 z / 2$, $C = 744 z^2 / 5$, and $S = d + h^2 = 816 z^2 - 31$. Any $r = 24$ integer solution $(N, k, X)$ satisfies three structural mechanisms:

1. **Gaussian descent and rank $1$ genus criterion.** In $\mathbb{Z}[i]$, $V = C - h k + i X = \sigma_G g^2$ with $\operatorname{Norm}(g) = k$, $\sigma_G = m + i n \in \mathbb{Z}[i]$ ($m$ even, $n$ odd, $\operatorname{Norm}(\sigma_G) = S$), and $g = a + i b$ solving $Q\sb{\sigma_G}(a, b) = (h + m) a^2 - 2 n a b + (h - m) b^2 = C$. Every odd prime $p \mid d$ makes $Q\sb{\sigma_G} \pmod{p}$ rank $1$, forcing $(C a_p / p) = +1$; at $E = 13$, all $16$ orientations $\sigma_G$ fail at $p = 1069$, independently certifying $E = 13$ empty.
2. **Synchronized bi-quaternionic division-algebra lifts.** Over $L = \mathbb{Q}(\sqrt{-31}, \sqrt{51})$ ($Cl(L) = \mathbb{Z}/60 \times \mathbb{Z}/2$), stripping $2$- and $5$-powers lifts every candidate simultaneously into the indefinite division quaternion algebra $B\sb{377} = (-31, 2639)/\mathbb{Q}$ of discriminant $377 = 13 \cdot 29$ (with reduced norm a finite constant multiple of $z$ and lattice $\Lambda_E$ having all four successive minima $\lambda_1, \dots, \lambda_4 \asymp \sqrt{z}$) and into $B_6 = (-1, 51)/\mathbb{Q}$ of discriminant $6 = 2 \cdot 3$ (fixed constant reduced norm $31/m$). Fixed rational lift formulas and cyclic unit orbits in $B_6$ are effectively bounded.
3. **Quartic reciprocity and an unbounded positive reduced integer counterexample at $E = 3$.** Of $480$ principal-ideal templates $(f, t)$, dyadic Hilbert symbols leave $240$ locally admissible templates. Even after fixing one global $\sigma_G$ and one template, quadratic characters at $3, 17, 31$ match automatically via quartic reciprocity in $\mathbb{Q}(i)$. At $E = 3$, the second orbit of $\sigma_G = 7712 + 27505 i$ produces a positive, block-reduced global integer solution ($\log\sb{10} k \approx 1440$) satisfying $P(N, k, 10^3) = 0$, $93 \mid L$, all coprimality conditions, and all quaternion equations—violating only the upper archimedean window $k < 174 z / 31$.

---

### Gaussian Descent, Rank $1$ Test, and Independent $E = 13$ Failure

Since $\gcd(k, 310) = 1$, $3 \nmid N$, and $P \equiv 0 \pmod{3}$ give $\gcd(k, 3) = 1$, while $X \equiv N \pmod{2, 3, 5}$ and $X \equiv z k \pmod{31}$ force $\gcd(X, C) = 1$, the Gaussian integer $U = C + i X$ is primitive of norm $k(d k + 2 h C)$ with $\gcd(k, d k + 2 h C) = 1$ (since $2 h C = 3720 z^3$ only involves $2, 3, 5, 31$). Hence $U$ admits a divisor $g = a + i b$ of norm $k$ capturing the full exponent of $U$ at each prime dividing $k$. Putting $V = U - h k$ ($\operatorname{Norm}(V) = S k^2$, $g^2 \mid V$) and $\sigma_G = V / g^2 = m + i n$ gives $m$ even, $n$ odd (since $k \equiv 1 \pmod{4}$ and $V \equiv i \pmod{2}$), $\operatorname{Norm}(\sigma_G) = S$, and

$$
Q_{\sigma_G}(a, b) = (h + m) a^2 - 2 n a b + (h - m) b^2 = C, \qquad k = a^2 + b^2, \qquad X = \operatorname{Im}(\sigma_G g^2).
$$

For every odd prime $p \mid d$, $p \nmid C$ and $-\det Q\sb{\sigma_G} = d \equiv 0 \pmod{p}$ with trace $2 h \not\equiv 0 \pmod{p}$, making $Q\sb{\sigma_G} \equiv a_p(a - \lambda b)^2 \pmod{p}$ (where $a_p \in \lbrace h + m, h - m \rbrace$ is nonzero modulo $p$), forcing $(C a_p / p) = +1$. At $E = 13$, $S = 816 \cdot 10^{26} - 31 = (44^2 + 29^2)(150^2 + 7^2)(28865132657^2 + 21677911902^2)$ (all three factors Pocklington-certified prime), and every one of the $16$ parity-valid orientations $\sigma_G$ gives $(C a_p / 1069) = -1$ at $p = 1069 \mid d$.

---

### Synchronized Biquaternionic Lifts to $B\sb{377}$ and $B_6$

Put $s = \sqrt{-31}$, $r = \sqrt{51}$, $K = \mathbb{Q}(s)$, $F = \mathbb{Q}(r)$, $L = K F$, let $\sigma, \tau, \iota$ flip $s, r, i$ respectively, and write $\ast  = \sigma \tau$. With $C_r = 2976 / 5$, $d\sb{\pm} = B/2 \pm C_r r$, $L\sb{\pm} = A k + d\sb{\pm} z$, and $\delta = X - s k$, the factorization identity

$$
A \delta \bar{\delta} = z^2 L_+ L_-
$$

makes $(\delta, \bar{\delta}) = 1$ and $(L\sb+, L\sb-) = 1$ away from bounded primes and $\lbrace 2, 5 \rbrace$. Stripping $\gamma = \pi_2^{m_2} \pi_5^{m_5}$ with $m_2 = \lfloor (2E - 3)/3 \rfloor$ and $m_5 = \lfloor 2E / 3 \rfloor$ from the deep prime side leaves $\beta_0 = \delta / \gamma \in \mathcal{O}\sb K$. Decomposing $I = (\beta_0, 20 L\sb+)$ in $Cl(L) = \mathbb{Z}/60 \times \mathbb{Z}/2$ yields elements $f \in F^{\ast}$, $t \in K^{\ast}$ from a finite table and $u \in \mathcal{O}\sb L$ with $\lvert u \rvert = O(\sqrt{z})$ solving

$$
u u^{\sigma} = f L_+, \qquad u u^{\tau} = t \frac{\delta}{\gamma}, \qquad N_F(f) = \frac{\nu}{A} N_K(t), \quad \nu = \frac{z^2}{N_K(\gamma)}.
$$

Writing $f^{-1} = m + n r$ and $u = a + b r$ ($a, b \in K$) produces $v = a + (m/n) b + (b/n) j \in B\sb{377} = (-31, \Delta) \cong (-31, 2639)$ of reduced norm $\operatorname{Nrd}(v) = (C_r / n) z$. Because $B\sb{377}$ is a division algebra ramified at $13$ and $29$ (split over $\mathbb{R}$), its non-vanishing norm bounds $\lvert Q_f(u) \rvert \ge z / D_0$ on the $4$-dimensional congruence lattice $\Lambda_E \subset \mathcal{O}\sb L$ (covolume $\asymp z^2$), forcing all four successive minima $\lambda_1, \dots, \lambda_4 \asymp \sqrt{z}$ by Minkowski's second theorem.

Setting $\gamma = \gamma_0 \Theta^2$ inside $H = L(i)$ with $T = s r / i$ ($T^2 = 1581$), $b_0 = s / i$, $\ell\sb{\pm} = 31 \pm 4 T z$, and $H\sb{\pm} = 25/2 \pm 4 r$,

$$
D = \frac{i \gamma}{t} u - \frac{H_+ z}{A f^{\tau}} u^{\ast}, \qquad v_6 = \frac{D}{e \Theta g} \in L' = \mathbb{Q}(i, T)
$$

lifts into the discriminant $6$ division quaternion algebra $B_6 = (-1, 51)/\mathbb{Q}$ with bounded denominator and constant reduced norm $31/m$ ($m = -31 \beta \neq 0$). Any fixed rational lift $u = P(\Theta, \bar{\Theta})$ along a congruence $E \equiv e \pmod{3 d}$ or fixed cyclic unit orbit $q_0 \varepsilon^j$ in $B_6$ is effectively bounded via valuation parity on $Q[a, b]$ and $S$-unit approximation via [Calegari–Dimitrov–Tang Theorem 1.1](https://arxiv.org/abs/2510.04156).

---

### Quartic Reciprocity and Global Unbounded Integer Counterexample at $E = 3$

Of the $480$ principal-ideal templates $(f, t)$, dyadic Hilbert symbols leave $240$ locally admissible templates ($20$ per $(\operatorname{mod}\ 3,\; 2\text{-adic},\; 5\text{-adic})$ sign branch). Fixing any global $\sigma_G = m + i n$ imposes quadratic compatibility at $p \in \lbrace 3, 17, 31 \rbrace$: $\varepsilon_3 = \chi_3(m n)$, $\varepsilon\sb{17} = \chi\sb{17}(m + 4 n)$, and $\varepsilon\sb{31} = (z(3 + i)/\sigma_G)^{16}$ satisfy $\varepsilon_3 \varepsilon\sb{17} \varepsilon\sb{31} = +1$, guaranteed automatically by quartic reciprocity in $\mathbb{Q}(i)$ for $D_0 = 1581 = 3 \cdot 17 \cdot 31$:

$$
(\sigma' / D_0)_4 = \varepsilon_3 \varepsilon_{17} \varepsilon_{31} = (D_0 / \sigma')_4 = \bigl(31 / (4 z) / \sigma'\bigr)_2 = \bigl(31 / (4 z) / S\bigr) = +1
$$

(via $16 D_0 z^2 - 31^2 = 31 S$).

At $E = 3$ ($z = 1000$), taking $\sigma_G = 7712 + 27505 i$ and its second primitive orbit $(a_0, b_0)$ solving $Q\sb{\sigma_G}(a_0, b_0) = 74400000$ ($721$- and $722$-digit integers) yields $k = a_0^2 + b_0^2$ ($1440$ digits), $X > 0$, $N = (X + 30 z k)/31 > 0$, and $a = \bigl(120 z^3 + 60 N z - (1 + 31 z^2 / 2) k\bigr)/93 > 0$ obeying $\gcd(N, M) = \gcd(a, b) = \gcd(k, 310) = 1$, $\gcd(X, T) = 1$, the full word/sphere system, and every quaternion equation—failing solely the upper real window $k < 174 z / 31$.

Positive-definite Gram factorizations $M = e Q^T Q$ of fixed determinant $(2 H \cdot 744 / 5)^2$ in $B\sb{377}$ independently verify zero solutions on $3 \le E \le 100$ in [quaternion_lifts.py](../checks/ray24/quaternion_lifts.py).

---

## 5. Proved Methodological Obstructions

<a id="a2-g22"></a>
## A2-G22. Methodological Constraints Across the $r = 24$ Window

Dependencies: [A2-G15](a2-special-denominators.md#a2-g15), [A2-G16](a2-special-denominators.md#a2-g16), [A2-G20](a2-special-denominators.md#a2-g20).

Over the full $r = 24$ integer box $X^2 = F := (a_0 z^2 - 31) k^2 + b_0 z^3 k - c_0 z^4$ ($X = 31 N - 30 z k$, $a_0 = 2639/4$, $b_0 = 3720$, $c_0 = (744/5)^2$, $5 z < k < 6 z$, $-139 z^2 < X < -119 z^2$, $\gcd(X k, 10) = 1$):

### Moving Real Quadratic Fields After Completing the Square

With $d = a_0 z^2 - 31$, $J = b_0 z^3$, $c = c_0 z^4$, and $S = 816 z^2 - 31$, $Y = 2 d k + J$ and $Z = 2 X$ satisfy $Y^2 - d Z^2 = 4 c S$. Since $d \equiv 8 \pmod{13}$, $d$ is positive and non-square for every $E$. Writing its squarefree part as $D$ and setting $E = 2n + e$ ($e \in \lbrace 0, 1 \rbrace$), $t = 10^n$, $d = D v^2$ becomes

$$
2639 \cdot 10^{2e} t^4 - 124 = 4 D v^2,
$$

which has distinct roots and therefore bounded $t$ via [Bérczes–Evertse–Győry Theorem 2.2](https://arxiv.org/pdf/1301.7168) for any fixed $D$. Along $600 z^2 < d < 660 z^2$ and $24 z < \sqrt{d} < 26 z$,

$$
15432 z^3 < Y - 2 X \sqrt{d} < 18868 z^3,
$$

whose upper-to-lower ratio is below $2 < (3 + \sqrt{5})/2$, permitting at most one generator per norm $4 c S$ ideal; both field discriminant and ideal norm vary with $E$.

---

### Linear Forms in Logarithms Inside the Fixed Field $K = \mathbb{Q}(\sqrt{-31})$

Put $s = \sqrt{-31}$, $\mathcal{O}\sb K = \mathbb{Z}[(1 + s)/2]$, and

$$
\delta = X - s k, \qquad \eta = \frac{2 s X + 62 k - a_0 z^2 k - b_0 z^3}{4} = -\frac{c_0 z^4 + \delta^2}{4 k} \in \mathcal{O}\sb K.
$$

Because $2$ and $5$ split in $K$, choosing the prime ideal $\mathfrak{p}\sb p$ maximizing $v\sb{\mathfrak{p}\sb p}(\delta)$ gives exact valuations:

| $p$ | $v\sb{\mathfrak{p}\sb p}(\delta)$ | $v\sb{\bar{\mathfrak{p}}\sb p}(\delta)$ | $v\sb{\mathfrak{p}\sb p}(\eta)$ | $v\sb{\bar{\mathfrak{p}}\sb p}(\eta)$ |
|---:|---:|---:|---:|---:|
| $2$ | $2E - 3$ | $1$ | $4E - 8$ | $0$ |
| $5$ | $2E$ | $0$ | $4E - 2$ | $0$ |

Choosing $\pi_p \in \lbrace (1 \pm s)/2 \rbrace$ ($p = 2$) and $\lbrace 1 \pm 2s \rbrace$ ($p = 5$) with $(\pi_p) = \mathfrak{p}\sb p^3$, set

$$
m_2 = \left\lfloor \frac{4E - 8}{3} \right\rfloor, \qquad m_5 = \left\lfloor \frac{4E - 2}{3} \right\rfloor, \qquad g = \pi_2^{m_2} \pi_5^{m_5}, \qquad \xi = \frac{\eta}{g} \in \mathcal{O}\sb K, \qquad \rho = \frac{\xi}{\bar{\xi}}.
$$

Since $-\operatorname{Re}\eta \asymp z^3$ and $\lvert \operatorname{Im}\eta \rvert = \frac{\sqrt{31}}{2} \lvert X \rvert \asymp z^2$ while $\lvert g \rvert \asymp z^2$, we obtain $\lvert \xi \rvert \asymp z$ and $\alpha_p = \pi_p / \bar{\pi}\sb p$ satisfying

$$
0 < \lvert \alpha_2^{m_2} \alpha_5^{m_5} \rho - 1 \rvert = \left\lvert \frac{\eta}{\bar{\eta}} - 1 \right\rvert \asymp 10^{-E}.
$$

Applying [Baker–Wüstholz (1993)](https://geodesic.mathdoc.fr/item/JRAM_1993__442_153550/) produces an effective absolute constant $C$ such that

$$
\boxed{E \le C\bigl(1 + h(\rho)\bigr)\log(E + 2),}
$$

where $h(\rho) = \log(\lvert \xi \rvert / q) = E \log 10 - \log q + O(1)$ with $q = \gcd(X, T) > 0$, $C_z = 62 - a_0 z^2$, $T = C_z k - J$, $(\xi) + (\bar{\xi}) = q \mathcal{O}\sb K$, and $q \mid (C_z^2 - 19375 z^2)$, using $\gcd(q, c) = 1$ in $C_z^2 X^2 + c(C_z^2 - 19375 z^2) = T(d T + a_0 z^2 J)$. Any local finite-modulus sieve fails to force $q$ divisibility because [A2-G20](a2-special-denominators.md#a2-g20) supplies local units among $X, T$ at every prime $p$ individually.

---

### Contact Order of a Single Fixed-Degree Auxiliary Polynomial

For fixed $A, B \in \mathbb{Q}[z, k]$ not both zero with $W = \max(\deg A, 2 + \deg B) \ge 1$, put $f = A + s X B$ and evaluate along the two formal power-series branches $X\sb{\pm} = \pm s k + O(z^2)$ of $X^2 = F$ in $K(k)[[z]]$. Writing $v\sb{\pm} = \operatorname{ord}\sb z f\sb{\pm}$ and using $f\sb+ f\sb- = A^2 + 31 F B^2$ (note $961 - 31 a_0 z^2$ is non-square in $\mathbb{Q}(z)$, so the leading $k$-term cannot cancel when $B \neq 0$) shows that whenever $k$ appears its $z$-degree is at most $2 W - 1$:

$$
\boxed{\max(v_+, v_-) \le 2 W - 1.}
$$

While total contact $v\sb+ + v\sb- \le 2 W$ supplies $p$-adic norm divisibility $v_p(f\sb+ f\sb-) \le 2 W E + O(1)$ at $2$ and $5$, the archimedean norm $A^2 + 31 X^2 B^2$ reaches order $O(z^{2W})$ along generic open arcs of the real box, yielding zero net exponential saving over the full window for any single auxiliary quantity.

---

<a id="a2-g23"></a>
## A2-G23. Exact Double-Branch Contact Polygon and Higher-Dimensional Runge Barrier

Dependencies: [A2-G16](a2-special-denominators.md#a2-g16), [A2-G22](#a2-g22). Verification script: [contact_subspace.py](../checks/ray24/contact_subspace.py) ($e \bar{e}$, double-branch polygon, and quotient dimensions for $W = 1, \dots, 8$).

Assign $(z, k, X)$ weights $(1, 1, 2)$. In the normal affine surface ring $R = \overline{\mathbb{Q}}[z, k, X]/(X^2 - F)$, set $e = 2 s X + 62 k - a_0 z^2 k - b_0 z^3$ and $\bar{e} = -2 s X + 62 k - a_0 z^2 k - b_0 z^3$. Then every nonzero weighted-degree $\le W$ element $f = a(z, k) + X b(z, k) \in R\sb{\le W}$ satisfies the sharp double-branch contact polygon

$$
\boxed{3 v_+(f) + v_-(f) \le 4 W, \qquad v_+(f) + 3 v_-(f) \le 4 W,}
\tag{A2-ray24-polygon}
$$

with $v\sb{\pm}(f) \le \lfloor 4W / 3 \rfloor$ achieved by $z^r e^n$ when $W = 3n + r$ ($r \in \lbrace 0, 1, 2 \rbrace$), $e^{v\sb+(f) - W} \mid f$ whenever $v\sb+(f) > W$, and

$$
v_+(f) + v_-(f) \le 2 W,
$$

with equality exclusively when $f = c z^W$ ($c \neq 0$). Consequently, single-branch auxiliary polynomials, Padé approximants, and naive higher-dimensional Runge methods achieve zero exponential height saving against full real boxes.

*Proof.* Since $F$ is squarefree over $\overline{\mathbb{Q}}(z)$, $\operatorname{Spec} R$ is normal (Serre $R_1$ and $S_2$). Expanding $e \bar{e} = z^4\bigl((a_0 k + b_0 z)^2 - 124 c_0\bigr)$ shows that $\operatorname{div}(e)$ consists of $X = +s k$ along $z = 0$ (multiplicity $4$) plus the two lines $a_0 k + b_0 z = \pm \sqrt{124 c_0}$, $X = s k + z^2(a_0 k + b_0 z)/(2 s)$ (multiplicity $1$). Any $f \in R\sb{\le W}$ with $v\sb+(f) > W$ vanishes identically on both lines (degree $\le W$ with order $\ge W + 1$ at $z = 0$), forcing $f / e \in R$ for $W \ge 3$ by normality (and checking $W \le 2$ directly). Since $\operatorname{wt}(e) = 3$ and $(v\sb+(e), v\sb-(e)) = (4, 0)$ while the weighted leading-term ring is an integral domain, factoring out $e^m$ ($m = v\sb+ - W$) gives $g = a' + X b'$ of weight $W' = 4 W - 3 v\sb+$ with $v\sb+(g) = W'$ and $v\sb-(g) = v\sb-(f)$. Comparing degree and order of $g \bar{g}$ yields $v\sb-(g) \le W'$, i.e., $3 v\sb+ + v\sb- \le 4 W$ (with equality forcing $b' = 0$ and $g = c z^{W'}$). Symmetrically $v\sb+ + 3 v\sb- \le 4 W$, and summing gives $v\sb+ + v\sb- \le 2 W$ with equality forcing $v\sb+ = v\sb- = W$ and $f = c z^W$. $\square$

---

## Six Structural Barriers Blocking Standard Unconditional Approaches

Combining [A2-G22](#a2-g22)–[A2-G25](#a2-g25) isolates six concrete barriers that every unconditional closure of $r = 24$ must bypass:

**1. Arbitrary-degree $2$-dimensional $\mathbb{Q}$-subspace obstruction ($k$-Wronskian–resultant theorem) and $V_3$ Bruhat balance.** For arbitrary $A, B \in \mathbb{Q}[z, k]$ of total degrees at most $W_A, W_B$ ($B \neq 0$), the one-branch contact order satisfies $v\sb+(A + s X B) \le W_A + W_B + 2$: assuming $v \ge W_A + W_B + 3$, differentiation in $k$ makes the $k$-Wronskian $\Delta_k = 2 F(A B_k - A_k B) + F_k A B$ divisible by $z^v$, forcing $\Delta_k = c z^{W_A + W_B + 3}$ ($c \in \mathbb{Q}^{\times}$); evaluating across the two $F$-roots gives the resultant identity

$$
-4 c_0 z^4 (816 z^2 - 31) \operatorname{Res}_k(F, A) \operatorname{Res}_k(F, B) = c^2 z^{2(W_A + W_B + 3)} (a_0 z^2 - 31)^{d_A + d_B},
$$

contradicting irreducibility of $816 z^2 - 31$ against $z$ and $a_0 z^2 - 31$ ($816 - a_0 = 625/4$). Decoupling any $2$-dimensional subspace $U = \operatorname{span}\sb{\mathbb{Q}}(f_1, f_2) \subset R$ ($f_i \in R\sb{\le W_i}$, $W_1 \le W_2$) via real/imaginary parts gives $v\sb+(U) \le W_1 + W_2 = w\sb{\infty}(U)$, blocking $2$-dimensional Roth/Ridout/Bombieri–Thue–Siegel approximations of all degrees. Simultaneously, in the $19$-dimensional space $V_3$, the synchronized filtration pairs $(w\sb{\infty}, v\sb+)$ sum to $128$ vs. $129$, arising from $+11$ gain terms, led by $e^3$ at weight pair $(9, 12)$, offset by $-10$ loss terms ($k^3, k^2 X$, etc.), so the $+1$ surplus appears only globally in high dimension.

**2. Small $q$ pigeonhole barrier ([A2-G24](#a2-g24)).** Counting $\mathcal{O}\sb K$-integers of size $O(z)$ on $\asymp z$ unit-circle arcs yields $\asymp z$ pseudo-solutions with $q = O(1)$ and $\lvert \gamma(\xi / \bar{\xi}) - 1 \rvert \le z^{-1}$ at every $E$, blocking moving-coset linear forms uncoupled from $X^2 = F$.

**3. Quartic reciprocity closure failure ([A2-G25](#a2-g25)).** For any fixed $\sigma_G$, quadratic compatibility at $p \in \lbrace 3, 17, 31 \rbrace$ holds automatically via quartic reciprocity, collapsing local–global checks solely to the rank $1$ genus test at primes dividing $d$ (which passes at $E = 18, 21, 23$ before integer lattice closure).

**4. Unbounded positive reduced integer counterexample at $E = 3$ ([A2-G25](#a2-g25)).** Orbit $2$ of $\sigma_G = 7712 + 27505 i$ generates positive coprime $1441$- to $1447$-digit integers $(N, k, a)$ solving every algebraic, local, coprimality, and quaternionic equation at $E = 3$, proving that ignoring the archimedean window $5 z < k < 174 z / 31$ dooms any algebraic, local, or Brauer–Manin obstruction.

**5. Quantitative Subspace-location gap and $3$-term $abc$ barrier.** Evertse–Ferretti bounds count exceptional subspaces without locating low-height anomalous curves, while $\operatorname{covol}(\Lambda_E) \asymp z^2$ matches the real $4$-volume and every natural $3$-term sum (e.g. $X^2 + C^2 = k(d k + 2 h C)$ or $D u^{\tau} = V + (\ell\sb- / b_0) k$) has radical comparable to height $H \asymp z^4$ (or $z^2$), leaving classical $3$-term $abc$ powerless.

**6. Finite prime sieves and near $2E$ decimal precision congruences.** For any finite prime set $\mathcal{P}$ and non-decimal modulus $D$, putting $S_3 = 7712^2 + 27505^2$ and letting $T$ be the multiplicative order period of $10$ modulo $\prod\sb{p \in \mathcal{P} \cup \lbrace D \rbrace} p^{1 + v_p(S_3)}$, every sufficiently large $E \equiv 3 \pmod{T}$ admits pairs $(N, k)$ inside the true reduced integer boxes satisfying $93 \mid L$, local solvability across $\mathcal{P} \cup \lbrace 2, 3, 5, 31 \rbrace$, and

$$
P(N, k, 10^E) \equiv 0 \pmod{D \cdot 10^{2E - b}}, \qquad \frac{\lvert P \rvert}{z^4} = O\left(D' 10^{-b} + \frac{D'}{z}\right) \to 0.
$$

Thus finite prime sets or decimal congruences weaker than full precision $2E$ cannot close $r = 24$.

All resultant identities, discriminant factorizations, and $V_3$ Bruhat weights ($+11 - 10 = +1$) are verified in [cayley_vojta.py](../checks/ray24/cayley_vojta.py).
