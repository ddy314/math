# DD Branch: Gap System, Canonical Boundary, and Sparsity Entropy

The $\mathrm{DD}$ branch satisfies $s_3 > 0$ and $s_2 + s_3 > 0$. Throughout this document set $`S = S_{12} = m_1 + m_2`$, $d = d_3 = s_3 = n_3 - m_3 > 0$, $`k_{12} = s_2 + s_3 > 0`$, $Q = b_1 \cdot 10^{m_2} + b_2$, $`A_{12} = a_1 \cdot 10^{n_2} + a_2`$, $G = b_1 b_2$, and $`\mathcal{N}_{12} = a_1^2 b_2^2 + a_2^2 b_1^2`$.

---

## 1. Surplus Simplex, Original Gap System, and Determinants

**Surplus simplex.** From $10^{s_1 + s_2 + d_3 - 1} < \alpha / \beta = \mathcal{R} < \sqrt{3}\cdot 10^{\max(s_1, s_2, d_3) + 1}$, comparing exponents gives $s_1 + s_2 + d_3 - \max(s_1, s_2, d_3) \le 2$. Outside the $d_3$-dominated cone one always has $n_3 \le 7 S + 4$; inside the $d_3$-dominated cone necessarily $d_3 = \max(s_1, s_2, d_3)$ and $s_1 + s_2 \le 2$.

**Original gap parametrization.** Put $T = 10^{m_3}$, $\omega = \gcd(T, b_3)$, $L = T / \omega$, $\tau = b_3 / \omega$ ($\gcd(L, \tau) = 1$), $e = H - y_3 = L a$ ($`a \in \mathbb{Z}_{>0}`$), and $`\mathcal{G} = q_{\mathrm{lcm}} A_{12} 10^d - Q H = \tau a`$. Then $L a \mid (y_1^2 + y_2^2)$, the slope lock $1/10 \le \tau / L < 1$ and $L J = W^2$ ($W = L \Xi$, $\Xi = \lvert \mathcal{M} - C_0 a \rvert$) hold, and squarefree gap elimination yields $d_3 \le 3 S + \lvert s_1 - s_2 \rvert + 2 \le 5 S$, $m_3 \le 6 S + 2$ (for $S \ge 5$), and $\kappa^3(\kappa + 2 G) < 10^{8 S + 4}$.

**Near-square and gcd-normal parametrization.** Set $`F_- + F_+ = 2 G A_{12} 10^{n_3}`$. Writing $\kappa = \gamma u$ and $G = \gamma v$ ($\gcd(u, v) = 1$), $d_0 = \gcd(u, Q)$, $u = d_0 r$, and $Q = d_0 q$ ($\gcd(r, q) = 1$, $r \mid 10^{m_3}$) yields the exact dictionary $L = r$, $\tau = v q$, $\eta = \gcd(Q, \tau) = q$, $b_3 = \omega v q$, and $`c_i = q_{\mathrm{lcm}} / b_i`$.

**Concatenation determinant and $5$-adic cancellation.** With $`E = b_3 A_{12} 10^d - a_3 Q \in \mathbb{Z}_{>0}`$ ($q \mid E$), exact identities hold:

$$
G(\mathcal{R} - r_3) = \frac{E \kappa^2}{10^{m_3} Q^2 (\kappa + G)}, \qquad F_- Q(\kappa + G) = E \kappa(\kappa + 2 G), \qquad F_- = r(u + 2 v) a \frac{g_{\ast}}{v}.
$$

At primes $p \in \lbrace 2, 5 \rbrace$, the resonance identity reads $3 k_p + f_p = 2 m_3 + 4 q_p + 2 h_p + n_p - 2 e_p$ where $e_p = v_p(E)$. Inside the canonical high funnel, $`v_5(H_{\mathrm{sph}} - y_3) = T + \delta_5`$ and $v_5(\widehat{g}) = g_5 - \delta_5$ ($`\widehat{g} = g_{\ast} / V = \gamma / c_3`$) experience exact $5$-adic cancellation: $`v_5\bigl((H_{\mathrm{sph}} - y_3)\widehat{g}\bigr) = T + g_5`$, eliminating all $\delta_5$ case splitting.

---

## 2. Unconditional Upper-Cone Exclusions and Finite Suffix Sublayers

**1. Double-resonance cusp and single $5$-adic band exclusion (`DD-01`).**
If $10 S + 11 \le n_3 \le 11 S + 3$, then $d_3 \le 5 S$ gives $m_3 \ge 5 S + 11$, while $m_3 \le 6 S + 3$ forces $d_3 \ge 4 S + 8 > v_p(Q)$ ($p \in \lbrace 2, 5 \rbrace$). First $5 \mid b_3$ must hold, since otherwise $v_5(\kappa) \ge m_3$ forces $\kappa \ge 5^{5 S + 11} > 10^{2 S + 1} > \kappa$. Whether $2 \mid b_3$, giving $10^{2 m_3} \mid \kappa^3(\kappa + 2 G)$, or $2 \nmid b_3$, giving $200^{m_3} \mid \kappa^3(\kappa + 2 G)$, both force $\kappa^3(\kappa + 2 G) \ge 10^{2 m_3} \ge 10^{10 S + 22} > 10^{8 S + 4}$, a contradiction. The same bound rules out $m_3 = 6 S + 3$ ($S \ge 5$) and the entire upper $5$-adic resonance band $n_3 \ge 9 S + 2$, establishing $n_3 \le 9 S + 1$ unconditionally (the $5$-adic threshold enters at $7.86136 S + 1.43068$).

Moreover, $2$-max and all-odd denominator cones satisfy $`n_3 < (4 + \log_2 10) S + 2 \log_2 10`$ for all-odd denominators, and $`n_3 < (5 + \log_2 10) S - \log_2 10`$ for prefix $2$-max denominators (tightening to $`(3 + \log_2 10) S + 4 - \log_2 10`$ when $b_1$ is short and $2$-max).

**2. All-odd denominator modulo $4$ norm exclusion (`DD-02`).**
By the full-word Gaussian norm $`\Delta_{\mathrm{dec}}`$, whenever $b_1, b_2, b_3$ are all odd, $n_3 > m_3 \ge 2$ yields $`v_2(\Delta_{\mathrm{dec}}) = m_3 + 1`$, ruling out $(m_3 = 2,\quad  Q b_3 \equiv 3 \pmod{4})$ and $(m_3 \ge 3,\quad  Q b_3 \equiv 1 \pmod{4})$. For $m_3 = 1, n_3 > 1$ with $w = v_2(5 Q + b_3)$ and $c = (5 Q + b_3)/2^w$, it rules out $(w \le 2 n_3 - 4,\quad  Q c \equiv 1 \pmod{4})$, $(w = 2 n_3 - 3,\quad  Q c \equiv 3 \pmod{4})$, and $w = 2 n_3 - 1$.

