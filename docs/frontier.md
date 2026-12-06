# Open Frontier and Methodological Barriers

After eliminating elementary congruences, short denominators, and smooth decimal families, the three-block Exact Lift conjecture reduces to bounded open cores across **A2**, **DD**, and **A1**. Its cleanest surviving one-parameter slice, the ray $r=24$, is qualitatively finite, verified empty for $3 \le E \le 200000$, and equivalent on an 8-point blowup $\mathcal{S}_1$ of a Cayley 4-nodal cubic surface to an explicit $+\frac{1}{3}$ Vojta defect—placing full effectivity on par with making $\gcd(2^n-1, 3^n-1) < 2^{\varepsilon n}$ effective.

---

## 1. Difficulty Tiers of the Open Frontier

### Tier 1: Qualitatively Finite, Blocked by Effective Subspace / Effective Vojta

1. **The $r=24$ ray ($E \ge 200001$)**: See [a2-ray24.md](../proofs/a2-ray24.md). The $p$-adic Subspace Theorem proves finiteness and descends in at most 5 steps without Siegel's theorem. Lattice scanning plus a self-certified prime-norm sieve eliminate $3 \le E \le 200000$. Unconditional effective algorithms also close $q \ge z^{1-\varepsilon}$, arbitrary-degree curves of genus $\le 1$, explicit cubic relations, $|c|\le 4$ cubics, and multiplicative windows $[E_1, \frac{38}{37}E_1-4]$. Under Effective Vojta on $(\mathcal{S}_1, D_1)$ and Effective Mordell for curves of genus $\ge 2$, the entire ray is decidable.
2. **Fixed significands $b_2 = r \cdot 10^t$ with $5+$ digits**: In [a2-special-denominators.md](../proofs/a2-special-denominators.md), Bugeaud's theorem reduces large exponents to single-exponent double-minus rays of the exact same quadratic type as $r=24$, and the 19D cubic Subspace Theorem plus Siegel's theorem guarantee finitely many solutions per fixed $r$ without an effective exponent bound.

### Tier 2: Moving-Parameter Cores Pending Uniform Finiteness

1. **General A2 with $\ge 5$-digit non-smooth $b_2$**: [proofs/a2-reduction.md](../proofs/a2-reduction.md) establishes $m_2 < 10^{100000 + 32400 m_3}$ for fixed $m_3$ and $m_3 \le 6 m_2$ uniformly across A2, leaving the simultaneous bound on moving $(m_2, m_3)$ open.
2. **DD canonical and upper-range cores**: [proofs/dd.md](../proofs/dd.md) proves non-circular sparse entropy $10^{(\delta_0/\lambda)S + o(S)}$ and asymptotic elimination of $Z \equiv 3 \pmod{4}$ in $t_2 = 1, \delta \le 1/2$, using the non-effective Schmidt bound. Open cores are the **$Z \equiv 1 \pmod{4}$ ordinary small-gap joint $(a_2, R_0, g_0, \Omega)$ family**, the exact boundary slope $c_* = 6.3088835776\ldots$, the **pure-source hard core $X_{H,D}$** satisfying $\log X_{H,D} = S - o(S)$, and all $\delta > 1/2$ (including the large-gap region $\delta \ge 0.67645$).
3. **A1 moving-prefix and non-JS layers**: [proofs/a1.md](../proofs/a1.md) proves third-block finiteness for each fixed prefix $(a_1, b_1, a_2, b_2)$ without a moving-prefix uniform bound. Layers $d \in \lbrace -1, 0, 1 \rbrace$ (outside $d=-1, \tau_2 \le \tau_1$ and balanced families) and $d=2, g=0$ general denominators remain open.

### Tier 3: Bounded Boxes and Local Residual Fragments

