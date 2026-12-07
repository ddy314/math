# Local Geometry and Prime Lifts of the A2 Deep-Even Channel

This document summarizes the local $p$-adic geometry, $q/f$-height collapse, real quartic transport, and prime-lifting boundaries for the remaining ordinary $A_2$ deep-even channel, in which $b_1 = 2$, $a_1 \in \lbrace 5, 7, 9, 11, 13 \rbrace$, and the second denominator dominates $2$-adically.

## 1. Deep-Even Channels, Three $5$-Adic Regimes, and Inert Excess Primes

Set $b_1 = 2$, $b_2 = 2^{m_2 + m_3 + t} u$ ($t \ge 3$), $b_3 = 2^{m_2 + 1} \delta_3 c$ ($\delta_3 = 5^J$), $Q_0 = 5^{m_2} + 2^{m_3 + t - 1} u$, and let $L = 5^{\lambda} > 3 \cdot 2^{m_2 + 1}$ be the pure $5$-power tail quotient of [A2-G05](a2-reduction.md#a2-g05).

**Dyadic Hensel lock.** Exact cancellation forces $t = 1 + v_2(5^{m_2 + \lambda} + c)$, so in particular $c \equiv 3 \pmod{4}$.

**Source factorization and three $5$-adic channels.** Writing $\sigma_5 = v_5(u)$, [A2-G05](a2-reduction.md#a2-g05) gives the coprime unitary split $c = c_Q c_u$ where $p \mid c_u \implies p \equiv 1 \pmod{4}$ (forcing $c_Q \equiv 3 \pmod{4}$), with $Q_0 = 5^{\sigma_5} c_Q q_Q$, $u = 5^{\sigma_5} c_u \rho$, and $E_5 = \lambda + \sigma_5$. The $5$-adic arithmetic partitions into three regimes:
1. **Type I ($\sigma_5 > 0$):** $m_3 = \frac{3}{2} E_5$;
2. **Type II (reflected):** $\sigma_5 = 0$ and $\lambda < m_3 \le \frac{3}{2} \lambda$, with residual depth $\nu_5 = 3 \lambda - 2 m_3$;
3. **Type III (balanced):** $\sigma_5 = 0$ and $\lambda = m_3$.

**Odd square difference and inert excess primes.** In the positive integer identity $`\mathcal{A}^2 - Z^2 = 5^{\lambda} Q_0 \mathcal{N}_0 (5^{\lambda} Q_0 + 2 c)`$ with $`\mathcal{N}_0 = (a_1 b_2 / 2)^2 + a_2^2`$ and Gaussian product $L_0 + i M_0 = (U_5 + 10 i H_s)(a_2 + i C_0)$, the prefix norm discriminant $`\Delta_{\mathrm{pref}} = A_0^2 + C_0^2 - P^2 \equiv 7 \pmod{8}`$ (strictly positive for $a_1 \in \lbrace 9, 11, 13 \rbrace$) satisfies $`\gcd(q_Q f, E_1) = \gcd(q_Q f, \Delta_{\mathrm{pref}})`$. Because $E_1 \equiv 3 \pmod{4}$, an odd power of some inert prime $p \equiv 3 \pmod{4}$ must appear in three possible loci:
1. **Denominator prefix:** $p \mid q_Q f$;
2. **Source ($p \mid \mathfrak{n}$):** compressed into a $2h : h$ double Hensel contact,

$$
v_p\bigl(\Phi(x, z)\bigr) = 2 h, \qquad v_p\bigl(\Psi_{a_1}(y, z)\bigr) \ge h \qquad \left(z = \frac{b_2}{w}\right),
$$

with $\Phi(x, z) = (99 x - 4) z - 2 x - 4$ and $`\Psi_{a_1}(y, z) = 400 a_1 (z + 1)^2 - y(99 z - 2)^2`$;

3. **Spontaneous angular excess:** $`p \nmid \mathfrak{n} q_Q f \mathcal{N}_0`$.

---

## 2. Real Phase Windows, Endpoint $(9, 2)$, and $q/f$-Height Collapse

**Real phase and multiplicative windows.** Scale-free ratios satisfy $\frac{n}{\Sigma} = \frac{x \Phi(x, z)}{(x + 2)\bigl(z(x + 2) + 2 x\bigr)} < \frac{x(99 x - 4)}{(x + 2)^2}$ and $\frac{J}{A} = \frac{25 a x^2 - y}{5 x(a + y)}$, producing sharp angular caps ($T/A < \frac{3}{8}, \frac{31}{100}, \frac{13}{50}, \frac{21}{100}, \frac{1}{6}$ respectively for $a_1 \in \lbrace 5, 7, 9, 11, 13 \rbrace$) and the multiplicative window

$$
\eta_a < \frac{f c_-^2 X}{q c_+^2 Y} < 1, \qquad \eta_a = \frac{5}{11},\quad  \frac{69}{131},\quad  \frac{37}{63},\quad  \frac{79}{121},\quad  \frac{5}{7} \qquad (a_1 = 5, 7, 9, 11, 13).
$$

Combining with $\vartheta = 5^E q / f > 10^{11}/(10^{11} + 1)$ tightens four of the seven finite defect states $(a_1, k)$ dramatically, for example giving $R / D > 247 / 250$ at $(9, 2)$ and $R / D > 103 / 125$ at $(11, 3)$.

**Endpoint $(a_1, k) = (9, 2)$ and closure of the midline $M = 2 m$.** This state forces $1/10 < x < 2/19$, $249/250 < y < 1$, $0 < C = D - R < \frac{3}{250} D$, and $C \mid F(j)$ ($C \theta \equiv U A_j \pmod{2^m c_u}$). Writing $M = m_2$ and $m = m_3$:
- $`m > 6 M / 11 \implies u_0 / K_{\rho} < 1/304`$;
- $m \le 6 M / 11 \implies \sigma_5 = 0$ and $3 M / 7 < \lambda \le m$, forcing $`v_5(\mathcal{N}_0) > 6 M / 77`$ ($> 15 M / 77$ on the reflected branch and $\ge m > 3 M / 7$ on the balanced branch) and $`\mathcal{L}_0 = 2^{2t - 1} u_0^2 > 1000 C`$;
- on the reflected midline $M = 2 m$, $\rho^2$ cannot enter the high $2$-adic factor ($v_2 = 2t - 3$), as $d \ge 3$ violates $G < 1212/125$ while $d \in \lbrace 1, 2 \rbrace$ miss the discrete $k_h$ archimedean slots.

**Height collapse on $q$ and $f$.** Writing the reduced concatenation ratio as $\alpha / \beta = W_q / S$ ($\gcd(W_q, S) = 1$, $\omega = \gcd(\alpha, \beta)$, $W_q = H_0 / c_u$), resultant elimination yields:
- if $p \mid W_q$ and $`p \mid \mathcal{L}_{23}`$, then $2 K - 9 \equiv 0 \pmod{p}$;
- generic $q$-carriers ($p \notin \lbrace 11, 23 \rbrace$) satisfy $p \nmid c_Q W_q$ (only $p = 23$ hits the $q$-carrier);
- the $f$-carrier height intersection collapses to $301 \equiv 0 \pmod{p}$, restricting to $p \in \lbrace 7, 43 \rbrace$ with first-order Hensel transversality:

$$
\min\bigl\lbrace v_p(\widehat{\mathcal{T}}_2),\quad  v_p(f),\quad  v_p(W_q) \bigr\rbrace = 1;
$$

- global sign parity satisfies $W_q / 3^{\delta} \equiv 1 \pmod{4}$ ($\delta = 1 \iff Z \equiv 1 \pmod{4}$), forcing even total multiplicity of odd inert primes $p \neq 3$ dividing $W_q$.

---

## 3. Minus-Direction Quartic Recursion, $p_C$ Saturation, and Fixed $3$ / Shared $7$

**Quartic terminal gate.** Taking the true minus-direction expansion parameters $F = U(J_0 - J)$ and $L = (R_0 - R)/K^2$ ($U = 2 K - 9$) with $F = K^2 s Y$ and $L = s(X + Y)$ gives the exact quartic layer form

$$
\mathcal{H}_4 = 26\bigl(27(X + Y)\bigr)^4 - (55 Y)^4,
$$

yielding the terminal quadratic character condition $(26 / p) = +1$ (equivalently $(-26 / p) = -1$ for $p \equiv 3 \pmod{4}$). Across the parent box $0 \le 1/K, \zeta/K \le 1/1000$, $0 \le X/Y \le 1/23$, Bernstein positivity also enforces $`\mathcal{H}_1 < 0`$, $`\mathcal{H}_2 < 0`$, and $`\mathcal{H}_3 > 0`$.

**Outer prime $p_C$ saturation barrier and elimination of $`p_{\ast}`$.** On `Q4 / r=3` ($p_C = 24303427940647$), the four objects share exact depth $t_C = 1$: second-layer lifting fails, and $`\mathcal{H}_4(\chi_{\mathrm{geom}}, 1) \not\equiv 0 \pmod{p_C}`$. Hence strict lower-block over-depth $`v_{p_C}(M) > 4 h`$ is impossible; any deeper cancellation requires exact triple saturation $\rho = \sigma = \tau = h$, leaving $`v_{p_C}(N_3) = 4 h`$ even. Meanwhile the old shared-prime candidate $`p_{\ast}`$ is eliminated by intersecting $\Phi_0(2) = \Phi_0(4) = 0$ with $18 K - 55 = 0$, leaving only $13$ and $1350049$ (both $\equiv 1 \pmod{4}$).

**Fixed $3$ exact depths $8/12$ and eight contact slots.** On the actual surface $P_3(K, \zeta, \vartheta)$:
- along $a_2$-shallow configurations with $3 \nmid f$, $`v_3(\mathcal{N}_{63}^{(3)}) = 8`$; along all $a_3$-shallow configurations (including deep central layers with $81 \mid Y_d$ where $125$ monomials collapse modulo $27$ to $9 t^2 x^3$), the exact depth is $12$ regardless of $3 \mid f$;
- in $a_2$-shallow $f$-contact configurations ($3 \mid f$), $e_3 = v_3(k_h) \in \lbrace 1, 3 \rbrace$ forces $\sigma \varepsilon = -1$ ($e_3 = 1 \implies \varepsilon = +1$ positive slot; $e_3 = 3 \implies \varepsilon = -1$ negative slot), killing $\eta = 1$ contacts and compressing $\eta = 2$, $e_3 = 1$ to eight positive slots: $(7, 219)$, $(31, 51)$, $(511, 3)$, $(523, 3)$, $(527, 3)$, $(539, 3)$ at $d = 1$ and $(103, 3)$, $(107, 3)$ at $d = 2$.

**Shared $7$ and infinite local $3/7$-adic Hensel lifts.** For the source residual $`\mathcal{A}_3 = U g \omega - K c_u`$, common intersections are tightly bounded: $`\gcd(\mathcal{A}_3, \widehat{\mathcal{T}}_2, \mathcal{L}_{23}, q f) \mid 11`$, $`\gcd(\mathcal{A}_3, q, G_{\Delta}) \mid 43 \cdot 109`$, $`\gcd(\mathcal{A}_3, f, G_{\Delta}) \mid 7`$, and $`\gcd(\mathcal{A}_3, W_q, G_{\Delta}) \mid 7 \cdot 12569471`$ (leaving $p = 7$ as the sole outer shared prime). On $\eta = 2$, only $(31, 51)$ and $(527, 3)$ survive ($m \equiv 2, 5 \pmod{6}$, cleared by CRT and boxes through $m \ge 68, 80$), uniquely reconstructing $(a_2, a_3)$ from $(m, c_u, g)$ via $\mathcal{L} Q_E + R_E = \mathcal{E} - c_u T$ ($1 < a_3 / T < 251 / 250$). However, both the $7$-adic source equation (producing $v_7(N_3) = 3$ for $m \equiv 14 \pmod{21}$) and the $3$-adic source equation (Jacobian $\equiv -1 \pmod{3}$) admit infinite Hensel towers preserving odd depth, so local $3/7$-adic arithmetic alone cannot exclude these two channels without combining true decimal digit windows and global sphere constraints.

---

<a id="a2-05"></a>
## A2-05. Exact Minus-Direction Quartic Transport and Terminal Character

Verification script: [quartic_transport.py](../checks/a2/quartic_transport.py).

Using the exact quartic source polynomial

$$
\Phi(J, R) = J(J + 2 \zeta)(K - J)^2 - R(J + \zeta)^2, \qquad U = 2 K - 9,
$$

with true parent expansion center

$$
R_0 = K^2 - (18 + 4 \zeta) K + 18 \zeta + 55, \qquad J_0 = \frac{K^2 - 64 K \zeta - 576 K + 288 \zeta + 1296}{16 U},
$$

define the true minus-direction displacements $F = U(J_0 - J)$ and $L = (R_0 - R) / K^2$. Expanding in Euclidean remainders sets

$$
\begin{aligned}
L_K &= K^2 - 576 K + 1296, \qquad A_0 = 5 K^2 + 144 K - 324, \\
B_2 &= 381 K^4 - 78048 K^3 - 277520 K^2 + 2392704 K - 3074112, \\
B_1 &= 189 K^4 - 126720 K^3 + 132784 K^2 + 1359360 K - 2218752, \\
B_0 &= 63 K^4 - 54432 K^3 + 136672 K^2 + 239616 K - 539136, \\
E_{63} &= 98304 U^3 A_0 \zeta^3 - 1024 U^2 B_2 \zeta^2 + 32 U L_K B_1 \zeta - L_K^2 B_0.
\end{aligned}
$$

Putting $r = 1/K$ and $u = \zeta / K$, let $Q(r, u, v)$ be the Euclidean quotient of $`r^8 E_{63}(1/r, u/r)`$ modulo $55 r^2 + 18(u - 1) r + 1 - 4 u - v$ in $r$. With $v = R_0 / K^2 - L$, set

$$
E_{\mathrm{proj}} = \frac{65536 U^4}{K^8}\Bigl(\Phi(J_0, R_0) - \Phi\bigl(J_0 - F/U,\quad  R_0 - K^2 L\bigr)\Bigr), \qquad M = E_{\mathrm{proj}} - Q\left(\frac{1}{K}, \frac{\zeta}{K}, \frac{R_0}{K^2} - L\right) L.
$$

Then $M$ has total degree $4$ in $(F, L)$, supported exclusively on the ten monomials $(1,0)$, $(0,1)$, $(2,0)$, $(1,1)$, $(0,2)$, $(3,0)$, $(2,1)$, $(0,3)$, $(4,0)$, $(0,4)$. Substituting $F = K^2 s Y$ and $L = s(X + Y)$ gives graded rational slices $`H_{\mathrm{rat}, j}`$ ($j = 1, 2, 3, 4$) whose denominators and positive contents normalize into integer polynomials $H_j$:

| $j$ | Denominator | Numerator content |
|---|---|---:|
| $1$ | $5^7 \cdot 11^7 K^6$ | $64$ |
| $2$ | $5^5 \cdot 11^6 K^4$ | $256$ |
| $3$ | $5^5 \cdot 11^5 K^2$ | $8192$ |
| $4$ | $5^4 \cdot 11^4$ | $65536$ |

In particular, the fourth layer equals identically

$$
\boxed{\mathcal{H}_4 = 26\bigl(27(X + Y)\bigr)^4 - (55 Y)^4.}
$$

Whenever an inert prime $p$ outside the bad primes of the denominator clearing divides both parents to common depth $h$ and saturates the first three layers while pushing the fourth layer beyond $4 h$, reduction modulo $p$ forces $`\mathcal{H}_4 \equiv 0 \pmod{p}`$, where in the strict terminal sector $Y$ and $27(X + Y)$ are $p$-adic units, so

$$
26 \equiv \left(\frac{55 Y}{27(X + Y)}\right)^4 \pmod{p},
$$

forcing the quadratic character gate $(26 / p) = +1$ (since on $p \equiv 3 \pmod{4}$ nonzero fourth powers coincide with nonzero squares). Note that all layers expand one single form $M$ rather than four independent constraints.

On the real parent box $0 \le 1/K \le 1/1000$, $0 \le \zeta/K \le 1/1000$, $0 \le X/Y \le 1/23$, Bernstein coefficients verify $H_1 < 0$, $H_2 < 0$, and $H_3 > 0$ globally across the rectangle (minimum third-layer Bernstein coefficient $77742383923 > 0$). Under the physical dyadic parity ($X$ odd, $v_2(Y) = m + t - 1$), the unique shallowest monomial in layer $3$ is $-8800610472 X^3 \zeta^2 = -2^3 \cdot 3^8 \cdot 107 \cdot 1567 X^3 \zeta^2$ (giving positive-primitive $N_3 \equiv 3 \pmod{4}$), and in layer $4$ is $2 \cdot 3^{12} \cdot 13 X^4$. All coefficient tables and inequalities are verified by [quartic_transport.py](../checks/a2/quartic_transport.py).