**3. Closed finite-suffix sublayers (unbounded $b_1$ and numerator lengths).**
- One-digit even tail $b_3 \in \lbrace 2, 4, 6, 8 \rbrace$ with $v_2(b_3) > \max(v_2(b_1), v_2(b_2))$: reduced to $4$ triples and cleared across $7{,}020$ rows.
- Sublayer $m_2 = 2$, $b_3 \in \lbrace 4, 8 \rbrace$, $n_3 \ge 2$, $n_2 + n_3 > 3$: $b_3 = 8$ reduces to $5$ denominator states and clears across $103{,}548{,}188$ rows; $b_3 = 4$ maps via a valid $2 \times$ denominator scaling to $b_3 = 8$.
- Unique-five tail $b_3 = 5$, $5 \nmid b_1 b_2$, $1 \le m_2 \le 2$, $n_3 > 1$: completely closed.

---

<a id="dd-06"></a>
## 3. Canonical High Funnel, Schmidt Boundary, and Quantitative Defect

In the canonical `t_2 = 1` phase ($5 \mid b_3$, $k_5 > g_5$, $b_3$ uniquely $2$-max, $B_5 < m_3$, $\gcd(V, 10) = \gcd(U, 10) = \gcd(Z, 10) = 1$), put $v = V = v_1 v_2$, $u = 2 F U$ ($F = 5^T$), $`Q = U q_{\mathrm{src}}`$, $B = 10^{m_3}/(2 F)$, and $`b_3 = B V q_{\mathrm{src}}`$, giving the core $S$-unit equation

$$
2^H Z - 5^T U = V \qquad \bigl(\gcd(U, Z) = 1,\quad \Sigma := 2^H Z + 5^T U\bigr).
$$

Put $`\alpha = \log_{10} 2`$, $\beta = 1 - \alpha$, and define the structural constants

$$
A = \frac{2(1 + 2\alpha)}{3}, \qquad \lambda = \frac{2 + \alpha}{1 + 2\alpha} = 1.4362945\dots, \qquad M_{\ast} = \frac{3}{A} = 2.8088835\dots, \qquad c_{\ast} = 2 + 3\lambda = 6.3088835\dots,
$$

$$
U_{\ast} = 2 - \frac{2\beta}{3} M_{\ast} = 0.6911164\dots, \qquad Z_{\ast} = 2 - 2\alpha M_{\ast} = 0.3088835\dots, \qquad K_{\ast} = \frac{9}{2} - M_{\ast} = 1.6911164\dots, \qquad \kappa_{\mathrm{dig}} = \frac{2 + \alpha}{3} = 0.7670099\dots.
$$

With $\mathcal{N} = n_3 / S$, $M = m_3 / S$, $`\delta = c_{\ast} - \mathcal{N}`$, $`\mu = M_{\ast} - M`$, normalized depths $Q_2, N_2, Q_5, G_5, N_5$, $`R = \frac{\log_{10} \gamma_0}{S}`$, and Schmidt slack $\sigma_S \ge -o(1)$, the height relation and Schmidt budget

$$
A \mu = \sigma_S + 2\alpha Q_2 + \alpha N_2 + \frac{\beta}{3}(2 Q_5 + 4 G_5 + N_5) + 2 R + o(1)
$$

eliminate $M$ (via $\lambda A = \frac{2(2 + \alpha)}{3}$) to give the Schmidt slope frontier $`\mathcal{N} \le c_{\ast}`$ and the quantitative defect inequality

$$
\delta = c_{\ast} - \mathcal{N} \ge \lambda \sigma_S + 2\alpha\lambda Q_2 + \alpha\lambda N_2 + \frac{2\beta(\lambda + 1)}{3} Q_5 + \frac{2\beta(2\lambda - 1)}{3} G_5 + \frac{\beta(\lambda + 1)}{3} N_5 + (2\lambda - 1) R - o(1).
$$

Immediate consequences:
- **Prefix polarization** (ordering prefix blocks so $s_1 \ge s_2$): $`m_1, n_2 \le \kappa_{\mathrm{dig}} \delta S + o(S)`$.
- **Single-channel factorization** ($V = v_1 v_2$, $v_i \mid b_i$): $`\frac{\log_{10} v_1}{S} \le \kappa_{\mathrm{dig}} \delta + o(1)`$ and $`\frac{\log_{10} v_2}{S} \ge 1 - \delta - o(1)`$.

---

## 4. Dual Coprime Gap Readers and Asymptotic Large-Gap Exclusion

From $`v \mid H_{\mathrm{sph}}`$, two coprime gap congruences (the $d_0$- and $v$-readers) give $`a \equiv \omega c_3 A_{12} 10^d \pmod{d_0}`$ and $a \equiv -a_3 c_3 L^{-1} \pmod{v}$, combining via CRT to $a \equiv \rho_a \pmod{d_0 v}$.
- **Small gap ($0 < a < d_0 v$):** $a = \rho_a$ is uniquely pinned.
- **Large gap ($a \ge d_0 v$):** $F_- > Q^2 v^3$ yields $`\frac{1}{S} \log_{10} \frac{a}{d_0 v} \le -K_{\ast} + \frac{5}{2} \delta + o(1)`$. For every $\delta \le 1/2$, the right-hand side is at most $-0.441116\dots + o(1) < 0$, proving asymptotic emptiness of the large-gap regime inside $\delta \le 1/2$ (large gaps require $`\delta \ge \frac{2}{5} K_{\ast} - o(1) \approx 0.67645`$; when $`\delta < \frac{2}{5} U_{\ast} \approx 0.27645`$, even $0 < a < \min(d_0, v)$ holds).

(For odd $d_0$, extracting common prefix depth $`D_{d_0} \mid C_Q`$ and $`X_N X_H \mid D_{d_0}`$ recovers the common prefix valuation $E$.)

---

## 5. Noncircular Sparsity Entropy Bound and $Z \equiv 3 \pmod{4}$ Exclusion

