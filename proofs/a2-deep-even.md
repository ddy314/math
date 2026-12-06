# A2 深度偶尾局部几何与素数提升

本文归纳普通 A2 中尚未关闭的深度偶尾（deep-even）通道——即 $b_1=2,\ a_1 \in \{5,7,9,11,13\}$ 且第二分母二进主导——的局部几何、高度塌缩与素数提升边界。

## 1. Deep-Even 通道、三五进支与惯性多余素数

设定 $b_1=2$、$b_2=2^{m_2+m_3+t}u$（$t \ge 3$）、$b_3=2^{m_2+1}\delta_3 c$（$\delta_3=5^J$），$Q_0 = 5^{m_2} + 2^{m_3+t-1}u$，以及纯五次幂尾商 $L = 5^\lambda > 3\cdot 2^{m_2+1}$。

- **二进 Hensel 锁**：$t = 1 + v_2(5^{m_2+\lambda} + c)$，强迫 $c \equiv 3 \pmod 4$。
- **源分解与三条五进通道**：记 $\sigma_5 = v_5(u)$，由 [a2-reduction.md](a2-reduction.md) 的共同支持规则，将 $c$ 唯一分解为互素两项 $c = c_Q c_u$，其中 $p \mid c_u \implies p \equiv 1 \pmod 4$（从而 $c_Q \equiv 3 \pmod 4$），且 $Q_0 = 5^{\sigma_5} c_Q q_Q$、$u = 5^{\sigma_5} c_u \rho$、$E_5 = \lambda + \sigma_5$。五进结构按 $\sigma_5$ 与 $\lambda$ 分为三通道：
  1. **I 型**（$\sigma_5 > 0$）：$m_3 = \frac{3}{2}E_5$；
  2. **II 型（反射支）**：$\sigma_5 = 0,\ \lambda < m_3 \le \frac{3}{2}\lambda$，余深度 $\nu_5 = 3\lambda - 2m_3$；
  3. **III 型（平衡支）**：$\sigma_5 = 0,\ \lambda = m_3$。
- **奇平方差与惯性多余素数**：在正整数配置 $\mathcal A^2 - Z^2 = 5^\lambda Q_0 \mathcal N_0 (5^\lambda Q_0 + 2c)$（$\mathcal N_0 = (a_1 b_2/2)^2 + a_2^2$）与高斯矩形 $L_0+iM_0 = (U_5 + 10i H_s)(a_2 + i C_0)$ 中，前提判别式 $\Delta_{\rm pref} = A_0^2 + C_0^2 - P^2 \equiv 7 \pmod 8$（对 $a_1 \in \{9,11,13\}$ 严格为正），且 $\gcd(q_Q f, E_1) = \gcd(q_Q f, \Delta_{\rm pref})$。因 $E_1 \equiv 3 \pmod 4$，必出现奇次幂的多余惰性素数 $p \equiv 3 \pmod 4$，分三类产生：
  1. **分母前缀类**：$p \mid q_Q f$；
  2. **源（source）类**：$p \mid \mathfrak n$，被压缩为 **$2h:h$ 双 Hensel 接触**：
     $$v_p(\Phi(x,z)) = 2h,\qquad v_p(\Psi_{a_1}(y,z)) \ge h \qquad (z = b_2/w),$$
     其中 $\Phi(x,z) = (99x-4)z - 2x - 4$、$\Psi_{a_1}(y,z) = 400 a_1 (z+1)^2 - y(99z-2)^2$；
  3. **自发角多余素数**：$p \nmid \mathfrak n q_Q f \mathcal N_0$。

## 2. 实相位窗、端点 $(9,2)$ 与 $q/f$-高度塌缩

**实相位与乘法窗**：无尺度比满足 $\frac{n}{\Sigma} = \frac{x\Phi(x,z)}{(x+2)(z(x+2)+2x)} < \frac{x(99x-4)}{(x+2)^2}$ 与 $\frac{J}{A} = \frac{25ax^2-y}{5x(a+y)}$，对 $a_1 \in \{5,7,9,11,13\}$ 给出核心相关的角上界（$T/A < \frac{3}{8}, \frac{31}{100}, \frac{13}{50}, \frac{21}{100}, \frac{1}{6}$）以及乘法窗口：

