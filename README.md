# Three-Block Decimal Concatenation Exact Lift

Given three positive reduced fractions $r_i = a_i / b_i$ with $\gcd(a_i,b_i)=1$, $n_i = \operatorname{digits}(a_i)$, and $m_i = \operatorname{digits}(b_i)$, let $\alpha$ and $\beta$ be the base-10 concatenations of their numerators and denominators. We study the Exact Lift equation:

$$
\frac{\alpha}{\beta} = \frac{a_1 10^{n_2+n_3} + a_2 10^{n_3} + a_3}{b_1 10^{m_2+m_3} + b_2 10^{m_3} + b_3} = \sqrt{\left(\frac{a_1}{b_1}\right)^2 + \left(\frac{a_2}{b_2}\right)^2 + \left(\frac{a_3}{b_3}\right)^2} =: \mathcal{R}.
$$

The global conjecture states that this equation has no solutions in positive reduced rationals. All candidates partition into three exceptional branches (**A2**, **DD**, **A1**), and progress concentrates on the surviving one-parameter ray $r=24$, reducing it unconditionally through $E \le 200000$ and conditionally to the Effective Vojta Conjecture.

---

## Core Results

- **Common and global reductions**: The normal-digit region ($s_3 \le 0, s_2+s_3 \le 0$), same-base and pure power-of-10 rays $(b \cdot 10^{e_1}, b \cdot 10^{e_2}, b \cdot 10^{e_3})$, forbidden modulo-9 classes, one-digit trailing denominator pairs ($1 \le b_2, b_3 \le 9$, including all three-single-digit triples), and uniform effective height bounds for fixed $(m_2, m_3)$ are closed.
- **Branch A2 and the $r=24$ core ray**: Only 13 first blocks $(b_1, a_1)$ survive. Odd tails satisfy $m_3 \le 6$ and $m_2 < 10^{294400}$. Denominators with 1-to-4-digit significands leave only the double-minus ray $r=24$, and every fixed significand $r$ has finitely many solutions. On $r=24$, exponents $3 \le E \le 200000$ are empty; large-gcd subsets ($q \ge z^{1-\varepsilon}$), arbitrary-degree curves of genus $\le 1$, explicit cubic relations, $\lvert c \rvert \le 4$ cubics, and multiplicative windows $[E_1, \frac{38}{37}E_1 - 4]$ are effectively closed. The 8-point blowup $\mathcal{S}_1$ of the Cayley 4-nodal cubic yields an exact $+\frac{1}{3}$ Vojta defect, making $r=24$ decidable under Effective Vojta and Effective Mordell while six classes of standard Diophantine methods fail.
- **Branches DD and A1**: DD closes the upper cone $n_3 \ge 9S_{12}+2$ and targeted tail families, and proves non-circular sparse entropy $10^{(\delta_0/\lambda)S + o(S)}$ plus asymptotic elimination of $Z \equiv 3 \pmod{4}$ inside the canonical window $t_2 = 1, \delta \le 1/2$. A1 closes the global layer decomposition $d \in \lbrace -1, 0, 1, 2 \rbrace$, the joint-surplus stability region $N \le \min(4g, 2k)$, and infinite families of balanced and pure equal-prefix denominators.

---

## Repository Map

| Path | Responsibility and Contents |
|---|---|
| [docs/frontier.md](docs/frontier.md) | Three-tier open frontier map, six proven $r=24$ barriers, and paper outline |
| [proofs/common.md](proofs/common.md) | Carrier partition, integer sphere recovery, prime-power complement divisibility, Gaussian norm, and height bounds |
| [proofs/a2-reduction.md](proofs/a2-reduction.md) | A2 13 first blocks, odd-tail effective bound $m_2 < 10^{100000+32400 m_3}$, even-tail 2/5-adic split, and smooth closure |
| [proofs/a2-special-denominators.md](proofs/a2-special-denominators.md) | Reductions for $b_2 = r \cdot 10^t$, bidirectional recovery for $r=24$, and fixed-head 19D Subspace finiteness |
| [proofs/a2-ray24.md](proofs/a2-ray24.md) | Flagship $r=24$ monograph: $E \le 200000$ certificate, effective subfamilies, Cayley blowup, and six barriers |
| [proofs/a2-deep-even.md](proofs/a2-deep-even.md) | A2 deep-even local geometry, $q/f$-height collapse, minus-sign quartic $\mathcal{H}_4$, and fixed-3/shared-7 lifts |
| [proofs/dd.md](proofs/dd.md) | DD gap/surplus system, upper-cone exclusions, canonical Schmidt frontier, and asymptotic theorems |
| [proofs/a1.md](proofs/a1.md) | A1 rational-contact equation, four-layer partition, JS stability proof, and balanced/equal-prefix exclusions |
| [checks/ray24/](checks/ray24/cayley_vojta.py) | Symbolic, quaternion, Bruhat, Cayley–Vojta, and C++/GMP 2D lattice audits for $r=24$ |
| [checks/a2/](checks/a2/rational_recovery.py) | Audits for special second denominators, Bugeaud exponent cycles, and quartic transport $\mathcal{H}_4$ |
| [checks/dd/canonical_asymptotics.py](checks/dd/canonical_asymptotics.py) | Shared-budget, two-sheet projection, and $Z \equiv 3 \pmod{4}$ audits for DD |
| [checks/a1/joint_surplus.py](checks/a1/joint_surplus.py) | Algebraic identities, parameter-grid regressions, and contact-wall audits for A1 |

---

## Verification

Requires Python 3.11+ (`sympy`, `gmpy2`) and `g++` with GMP C++ development headers (`gmpxx.h`) to compile [lattice_scan.cpp](checks/ray24/lattice_scan.cpp). Run from the repository root:

```bash
python3 checks/ray24/cayley_vojta.py
python3 checks/ray24/contact_subspace.py
python3 checks/ray24/quaternion_lifts.py
python3 checks/ray24/lattice_scan.py        # Audits 13 <= E <= 2000 and E=1285 boundary; pass --full for E <= 200000
python3 checks/a2/rational_recovery.py
python3 checks/a2/decimal_divisor.py
python3 checks/a2/decimal_rays.py
python3 checks/a2/quartic_transport.py
python3 checks/dd/canonical_asymptotics.py
python3 checks/a1/joint_surplus.py
```