**Noncircular sparsity entropy (`DD-08`).** For any fixed $0 \le \delta_0 < 1/2$, the terminal window $\delta \le \delta_0$ obeys an unconditional counting hierarchy:
1. **Denominator and $S$-unit entropy.** Farey spacing caps $(U, Z)$ pairs at $\le 10^{\sigma_S S + o(S)}$; along $\delta \le 1/2$, the common-scale condition $`\frac{\log_{10}(U V)}{S} \ge 1 + U_{\ast} - \delta - o(1) > 1`$ reduces the $\gamma_0$-counting cost from $R$ to $R/2$, giving $`N_{\mathrm{den/SU}} \le 10^{(\sigma_S + R/2) S + o(S)}`$.
2. **Noncircular numerator bound.** Enumerating the unpinned middle numerator $a_2 \in [10^{n_2-1}, 10^{n_2})$ and Gaussian channel orientations ($\le 2^{\omega(V)} = 10^{o(S)}$) makes the oriented reader $`K_{\Omega} R_0 \equiv a_2 c_2 g_0 \pmod{v_2}`$ ($`K_{\Omega} = 2 F \iota_{\Omega} c_3`$) depend solely on fixed data; since $`\frac{\log_{10} v_2}{S} \ge 1 - \delta - o(1)`$ and $`\lvert \Delta_{\mathrm{gap}} \rvert = \lvert R_0 g_0' - R_0' g_0 \rvert \le 10^{\delta S + o(S)}`$, $\delta < 1/2$ pins at most one reduced pair $(R_0, g_0)$, after which $`P_{\mathrm{2sh}} = U v_1^2 v_2 \mid \Delta A_{12}`$ ($`\frac{\log_{10} P_{\mathrm{2sh}}}{S} \ge 1 + U_{\ast} - \delta - o(1) > 1`$) pins $`A_{12}`$ and $(a_1, a_3)$. Hence $`N_{\mathrm{num}} \le 10^{n_2 + o(S)}`$.
3. **Joint optimization on the shared budget.** Combining the sharp suffix bound $\frac{n_2}{S} \le \frac{\delta}{2} - \left(1 - \frac{\beta}{3}\right)\mu - \frac{\beta}{3} Q_5 + \frac{\beta}{3} G_5 - \frac{\beta}{6} N_5 + \frac{R}{2} + o(1)$ with $\frac{1 - \beta/3}{A} = \frac{\lambda}{2}$, the combined exponent $E := \sigma_S + \frac{R}{2} + \frac{n_2}{S}$ satisfies

$$
E \le \frac{\delta}{2} + \left(1 - \frac{\lambda}{2}\right)\sigma_S - \alpha\lambda Q_2 - \frac{\alpha\lambda}{2} N_2 - \frac{\beta(1 + \lambda)}{3} Q_5 + \frac{\beta(1 - 2\lambda)}{3} G_5 - \frac{\beta(1 + \lambda)}{6} N_5 + (1 - \lambda) R + o(1).
$$

Since $1 < \lambda < 2$, every term except $\sigma_S$ has negative coefficient; inserting $\lambda \sigma_S \le \delta + o(1)$ yields $E \le \delta / \lambda + o(1)$, hence globally

$$
N_{\mathrm{term}}(S; \delta_0) \le 10^{(\delta_0 / \lambda) S + o(S)} \qquad \left(0 \le \delta_0 < \frac{1}{2},\quad \lambda^{-1} = 0.696236030971719\dots\right).
$$

**Canonical $Z \equiv 3 \pmod{4}$ asymptotic exclusion (`DD-10`).** Inside $\delta \le 1/2$, the long $2$-depth lock $v_2(b_2) = v_2(Q) = \mathfrak{q}$ implies $H = 2 m_3 + e_N - 2 r_1 - 4$, placing exact $2$-adic valuation $\ell = 2 m_3 + 2\mathfrak{q} + H$ on the subtracted term of $`\Delta_{\mathrm{dec}} = t_1^2 + t_2^2 - 4 B^2 q_{\mathrm{src}}^2 F U(F U + V)`$. Since $\alpha > 1/4$ ($2^4 > 10$), both positive square margins satisfy $`\frac{L_i}{S} \ge 2 U_{\ast} - 1 - o(1) \approx 0.38223 > 0`$ and $H \ge 2$, forcing $`v_2(\Delta_{\mathrm{dec}}) = \ell`$ and $`\Delta_{\mathrm{dec}} / 2^{\ell} \equiv -U Z \pmod{4}`$. Because $`\Delta_{\mathrm{dec}}`$ is a sum of two rational squares, $V \equiv 1 \pmod{4}$, and $U \equiv -V \equiv 3 \pmod{4}$, this forces $Z \equiv 1 \pmod{4}$, excluding $Z \equiv 3 \pmod{4}$ asymptotically across $\delta \le 1/2$.

---

## 6. Remaining Open Core

1. **Ordinary small-gap joint family with $Z \equiv 1 \pmod{4}$** (and the $`c_{\ast}`$ boundary slope): eliminating $H_0$ returns the original determinant identity, while $`G_{\mathrm{dec}}`$ acts as a local unit at split overlap primes, offering no second full $V$ oriented congruence.
2. **Pure-source core $`X_{H, D}`$.** Factoring the non-decimal source layer as $X_Q = X_B X_a X_N X_3 X_H$, the remaining deep factor ($h > y$) after quadratic Schmidt bootstrapping $3 \log F_- + \log(X_N X_3 X_H) \ge 3 S - o(S)$ can still carry $`\log X_{H, D} = S - o(S)`$ at subexponential auxiliary cost $`Y_{H, D} = T_H^2 N_H M_H J_H = 10^{o(S)}`$.
3. **$\delta > 1/2$ and effective cutoffs.** All asymptotic bounds in this canonical regime are noneffective and leave $\delta > 1/2$ and finite low-cone exceptions open.

---

## 7. Complete Proofs of the Canonical Asymptotic Theorems

Verification script: [canonical_asymptotics.py](../checks/dd/canonical_asymptotics.py).

<a id="dd-06-proof"></a>
### DD-06. Asymptotic Exclusion of Canonical Large Gaps on the Shared Budget

Verification script: [canonical_asymptotics.py](../checks/dd/canonical_asymptotics.py) (algebraic identities, sign checks, thresholds, and local models for DD-06, DD-08, and DD-10).

#### Notation and Statement

Retain $`a \in \mathbb{Z}_{>0}`$ as the gap quotient, and put

$$
\alpha := \log_{10} 2, \qquad \beta := 1 - \alpha, \qquad A := \frac{2(1 + 2\alpha)}{3}, \qquad \lambda := \frac{2 + \alpha}{1 + 2\alpha},
$$

$$
M_{\ast} := \frac{3}{A}, \qquad c_{\ast} := 2 + 3\lambda, \qquad \mu := M_{\ast} - \frac{m}{S}, \qquad \delta := c_{\ast} - \frac{n}{S}.
$$

Writing $G = \gamma V$ with $\gcd(V, 10) = 1$ gives

$$
\boxed{\Gamma := \frac{\log_{10}\gamma}{S} = \alpha G_2 + \beta G_5 + R,}
$$

**(DD06-10.1)**