$$\eta_a < \frac{f c_-^2 X}{q c_+^2 Y} < 1, \qquad \eta_a = \frac{5}{11},\ \frac{69}{131},\ \frac{37}{63},\ \frac{79}{121},\ \frac{5}{7} \quad (a_1=5,7,9,11,13).$$

结合 $\vartheta = 5^E q/f > 10^{11}/(10^{11}+1)$ 将 7 个有限缺陷状态 $(a_1,k)$ 中的 4 个大幅收紧，例如对 $(a_1,k)=(9,2)$ 得 $R/D > 247/250$，对 $(11,3)$ 得 $R/D > 103/125$。

**端点 $(a_1,k)=(9,2)$ 与中线排除**：强制 $1/10 < x < 2/19$、$249/250 < y < 1$、$0 < C = D-R < \frac{3}{250}D$ 且 $C \mid F(j)$（$C\theta \equiv U A_j \pmod{2^m c_u}$）。记 $M=m_2,\ m=m_3$，高/低 $m$ 二分为：
- $m > 6M/11 \implies u_0 / K_\rho < 1/304$；
- $m \le 6M/11 \implies \sigma_5 = 0$ 且 $3M/7 < \lambda \le m$，迫使 $v_5(\mathcal N_0) > 6M/77$（反射支 $> 15M/77$，平衡支 $\ge m > 3M/7$）且 $\mathfrak L_0 = 2^{2t-1} u_0^2 > 1000 C$。
- **中线 $M=2m$ 反射支已关闭**：$\rho^2$ 无法进入高 2 因子（$v_2 = 2t-3$）——$d \ge 3$ 超出 $G < 1212/125$ 上界，$d = 1,2$ 均落空离散 $k_h$ 阿基米德槽。

**$q/f$-高度塌缩**：在拼接既约分数 $\alpha/\beta = W_q / S$（$\gcd(W_q, S)=1$，$\omega=\gcd(\alpha,\beta)$，$W_q = H_0/c_u$）中，由结式消元得到：
- 若 $p \mid W_q$ 且 $p \mid \mathscr L_{23}$，则 $2K-9 \equiv 0 \pmod p$；
- 通用 $q$-载体（$p \ne 11,23$）满足 $p \nmid c_Q W_q$（$q$-载体与高度交集仅为 $p=23$）；
- **$f$-载体与高度交集塌缩为 $301 \equiv 0 \pmod p \implies p \in \{7, 43\}$**，且满足一阶 Hensel 横截性：
  $$\min\{v_p(\widehat{\mathcal T}_2),\ v_p(f),\ v_p(W_q)\} = 1.$$
- 总体奇偶约束：$W_q / 3^\delta \equiv 1 \pmod 4$（其中 $\delta=1 \iff Z \equiv 1 \pmod 4$），故非 3 的奇惰性载体在 $W_q$ 中总重数为偶。

## 3. 实际减向四阶递推、$p_C$ 边界与 Fixed-3 / Shared-7

**减向四阶与 terminal gate**：取实际减向参数 $F = U(J_0 - J)$、$L = (R_0 - R)/K^2$（$U = 2K-9$），消元展开（令 $F = K^2 s Y,\ L = s(X+Y)$）给出真实四阶齐次形式：

$$\mathcal H_4 = 26[27(X+Y)]^4 - [55Y]^4.$$

由此得到严格的终端二次特征条件 **$(26/p) = +1$**（对 $p \equiv 3 \pmod 4$ 等价于 $(-26/p) = -1$）。在实 parent 箱（$0 \le 1/K, \zeta/K \le 1/1000,\ 0 \le X/Y \le 1/23$）上，Bernstein 正性同时给出 $\mathcal H_1 < 0,\ \mathcal H_2 < 0,\ \mathcal H_3 > 0$。

