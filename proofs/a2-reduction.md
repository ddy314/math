# Global A2 Reductions

The $A_2$ branch satisfies $s_3 > 0$ and $s_2 + s_3 \le 0$, with the second coordinate acting as the carrier. This document restricts the first block unconditionally to $13$ possibilities, proves the absolute odd-tail bound $m_3 \le 6$ and qualitative finiteness of all odd-tail $A_2$ candidates, establishes the effective prefix bound $m_2 < 10^{100000 + 32400 m_3}$ at fixed tail length $m_3$, derives the $2$-adic and $5$-adic classifications of even tails together with the uniform relative tail bound $m_3 \le 10 m_2$ ($m_3 \le 3 m_2$ when $5 \nmid b_2 b_3$), and closes all $\lbrace 2, 5 \rbrace$-smooth second denominators whose tail non-decimal part satisfies $C \equiv 1 \pmod{4}$.

---

<a id="a2-g01"></a>
## A2-G01. Absolute Bounds on the First Block and Third-Ratio Windows

Dependencies: [C01](common.md#c01).

### Adjacent Digit-Excess Boundaries

In $A_2$, put $k = s_3 \ge 1$ and $s_2 \le -k$. The decimal digit-length windows give

$$
r_2 < 10^{s_2+1} \le 10^{1-k}, \qquad r_3 > 10^{k-1}.
$$

Because $s_2 + s_3 \le 0$, the first carrier cannot exceed $r_1 < \mathcal{R}$, so the second carrier must satisfy $10^k r_2 > \mathcal{R} > r_3$. The left-hand side is strictly less than $10$, whereas the right-hand side exceeds $10^{k-1}$, ruling out $k \ge 2$. When $k = 1$ and $s_2 \le -2$, the second carrier satisfies $10 r_2 < 1 < r_3$, again impossible. Hence

$$
\boxed{s_3 = 1, \qquad s_2 = -1, \qquad m_2 \ge 2.}
$$

---

### Strict Prefix Inequality from the Concatenation Word

Write $A = a_1$, $B = b_1$, $T = 10^{m_2}$, $U = 10^{m_3}$, and set

$$
x = \frac{b_2}{T}, \qquad z = r_2, \qquad w = r_3, \qquad \varepsilon = \frac{b_3}{T U}.
$$

The digit-length bounds translate into $1/10 \le x < 1$, $x z = a_2 / T < 1/10$, and $w > 1$, forcing $0 < z < 1$. Dividing the concatenation word equation by $T U$ yields

$$
(B + x + \varepsilon) \mathcal{R} = A + 10 x z + \varepsilon w, \qquad \mathcal{R} = \sqrt{(A/B)^2 + z^2 + w^2}.
$$

Because $\mathcal{R} > w$, a strict margin remains:

$$
\boxed{(B + x)\mathcal{R} = A + 10 x z - \varepsilon(\mathcal{R} - w) < A + 10 x z.}
$$

**(A2-prefix-strict)**

---

### First Denominator Restricted to $1$ or $2$

Applying Cauchy–Schwarz to the pairs $\bigl(A/B,\quad  \sqrt{z^2 + w^2}\bigr)$ and $\bigl(B,\quad  \sqrt{x(2B + x)}\bigr)$ gives

$$
A + \sqrt{x(2B + x)}\sqrt{z^2 + w^2} \le (B + x)\mathcal{R} < A + 10 x z.
$$

Subtracting $A$, squaring both sides, dividing by $x z^2 > 0$, and using $w/z > 10x$ yields

$$
(2B + x)(1 + 100 x^2) < 100 x, \qquad 2B + x < \frac{100 x}{1 + 100 x^2} \le 5,
$$

where the last inequality is equivalent to $(10x - 1)^2 \ge 0$. Because $x \ge 1/10$, we get $B < 49/20$, so the positive integer $B = b_1$ is restricted to $\lbrace 1, 2 \rbrace$.

---

### Upper Bound on the First Numerator

Rearranging [(A2-prefix-strict)](#a2-g01) gives $B\mathcal{R} - A < x(10 z - \mathcal{R})$. Since the left-hand side is positive, $10 z - \mathcal{R} > 0$, so $x < 1/(10 z)$ implies

$$
\left(B + \frac{1}{10 z}\right)\sqrt{\frac{A^2}{B^2} + 1 + z^2} < \left(B + \frac{1}{10 z}\right)\mathcal{R} < A + 1.
$$

**(A2-numerator-cap)**

Let $c_0 = A^2/B^2 + 1$. Differentiating the left-hand side with respect to $z$ gives

$$
\frac{B z - c_0/(10 z^2)}{\sqrt{c_0 + z^2}}.
$$

Whenever $c_0 \ge 10 B$, this function decreases strictly on $0 < z \le 1$, so evaluating at $z = 1$ gives the necessary inequality

$$
\left(B + \frac{1}{10}\right)^2\left(\frac{A^2}{B^2} + 2\right) < (A + 1)^2.
$$

- For $B = 1$ and $A \ge 9$, this simplifies to $21 A^2 - 200 A + 142 < 0$, which equals $43$ at $A = 9$ and increases strictly thereafter.
- For $B = 2$ and $A \ge 15$, this simplifies to $41 A^2 - 800 A + 3128 < 0$, which equals $353$ at $A = 15$ and increases strictly thereafter.

In both regimes $c_0 \ge 10 B$ holds. Hence $1 \le A \le 8$ when $B = 1$, and by coprimality $\gcd(A, 2) = 1$, $A$ is odd with $A \le 13$ when $B = 2$.

---

### Elimination of $(B, A) = (2, 1)$ and $(2, 3)$

When $B = 2$ and $A = 1$, [(A2-prefix-strict)](#a2-g01) gives $\mathcal{R} < (1 + 10 x z)/(2 + x) < 20/21 < 1$, contradicting $w > 1$.

When $B = 2$ and $A = 3$, [(A2-numerator-cap)](#a2-g01) requires $(2 + 1/(10 z))\mathcal{R} < 4$. On the other hand,

$$
\mathcal{R}^2 > \frac{13}{4} + z^2 > \left(\frac{7}{4} + \frac{z}{5}\right)^2,
$$

because the difference between the right-hand side and left-hand side cancels to $(384 z^2 - 280 z + 75)/400$, which has positive leading term and negative discriminant. Moreover $(16 z^2 - 20 z + 7)/(40 z) > 0$ for all $z > 0$, giving

$$
\left(2 + \frac{1}{10 z}\right)\mathcal{R} > \frac{7}{2} + \frac{1}{50} + \frac{2 z}{5} + \frac{7}{40 z} > \frac{7}{2} + \frac{1}{50} + \frac{1}{2} = \frac{201}{50} > 4,
$$

a contradiction. Therefore all $A_2$ candidates satisfy the unconditional first-block classification:

$$
\boxed{
(b_1, a_1) \in \lbrace (1, 1), (1, 2), \dots, (1, 8) \rbrace \cup \lbrace (2, 5), (2, 7), (2, 9), (2, 11), (2, 13) \rbrace.
}
$$

**(A2-first-block)**

---

### Third-Ratio and Tail-Denominator Windows

Put $y = 10 x z \in (0, 1)$. From [(A2-prefix-strict)](#a2-g01), $w^2 < F := (A + y)^2/(B + x)^2 - A^2/B^2 - y^2/(100 x^2)$. Completing the square in $A$ gives

$$
F = -\frac{x(2B + x)}{B^2(B + x)^2}\left(A - \frac{B^2 y}{x(2B + x)}\right)^2 + y^2 f_B(x), \qquad f_B(x) = \frac{1}{x(2B + x)} - \frac{1}{100 x^2}.
$$

Hence $f_B(x) > 0$ and $w^2 < F \le y^2 f_B(x) < f_B(x)$. For $B \in \lbrace 1, 2 \rbrace$ and $x \ge 1/10$,

$$
f_B'(x) = -\frac{-4 B^2 + 96 B x + 99 x^2}{50 x^3 (2B + x)^2} < 0,
$$

because the numerator polynomial in brackets increases with $x$ and is already positive at $x = 1/10$. Evaluating $f_B(1/10)$ and combining with $a_3 \ge 10^{m_3}$ gives the uniform tail windows:

$$
\boxed{b_1 = 1: \quad 1 < r_3 < \sqrt{\frac{79}{21}} < 2, \quad b_3 > \frac{10^{m_3}}{2};}
$$

$$
\boxed{b_1 = 2: \quad 1 < r_3 < \sqrt{\frac{59}{41}} < \frac{6}{5}, \quad b_3 > \frac{5 \cdot 10^{m_3}}{6}.}
$$

---

### Sharper Real Windows Retaining the First Numerator

Instead of eliminating $A$, we can maximize directly at $y < 1$. Across all $13$ first blocks in [(A2-first-block)](#a2-g01), $100(A + 1) > (10 B + 1)^2$. Whenever $1/(B + x)^2 - 1/(100 x^2) \ge 0$, we have $\partial F / \partial y > 0$; when this difference is negative, the minimum of $\partial F / \partial y$ on $0 < y \le 1$ satisfies

$$
\frac{\partial F}{\partial y} \ge \frac{2(A + 1)}{(B + x)^2} - \frac{1}{50 x^2} > 0,
$$

since $(B + x)/x \le 10 B + 1$. Thus for every allowed $(B, A)$,

$$
\boxed{w^2 < F(A, x, 1) = \frac{(A + 1)^2}{(B + x)^2} - \frac{A^2}{B^2} - \frac{1}{100 x^2}.}
$$

The derivative with respect to $x > 0$ vanishes at the single point $`x_{\ast} = B / \bigl((100(A + 1)^2)^{1/3} - 1\bigr)`$, being positive for $`x < x_{\ast}`$ and negative for $`x > x_{\ast}`$. The unconstrained maximum over $x > 0$ is therefore

$$
\frac{\bigl((A + 1)^{2/3} - 100^{-1/3}\bigr)^3 - A^2}{B^2}.
$$

Whenever $100(A + 1)^2 > (10 B + 1)^3$, we have $`x_{\ast} < 1/10`$, so $F(A, x, 1)$ decreases strictly throughout $x \ge 1/10$. This applies to $B = 1, A \ge 3$ and $B = 2, A \ge 9$. Evaluating the four even first numerators for $B = 1$ (noting $9^{1/3} < 2081/1000$, $100^{-1/3} > 215/1000$, hence their difference is below $933/500$ whose cube is below $13/2$, while $A = 4, 6, 8$ evaluate at $x = 1/10$) yields

$$
\boxed{A = 2: \quad w^2 < \frac{5}{2}; \qquad A = 4: \quad w^2 < \frac{443}{121}; \qquad A = 6: \quad w^2 < \frac{423}{121}; \qquad A = 8: \quad w^2 < \frac{235}{121}.}
$$

Similarly, for the remaining small $A$ blocks: $4^{1/3} < 1588/1000$ gives difference below $1373/1000$ with cube below $13/5$, $36^{1/3} < 3302/1000$ gives difference below $3087/1000$ with cube below $59/2$, and $64^{1/3} = 4$ gives difference below $757/200$ with cube below $163/3$, establishing

$$
\boxed{(B, A) = (1, 1): \quad w^2 < \frac{8}{5}; \qquad (B, A) = (2, 5): \quad w^2 < \frac{9}{8}; \qquad (B, A) = (2, 7): \quad w^2 < \frac{4}{3}.}
$$

For fixed tail tags parametrizing $x(T) = x_0 + \rho / T$ with $x_0, \rho > 0$, one has $w^2 < F(A, L, 1)$ with $L = \max(1/10, x_0)$ whenever $B = 1, A \ge 3$; for $(B, A) = (1, 2)$ and $x_0 \ge 3/25$, $(28/3)^3 < 900$ places $`x_{\ast} < 3/25`$ so $w^2 < F(2, x_0, 1)$ (while smaller $x_0$ keep $w^2 < 5/2$); for $(B, A) = (1, 1)$ and $x_0 \ge 1/5$, $6^3 < 400$ gives $w^2 < F(1, x_0, 1)$ (while smaller $x_0$ keep $w^2 < 8/5$). Tags violating these windows have zero solutions for all $m_2$.

---

<a id="a2-g02"></a>
## A2-G02. Absolute Tail-Length Bound and Finite Series Recovery for Odd Tails

Dependencies: [A2-G01](#a2-g01), [C02](common.md#c02), [C04](common.md#c04), [C05](common.md#c05).

### Odd Tails Force Even Prefix Numerators and $m_3 \le 6$

By [C05](common.md#c05), an odd tail denominator $b_3$ forces all three denominators odd. By [A2-G01](#a2-g01), $b_1 = 1$ and $1 \le A = a_1 \le 8$. Hence $q = \mathrm{lcm}(1, b_2, b_3)$ is odd, and $(y_1, y_2, y_3) = (q A, q a_2/b_2, q a_3/b_3)$. Modulo $2$, the word equation $q \alpha = H \beta$ gives $H \equiv y_3 \pmod{2}$, so on the integer sphere

$$
y_1^2 + y_2^2 = H^2 - y_3^2 \equiv 0 \pmod{4}.
$$

Two integer squares sum to $0 \pmod{4}$ only if both are even. Hence $A$ and $a_2$ are both even, restricting $A \in \lbrace 2, 4, 6, 8 \rbrace$. Put $v = v_2(A) \in \lbrace 1, 2, 3 \rbrace$ and $t = v_2(a_2) \ge 1$. Then

$$
v_2(y_1^2 + y_2^2) =
\begin{cases}
2\min(v, t), & v \neq t, \\
2v + 1, & v = t,
\end{cases}
\qquad \le 2v + 1.
$$

Put $T = 10^{m_2}$, $U = 10^{m_3}$, and $Q = T + b_2$. Rewriting $q \alpha - \beta y_3$ gives the exact gap identity

$$
\beta(H - y_3) = U \bigl(q(A T + 10 a_2) - Q y_3\bigr).
$$

Since $\beta$ is odd and the bracketed factor is an integer, $v_2(H - y_3) \ge m_3$. Moreover $H + y_3$ is even, so $v_2(H + y_3) \ge 1$. Combining with $(H - y_3)(H + y_3) = y_1^2 + y_2^2$ yields

$$
m_3 + 1 \le v_2\bigl((H - y_3)(H + y_3)\bigr) \le 2v + 1, \qquad \boxed{m_3 \le 2 v_2(A) \le 6.}
$$

Specifically, $m_3 \le 2$ when $A \in \lbrace 2, 6 \rbrace$, $m_3 \le 4$ when $A = 4$, and $m_3 \le 6$ when $A = 8$, uniformly for every $m_2 \ge 2$.

---

### Finite Tagging of All Tail Blocks and Denominator Series

Since $U \le 10^6$, $U/2 < b_3 < U$, $U \le a_3 < 2 b_3$, and $\gcd(a_3, b_3) = 1$, there are only finitely many tuples $(A, m_3, b_3, a_3)$. Set $c = \gcd(b_2, b_3)$. By [C04](common.md#c04), $b_2 \mid \mathrm{lcm}(b_3, T U + b_3)$, so prime-by-prime $b_2 / c \mid T U + b_3$. Define the positive integer

$$
k = \frac{c(T U + b_3)}{b_2}, \qquad \boxed{b_2 = \frac{c(U T + b_3)}{k}.}
$$

Here $c \mid b_3$, while $b_2 / T \in [1/10, 1)$, $T \ge 100$, and $b_3 < U$ force the strict effective tag bound

$$
\boxed{c U < k < \frac{101}{10} c U.}
$$

Thus the tag space $(A, m_3, b_3, a_3, c, k)$ is an explicit finite set; the sole remaining unbounded parameter is the prefix scale $T = 10^{m_2}$ ($m_2 \ge 2$). Furthermore, $c, b_2, b_3$ are odd while $U T$ is even, so $k b_2 = c(U T + b_3)$ forces $k$ to be odd, making $\Lambda = k + c U$ odd while $10 c U$ is even.

---

### Exact Recovery Equation for the Second Numerator

For any fixed tag, put $B(T) = c(U T + b_3)/k$ and $\Lambda = k + c U$. The denominator identity $\beta = (T + B(T))U + b_3 = B(T)\Lambda / c$ together with $c \alpha = A k B(T) + 10 c U a_2 + c(a_3 - A b_3)$ transforms $\alpha^2 = \beta^2(A^2 + a_2^2/b_2^2 + a_3^2/b_3^2)$ identically into

$$
\boxed{
\Lambda^2 \left(\left(A^2 + \frac{a_3^2}{b_3^2}\right) B(T)^2 + a_2^2\right) = \bigl(A k B(T) + 10 c U a_2 + c(a_3 - A b_3)\bigr)^2.
}
$$

**(A2-odd-tail-recovery)**

An exact candidate retains all block integrality, digit-length, and coprimality conditions: $B(T)$ must be an odd integer in $[T/10, T)$ with $\gcd(B(T), b_3) = c$, $a_2$ must be an even integer in $[T/100, T/10)$ with $\gcd(a_2, B(T)) = 1$, and the tail tag must satisfy $m_3 \le 2 v_2(A)$. Under these conditions, positive roots recover the exact original $\alpha/\beta$. Clearing fixed denominators turns [(A2-odd-tail-recovery)](#a2-g02) into a quadratic in $a_2$ whose leading coefficient $\Lambda^2 - 100 c^2 U^2$ is odd, hence nonzero, allowing at most two roots $a_2$ for each tag and each $m_2$.

---

<a id="a2-g03"></a>
## A2-G03. Qualitative Finiteness of the Entire Odd-Tail $A_2$ Branch

Dependencies: [A2-G02](#a2-g02) and Schlickewei's $p$-adic Subspace Theorem.

### External Input and Fixed-Quadratic Lemma

We invoke the qualitative $p$-adic Subspace Theorem: let $S$ be a finite set of places of $\mathbb{Q}$ containing $\infty$, and at each $v \in S$ let $L_{1,v}, L_{2,v}, L_{3,v}$ be three linearly independent linear forms in three variables with algebraic coefficients. Then for any fixed constants $C > 0$ and $\delta > 0$, all primitive integer triples $\mathbf{x} \in \mathbb{Z}^3$ satisfying $\prod_{v \in S} \prod_{i=1}^3 \lvert L_{i,v}(\mathbf{x}) \rvert_v \le C \Vert \mathbf{x} \Vert^{-\delta}$ lie in finitely many proper rational subspaces of $\mathbb{Q}^3$ ([Evertse, Theorem 1.1, pp. 1–2](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf); [Schlickewei, 1992, §1](https://www.numdam.org/item/CM_1992__82_3_245_0.pdf)).

**Lemma.** Let $P(X) = p_2 X^2 + p_1 X + p_0 \in \mathbb{Z}[X]$ satisfy $p_2 > 0$ and $p_1^2 - 4 p_2 p_0 \neq 0$. Then there exist only finitely many pairs $(m, Y) \in \mathbb{Z}_{\ge 0} \times \mathbb{Z}$ with $P(10^m) = Y^2$.

*Proof.* Take $Y \ge 0$ and write $T = 10^m$, $\alpha = \sqrt{p_2} > 0$, and $\gamma = p_1 / (2 \alpha)$. Expanding the square root gives

$$
Y = \alpha T + \gamma + O(T^{-1}).
$$

On the primitive vectors $\mathbf{x} = (Y, T, 1)$, take at $v = \infty$ the three linearly independent forms $X_1 - \alpha X_2 - \gamma X_3, X_2, X_3$, and at $v \in \lbrace 2, 5 \rbrace$ the coordinate forms $X_1, X_2, X_3$. Then

$$
\prod_{v \in \lbrace \infty, 2, 5 \rbrace} \prod_{i=1}^3 \lvert L_{i,v}(\mathbf{x}) \rvert_v = \lvert Y - \alpha T - \gamma \rvert \cdot T \cdot \lvert Y T \rvert_2 \lvert Y T \rvert_5 \le \lvert Y - \alpha T - \gamma \rvert \cdot T \cdot \lvert T \rvert_2 \lvert T \rvert_5 = O(T^{-1}),
$$

since $\lvert T \rvert_2 \lvert T \rvert_5 = T^{-1}$ and $\Vert \mathbf{x} \Vert \asymp T$. Taking $\delta = 1/2$, all sufficiently large solutions lie in finitely many proper rational subspaces $u Y + v T + w = 0$ with $(u, v, w) \neq (0, 0, 0)$. Any subspace with $u = 0$ fixes at most one value of $T$. If $u \neq 0$, substituting $Y = -(v T + w)/u$ into $Y^2 = P(T)$ gives

$$
P(T) - \left(-\frac{v T + w}{u}\right)^2 = 0,
$$

which cannot vanish identically because $p_1^2 - 4 p_2 p_0 \neq 0$. Hence each subspace contains at most two values of $T$, and their finite union yields only finitely many exponents $m$. $\square$

---

### Absence of Infinite Degenerate Odd-Tail Branches

Using the notation of [A2-G02](#a2-g02) for a fixed tag, set $B = B(T)$, $w = a_3 / b_3$, $u = 10 c U$, $\Lambda = k + c U$, $h = \Lambda^2 - u^2$, $C = A^2 + w^2 > 0$, and $j = c(a_3 - A b_3)$. Since $A \ge 2$ and $w < 2$, we have $j < 0$. Moreover $\Lambda$ is odd and $u$ is even, so $h$ is odd and hence nonzero. Writing $N = a_2$, equation [(A2-odd-tail-recovery)](#a2-g02) becomes

$$
F(N, B) = \Lambda^2(C B^2 + N^2) - (A k B + u N + j)^2 = 0.
$$

Its discriminant in $N$ is

$$
\mathrm{disc}_N F = 4 \Lambda^2 P(B), \qquad P(B) = (A k B + j)^2 - h C B^2,
$$

and $P(B)$ has discriminant $\mathrm{disc}_B P = 4 h C j^2 \neq 0$. A rational root $N$ forces $P(B)$ to be a rational square. Since $B(T) = c(U T + b_3)/k$ has nonzero slope, if $P$ is genuinely quadratic then $P(B(T))$ has nonzero discriminant; choosing a fixed integer $D > 0$ clearing denominators makes $D^2 P(B(T)) \in \mathbb{Z}[T]$ take integer square values on any exact candidate. If its leading coefficient is positive, the lemma gives finitely many exponents $m_2$; if negative, $P(B(T)) \ge 0$ holds only for finitely many $T$. Finally, if the quadratic term of $P$ vanishes, then $P(B) = j(2 A k B + j) < 0$ because $j < 0$ while $A k B + j = c(A U T + a_3) > 0$ and $A k B > 0$, leaving no solutions.

Because the tag set is finite and each tag admits finitely many exponents $m_2$ and at most two roots $N$ per exponent, the entire odd-tail $A_2$ branch contains only finitely many original candidates. Effective exponent bounds follow independently in [A2-G17](#a2-g17).

---

<a id="a2-g04"></a>
## A2-G04. Dyadic Classification of Even Tails and the Two Sphere Gap Branches

Dependencies: [A2-G01](#a2-g01), [C02](common.md#c02), [C05](common.md#c05).

### Unique Maximum Dyadic Depth Lies in $b_2$ or $b_3$

Write $A = a_1$, $B = b_1 \in \lbrace 1, 2 \rbrace$, $T = 10^{m_2}$, $U = 10^{m_3}$ ($m_2 \ge 2, m_3 \ge 1$), and define

$$
e = v_2(B) \in \lbrace 0, 1 \rbrace, \qquad f = v_2(b_2), \qquad g = v_2(b_3) \ge 1, \qquad Q = B T + b_2, \qquad d = v_2(Q), \qquad E = \max(e, f, g).
$$

Because $b_3$ is even and $\gcd(a_3, b_3) = 1$, $a_3$ and hence $\alpha$ are odd. By [C05](common.md#c05), $E$ is attained uniquely and $H$ is odd, so $q \alpha = H \beta$ gives $v_2(\beta) = E$. Since $e \le 1 \le g$, the first denominator never achieves $E$ strictly above both others, splitting all even-tail $A_2$ candidates into two exhaustive cases: $f > \max(e, g)$ or $g > \max(e, f)$.

---

### Second-Denominator Dominance: Exact Dyadic Source of Deep-Even

Suppose $f > \max(e, g)$. In $\beta = Q U + b_3$, unequal $2$-adic valuations cannot sum to $v_2(\beta) = f > g$, so we must have $d + m_3 = g$. If $f < e + m_2$, then $d = f$; if $f = e + m_2$, then $d \ge f + 1$. Both force $d + m_3 > f > g$, a contradiction. Therefore

$$
\boxed{f > e + m_2, \qquad d = e + m_2, \qquad g = e + m_2 + m_3.}
$$

In particular $g \ge 3$ and $f \ge 4$. Since $e < f - 1$, [C05](common.md#c05) modulo $8$ rules out $g = f - 1$, strengthening this to

$$
\boxed{f \ge g + 2 = e + m_2 + m_3 + 2.}
$$

Writing $b_2 = 2^f u$ and $b_3 = 2^g v$ with $u, v$ odd gives the exact dyadic table:

$$
\begin{array}{c|c|c}
B & b_3 & b_2 \\
\hline
1 & 2^{m_2+m_3} v & 2^{m_2+m_3+t} u,\quad t \ge 2 \\
2 & 2^{m_2+m_3+1} v & 2^{m_2+m_3+t} u,\quad t \ge 3
\end{array}
$$

The second row is the exact dyadic shape analyzed in [a2-deep-even.md](a2-deep-even.md) for all $B = 2$ candidates where $b_2$ dominates $2$-adically; the first row gives the corresponding $B = 1$ regime.

---

### Tail-Denominator Dominance: Minus-Gap and Plus-Gap Branches

Now suppose $g > \max(e, f)$. Requiring $v_2(Q U + b_3) = g$ forces

$$
\boxed{g < d + m_3,}
$$

since $d + m_3 < g$ makes $v_2(\beta) < g$ and $d + m_3 = g$ sums two $2^g$-units to valuation at least $g + 1$. On [C02](common.md#c02), $y_3 = q a_3 / b_3$ is odd while $y_1, y_2$ are even. Put

$$
C_0 = A T + 10 a_2, \qquad p_1 = g - e + v_2(A), \qquad p_2 = g - f + v_2(a_2),
$$

so the sphere right-hand side has valuation

$$
\sigma = v_2(y_1^2 + y_2^2) =
\begin{cases}
2\min(p_1, p_2), & p_1 \neq p_2, \\
2 p_1 + 1, & p_1 = p_2.
\end{cases}
$$

The exact concatenation gap identity reads

$$
\boxed{\beta(H - y_3) = U\bigl(q C_0 - Q y_3\bigr).}
$$

First consider $d \le g$. Since $C_0$ is even, $v_2(q C_0) \ge g + 1 > d = v_2(Q y_3)$, so the bracket has exact valuation $d$ and

$$
\boxed{\delta := v_2(H - y_3) = m_3 + d - g \ge 1.}
$$

Because $H$ and $y_3$ are both odd, $(H - y_3)(H + y_3) = y_1^2 + y_2^2$ partitions into two mutually exclusive cases:

$$
\boxed{
\begin{array}{ll}
\delta \ge 2: & v_2(H + y_3) = 1, \qquad \sigma = m_3 + d - g + 1; \\
\delta = 1: & v_2(H + y_3) = \sigma - 1 \ge 2.
\end{array}
}
$$

Indeed, $4 \mid (H - y_3)$ forces $H + y_3 \equiv 2 y_3 \equiv 2 \pmod{4}$, whereas $v_2(H - y_3) = 1$ forces $4 \mid (H + y_3)$.

---

### Cancellation Layers Under Tail Dominance When $d \ge g + 1$

There remains the regime $d \ge g + 1$. If $f \neq e + m_2$, then $d = \min(f, e + m_2) \le f < g$, impossible. Thus $f = e + m_2 \ge 2$, which by $\gcd(a_2, b_2) = 1$ forces $a_2$ odd. Then $4 \mid A T$ while $v_2(10 a_2) = 1$, giving $v_2(C_0) = 1$. Comparing $p_2 = g - f < g - e + v_2(A) = p_1$ gives $\sigma = 2(g - f)$.

**Case $d > g + 1$.** The bracket $q C_0 - Q y_3$ has exact valuation $g + 1$, giving $v_2(H - y_3) = m_3 + 1 \ge 2$ and $v_2(H + y_3) = 1$, hence

$$
\boxed{d > g + 1 \Longrightarrow m_3 + 2 = 2(g - f).}
$$

**Case $d = g + 1$.** Both terms inside the bracket have valuation $g + 1$ and cancel to at least $g + 2$, forcing $v_2(H - y_3) \ge m_3 + 2$ and $v_2(H + y_3) = 1$, hence

$$
\boxed{d = g + 1 \Longrightarrow m_3 + 3 \le 2(g - f).}
$$

---

<a id="a2-g05"></a>
## A2-G05. $5$-Adic Tail Dominance and Complete Tail-Quotient Reduction Under $2$-Adic Prefix Dominance

Dependencies: [A2-G01](#a2-g01), [A2-G04](#a2-g04), [C02](common.md#c02), [C03](common.md#c03), [C04](common.md#c04).

### Positive Maximum $5$-Adic Depth Must Occur Uniquely in the Tail Denominator

Let $B = b_1 \in \lbrace 1, 2 \rbrace$ (so $v_5(B) = 0$), $T = 10^{m_2}$, $U = 10^{m_3}$ ($m_2 \ge 2, m_3 \ge 1$), and write $F = v_5(b_2)$ and $J = v_5(b_3)$. We prove

$$
\boxed{(F, J) = (0, 0) \qquad \text{or} \qquad J > F.}
$$

*Proof.* Examine all alternatives with $F \ge J$ and $F > 0$:
1. **$F > 0, J = 0$.** Then $b_2$ uniquely maximizes the $5$-adic depth, so $H$ is a $5$-adic unit. Yet $\beta = Q U + b_3$ is a $5$-adic unit, contradicting $v_5(q \alpha) \ge F > 0 = v_5(H \beta)$.
2. **$F = J > 0$.** Put $s = m_2 + m_3$. Since $b_2 b_3 < 10^s < 25^s$, we must have $F < s$. Checking $F < m_2$, $F = m_2$, and $F > m_2$ gives $v_5(Q) = F$, $\ge m_2 + 1$, and $m_2$ respectively; in all three cases $v_5(Q U) > F$, so $v_5(\beta) = F$. Because $a_3$ and hence $\alpha$ are $5$-adic units, $q \alpha = H \beta$ forces $5 \nmid H$. On the sphere, $y_1 \equiv 0 \pmod{5}$ while $y_2, y_3$ are $5$-adic units, so $y_1^2 + y_2^2 + y_3^2 \pmod{5}$ sums two nonzero squares into $\lbrace 0, 2, 3 \rbrace$, never matching $H^2 \in \lbrace 1, 4 \rbrace \pmod{5}$.
3. **$F > J > 0$.** Here $b_2$ uniquely maximizes the $5$-adic depth, so $H$ and $\alpha$ are units and $v_5(\beta) = F$. In $\beta = Q U + b_3$, reaching $v_5(\beta) = F > J$ requires $v_5(Q) + m_3 = J$. Since $v_5(Q) \ge F$ whenever $F \le m_2$, we must have $F > m_2$ and $v_5(Q) = m_2$, forcing $J = m_2 + m_3 = s$ and $F \ge s + 1$. That gives $b_2 b_3 \ge 5^{2s + 1} > 10^s$, violating the digit-length bound. $\square$

---

### Pure Power of $5$ Tail Quotient Under Second-Denominator $2$-Adic Dominance

Return to the second-denominator $2$-adic dominance class of [A2-G04](#a2-g04), putting $e = v_2(B)$ and

$$
b_2 = 2^{m_2 + m_3 + t} u, \qquad b_3 = 2^{e + m_2 + m_3} v, \qquad u, v \text{ odd}, \qquad t - e \ge 2.
$$

If $J = v_5(b_3) \ge m_3$, then $b_3 \ge 2^{e + m_2 + m_3} 5^{m_3} = 2^{e + m_2} U > U$, impossible. Thus we may define

$$
\lambda = m_3 - J \in \lbrace 1, \dots, m_3 \rbrace, \qquad c = \frac{b_3}{2^{e + m_2 + m_3} 5^J}, \qquad \gcd(c, 10) = 1.
$$

In the canonical tail normalization of [C03](common.md#c03), this immediately gives

$$
\boxed{\delta_3 = 2^{m_3} 5^J, \qquad L = 5^{\lambda}, \qquad \tau = 2^{e + m_2} c,}
$$

so the tail significand is $b_3 / U = 2^{e + m_2} c / 5^{\lambda}$. With $\gamma_1 = 1/2$ and $\gamma_2 = 5/6$ from [A2-G01](#a2-g01),

$$
\boxed{\frac{\gamma_B 5^{\lambda}}{2^{e + m_2}} < c < \frac{5^{\lambda}}{2^{e + m_2}}.}
$$

---

### Hensel Lock and Coprime Source Factorization

Put $r = t - e \ge 2$. Then $Q = 2^{e + m_2} Q_0$ with $Q_0 = 5^{m_2} + 2^{m_3 + r} u$ odd, and

$$
\beta = 2^{e + m_2 + m_3} 5^J \bigl(5^{m_2 + \lambda} + c + 2^{m_3 + r} 5^{\lambda} u\bigr).
$$

By [A2-G04](#a2-g04), $v_2(\beta) = m_2 + m_3 + t$, so the bracketed expression has exact $2$-adic valuation $r$. Since the last term has valuation $m_3 + r > r$, this yields the exact Hensel lock

$$
\boxed{r = v_2(5^{m_2 + \lambda} + c).}
$$

Because $r \ge 2$ and powers of $5$ are $1 \pmod{4}$, we get $c \equiv 3 \pmod{4}$, so in particular $c \ge 3$ and $5^{\lambda} > 3 \cdot 2^{e + m_2}$.

For any prime $p \mid c$, we have $p \notin \lbrace 2, 5 \rbrace$. By [C04](common.md#c04) applied to $b_3$, $v_p(c) \le \max\bigl(v_p(u), v_p(Q_0)\bigr)$. Since $\gcd(u, Q_0) = \gcd(u, 5^{m_2})$ is a power of $5$, $u$ and $Q_0$ share no prime factor dividing $c$, giving the unique unitary coprime split

$$
\boxed{c = c_Q c_u, \qquad c_Q \mid Q_0, \quad c_u \mid u, \quad \gcd(c_Q, c_u) = 1,}
$$

where $c_u = \gcd(c, u)$ and $c_Q = c / c_u$. When $B = 2$ ($e = 1$, $r = t - 1$), these invariants feed directly into [a2-deep-even.md](a2-deep-even.md); when $B = 1$, they give the parallel $e = 0, r = t$ reduction.

---

<a id="a2-g06"></a>
## A2-G06. Lowest Dyadic Layer of Odd-Tail Numerators and Exact Tail-Length Classification

Dependencies: [A2-G02](#a2-g02), [C02](common.md#c02).

In the odd-denominator regime of [A2-G02](#a2-g02), set $v = v_2(A) \in \lbrace 1, 2, 3 \rbrace$, $t = v_2(a_2) \ge 1$, and $j = v_2(a_3)$. We first show that the third numerator strictly attains the unique minimum $2$-adic valuation among $(A, a_2, a_3)$:

$$
\boxed{0 \le j < \min(v, t).}
$$

*Proof.* Put $d = \min(v, t, j)$. Because $m_2 \ge 2$ and $m_3 \ge 1$, the first two terms of $\alpha = U(A T + 10 a_2) + a_3$ carry valuations at least $d + 3$ and $d + 2$ respectively. Since $q$ and $\beta$ are odd, $v_2(H) = v_2(\alpha)$. If $j > d$, then $2 \mid (H / 2^d)$, whereas $(y_1 / 2^d)^2 + (y_2 / 2^d)^2 + (y_3 / 2^d)^2 \equiv 1 \text{ or } 2 \pmod{4}$, contradiction. Hence $j = d$, making $\alpha / 2^j$ and $H / 2^j$ odd. Dividing the sphere equation by $2^{2j}$ then yields $1 \equiv (H/2^j)^2 \pmod{4}$; if either $v = j$ or $t = j$, at least two summands are odd, giving $2$ or $3 \pmod{4}$, impossible. $\square$

Dividing each numerator, sphere coordinate, and $H$ by $2^j$ (writing $A' = A/2^j$, $a_2' = a_2/2^j$, $a_3' = a_3/2^j$, $H' = H/2^j$, $y_i' = y_i/2^j$), $A'$ and $a_2'$ remain even while $a_3'$, $H'$, and $y_3'$ are odd. The gap identity

$$
\beta(H' - y_3') = U\bigl(q(A' T + 10 a_2') - Q y_3'\bigr)
$$

has an odd bracket (even minus odd), giving $v_2(H' - y_3') = m_3$. Whenever $m_3 \ge 2$, the companion factor $H' + y_3'$ satisfies $v_2(H' + y_3') = 1$, forcing an equality:

$$
\boxed{
m_3 + 1 =
\begin{cases}
2\min(v - j, t - j), & v \neq t, \\
2(v - j) + 1, & v = t.
\end{cases}
}
$$

Substituting $v \in \lbrace 1, 2, 3 \rbrace$ yields all admissible odd-tail patterns with $m_3 \ge 2$:

| $A$ | $j = v_2(a_3)$ | $t = v_2(a_2)$ | $m_3$ |
|---|---:|---:|---:|
| $2, 6$ | $0$ | $1$ | $2$ |
| $4$ | $0$ | $2$ | $4$ |
| $4$ | $0$ | $t \ge 3$ | $3$ |
| $4$ | $1$ | $2$ | $2$ |
| $8$ | $0$ | $2$ | $3$ |
| $8$ | $0$ | $3$ | $6$ |
| $8$ | $0$ | $t \ge 4$ | $5$ |
| $8$ | $1$ | $3$ | $4$ |
| $8$ | $1$ | $t \ge 4$ | $3$ |
| $8$ | $2$ | $3$ | $2$ |

When $m_3 = 1$, $v_2(H' + y_3') \ge 2$ gives only the inequality $2\min(v - j, t - j) + [v = t] \ge 3$. Together with the exhaustive verification of $m_3 = 1$ and $m_3 = 2$, odd-tail survivors are confined to $m_3 \in \lbrace 3, 4, 5, 6 \rbrace$.

---

<a id="a2-g07"></a>
## A2-G07. Coprime-Root Prime Sieve for Odd-Tail Series

Dependencies: [A2-G02](#a2-g02).

For any odd-tail tag $(A, b = b_3, a = a_3, c, k)$ with $U = 10^{m_3}$, $\Lambda = k + c U$, $u = 10 c U$, $h = \Lambda^2 - u^2$, $B = b_2 = c(U T + b)/k$, $N = a_2$, and $j = c(a - A b)$, [(A2-odd-tail-recovery)](#a2-g02) reads

$$
\Lambda^2\left(\left(A^2 + \frac{a^2}{b^2}\right) B^2 + N^2\right) - (A k B + u N + j)^2 = 0.
$$

Suppose a prime $p$ satisfies $p \nmid 10 k b$, $p \mid (a - A b)$, and $p \nmid h$. Because $c \mid b$, all coefficients reduce validly modulo $p$. If $p \mid (U T + b)$, then $p \mid B$ and $p \mid j$, reducing the recovery equation modulo $p$ to $h N^2 \equiv 0 \pmod{p}$, whence $p \mid N$, violating $\gcd(N, B) = 1$. Thus

$$
\boxed{p \nmid 10 k b, \quad p \mid (a - A b), \quad p \nmid h \implies U T + b \not\equiv 0 \pmod{p}.}
$$

For example, the two-digit odd-tail tag $(A, b, a, c, k) = (4, 89, 134, 89, 85987)$ has $a - A b = -222$ (divisible by $3$), $h \not\equiv 0 \pmod{3}$, and $3 \nmid 10 k b$, whereas $100 T + 89 \equiv 0 \pmod{3}$ for every $T = 10^{m_2}$ with $m_2 \ge 2$, eliminating this tag across all exponents.

---

<a id="a2-g08"></a>
## A2-G08. Effective Prefix Bounds at Fixed Even Tail Length and Joint Ordinary Exclusions

Dependencies: [A2-G04](#a2-g04), [A2-G05](#a2-g05), [C02](common.md#c02).

Write $m = m_3$, $U = 10^m$, $e = v_2(B)$, $f = v_2(b_2)$, $g = v_2(b_3)$, and define the integers

$$
G(m) = \max\lbrace g \ge 0 : 2^g \le 10^m - 1 \rbrace, \qquad H(m) = \max\lbrace h \ge 0 : 3 \cdot 2^h < 5^m \rbrace.
$$

**1. Second-denominator $2$-adic dominance ($f > g$).** By [A2-G05](#a2-g05), there exists $1 \le \lambda \le m$ such that $3 \cdot 2^{e + m_2} < 5^{\lambda} \le 5^m$, giving

$$
\boxed{f > g \implies m_2 \le H(m) - e.}
$$

**2. Tail dominance with $f \ge e + m_2$.** Here $f \ge 2$ and $e \le 1 < f$. By [C05](common.md#c05) modulo $8$, $g = f + 1$ is impossible because a single block would lie at depth $g - 1$. Hence $g \ge f + 2$, and $2^g \le b_3 \le 10^m - 1$ gives $g \le G(m)$, so

$$
\boxed{g > \max(e, f),\quad  f \ge e + m_2 \implies m_2 \le G(m) - e - 2.}
$$

Thus at fixed tail length $m$, both bounded classes satisfy explicit prefix bounds leaving finite verification via [A2-G01](#a2-g01).

---

### Dyadic Minus-Gap and Plus-Gap in the Ordinary Class

Outside those two classes we are in the ordinary class $g > \max(e, f)$ and $f < e + m_2$, so $d = v_2(B \cdot 10^{m_2} + b_2) = f$. Put $D = g - f > 0$. By [A2-G04](#a2-g04), the minus-gap valuation is $\delta = m - D \ge 1$.

**Case $f > e$.** Coprimality forces $a_2$ odd, so $p_2 = D < p_1$ and $\sigma = 2 D$, yielding

$$
\boxed{
\begin{array}{ll}
\delta \ge 2: & m = 3 D - 1; \\
\delta = 1: & m = D + 1,\quad D \ge 2,
\end{array}
}
$$

where $D \ge 2$ in the second case comes from $v_2(H + y_3) = 2 D - 1 \ge 2$.

**Case $f = e = 1$.** Here $B = 2$ while $A$ and $a_2$ are odd, so $p_1 = p_2 = D$ and $\sigma = 2 D + 1$, giving

$$
\boxed{\delta \ge 2 \implies m = 3 D, \qquad \delta = 1 \implies m = D + 1.}
$$

When $f = e = 0$, $\sigma$ continues to retain numerator valuations $v_2(A)$ and $v_2(a_2)$ as in [A2-G04](#a2-g04).

---

### Positive $5$-Adic Ordinary Layers and a Joint Empty Subclass

Assume $0 < F = v_5(b_2) < m_2$. By [A2-G05](#a2-g05), $J = v_5(b_3) > F$, so $y_3$ is uniquely a $5$-adic unit, $5 \mid y_1, y_2$, hence $5 \nmid H$, and $v_5(\beta) = J$. Because $v_5(Q) = F$, $\beta = Q U + b_3$ forces $J \le m + F$.

**Case $J < m + F$.** Reducing $q \alpha = H \beta$ modulo $5^{J+1}$ gives $H \equiv y_3 \pmod{5}$, so $5 \nmid (H + y_3)$. Meanwhile $v_5(y_2) = J - F < v_5(y_1) = J$ gives $v_5(H - y_3) = v_5(y_1^2 + y_2^2) = 2(J - F)$. On the other hand, the bracket $q(A T + 10 a_2) - Q y_3$ has exact valuation $F$ (the first term has valuation $\ge J + 1 > F$ since $5 \nmid a_2$, the second has valuation $F$), so $v_5(H - y_3) = m + F - J$. Equating both expressions yields

$$
\boxed{0 < F < m_2,\quad  J < m + F \implies m = 3(J - F).}
$$

**Case $J = m + F$.** The minus-gap has $v_5(H - y_3) = 0$ and the sphere forces the deep $5$-adic plus-gap:

$$
\boxed{J = m + F \implies v_5(H + y_3) = 2m, \quad H \equiv -y_3 \pmod{5}, \quad 5^F < 2^m.}
$$

Combining $m = 3(J - F)$ with the $f > e$ dyadic minus-gap law $m = 3 D - 1$ yields the immediate contradiction $m \equiv 0 \pmod{3}$ and $m \equiv 2 \pmod{3}$, ruling out the entire unbounded subclass

$$
\boxed{f > e,\quad  f < e + m_2,\quad  0 < F < m_2,\quad  J < m + F,\quad  \delta \ge 2 \implies \varnothing.}
$$

---

### Tail Depth Bound When $b_2$ is a $5$-Adic Unit ($F = 0$)

If $F = 0$ and $J > 0$, then $Q$ is a $5$-adic unit, $H, y_3, \alpha$ are units, and $v_5(\beta) = J \le m$. When $J < m$, the bracket has valuation $0$, so $v_5(H - y_3) = m - J > 0$, forcing $5 \nmid (H + y_3)$, whereas $5^J \mid y_1, y_2$ gives $v_5(y_1^2 + y_2^2) \ge 2J$, yielding

$$
\boxed{F = 0,\quad  0 < J < m \implies m \ge 3 J,}
$$

and more precisely $v_5(A^2 b_2^2 + B^2 a_2^2) = m - 3 J \ge 0$. (When $J = m$, $5 \mid (H + y_3)$ keeps the deep plus-gap active.) Combined with [A2-G04](#a2-g04), three-digit tails ($m = 3$) with $F = 0$ allow only $J \in \lbrace 0, 1, 3 \rbrace$, excluding $J \in \lbrace 2, 4 \rbrace$.

---

<a id="a2-g09"></a>
## A2-G09. Finite Tagging and Discriminant Squares at Any Fixed Tail Length

Dependencies: [A2-G01](#a2-g01), [A2-G02](#a2-g02), [A2-G03](#a2-g03), [C04](common.md#c04).

For every fixed positive integer $m_3$, and hence for every bounded tail length $m_3 \le M$, the set of original $A_2$ candidates is finite.

*Proof.* Fix $m = m_3$ and $U = 10^m$. By [A2-G01](#a2-g01), there are $13$ first blocks $(A, B)$ and finitely many $(b, a) = (b_3, a_3)$ with $U/2 < b < U$ and $U \le a < 2 b$. Since [A2-G02](#a2-g02) eliminates odd tails when $B = 2$, we always have $B \mid b$. By [C04](common.md#c04), $b_2 \mid \mathrm{lcm}(b, B \cdot 10^{m_2} U + b)$. Setting $c = \gcd(b_2, b)$ and $T = 10^{m_2}$,

$$
k = \frac{c(B U T + b)}{b_2} \in \mathbb{Z}_{>0}, \qquad M(T) = b_2 = \frac{c(B U T + b)}{k}, \qquad B c U < k < \left(10 B + \frac{1}{10}\right) c U.
$$

Because $c \mid b$, there are only finitely many tags $(A, B, b, a, c, k)$. Using $\Lambda = k + c U$, $u = 10 c U$, $h = \Lambda^2 - u^2$, $C = A^2 + B^2 a^2 / b^2 > 0$, and $j = c(B a - A b)$, the identity of [A2-G02](#a2-g02) generalizes verbatim to

$$
\Lambda^2 \bigl(C M(T)^2 + B^2 N^2\bigr) = \bigl(A k M(T) + u B N + j\bigr)^2, \qquad N = a_2.
$$

Two degeneracies are excluded without odd-tail parity:
1. **$h \neq 0$.** Since $\Lambda, u > 0$, $h = 0$ gives $k = 9 c U$, forcing $9 U b_2 = B T U + b$, whence $U \mid b$, impossible since $0 < b < U$.
2. **$j \neq 0$.** When $(B, A) = (1, 1)$, $a/b > 1 = A/B$ gives $j > 0$; when $B = 1, A \ge 2$, $a/b < 2 \le A/B$ gives $j < 0$; when $B = 2$, $a/b < 6/5 < A/B$ gives $j < 0$.

Thus the quadratic coefficient $h B^2$ in $N$ is nonzero, yielding at most two roots $N$ per $m_2$. Existence of a rational root forces $P(M) = (A k M + j)^2 - h C M^2$ to be a rational square, where $\mathrm{disc}_M P = 4 h C j^2 \neq 0$.

- If $P(M)$ has nonzero quadratic term, substituting $M(T)$ and clearing fixed denominators by an integer square $D^2$ gives an integer quadratic $\widetilde{P}(T)$ of nonzero discriminant taking integer square values. Negative leading coefficient leaves finitely many positive $T$; positive leading coefficient leaves finitely many $m_2$ by the lemma of [A2-G03](#a2-g03).
- If the quadratic term vanishes, $P(M) = j(2 A k M + j)$ with $A k M + j = c B(A U T + a) > 0$ and $A k M > 0$. If $j < 0$, then $P(M) < 0$ (impossible). If $j > 0$, substituting $M(T)$ gives a linear polynomial of positive slope with constant term $P(M(0)) = j(2 A c b + j) = c^2\bigl((B a)^2 - (A b)^2\bigr) > 0$. Clearing denominators turns this into $\ell T + d = Y^2$ with $\ell, d \in \mathbb{Z}_{>0}$. Splitting $m_2 = 2n + \varepsilon$ ($\varepsilon \in \lbrace 0, 1 \rbrace$) produces $\ell \cdot 10^{\varepsilon} (10^n)^2 + d = Y^2$, which has positive leading term and nonzero discriminant $-4 \ell 10^{\varepsilon} d \neq 0$, again leaving finitely many exponents by the [A2-G03](#a2-g03) lemma. $\square$

In light of [A2-G03](#a2-g03), any infinite family of $A_2$ solutions would have to lie along even tails of unbounded length $m_3$.

---

<a id="a2-g10"></a>
## A2-G10. Effective Tail-Length Bound for Fixed First Two Blocks and Uniform Relative Bounds

Dependencies: [A2-G01](#a2-g01), [A2-G02](#a2-g02), [A2-G04](#a2-g04), [A2-G05](#a2-g05), [C02](common.md#c02), [C04](common.md#c04).

Fix the first two blocks $(A, B, N, M) = (a_1, b_1, a_2, b_2)$ with $T = 10^{m_2}$, and put

$$
Q = B T + M, \qquad C_0 = A T + 10 N, \qquad D_0 = (B M)^2, \qquad S = (A M)^2 + (B N)^2,
$$

$$
e = v_2(B), \qquad f = v_2(M), \qquad F = v_5(M), \qquad d_p = v_p(Q), \qquad c_p = v_p(C_0), \qquad \kappa_p = v_p(S) - v_p(D_0) \quad (p \in \lbrace 2, 5 \rbrace).
$$

Note $c_2, c_5 \ge 1$. Let $L$ be the $\lbrace 2, 5 \rbrace$-free part of $\mathrm{lcm}(B, M, Q)$. By [C04](common.md#c04), any tail denominator takes the form

$$
b_3 = 2^g 5^J C, \qquad C \mid L, \qquad U = 10^m,\quad m = m_3, \qquad \frac{1}{2} < \frac{b_3}{U} < 1.
$$

When prime $p$ is uniquely dominated by $b_3$, $v_p(y_1^2 + y_2^2) = 2 v_p(b_3) + \kappa_p$ since $q^2(r_1^2 + r_2^2) = q^2 S / D_0$.

### Three $2$-Adic Regimes

Odd tails satisfy $m \le 6$ by [A2-G02](#a2-g02), and second-denominator $2$-adic dominance satisfies $g = d_2 + m$ and $f \ge g + 2$ by [A2-G04](#a2-g04), giving $m \le f - d_2 - 2$.

Under tail $2$-adic dominance:
**Critical regime $g + c_2 \le d_2$.** The minus-gap bracket has valuation at least $g + c_2$, giving $v_2(H - y_3) \ge m + c_2 \ge 2$ and $v_2(H + y_3) = 1$, hence $2 g + \kappa_2 \ge m + c_2 + 1$ with $g \le d_2 - c_2$, yielding

$$
m \le 2 d_2 + \kappa_2 - 3 c_2 - 1.
$$

**Generic regime $g + c_2 > d_2$.** Here $\delta_2 = v_2(H - y_3) = m + d_2 - g \ge 1$, splitting into two branches:

$$
\begin{array}{ll}
\delta_2 \ge 2: & 3 g = m + d_2 + 1 - \kappa_2; \\
\delta_2 = 1: & g = m + d_2 - 1.
\end{array}
$$

---

### Three $5$-Adic Regimes

By [A2-G05](#a2-g05), either $(F, J) = (0, 0)$ (treated via the $5^m$ window directly) or $J > F$, where $H, y_3, \alpha$ are $5$-adic units and $v_5(\beta) = J \le m + d_5$.

**Critical regime $J + c_5 \le d_5$.** The minus-gap has valuation at least $m + c_5 \ge 2$ while $5 \nmid (H + y_3)$, so $2 J + \kappa_5 \ge m + c_5$ and $J \le d_5 - c_5$, yielding

$$
m \le 2 d_5 + \kappa_5 - 3 c_5.
$$

**Generic regime $J + c_5 > d_5$.** Here $\delta_5 = m + d_5 - J \ge 0$, splitting into

$$
\begin{array}{ll}
\delta_5 \ge 1: & 3 J = m + d_5 - \kappa_5; \\
\delta_5 = 0: & J = m + d_5.
\end{array}
$$

---

### Deep Plus-Gaps Cannot Occur at Both $2$ and $5$

Suppose simultaneously $\delta_2 = 1$ and $\delta_5 = 0$. Then $b_3 / U = C \cdot 2^{d_2 - 1} 5^{d_5}$. Checking $d_2 \ge 1$ (ratio $\ge 1$), $d_2 = 0$ with $d_5 \ge 1$ (ratio $\ge 5/2$), and $d_2 = d_5 = 0$ (ratio $C/2 = 1/2$ if $C = 1$, or $\ge 3/2$ if $C \ge 3$) violates $1/2 < b_3 / U < 1$ in every case.

**In the dyadic minus-gap regime** ($g = (m + d_2 + 1 - \kappa_2)/3$), using $J \le m + d_5$ and $C \le L$ in $b_3 < U = 10^m$ gives

$$
2^{2m} < L^3 \cdot 2^{d_2 + 4 - \kappa_2} 5^{3 d_5}.
$$

**In the dyadic plus-gap regime** ($g = m + d_2 - 1$), if $J > 0$ outside the $5$-adic critical bound above, we must lie in the $5$-adic minus-gap ($3 J = m + d_5 - \kappa_5$), forcing

$$
5^{2m} < L^3 \cdot 2^{3 d_2} 5^{d_5 - \kappa_5},
$$

while if $J = 0$, $b_3 < U$ directly gives $5^m < L \cdot 2^{d_2}$.

Defining $E(b, t, X) = \max\lbrace m \ge 0 : b^{tm} < X \rbrace$ ($\max \varnothing = -1$), every $A_2$ candidate with fixed $(A, B, N, M)$ satisfies the computable bound

$$
\boxed{
m_3 \le \max\bigl\lbrace 6,\quad  f - d_2 - 2,\quad  2 d_2 + \kappa_2 - 3 c_2 - 1,\quad  2 d_5 + \kappa_5 - 3 c_5,\quad  E(2, 2, L^3 2^{d_2+4-\kappa_2} 5^{3 d_5}),\quad  E(5, 2, L^3 2^{3 d_2} 5^{d_5-\kappa_5}),\quad  E(5, 1, L 2^{d_2}) \bigr\rbrace.
}
$$

Hence at any fixed $m_2$, the finite set of valid first two blocks yields finitely many denominators $b_3$ and finitely many third numerators, making every fixed $m_2$ slice effectively decidable.

---

### Uniform Relative Tail Bound Across All Prefixes

The preceding inequalities yield the uniform relative bound

$$
\boxed{m_3 \le 10 m_2.}
$$

*Proof.* Put $n = m_2 \ge 2$ and $T = 10^n$. By [A2-G01](#a2-g01), $1 < w^2 < f_B(x)$ with $x = M/T \ge 1/10$ and $f_B'(x) < 0$. Computing

$$
f_1(2/5) = \frac{47}{48} < 1, \qquad f_2(37/200) = \frac{1145200}{1145853} < 1
$$

forces $M < 2 T / 5$ for $B = 1$ and $M < 37 T / 200$ for $B = 2$, so $M Q < 14 T^2 / 25$ when $B = 1$ and $M Q < 16169 T^2 / 40000$ when $B = 2$ (both $< T^2$). Writing $M_0 = M / (2^f 5^F)$ and $Q_0 = Q / (2^{d_2} 5^{d_5})$, we have $L \le M_0 Q_0$, while integrality of $S$ gives $\kappa_2 \ge -2(e + f)$ and $\kappa_5 \ge -2 F$. Thus

$$
\begin{aligned}
L^3 \cdot 2^{d_2 + 4 - \kappa_2} 5^{3 d_5} &\le \frac{16 \cdot 2^{2e} M^3 Q^3}{2^{f + 2 d_2} 5^{3 F}} \le 16 B^2 (M Q)^3 < K_B T^6, \\
L^3 \cdot 2^{3 d_2} 5^{d_5 - \kappa_5} &\le \frac{M^3 Q^3}{2^{3f} 5^{F + 2 d_5}} \le (M Q)^3 < T^6,
\end{aligned}
$$

with $K_1 = 16(14/25)^3 = 43904/15625 < 4$ and $K_2 = 64(16169/40000)^3 = 4227167754809/10^{12} < 2^{42}/10^{12}$.

In the remaining cases: $g \le d_2 - c_2$ gives $2^m < 2 L 2^{d_2 - c_2} 5^{d_5} \le M Q < T^2$; $J \le d_5 - c_5$ gives $5^m < L 2^{d_2} 5^{d_5 - c_5} \le M Q < T^2$; dyadic plus-gap with $J = 0$ gives $5^m < L 2^{d_2} \le M Q < T^2$; odd tails satisfy $m \le 6$; and $2$-adic second dominance gives $2^m < T$.

Now suppose $m \ge 10 n + 1$. With $\rho = 2^{20} / 10^6 > 1$, we get $2^{2m} \ge 4 \rho^n T^6$, which exceeds $4 T^6 > K_1 T^6$ for $B = 1$ and is at least $4 \rho^2 T^6 = 2^{42} T^6 / 10^{12} > K_2 T^6$ for $B = 2, n \ge 2$ (with $5^{2m}$ even larger), contradicting both minus-gap thresholds. Likewise $2^m \ge 2 \cdot 2^{10n} > 2 T^3 > T^2$ contradicts every remaining case. Hence $m \le 10 n$. $\square$

---

### Stronger Relative Bound When $5 \nmid b_2 b_3$

When $F = J = 0$, every parameter $M, b_3, B, \beta, q = \mathrm{lcm}(B, M, b_3)$ is a $5$-adic unit, and $H = q \alpha / \beta$, $y_3 = q a_3 / b_3$ are $5$-adic integers. The gap equation

$$
H - y_3 = \frac{q U (b_3 C_0 - Q a_3)}{\beta b_3}
$$

forces $v_5(H - y_3) \ge m$, while $v_5(H + y_3) \ge 0$, so $5^m \mid (y_1^2 + y_2^2)$ gives

$$
\boxed{m \le v_5(S) = v_5\bigl((A M)^2 + (B N)^2\bigr).}
$$

Because $\alpha / \beta = \mathcal{R} > a_3 / b_3$ is a positive weighted average of $C_0 / Q$ and $a_3 / b_3$, we have $C_0 / Q > \mathcal{R} > A / B$, which cross-multiplies to

$$
\boxed{A M < 10 B N.}
$$

Hence $S < 101 B^2 N^2 < 101 B^2 T^2 / 100 \le 101 T^2 / 25 < 5 T^2$. If $m \ge 3n + 1$, then $5^m \ge 5 \cdot 125^n > 5 \cdot 100^n = 5 T^2 > S$, contradicting $5^m \mid S$. Therefore

$$
\boxed{F = J = 0 \implies m_3 \le 3 m_2.}
$$

In particular, every $3$-digit tail candidate with $5 \nmid b_2 b_3$ must satisfy $125 \mid (A M)^2 + (B N)^2$.

---

<a id="a2-g11"></a>
## A2-G11. Non-Decimal Common Support and Exact Tag–Word Factorization

Dependencies: [A2-G01](#a2-g01), [A2-G02](#a2-g02), [C02](common.md#c02), [C04](common.md#c04).

Retain $B \in \lbrace 1, 2 \rbrace$, $T = 10^{m_2}$, $U = 10^{m_3}$, $M = b_2$, $b = b_3$. Suppose $p \notin \lbrace 2, 5 \rbrace$ divides both $M$ and $b$, with valuations $f_p, g_p > 0$. Since $B T U + b$ and $(B T + M)U$ are $p$-adic units, [C04](common.md#c04) applied to $b_2$ and $b_3$ yields $f_p \le g_p$ and $g_p \le f_p$, forcing exact equal depth:

$$
\boxed{v_p(M) = v_p(b).}
$$

Then $\beta = (B T + M)U + b$ is also a $p$-adic unit, $v_p(q) = f_p = g_p$, $p \mid H$ and $p \mid y_1$, while $y_2, y_3$ are $p$-adic units. Reducing the integer sphere modulo $p$ gives $y_2^2 + y_3^2 \equiv 0 \pmod{p}$, forcing

$$
\boxed{p \mid \gcd(M, b),\quad  p \notin \lbrace 2, 5 \rbrace \implies p \equiv 1 \pmod{4}.}
$$

Put $c = \gcd(M, b)$, and let $`c_{\ast}`$ and $`b_{\ast}`$ denote the $\lbrace 2, 5 \rbrace$-free parts of $c$ and $b$. Then $`c_{\ast}`$ is a unitary divisor of $`b_{\ast}`$ composed entirely of primes $p \equiv 1 \pmod{4}$:

$$
\boxed{c_{\ast} \mid b_{\ast}, \qquad \gcd(c_{\ast}, b_{\ast} / c_{\ast}) = 1, \qquad p \mid c_{\ast} \implies p \equiv 1 \pmod{4}.}
$$

Since $B \mid b$ holds across all $A_2$ candidates (via [A2-G02](#a2-g02) when $B = 2$), [C04](common.md#c04) gives $M/c \mid B T U + b$. Defining $k = c(B T U + b)/M$ and $b_0 = b_* / c_*$, each $p \mid b_0$ has $p \nmid M$, so [C04](common.md#c04) gives $p^{v_p(b_0)} \mid B T + M$. Substituting into the exact identity

$$
k(B T + M) = B(k + c U) T + c b
$$

with $\gcd(B T, b_0) = 1$ and $b_0 \mid b$ establishes the prime-power tag lock

$$
\boxed{b_0 \mid k + c U.}
$$

Moreover, $q = M b / c$ and $\beta = (k + c U) M / c$, so radius integrality on [C02](common.md#c02) gives

$$
\boxed{H = \frac{b \alpha}{k + c U} \in \mathbb{Z}, \qquad k + c U \mid b \alpha.}
$$

When $b_3$ is odd and $5 \nmid b$ (so $B = 1$, $b_2$ odd, and by [C04](common.md#c04) also $5 \nmid M$), $c$, $b/c$, and $k$ are coprime to $10$, and $\gcd(k, c) = 1$ implies $\gcd(k + c U, c) = 1$. Writing $b = c b_0$ and $k + c U = b_0 \ell$ gives the exact numerator congruence

$$
\boxed{\ell \mid \alpha = A T U + 10 U N + a, \qquad N \equiv -(A T U + a)(10 U)^{-1} \pmod{\ell},}
$$

and putting $V = M/c$ yields $q = c V b_0$ with $\gcd(H, q) = c$, so the reduced denominator of $\mathcal{R} = \alpha/\beta$ equals $V b_0$ while $\beta = b_0 \ell V$, giving the exact concatenation word GCD:

$$
\boxed{\gcd(\alpha, \beta) = \ell = \frac{k + c U}{b / c}, \qquad \gcd\left(\frac{\alpha}{\ell}, V b_0\right) = 1.}
$$

In the fixed-prefix notation of [A2-G10](#a2-g10), $\gcd(M_0, Q_0) = 1$ because any common prime $p \notin \lbrace 2, 5 \rbrace$ would divide $Q - M = B T$, impossible. Hence the $\lbrace 2, 5 \rbrace$-free tail divisor $C \mid L = M_0 Q_0$ factors uniquely as $C = C_M C_Q$ with $C_M = \gcd(C, M_0)$, $C_Q = C / C_M \mid Q_0$, $\gcd(C_M, M_0 / C_M) = 1$, and every prime factor of $C_M$ congruent to $1 \pmod{4}$.

---

<a id="a2-g17"></a>
## A2-G17. Effective Prefix Bound at Fixed Tail Length

Dependencies: [A2-G01](#a2-g01), [A2-G06](#a2-g06), [A2-G09](#a2-g09), [C11](common.md#c11), and [Bérczes, Evertse, and Győry, Theorem 2.2](https://arxiv.org/pdf/1301.7168#page=4).

Every $A_2$ candidate satisfies

$$
\boxed{m_2 < 10^{100000 + 32400 m_3},}
$$

making $A_2$ effectively finite at every fixed tail length $m_3$ (and yielding $m_2 < 10^{294400}$ uniformly across all odd tails via $m_3 \le 6$).

### Reduction to Fixed-Coefficient Cubic Hyperelliptic Equations

Let $P(T) = p_2 T^2 + p_1 T + p_0 \in \mathbb{Z}[T]$ satisfy either $p_2 \neq 0, p_1^2 - 4 p_2 p_0 \neq 0$ or $p_2 = 0, p_1 p_0 \neq 0$. Whenever $T = 10^m$ satisfies $P(T) = Y^2$ with $Y \in \mathbb{Z}$, transform into $f(x) = b_0 y^2$ in three cases:
1. **$p_2 p_0 \neq 0$.** Write $m = 2n + e$ ($e \in \lbrace 0, 1 \rbrace$), set $x = T$, $y = 10^n Y$, $b_0 = 10^e$, and $f(x) = x P(x)$ (distinct roots since $P$ has nonzero constant term and nonzero discriminant).
2. **$p_2 \neq 0, p_0 = 0$.** Nonzero discriminant gives $p_1 \neq 0$. Write $m = 6n + e$ ($0 \le e < 6$); since $10^{6n} \mid Y^2$, take integers $y = Y / 10^{3n}$, $x = 10^{2n}$, $b_0 = 1$, giving $f(x) = 10^{2e} p_2 x^3 + 10^e p_1$.
3. **$p_2 = 0, p_1 p_0 \neq 0$.** Write $m = 3n + e$ ($0 \le e < 3$), set $x = 10^n$, $y = Y$, $b_0 = 1$, giving $f(x) = 10^e p_1 x^3 + p_0$.

In each case $f(x)$ is a cubic polynomial without repeated roots. Let $H_0$ be the maximum of $1$, $\lvert b_0 \rvert$, and the absolute values of the integer coefficients of $f$. Applying [Bérczes, Evertse, and Győry, Theorem 2.2](https://arxiv.org/pdf/1301.7168#page=4) with $K = \mathbb{Q}$, $S = \lbrace \infty \rbrace$, and degree $3$ yields

$$
\log x \le 12^{212 \cdot 3^4} H_0^{50 \cdot 3^4} = 12^{17172} H_0^{4050}
$$

(with $Y = 0$ already bounded by $x \le 1 + H_0$), and in all three substitutions $m \le 3 \log_{10} x + 5 \le 3 \log x + 5$.

---

### Uniform Coefficient Bound in Terms of $U = 10^{m_3}$

With the notation of [A2-G09](#a2-g09), clear the denominator $(b k / c)^2$ from $P(M)$ to obtain the integer polynomial

$$
P_{\ast}(T) = (b k B)^2 (A U T + a)^2 - h(A^2 b^2 + B^2 a^2)(B U T + b)^2,
$$

which takes integer square values at any original solution and inherits the non-degeneracy conditions verified in [A2-G09](#a2-g09). Using [A2-G01](#a2-g01) and [A2-G09](#a2-g09), we have $A \le 13$, $B \le 2$, $b < U$, $a < 2 U$, $c \le b$, and $k < 21 U^2$, giving $\lvert h \rvert < 484 U^4$, $(b k B)^2 < 1764 U^6$, and $A^2 b^2 + B^2 a^2 < 185 U^2$. Coefficients of $(A U T + a)^2$ and $(B U T + b)^2$ are at most $169 U^2$ and $4 U^2$, respectively, so every coefficient of $P_*$ has absolute value strictly below $(1764 \cdot 169 + 484 \cdot 185 \cdot 4) U^8 < 10^6 U^8$. The maximum scaling among the three substitutions is $10^{10}$, giving $H_0 \le 10^{16} U^8$. Hence

$$
m_2 \le 3 \cdot 12^{17172} (10^{16} U^8)^{4050} + 5 < 10^{100000 + 32400 m_3}.
$$

Since every odd tail has $m_3 \le 6$ by [A2-G06](#a2-g06), all odd-tail $A_2$ candidates satisfy $m_2 < 10^{294400}$.

---

<a id="a2-g21"></a>
## A2-G21. Tail Dyadic Unit Lock and Complete Closure of Smooth Second Denominators

Dependencies: [A2-G01](#a2-g01), [A2-G02](#a2-g02), [A2-G04](#a2-g04), [A2-G05](#a2-g05), [A2-G10](#a2-g10), [C02](common.md#c02), [A2-G12](a2-special-denominators.md#a2-g12), [A2-G14](a2-special-denominators.md#a2-g14), together with the exhaustive finite certificates for $m_3 \in \lbrace 1, 2 \rbrace$ and $m_2 \in \lbrace 2, 3, 4 \rbrace$.

We prove four global structural theorems closing smooth second denominators:
1. If $b_2$ is $\lbrace 2, 5 \rbrace$-smooth and the $\lbrace 2, 5 \rbrace$-free part $C$ of $b_3$ satisfies $C \equiv 1 \pmod{4}$, then no $A_2$ solution exists. In particular, the entire unbounded subdomain in which both $b_2$ and $b_3$ are $\lbrace 2, 5 \rbrace$-smooth is empty.
2. If $v_5(b_2) > m_2$, no odd-tail solution exists, and every even-tail solution requires the non-decimal parts of $b_2$ and $b_3$ to lie in opposite residue classes modulo $4$.
3. If $v_2(b_2) \ge m_2 + v_2(b_1) + 2$, the non-decimal part of $b_3$ must satisfy $C \equiv 3 \pmod{4}$.

### Dyadic Unit Lock Under Tail Dominance

By the $m_3 \in \lbrace 1, 2 \rbrace$ certificates we may assume $m_3 \ge 3$. Put $A, B, N, M, a, b$ for $a_1, b_1, a_2, b_2, a_3, b_3$, $T = 10^{m_2}$, $U = 10^{m_3}$, $Q = B T + M$, $C_0 = A T + 10 N$, $e = v_2(B)$, $f = v_2(M)$, $g = v_2(b)$, $d_2 = v_2(Q)$, and let $Q_0, C$ be the $\lbrace 2, 5 \rbrace$-free parts of $Q, b$.

Suppose $b$ uniquely dominates the $2$-adic depth and $g > d_2$. By [A2-G04](#a2-g04), $H$ and $y_3 = (q/b)a$ are odd and $v_2(\beta) = g$. Define

$$
\delta = v_2(H - y_3) = m_3 + d_2 - g, \qquad \frac{Q U}{b} = 2^{\delta} \rho, \qquad \rho \equiv \frac{Q_0}{C} \pmod{4}
$$

(since odd powers of $5$ are $1 \pmod{4}$). Set $\sigma = v_2(y_1^2 + y_2^2)$. We claim that if $\rho \equiv 1 \pmod{4}$, then $\sigma = 3$:
- When $\delta = 1$, set $V = q/b$ ($2$-adic unit). The word identity gives $(\beta/b)(H + y_3) = V U C_0 + 2 V a(1 + \rho)$. Since $m_3 + 1 \ge 3$ and $1 + \rho \equiv 2 \pmod{4}$, the first term has valuation at least $3$ and the second exact valuation $2$, giving $v_2(H + y_3) = 2$, so $\sigma = 1 + 2 = 3$.
- When $\delta = 2$, $v_2(H + y_3) = 1$, giving $\sigma = 2 + 1 = 3$.
- If $\delta \ge 3$, put $K = (H - y_3)/2^{\delta}$. The minus-gap equation gives $(\beta/b)K = V U C_0 / 2^{\delta} - V \rho a$. Here $v_2(V U C_0 / 2^{\delta}) \ge g - d_2 + 1 \ge 2$, forcing $K y_3 \equiv -\rho \pmod{4}$. Yet $(y_1^2 + y_2^2) / 2^{\delta+1} = K(y_3 + 2^{\delta-1} K)$ is a $2$-adic odd unit equal to a sum of two integer squares divided by $2^{\delta+1}$, hence $\equiv 1 \pmod{4}$, forcing $\rho \equiv 3 \pmod{4}$, a contradiction.

Now $\sigma = 3$ forces both prefix sphere coordinates to have exact valuation $1$ (sums of two squares of unequal valuation have even total valuation). Thus $g - e + v_2(A) = g - f + v_2(N) = 1$. Since tail dominance forbids $g = e$ and $g = f$, we get $g = e + 1 = f + 1$ with $A, N$ odd, hence $d_2 = f$ and $\delta = m_3 - 1 \le 2$, forcing $m_3 \le 3$.

---

### Overly $5$-Adically Deep Second Denominators

Write $n = m_2$, $m = m_3$, and $F = v_5(M) = n + L$ with $L \ge 1$. Then $M < 10^n$ implies $2^{n - f} > 5^L$, so $n - f \ge 3$. Consequently $d_2 = f$ and $b_2$ cannot dominate $2$-adically. Letting $M_0$ be the $\lbrace 2, 5 \rbrace$-free part of $M$,

$$
Q_0 = B \cdot 2^{n - f} + M_0 \cdot 5^L \equiv M_0 \pmod{4}.
$$

- If $b$ is even and $M_0 \equiv C \pmod{4}$, then $\rho \equiv 1 \pmod{4}$ in the preceding argument gives $m \le 3$. By [A2-G05](#a2-g05), $v_5(b) > F > n$, and the $m_2 \in \lbrace 2, 3, 4 \rbrace$ certificates give $n \ge 5$, forcing $b \ge 5^{n+2} > 10^3$, impossible.
- If $b$ is odd, [A2-G02](#a2-g02) gives $B = 1$, $f = 0$, and $m \le 6$. Write $J = v_5(b) = F + E$ with $E \ge 1$. Here $v_5(Q) = n$ and $v_5(C_0) = 1$, so the $5$-adic minus-gap has valuation $m + n - J = m - L - E$, while $v_5(y_1^2 + y_2^2) = 2 E$ (as $5 \nmid N$). If $m - L - E = 0$, then $J = m + n$, and $b < 10^m$ forces $5^n < 2^m$, contradicting $n \ge 5, m \le 6$. If $m - L - E > 0$, then $5 \nmid (H + y_3)$ forces $m - L - E = 2 E$, i.e., $m = 3 E + L \le 6$, forcing $E = 1$ and $L \in \lbrace 1, 2, 3 \rbrace$. Yet $b \ge 5^J = 5^{n + L + 1} \ge 5^{L + 6} > 10^{3 + L} = 10^m$, impossible.

---

### Overly $2$-Adically Deep Second Denominators and the Smooth Subdomain

Now suppose $f = n + e + L$ with $L \ge 2$. Then $F < n$ and $Q_0 = 5^{n - F} + 2^L M_0 \equiv 1 \pmod{4}$. If $b_2$ dominates $2$-adically, [A2-G05](#a2-g05) already forces $C \equiv 3 \pmod{4}$. If $b$ dominates $2$-adically, then $g > f > d_2 = n + e$, and [C05](common.md#c05) modulo $8$ requires $g - f \ge 2$, giving $\sigma = 2(g - f) \ge 4$; this forbids $C \equiv 1 \pmod{4}$, which would imply $\rho \equiv 1 \pmod{4}$ and hence $\sigma = 3$.

Finally, specialize to $M_0 = 1$ ($\lbrace 2, 5 \rbrace$-smooth $b_2$) and $C \equiv 1 \pmod{4}$. If $f \le n + e$ and $F \le n$, then $b_2 \mid B \cdot 10^n$, excluded by [A2-G12](a2-special-denominators.md#a2-g12). The two overly deep regimes above are excluded, leaving only the boundary $f = n + e + 1$. On that boundary $M / T = 2^{e+1} / 5^{n - F}$. Since $1/10 \le M/T < 2/5$ when $B = 1$ ($e = 0$), no integer power $5^{n - F}$ yields $2 / 5^{n - F} \in [1/10, 2/5)$. When $B = 2$ ($e = 1$), $1/10 \le M/T < 37/200$ permits only $n - F = 2$, i.e., $M = 16 \cdot 10^{n-2}$, which is closed unconditionally by [A2-G14](a2-special-denominators.md#a2-g14). $\square$