where $G_2 = v_2(G)/S$, $G_5 = v_5(G)/S$, $`R = \log_{10}(\mathrm{core}_{10}(\gamma))/S`$, and $Q_2, N_2, Q_5, N_5$ alongside $\sigma_S \ge -o(1)$ are normalized non-negative Schmidt/valuation defects. Setting

$$
K_{\ast} := c_{\ast} + 1 - 2 M_{\ast} = \frac{9}{2} - M_{\ast} = 1.691116422381968\dots,
$$

**(DD06-10.2)**

we prove the quantitative gap location estimate across the entire one-channel neighborhood:

$$
\boxed{\frac{1}{S} \log_{10}\frac{a}{d_0 v} \le -K_{\ast} + \frac{5}{2} \delta + o(1).}
$$

**(Canonical-small-gap-location)**

In particular, for $\delta \le 1/2$, the right-hand side is at most $-0.441116422381968\dots + o(1)$, ruling out any unbounded $\mathrm{DD}$ sequence with $a \ge d_0 v$; all sufficiently large sequences satisfy $0 < a < d_0 v$, uniquely fixing $a = \rho_a$.

#### Shared-Budget Bound on $3\Gamma - 2\mu$

Start from the sharp short-head bound

$$
\frac{m_1}{S} \le \frac{\delta}{2} - \left(1 - \frac{\beta}{3}\right)\mu - \frac{\beta}{3} Q_5 + \frac{\beta}{3} G_5 - \frac{\beta}{6} N_5 + \frac{R}{2} + o(1).
$$

**(DD06-10.3)**