**外例外素数 $p_C$ 饱和边界与 $p_*$ 删除**：在 `Q4 / r=3`（$p_C = 24303427940647$）处，四对象的公共深度恰为 $t_C = 1$（第二层 lift 失败，且 $\mathcal H_4(\chi_{\rm geom}, 1) \not\equiv 0 \pmod{p_C}$）。从而不允许严格下块过深 $v_{p_C}(M) > 4h$，唯一可行的更深循环是**精确三重饱和** $\rho = \sigma = \tau = h$（此时 $v_{p_C}(N_3) = 4h$ 为偶数，不贡献奇偶支付）。旧候选共享外素数 $p_*$ 已被加法锁 $\Phi_0(2) = \Phi_0(4) = 0$ 与 $18K-55=0$ 交集（只剩 $13, 1350049 \equiv 1 \pmod 4$）严格删除。

**Fixed-3 真实深度 8/12 与接触八槽**：基于实际球面/平面 $P_3(K,\zeta,\vartheta)$：
- 在 $a_2$-浅层（且 $3 \nmid f$）精确深度为 **$v_3(\mathscr N_{63}^{(3)}) = 8$**；在全部 $a_3$-浅层（含更深中央层，$81 \mid Y_d$ 且 125 个单项式在模 27 下塌缩为 $9t^2x^3$）精确深度恒为 **$12$**（与 $3\mid f$ 无关）。
- 在 $a_2$-浅层 $f$-接触（$3\mid f$）中，$e_3 = v_3(k_h) \in \{1,3\}$ 强迫方向选择子满足 $\sigma\varepsilon = -1$（$e_3=1 \implies \varepsilon=+1$ 正槽，$e_3=3 \implies \varepsilon=-1$ 负槽）。这直接消灭 $\eta=1$ 接触，并把 $\eta=2$ 正 $e_3=1$ 压为 **8 个正槽**：$d=1$ 处 $(7,219),(31,51),(511,3),(523,3),(527,3),(539,3)$ 及 $d=2$ 处 $(103,3),(107,3)$。

**Shared-7 与局部无限 Hensel 提升（非障碍证明）**：对源余量 $\mathscr A_3 = Ug\omega - Kc_u$，其共同饱和交集极其受限：$\gcd(\mathscr A_3,\widehat{\mathcal T}_2,\mathscr L_{23},qf)\mid 11$、$\gcd(\mathscr A_3,q,G_\Delta)\mid 43\cdot 109$、$\gcd(\mathscr A_3,f,G_\Delta)\mid 7$、$\gcd(\mathscr A_3,W_q,G_\Delta)\mid 7\cdot 12569471$（仅 $p=7$ 可承担外余因子）。在 $\eta=2$ 上 shared-7 仅剩 $(31,51)$ 与 $(527,3)$（$m \equiv 2,5 \pmod 6$；经 $c_u$ CRT 与区间筛选分别清至 $m \ge 68, 80$），且由 $\mathcal L Q_E + R_E = \mathcal E - c_u T$（$1 < a_3/T < 251/250$）对给定 $(m,c_u,g)$ 唯一恢复 $(a_2,a_3)$。然而，**7-adic 源方程（在 $m \equiv 14 \pmod{21}$ 上产生 $v_7(N_3)=3$）与 3-adic 源方程（Jacobian 行列式 $\equiv -1 \pmod 3$）均允许无限保持奇深度的局部 Hensel 提升**。因此局部 3/7-adic 算术不能排除这两条剩余通道，必须联合真实十进制位数窗与全局除数/球面约束。

---

<a id="a2-05"></a>
### A2-05　实际减向四阶 transport 与 terminal character

**状态：已严格完成。** 实际 F=U(J0−J)、L=(R0−R)/K²；strict terminal 条件 (26/p)=+1。

校验脚本：[quartic_transport.py](../checks/a2/quartic_transport.py)。

采用真实四次多项式

```math
\Phi(J,R)=J(J+2\zeta)(K-J)^2-R(J+\zeta)^2,\quad U=2K-9,
```

```math
R_0=K^2-(18+4\zeta)K+18\zeta+55,\quad
J_0=\frac{K^2-64K\zeta-576K+288\zeta+1296}{16U}.
```

原 source 平面给 `Phi(J,R)=0`，实际正 parent 定义为

```math
F=U(J_0-J),\qquad L=(R_0-R)/K^2.
```

为完整写出 Euclidean 项，令