| Branch | Remaining Bounded / Local Channels | Reference |
|---|---|---|
| A2 odd tails | Within $m_2 < 10^{294400}$: $m_3=3$ with $\gcd(b_2,b_3)>1, 5 \nmid b_2 b_3$, and non-5-deep $m_3 \in \lbrace 4, 5, 6 \rbrace$ | [a2-reduction.md](../proofs/a2-reduction.md#a2-g17) |
| A2 even tails | Ordinary 2-adic classes ($g > \max(e,f), f < e+m_2$) for $m_3 \in \lbrace 3, 4, 5, 6 \rbrace$ | [a2-reduction.md](../proofs/a2-reduction.md#a2-g08) |
| A2 deep-even | Endpoints $(9,2)$ off-midline ($M \ne 2m$), $(9,3),(11,4),(13,5)$; $\eta=2$ shared-7 slots $(31,51),(527,3)$; triple saturation $\rho=\sigma=\tau=h$ at $p_C$; Type III spontaneous inert primes | [a2-deep-even.md](../proofs/a2-deep-even.md) |
| DD low cone | All-odd denominators with $w = 2n_3 - 2$ or $w \ge 2n_3$; $m_3=1, b_3=5$ with $5 \mid b_1 b_2$ or $m_2 \ge 3$ | [dd.md](../proofs/dd.md) |
| A1 edges & balanced | $d=2, g \ge 1$ amplified radius ($N > 4g$) and curvature ($N > 2k$), contact-wall corridors $u > 0.529$; pure equal-prefix even $e \ge 6$ ($g=0$), even $e \ge 4, \delta \ge 3$ ($g=1$), general $g \ge 2$ equal-word depth | [a1.md](../proofs/a1.md) |

---

## 2. Proven Obstructions and Branch Non-Obstructions

### Six Barriers Blocking Standard Effective Attacks on $r=24$

All six barriers are proved rigorously in [proofs/a2-ray24.md](../proofs/a2-ray24.md):

1. **Single-function contact polygon and arbitrary-degree 2D $\mathbb{Q}$-subspace obstruction**: On the normal surface $R$, every nonzero $f \in R_{\le W}$ obeys $3v_+(f)+v_-(f) \le 4W$, $v_+(f)+3v_-(f) \le 4W$, and $v_+(f)+v_-(f) \le 2W$, blocking 1D auxiliary polynomials, Padé approximants, $G$-functions, and high-dimensional Runge bounds. The $k$-Wronskian–resultant theorem extends this to any 2D $\mathbb{Q}$-subspace $U \subset R$ of arbitrary degree, forcing $v_+(U) \le w_\infty(U)$ and blocking Roth, Ridout, and Bombieri–Thue–Siegel approximations; the net $+1 = +11 - 10$ Bruhat surplus in $V_3$ exists only in the global multi-dimensional filtration.
2. **Small $q$ pigeonhole barrier**: Lattice points of count $\asymp z^2$ in $\mathcal{O}_K$ produce $\asymp z$ pseudo-solutions per $E$ with $q = O(1)$ and $\lvert \gamma(\xi/\bar\xi)-1 \rvert \le z^{-1}$, restricting linear forms in logarithms to $q \ge z^{1-\varepsilon}$.
3. **Quartic reciprocity triviality**: Across $B_{377}/B_6$ templates with shared $\sigma_G$, the quadratic characters at $p \in \lbrace 3, 17, 31 \rbrace$ automatically multiply to $+1$ by $(\sigma'/1581)_4 = +1$ in $\mathbb{Q}(i)$, leaving only the rank-1 genus condition at $p \mid d$.
4. **$E=3$ global positive coprime integer witness**: An explicit 1441-digit positive coprime solution satisfies the exact fixed-offset equation, $93 \mid L$, and the quaternion system, violating only the Archimedean window $k < 174z/31$—ruling out purely modular, local, Hasse-principle, and Brauer–Manin obstructions.
5. **Evertse–Ferretti location gap and three-term $abc$ barrier**: Quantitative Subspace bounds count exceptional subspaces without bounding the height of the first low-height exceptional curve, while $\operatorname{covol}(\Lambda_E) \asymp z^2$ matches the Archimedean window volume. Natural 3-term additive equations satisfy $\log \operatorname{rad} \asymp h$, preventing effective bounds from standard $abc$.
6. **G26 finite-prime sieve and near $2E$ congruence counterexamples**: For any finite prime set $\mathcal{P}$ and modulus $D$, infinitely many exponents $E$ admit coprime integer pairs $(N,k)$ strictly inside the full real window satisfying local solubility at $\mathcal{P} \cup \lbrace 2,3,5,31 \rbrace$, $93 \mid L$, and $P(N,k,10^E) \equiv 0 \pmod{D \cdot 10^{2E-b}}$.

### Local Non-Obstructions in Other Branches

- **A2 deep-even**: The fixed-3 and shared-7 source equations at $(31,51)$ and $(527,3)$ admit infinite odd-depth local Hensel lifts in [a2-deep-even.md](../proofs/a2-deep-even.md); closure requires combining global sphere/word constraints with the Archimedean window.
- **DD and A1**: Co-derived projections (gap quadratic, $C_0$ divisibility, prime-power complement, $G_{\mathrm{dec}}$, and selected sheets) cannot be charged multiple times in height budgets; univariate conditional uniqueness does not imply joint uniqueness; and phase windows plus modulo $9/27$ filters admit local non-solution witnesses along A1 contact corridors.

---

## 3. Standalone Paper Structure

The unconditional results in this repository form a complete, self-contained research manuscript covering:
1. Carrier trichotomy and global sphere/word reductions ([common.md](../proofs/common.md));
2. Complete A2 first-block classification, odd-tail finiteness, and special-denominator collapse to $r=24$ ([a2-reduction.md](../proofs/a2-reduction.md), [a2-special-denominators.md](../proofs/a2-special-denominators.md));
3. Unconditional $E \le 200000$ lattice certification, effective curve/relation theorems, Cayley 8-point blowup Vojta equivalence, and the six no-go theorems on $r=24$ ([a2-ray24.md](../proofs/a2-ray24.md)).