Combined with the $2$-adic reader bound $\alpha G_2 \le m_1 / S + \alpha Q_2 + o(1)$ and [(DD06-10.1)](#dd-06-proof), this gives

$$
\Gamma \le \frac{\delta}{2} - \left(1 - \frac{\beta}{3}\right)\mu + \alpha Q_2 - \frac{\beta}{3} Q_5 + \frac{4\beta}{3} G_5 - \frac{\beta}{6} N_5 + \frac{3}{2} R + o(1),
$$

**(DD06-10.4)**

whence

$$
3\Gamma - 2\mu + \delta \le \frac{5}{2} \delta - (5 - \beta)\mu + 3\alpha Q_2 - \beta Q_5 + 4\beta G_5 - \frac{\beta}{2} N_5 + \frac{9}{2} R + o(1).
$$

**(DD06-10.5)**

Invoking the same corrected Schmidt identity

$$
A \mu = \sigma_S + 2\alpha Q_2 + \alpha N_2 + \frac{\beta}{3}(2 Q_5 + 4 G_5 + N_5) + 2 R + o(1)
$$

**(DD06-10.6)**

and setting $C := (5 - \beta)/A = (4 + \alpha)/A$ expands the right-hand side into

$$
\begin{aligned}
3\Gamma - 2\mu + \delta \le{} & \frac{5}{2}\delta - C \sigma_S + \alpha(3 - 2C) Q_2 - \alpha C N_2 \\
& - \beta\left(1 + \frac{2C}{3}\right) Q_5 + \beta\left(4 - \frac{4C}{3}\right) G_5 \\
& - \beta\left(\frac{1}{2} + \frac{C}{3}\right) N_5 + \left(\frac{9}{2} - 2C\right) R + o(1).
\end{aligned}
$$

**(DD06-10.7)**

Because $\alpha < 2/3$ (as $2^3 < 10^2$), we have $C > 3$, making every correction coefficient above strictly negative, while $\sigma_S \ge -o(1)$ is absorbed into $o(1)$. Thus

$$
\boxed{3\Gamma - 2\mu + \delta \le \frac{5}{2}\delta + o(1).}
$$

**(Gamma-mu-shared-budget)**

#### Quantitative Gap Location from the Exact Small-Factor Identity

Without assuming $a \ge d_0 v$, Section 1 and $`g_{\ast} / v \ge 1`$ yield

$$
F_- \ge L(u + 2 v) a = \frac{a}{d_0 v} u v(u + 2 v) > \frac{a}{d_0 v} Q^2 v^3
$$

**(DD06-10.8)**

since $u = d_0 r$ with $L = r$ and $u > Q v$. Using $Q \ge 10^{S - 1}$, $G \ge 10^{S - 2}$, and $v = G / \gamma$ gives

$$
\frac{1}{S}\log_{10}\frac{a}{d_0 v} < \frac{\log_{10} F_-}{S} - 5 + 3\Gamma + o(1).
$$

**(DD06-10.9)**

Along any $d$-dominant canonical sequence, the Archimedean upper bound is

$$
\frac{\log_{10} F_-}{S} \le 4 + 2\frac{m}{S} - \frac{n}{S} + o(1).
$$

**(DD06-10.10)**

Substituting $`m/S = M_{\ast} - \mu`$, $`n/S = c_{\ast} - \delta`$, and [(Gamma-mu-shared-budget)](#dd-06-proof) yields [(Canonical-small-gap-location)](#dd-06-proof). In particular, $a \ge d_0 v$ forces $`\delta \ge \frac{2 K_{\ast}}{5} - o(1) = 0.676446568952787\dots - o(1)`$, incompatible with $\delta \le 1/2$.

#### Two Separate Ordinary Readers in Narrower Neighborhoods

Since $d_0 \mid Q$, $v \mid G$, and $Q, G < 10^S$, scaling [(Canonical-small-gap-location)](#dd-06-proof) by $d_0$ and $v$ separately yields

$$
\boxed{\max\left\lbrace \frac{1}{S}\log_{10}\frac{a}{v},\quad  \frac{1}{S}\log_{10}\frac{a}{d_0} \right\rbrace \le -U_{\ast} + \frac{5}{2}\delta + o(1),} \qquad U_{\ast} := K_{\ast} - 1 = 0.691116422381968\dots.
$$

**(Separate-gap-reader-window)**

Whenever $`0 \le \delta \le \delta_0 < \frac{2 U_{\ast}}{5} = 0.276446568952787\dots`$, eventually

$$
\boxed{0 < a < \min(d_0, v),}
$$

**(Separate-ordinary-gap-locks)**

turning both coprime gap congruences into exact least-residue reconstructions, writing $[x]_M$ for the representative of $x \pmod{M}$ in $[0, M)$:

$$
\boxed{a = [\omega c_3 A_{12} 10^d]_{d_0} = [-a_3 c_3 L^{-1}]_v.}
$$

**(Separate-ordinary-gap-readers)**

Eliminating $H_0$ between the $d_0$- and $v$-parents returns the existing determinant identity

$$
\boxed{c_3\bigl(v \omega A_{12} 10^d - d_0 a_3\bigr) = (u + v) a,}
$$

**(Gap-reader-elimination)**

so compatibility with the full concatenation word and chosen sign orientation remains necessary on the ordinary small-gap branch.

---

<a id="dd-07"></a>

<a id="dd-08"></a>
### DD-08. Denominator Entropy and Noncircular Joint Count

Dependencies: [DD-06](#dd-06); verification script [canonical_asymptotics.py](../checks/dd/canonical_asymptotics.py).

#### Notation and Slope Window

Put $`a := \log_{10} 2`$, $\lambda := \frac{2 + a}{1 + 2a} = 1.436294525872677\dots$, $`c_{\ast} := 2 + 3\lambda = 6.308883577618031\dots`$, and for a candidate write $`\delta' := c_{\ast} - n/S \ge 0`$. Fix $\delta_0 < 1/2$ and restrict to

$$
\boxed{0 \le \delta' \le \delta_0,}
$$

**(DD08-1.1)**

with all $o(S)$ errors uniform at fixed $\delta_0$. With Schmidt/Farey slack $\sigma_S$, rough core height $`R := \frac{1}{S}\log_{10}\gamma_0`$, and $\gamma = 2^{\mathfrak{g}} 5^{g_5} \gamma_0$ ($\gcd(\gamma_0, 10) = 1$), the defect inequality gives

$$
\boxed{\delta' \ge \lambda \sigma_S + (2\lambda - 1) R + \text{other nonnegative charged terms} - o(1),}
$$

**(DD08-1.2)**

where

$$
2\lambda - 1 = 1.872589051745354\dots > \lambda,
$$

**(DD08-1.3)**

yielding the shared budget

$$
\boxed{\sigma_S + R \le \frac{\delta'}{\lambda} + o(1) \le \frac{\delta_0}{\lambda} + o(1),}
$$

**(Shared-entropy-budget)**

with

$$
\boxed{\frac{1}{\lambda} = \frac{1 + 2a}{2 + a} = 0.696236030971719\dots.}
$$

**(DD08-1.4)**

#### Farey Side Pays Only $\sigma_S S$

On the canonical $S$-unit equation

$$
\boxed{2^H Z - 5^T U = V,} \qquad \gcd(U, Z) = 1,
$$

**(DD08-2.1)**

$1$-dimensional Diophantine separation in the `t_2 = 1` defect decomposition gives

$$
\left\lvert \frac{Z}{U} - \frac{5^T}{2^H} \right\rvert = \frac{10^{\sigma_S S + o(S)}}{U^2},
$$

**(DD08-2.2)**

allowing at most

$$
\boxed{N_{UZ} \le 10^{\sigma_S S + o(S)}}
$$

**(DD08-2.3)**

projective rational pairs $(U, Z)$ per exponent fiber. Since $H, T$, digit lengths, and valuation exponents are integers of size $O(S)$ (giving $S^{O(1)} = 10^{o(S)}$ combinatorial fibers) and slicing $\sigma_S$ into intervals of width $1/S$ costs another $S^{O(1)}$ factor, the Farey side costs strictly

$$
\boxed{\sigma_S S.}
$$

**(DD08-2.4)**

#### Rough Core of $\gamma$ Costs Only $R S$

Decomposing

$$
\boxed{\gamma = 2^{\mathfrak{g}} 5^{g_5} \gamma_0,}
$$

**(DD08-3.1)**

the valuation exponents satisfy $\mathfrak{g}, g_5 = O(S)$ ($S^{O(1)}$ choices), while $1 \le \gamma_0 \le 10^{R S + o(S)}$ gives at most

$$
\boxed{N_{\gamma} \le 10^{R S + o(S)}}
$$

**(DD08-3.2)**

choices inside a fixed $R$-layer (enumerating smooth exponents directly avoids paying the full raw height $10^{\log \gamma}$).

#### Fixed $(V, \gamma)$ Leaves Only $10^{o(S)}$ Denominator Factorizations

From the one-channel factorization and denominator product

$$
\boxed{V = v_1 v_2} \quad (v_1 \mid b_1,\quad  v_2 \mid b_2),
$$

**(DD08-4.1)**

$$
\boxed{G = b_1 b_2 = \gamma V,}
$$

**(DD08-4.2)**

setting $t_1 := b_1 / v_1$ and $t_2 := b_2 / v_2$ yields

$$
\boxed{t_1 t_2 = \gamma,}
$$

**(DD08-4.3)**

$$
\boxed{b_1 = v_1 t_1, \qquad b_2 = v_2 t_2.}
$$

**(DD08-4.4)**

Ordered assignments number at most $\tau(V)\tau(\gamma)$. Since $\log V, \log \gamma = O(S)$, the classical divisor bound $\log \tau(N) = O(\log N / \log\log N) = o(S)$ gives

$$
\boxed{\tau(V)\tau(\gamma) = 10^{o(S)},}
$$

**(DD08-4.5)**

absorbing all cofactor and channel prime assignments simultaneously.

#### Exact Reconstruction of Remaining Denominator and Source Data

At fixed digit lengths (in particular $m_2$),

$$
\boxed{Q = b_1 \cdot 10^{m_2} + b_2,}
$$

**(DD08-5.1)**

$$
\boxed{Q = U q,}
$$

**(DD08-5.2)**

uniquely test $U \mid Q$ and fix $q = Q / U$. Furthermore,

$$
\boxed{B = \frac{10^m}{2 \cdot 5^T},}
$$

**(DD08-5.3)**

$$
\boxed{b_3 = B V q}
$$

**(DD08-5.4)**

uniquely reconstruct $B$ and $b_3$. Thus $V = 2^H Z - 5^T U$, $\gamma$, and $(b_1, b_2, Q, q, B, b_3)$ contribute no further positive linear entropy, giving inside each $(\sigma_S, R)$ layer

$$
N_{\mathrm{den/SU}} \le 10^{(\sigma_S + R) S + o(S)},
$$

**(DD08-6.1)**

and by [(Shared-entropy-budget)](#dd-08),

$$
\boxed{N_{\mathrm{den/SU}}(S; \delta_0) \le 10^{(\delta_0 / \lambda) S + o(S)}}
$$

**(Den-SU-entropy)**

or numerically

$$
\boxed{N_{\mathrm{den/SU}}(S; \delta_0) \le 10^{0.696236030972\thinspace \delta_0 S + o(S)}.}
$$

**(DD08-6.2)**

#### Noncircular Numerator Count via Direct $a_2$ Enumeration

Fixing denominator and $S$-unit data, digit lengths, and the Gaussian channel orientation ($\le 2^{\omega(V)} = 10^{o(S)}$ since $\omega(V) = O(S / \log S)$ from $V \mid G < 10^S$), enumerate the unpinned second numerator $10^{n_2 - 1} \le a_2 < 10^{n_2}$ directly (at most $10^{n_2}$ values). For each choice, the oriented reader

$$
2 \cdot 5^T \iota_{\Omega} c_3 R_0 \equiv a_2 c_2 g_0 \pmod{v_2}
$$

contains neither $`A_{12}`$ nor $a_1$ and fixes all coefficients from denominator and orientation data alone. Combining gap height $\le \delta S + o(S)$ with $`\frac{\log_{10} v_2}{S} \ge 1 - \delta - o(1)`$ leaves at most one reduced pair $(R_0, g_0)$ throughout $\delta \le \delta_0 < 1/2$. Fixing $(a_2, R_0/g_0, \text{orientations})$ gives the exact $2$-sheet period

$$
\boxed{P_{\mathrm{2sh}} = U v_1^2 v_2, \qquad \frac{\log_{10} P_{\mathrm{2sh}}}{S} \ge 1 + U_{\ast} - \delta - o(1),}
$$

with $`U_{\ast} = 0.691116422381969\dots > 1/2`$, eventually forcing $`P_{\mathrm{2sh}} > 10^{S + 2} > A_{12}`$, pinning at most one $`A_{12}`$ and recovering $(a_1, a_3)$ via carry splitting. Thus the noncircular numerator count satisfies

$$
\boxed{N_{\mathrm{num}} \le 10^{n_2 + o(S)},}
$$

**(Direct-suffix-enumeration)**

and in coarse terms $`N_{\mathrm{num}}(S; \delta) \le 10^{\kappa_{\mathrm{dig}} \delta S + o(S)}`$ ($`\kappa_{\mathrm{dig}} = (2 + \log_{10} 2)/3`$).

#### Sharp Joint Optimization on the Shared Defect Budget

Along $\delta \le \delta_0 < 1/2$, extracting the common denominator/channel scale factor $\ell$ ($\gamma = \ell^2 \bar{\gamma}$) reduces the rough counting exponent from $R$ to $R/2$:

$$
\boxed{N_{\mathrm{den/SU}} \le 10^{(\sigma_S + R/2) S + o(S)}.}
$$

**(Denominator-scale-entropy)**

Meanwhile, under prefix polarization $s_1 = \max(s_1, s_2)$, $n_1 \ge s_1 + 1$ and $n_1 + n_2 \le S + 2$ give $n_2 / S \le 1 - s_1 / S + o(1)$, preserving the uncoarsened short-suffix inequality

$$
\boxed{\frac{n_2}{S} \le \frac{\delta}{2} - \left(1 - \frac{\beta}{3}\right)\mu - \frac{\beta}{3} Q_5 + \frac{\beta}{3} G_5 - \frac{\beta}{6} N_5 + \frac{R}{2} + o(1).}
$$

**(Suffix-sharp)**

Adding [(Denominator-scale-entropy)](#dd-08) and [(Direct-suffix-enumeration)](#dd-08), we bound $E := \sigma_S + \frac{R}{2} + \frac{n_2}{S}$ via [(Suffix-sharp)](#dd-08):

$$
E \le \frac{\delta}{2} + \sigma_S + R - \left(1 - \frac{\beta}{3}\right)\mu - \frac{\beta}{3} Q_5 + \frac{\beta}{3} G_5 - \frac{\beta}{6} N_5 + o(1).
$$

**(Joint-entropy-prebudget)**

Substituting the exact $\mu$-budget

$$
A \mu = \sigma_S + 2\alpha Q_2 + \alpha N_2 + \frac{\beta}{3}(2 Q_5 + 4 G_5 + N_5) + 2 R + o(1)
$$

**(Mu-budget)**

via the exact identity $\frac{1 - \beta/3}{A} = \frac{\lambda}{2}$ yields

$$
\boxed{
\begin{aligned}
E \le{} & \frac{\delta}{2} + \left(1 - \frac{\lambda}{2}\right)\sigma_S - \alpha\lambda Q_2 - \frac{\alpha\lambda}{2} N_2 \\
& - \frac{\beta(1 + \lambda)}{3} Q_5 + \frac{\beta(1 - 2\lambda)}{3} G_5 - \frac{\beta(1 + \lambda)}{6} N_5 + (1 - \lambda) R + o(1).
\end{aligned}
}
$$

**(Joint-entropy-shared-budget)**

Because $1 < \lambda < 2$, all correction coefficients except that of $\sigma_S$ are strictly negative, and $\lambda \sigma_S \le \delta + o(1)$ gives

$$
\boxed{E \le \frac{\delta}{2} + \left(1 - \frac{\lambda}{2}\right)\frac{\delta}{\lambda} + o(1) = \frac{\delta}{\lambda} + o(1).}
$$

**(Joint-entropy-bound)**

Summing over polynomially many $O(1/S)$-width layers establishes the noncircular global sparsity theorem for every $0 \le \delta_0 < 1/2$:

$$
\boxed{N_{\mathrm{term}}(S; \delta_0) \le 10^{(\delta_0 / \lambda) S + o(S)}, \qquad \lambda^{-1} = 0.696236030971719\dots.}
$$

**(Terminal-sparsity-noncircular)**

---

<a id="dd-09"></a>

<a id="dd-10"></a>
### DD-10. Asymptotic Exclusion of Canonical Sequences with $Z \equiv 3 \pmod{4}$

Dependencies: [DD-06](#dd-06), [C05](common.md#c05).

#### Notation

Put $`a := \log_{10} 2`$, $b := 1 - a$, $\lambda := \frac{2 + a}{1 + 2a}$, $`c_{\ast} := 2 + 3\lambda`$, and $`\delta := c_{\ast} - n/S`$, with quantitative-defect coefficients

$$
c_{Q_2} = 2 a \lambda, \qquad c_{G_5} = \frac{2 b(2\lambda - 1)}{3}, \qquad c_R = 2\lambda - 1 = \frac{3}{1 + 2a}.
$$

**(DD10-1.1)**

Prefix polarization (ordering prefix blocks so the longer denominator sits in block $2$) gives

$$
m_1, n_2 \le \kappa_{\mathrm{dig}} \delta S + o(S), \qquad m_2, n_1 \ge (1 - \kappa_{\mathrm{dig}} \delta) S - o(S),
$$

where

$$
\boxed{\kappa_{\mathrm{dig}} = \frac{2 + a}{3} = 0.767009998554660\dots.}
$$

**(DD10-1.2)**

#### Long-Denominator Dyadic Depth Equals $v_2(Q)$

From

$$
\boxed{Q = b_1 \cdot 10^{m_2} + b_2,}
$$

**(DD10-2.1)**

write $\mathfrak{q} := v_2(Q)$ and $Q_2 := \mathfrak{q} / S$. By the defect inequality,

$$
Q_2 \le \frac{\delta}{2 a \lambda} + o(1),
$$

**(DD10-2.2)**

while $`v_2(b_1 \cdot 10^{m_2}) = v_2(b_1) + m_2 \ge m_2 \ge (1 - \kappa_{\mathrm{dig}} \delta) S - o(S)`$. Throughout $\delta \le 1/2$ (and in fact whenever $`\delta < \bigl(\kappa_{\mathrm{dig}} + \frac{1}{2 a \lambda}\bigr)^{-1} = 0.519903730696\dots`$), $`\frac{\delta}{2 a \lambda} < 1 - \kappa_{\mathrm{dig}} \delta`$ with a positive gap, forcing $v_2(Q) < v_2(b_1 \cdot 10^{m_2})$ for sufficiently large $S$. Therefore

$$
\boxed{v_2(b_2) = v_2(Q) = \mathfrak{q}.}
$$

**(Long-2-depth)**

#### Explicit Upper Bound on $G_2 = v_2(b_1 b_2)/S$

From $G = b_1 b_2$ and $b_1 < 10^{m_1}$, we have

$$
v_2(b_1) < m_1 \log_2 10 = \frac{m_1}{a}.
$$

**(DD10-3.1)**

The uncoarsened digit defect bound $2 - (s + D_s)/S \le \delta + \frac{2b}{3} G_5 + R + o(1)$ together with $s_1 = \max(s_1, s_2)$ gives

$$
\boxed{\frac{m_1}{S} \le \frac{\delta}{2} + \frac{b}{3} G_5 + \frac{R}{2} + o(1).}
$$

**(DD10-3.2)**

Combining [(Long-2-depth)](#dd-10) and [(DD10-3.1)](#dd-10) gives $G_2 \le \frac{1}{a} \frac{m_1}{S} + Q_2 + o(1)$, whence

$$
G_2 \le \frac{\delta}{2 a} + Q_2 + \frac{b}{3 a} G_5 + \frac{R}{2 a} + o(1).
$$

**(DD10-3.3)**

Optimizing against the shared budget $c_{Q_2} Q_2 + c_{G_5} G_5 + c_R R \le \delta + o(1)$ compares cost ratios $\frac{1}{c_{Q_2}} = \frac{1}{2 a \lambda}$ against $\frac{b / (3 a)}{c_{G_5}} = \frac{1 / (2 a)}{c_R} = \frac{1}{2 a(2\lambda - 1)}$. Since $2\lambda - 1 > \lambda$, the first ratio dominates, establishing

$$
\boxed{G_2 \le \left(\frac{1}{2 a} + \frac{1}{2 a \lambda}\right)\delta + o(1) = \frac{3(1 + a)}{2 a(2 + a)}\delta + o(1) = 2.817387063422592\dots\thinspace \delta + o(1).}
$$

**(DD10-3.4)**

#### Explicit Window for $U$

From $\kappa = 2 \gamma 5^T U$ ($\gamma = 2^{\mathfrak{g}} 5^{g_5} \gamma_0$) and $`\log_{10} \kappa = 2 S + O(1)`$, we have

$$
\frac{\log_{10} U}{S} = 2 - a G_2 - b G_5 - R - b \frac{T}{S} + o(1).
$$

**(DD10-4.1)**

Using $T/S = (2 M + 2 Q_5 - 2 G_5 + N_5)/3$ gives

$$
\frac{\log_{10} U}{S} = 2 - \frac{2 b}{3} M - a G_2 - \frac{2 b}{3} Q_5 - \frac{b}{3} G_5 - \frac{b}{3} N_5 - R + o(1),
$$

**(DD10-4.2)**

where

$$
\boxed{U_{\ast} := 2 - \frac{2 b}{3} M_{\ast} = 0.691116422381969\dots}
$$

**(DD10-4.3)**

where $`M_{\ast} = 2.808883577618031\dots`$, so with $`\mu := M_{\ast} - M`$ obeying $0 \le \mu \le \delta + o(1)$,

$$
\frac{\log U}{S} - U_{\ast} = \frac{2 b}{3}\mu - a G_2 - \frac{2 b}{3} Q_5 - \frac{b}{3} G_5 - \frac{b}{3} N_5 - R + o(1).
$$

**(DD10-4.4)**

Dropping negative terms yields the upper bound

$$
\boxed{\frac{\log U}{S} \le U_{\ast} + \frac{2 b}{3}\delta + o(1),} \qquad \frac{2 b}{3} = 0.465980002890679\dots.
$$

**(U-upper)**

For the lower bound, substituting $a G_2 \le \frac{\delta}{2} + a Q_2 + \frac{b}{3} G_5 + \frac{R}{2} + o(1)$ caps the subtracted terms at $\frac{\delta}{2} + a Q_2 + \frac{2b}{3} Q_5 + \frac{2b}{3} G_5 + \frac{b}{3} N_5 + \frac{3 R}{2} + o(1)$, where the largest budget ratio is $\frac{3/2}{c_R} = \frac{1 + 2a}{2}$. Together:

$$
\boxed{U_{\ast} - (1 + a)\delta - o(1) \le \frac{\log_{10} U}{S} \le U_{\ast} + \frac{2 b}{3}\delta + o(1),}
$$

**(U-window)**

numerically $`U_{\ast} - 1.301029995663981\thinspace \delta - o(1) \le \frac{\log_{10} U}{S} \le U_{\ast} + 0.465980002890679\thinspace \delta + o(1)`$.

#### Explicit Window for $Z$

Using the companion $S$-unit relation $\kappa + 2 G = 2 \gamma 2^H Z$ with $`\log_{10}(\kappa + 2 G) = 2 S + O(1)`$ and $H/S = 2 M + 2 Q_2 + N_2 - 2 G_2 + o(1)$,

$$
\begin{aligned}
\frac{\log_{10} Z}{S} &= 2 - a G_2 - b G_5 - R - a\frac{H}{S} + o(1) \\
&= 2 - 2 a M - 2 a Q_2 - a N_2 + a G_2 - b G_5 - R + o(1),
\end{aligned}
$$

**(DD10-5.1)**

with

$$
\boxed{Z_{\ast} := 2 - 2 a M_{\ast} = 0.308883577618031\dots,}
$$

**(DD10-5.2)**

so

$$
\frac{\log Z}{S} - Z_{\ast} = 2 a \mu - 2 a Q_2 - a N_2 + a G_2 - b G_5 - R + o(1).
$$

**(DD10-5.3)**

For the lower bound, dropping $2 a \mu + a G_2 \ge 0$ and optimizing the remaining negative terms against the defect budget gives largest cost ratio $\frac{b}{c_{G_5}} = \frac{1 + 2a}{2} = 0.801029995663981\dots$:

$$
\boxed{\frac{\log Z}{S} \ge Z_{\ast} - \frac{1 + 2a}{2}\delta - o(1).}
$$

**(Z-lower)**

For the upper bound, substituting $a G_2 \le \frac{\delta}{2} + a Q_2 + \frac{b}{3} G_5 + \frac{R}{2} + o(1)$ into [(DD10-5.3)](#dd-10) and dropping negative terms leaves $`\frac{\log Z}{S} - Z_{\ast} \le 2 a \delta + \frac{\delta}{2} + a Q_2 + \frac{b}{3} G_5 + \frac{R}{2} + o(1)`$, with largest budget ratio $\frac{a}{c_{Q_2}} = \frac{1}{2\lambda}$, giving

$$
\boxed{\frac{\log Z}{S} \le Z_{\ast} + \left(2a + \frac{1}{2} + \frac{1}{2\lambda}\right)\delta + o(1),}
$$

**(Z-upper)**

with numerical slope $2 a + \frac{1}{2} + \frac{1}{2\lambda} = 1.450178006813822\dots$:

$$
\boxed{Z_{\ast} - 0.801029995663981\thinspace \delta - o(1) \le \frac{\log_{10} Z}{S} \le Z_{\ast} + 1.450178006813822\thinspace \delta + o(1).}
$$

**(Z-window)**

#### Asymptotic Exclusion of Unbounded $Z \equiv 3 \pmod{4}$ Sequences via the Decimal Norm

Return to the original full-word plane inside the canonical `t_2 = 1` chart with $n = n_3, m = m_3$, $F = 5^T$, and source $`q_{\mathrm{src}}`$:

$$
Q = U q_{\mathrm{src}}, \qquad B = \frac{10^m}{2 F}, \qquad b_3 = B V q_{\mathrm{src}}, \qquad F U + V = 2^H Z,
$$

with $U, V, Z$ odd, $`\mathfrak{q} = v_2(Q) = v_2(q_{\mathrm{src}})`$, $r_1 = v_2(b_1)$, and $`e_N = v_2(\mathcal{N}_{12})`$ ($N_2 = e_N / S$). Whenever [(Long-2-depth)](#dd-10) holds ($v_2(b_2) = \mathfrak{q}$, so $\mathfrak{g} = r_1 + \mathfrak{q}$), exact $2$-resonance gives

$$
\boxed{H = 2 m + 2\mathfrak{q} + e_N - 2\mathfrak{g} - 4 = 2 m + e_N - 2 r_1 - 4.}
$$

**(Canonical-H-exact-depth)**

With decimal weights $t_1 = b_1 \cdot 10^{n_2 + n}$, $t_2 = b_2 \cdot 10^n$, $t_3 = b_3$, and $`D = Q \cdot 10^m + b_3 = B q_{\mathrm{src}}(2 F U + V)`$, the norm discriminant expands to

$$
\boxed{\Delta_{\mathrm{dec}} = t_1^2 + t_2^2 - 4 B^2 q_{\mathrm{src}}^2 F U(F U + V),}
$$

**(Canonical-decimal-norm-expansion)**

where the subtracted term has exact dyadic valuation $\ell = 2 m + 2\mathfrak{q} + H$.

**Exact finite criterion.** Whenever [(Long-2-depth)](#dd-10), $H \ge 2$, and

$$
\boxed{\min\lbrace 2 n + 2 n_2 + 2 r_1,\quad  2 n + 2\mathfrak{q} \rbrace \ge \ell + 2}
$$

**(Canonical-decimal-two-unit-criterion)**

hold simultaneously, both positive squares $t_1^2$ and $t_2^2$ vanish modulo $2^{\ell + 2}$. Writing $`q_{\mathrm{src}} = 2^{\mathfrak{q}} q_{\mathrm{odd}}`$ gives

$$
\boxed{v_2(\Delta_{\mathrm{dec}}) = \ell, \qquad \frac{\Delta_{\mathrm{dec}}}{2^{\ell}} \equiv -U Z \pmod{4},}
$$

**(Canonical-decimal-norm-two-unit)**

since $4 B^2 = 2^{2m} 5^{2(m - T)}$, both odd squares and $`q_{\mathrm{odd}}^2`$ are $1 \pmod{4}$, and $F = 5^T \equiv 1 \pmod{4}$. By [C05](common.md#c05), any nonzero rational Gaussian norm has odd part $\equiv 1 \pmod{4}$, forcing $U Z \equiv 3 \pmod{4}$. Because every prime factor of $V$ is $1 \pmod{4}$, $V \equiv 1 \pmod{4}$, and $2^H Z - V = F U$ with $H \ge 2$ forces $U \equiv -V \equiv 3 \pmod{4}$, forcing

$$
\boxed{Z \equiv 1 \pmod{4}.}
$$

**(Canonical-Z-mod4)**

**Eventual coverage across $\delta \le 1/2$.** The two depth margins are

$$
\begin{aligned}
L_1 &= (2 n + 2 n_2 + 2 r_1) - \ell = 2 n - 4 m + 2 n_2 + 4 r_1 - 2\mathfrak{q} - e_N + 4, \\
L_2 &= (2 n + 2\mathfrak{q}) - \ell = 2 n - 4 m + 2 r_1 - e_N + 4.
\end{aligned}
$$

**(Canonical-decimal-two-depth-margins)**

Using $2 Q_2 + N_2 \le A \mu / \alpha + o(1)$ from the shared budget, $2^4 > 10 \iff 4 - A/\alpha > 0$, and $`2 c_{\ast} - 4 M_{\ast} = 2 U_{\ast}`$, both margins satisfy

$$
\begin{aligned}
\frac{L_i}{S} &\ge 2 U_{\ast} - 2\delta + 4\mu - 2 Q_2 - N_2 - o(1) \\
&\ge 2 U_{\ast} - 2\delta + \left(4 - \frac{A}{\alpha}\right)\mu - o(1) \\
&\ge 2 U_{\ast} - 1 - o(1) = 0.382232844763938\dots - o(1) > 0,
\end{aligned}
$$

**(Canonical-decimal-two-depth-shared-margin)**

so [(Canonical-decimal-two-unit-criterion)](#dd-10) holds for all sufficiently large $S$. Simultaneously, $r_1 \le m_1 / \alpha$ and prefix polarization give $`\frac{H}{S} \ge 2 M_{\ast} - \left(2 + \frac{2\kappa_{\mathrm{dig}}}{\alpha}\right)\delta - o(1) > 0`$ for $\delta \le 1/2$, forcing $H \ge 2$ eventually. Hence no unbounded canonical sequence with $\delta \le 1/2$ can satisfy $Z \equiv 3 \pmod{4}$.