```math
\begin{aligned}
L_K&=K^2-576K+1296,\quad A_0=5K^2+144K-324,\\
B_2&=381K^4-78048K^3-277520K^2+2392704K-3074112,\\
B_1&=189K^4-126720K^3+132784K^2+1359360K-2218752,\\
B_0&=63K^4-54432K^3+136672K^2+239616K-539136,\\
E_{63}&=98304U^3A_0\zeta^3-1024U^2B_2\zeta^2
 +32UL_KB_1\zeta-L_K^2B_0.
\end{aligned}
```

把 `r=1/K,u=zeta/K` 代入，`Q(r,u,v)` 是多项式
`r^8 E63(1/r,u/r)` 除以 `55r²+18(u−1)r+1−4u−v` 的 Euclidean 商。
使用 `v=R0/K²−L`，定义

```math
\begin{aligned}
E_{\rm proj}&=\frac{65536U^4}{K^8}
 \{\Phi(J_0,R_0)-\Phi(J_0-F/U,R_0-K^2L)\},\\
M&=E_{\rm proj}-Q(1/K,\zeta/K,R_0/K^2-L)L.
\end{aligned}
```

这是完整定义；不把近似点与真实点交换后沿加向 transport。
`M` 总次数为四，全部 `(F,L)` 次数对恰为
`(1,0),(0,1),(2,0),(1,1),(0,2),(3,0),(2,1),(0,3),(4,0),(0,4)`。
令 `F=K²sY,L=s(X+Y)`，按 `s` 次数取 `Hrat_j`。各层的分母和 content 为

| j | 分母 | numerator content |
|---|---|---|
| 1 | `5^7 11^7 K^6` | 64 |
| 2 | `5^5 11^6 K^4` | 256 |
| 3 | `5^5 11^5 K^2` | 8192 |
| 4 | `5^4 11^4` | 65536 |

去掉这些显式分母与正 content 后定义整数多项式 `H_j`。这一定义同时
固定下面 fixed-3 计算中的 `H2,H3`，不会在另一文件里更换符号。
四阶层精确为

```math
\boxed{\mathcal H_4=26[27(X+Y)]^4-[55Y]^4.}
```

当 inert `p` 不在清分母的 bad support、两原 parent 的共同深度为 `h`，
前三层均饱和且实际 terminal 层深度严格超过 `4h` 时，去 content 后
`H4=0 mod p`。严格 terminal sector 的 `Y` 与 `27(X+Y)` 为单位，故

```math
26=\left(\frac{55Y}{27(X+Y)}\right)^4\pmod p.
```

因此必须 `(26/p)=+1`。`p=3 mod4` 时非零四次幂集合与平方集合相同，
所以在这些非退化假设下这是精确的 character gate。该条件作为严格 terminal 扇区的精确二次特征闸门使用。

每一层若未达到下一饱和阈值，就由该层的非零初项决定深度；若达到阈值，
才移入下一层。次数四保证递推在第四层停止，但 terminal 的额外 cancellation
深度仍可变化。所有层都是同一个 `M` 的展开，不能各算一个独立 parent。

在实际 parent box `0≤1/K≤1/1000,0≤zeta/K≤1/1000,0≤X/Y≤1/23`，
有界矩形上的 Bernstein 系数逐项给 `H1<0,H2<0,H3>0`；三阶的最小
Bernstein 系数为 `77742383923>0`。清分母的上下界使四阶 remainder
不足以改变所需实数符号。这里的计算是有限个有理系数对整个矩形的证明，
有限组有理系数对整个有界矩形给出严格不等式。

物理二进类型 `X` 为奇数、`v2(Y)=m+t−1` 时，三阶唯一浅项是
`−8800610472 X³ zeta²`，其系数为 `−2³3⁸·107·1567`。
逐项比较斜率后，正 primitive 的 `N3=3 mod4`；四阶唯一浅项是
`2·3^12·13 X⁴`，同样解析给物理 positive primitive 的 orientation。
此范围不能推广到任意两个 odd parents。完整系数表与逐项比较由 [quartic_transport.py](../checks/a2/quartic_transport.py) 独立核对。

<a id="a2-06"></a>
