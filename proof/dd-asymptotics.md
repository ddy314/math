# DD 渐近排除与联合计数

[证明目录](../PROOF.md)

<a id="dd-06"></a>
### DD-06　共享预算下 canonical large gap 的渐近排除

**状态：已严格完成。** canonical t2=1，delta≤1/2 的无界序列最终 a<d0v；非有效，没有绝对 cutoff。

依赖：[DD-05](dd-results.md#dd-05)、[DD-B01](dd-canonical.md#dd-b01)

核对：`dd-gap-crt`

<a id="dd-06-detail-src-0174-721-1"></a>
#### 记号与命题

本节保留 `a` 为正整数 gap quotient，另用

```math
\alpha:=\log_{10}2,\qquad\beta:=1-\alpha,\qquad
A:=\frac{2(1+2\alpha)}3,\qquad
\lambda:=\frac{2+\alpha}{1+2\alpha},
```

```math
M_*:=\frac3A,\qquad c_*:=2+3\lambda,
\qquad \mu:=M_*-\frac mS,\qquad
\delta:=c_*-\frac nS.
```

Canonical `G=gamma V`、`(V,10)=1` 给

```math
\boxed{\Gamma:=\frac{\log_{10}\gamma}{S}
=\alpha G_2+\beta G_5+R.}
\tag{10.1}
```

这里 `G_2=v_2(G)/S`、`G_5=v_5(G)/S`、
`R=log_10(core_10(gamma))/S`；`Q_2,N_2,Q_5,N_5` 与
normalized Schmidt slack `sigma_S` 均沿上述 corrected quantitative-defect
文件定义，`sigma_S>=-o(1)`，其它 defects 非负。

令

```math
K_*:=c_*+1-2M_*
=\frac92-M_*
=1.691116422381968\ldots.
\tag{10.2}
```

则整个现行 one-channel neighborhood 有 quantitative gap location

```math
\boxed{
\frac1S\log_{10}\frac{a}{d_0v}
\le-K_*+\frac52\delta+o(1).}
\tag{Canonical-small-gap-location}
```

特别地 `delta<=1/2` 时右端至多
`-0.441116422381968...+o(1)`。所以该 neighborhood 中
**不存在 `a>=d_0v` 的无界 DD 序列**；任何满足这些假设的无界序列，最终都
落在 `0<a<d_0v`，并由 `(Gap-CRT-lock)` 得到 `a=rho_a`。

<a id="dd-06-detail-src-0174-721-2"></a>
#### 共享预算对 `3 Gamma - 2 mu` 的控制

未粗化 short-head estimate 为

```math
\frac{m_1}{S}
\le\frac\delta2
-\left(1-\frac\beta3\right)\mu
-\frac\beta3Q_5+\frac\beta3G_5
-\frac\beta6N_5+\frac R2+o(1).
\tag{10.3}
```

Two-adic reader给 `alpha G_2<=m_1/S+alpha Q_2+o(1)`。与 `(10.1)`
联立：

```math
\Gamma\le\frac\delta2
-\left(1-\frac\beta3\right)\mu
+\alpha Q_2-\frac\beta3Q_5
+\frac{4\beta}3G_5-\frac\beta6N_5
+\frac32R+o(1).
\tag{10.4}
```

因此

```math
3\Gamma-2\mu+\delta
\le\frac52\delta-(5-\beta)\mu
+3\alpha Q_2-\beta Q_5+4\beta G_5
-\frac\beta2N_5+\frac92R+o(1).
\tag{10.5}
```

使用**同一份** corrected Schmidt identity

```math
A\mu=\sigma_S+2\alpha Q_2+\alpha N_2
+\frac\beta3(2Q_5+4G_5+N_5)+2R+o(1),
\tag{10.6}
```

并写 `C:=(5-beta)/A=(4+alpha)/A`，得到

```math
\begin{aligned}
3\Gamma-2\mu+\delta
\le{}&\frac52\delta-C\sigma_S
+\alpha(3-2C)Q_2-\alpha C N_2\\
&-\beta\left(1+\frac{2C}3\right)Q_5
+\beta\left(4-\frac{4C}3\right)G_5\\
&-\beta\left(\frac12+\frac C3\right)N_5
+\left(\frac92-2C\right)R+o(1).
\end{aligned}
\tag{10.7}
```

因为 `alpha<2/3`（等价于 `2^3<10^2`），有 `C>3`。所以所有显示的
correction coefficients 都严格为负；`sigma_S>=-o(1)` 的误差仍可吸收进
`o(1)`。故

```math
\boxed{3\Gamma-2\mu+\delta\le\frac52\delta+o(1).}
\tag{Gamma-mu-shared-budget}
```

这一步没有把 common scale、prefix-common depth 或任何 local prime重复记账。

<a id="dd-06-detail-src-0174-721-3"></a>
#### exact small factor给 quantitative location

不先假设 large-gap。由 `(4.3)` 和 `g_*/v>=1`：

```math
F_-\ge L(u+2v)a
=\frac{a}{d_0v}\,uv(u+2v)
>\frac{a}{d_0v}\,Q^2v^3,
\tag{10.8}
```

最后一步使用 `u>Qv`。又 `Q>=10^{S-1}`、`G>=10^{S-2}`、
`v=G/gamma`，所以

```math
\frac1S\log_{10}\frac{a}{d_0v}
<\frac{\log_{10}F_-}{S}-5+3\Gamma+o(1).
\tag{10.9}
```

沿 d-dominant canonical sequence，前述 small-factor Archimedean upper 为

```math
\frac{\log_{10}F_-}{S}
\le4+2\frac mS-\frac nS+o(1).
\tag{10.10}
```

代入 `m/S=M_*-mu`、`n/S=c_*-delta`，再用
`(Gamma-mu-shared-budget)`，即得 `(Canonical-small-gap-location)`。

作为仅依赖 large-gap 假设的写法，`a>=d_0v` 会强迫

```math
\delta\ge\frac{2K_*}5-o(1)
=0.676446568952787\ldots-o(1),
```

与当前 `delta<=1/2` 有固定正余量。此 threshold 是联立不等式的必要条件，
不是把 one-channel 输入的作用域扩展到 `delta>1/2`。

<a id="dd-06-detail-src-0174-721-4"></a>
#### 更窄邻域中的两个单独 ordinary readers

本节还给出一个不增加 height payer 的位置推论。因为 `d_0|Q`、`v|G`，
且 `Q,G<10^S`，将 `(Canonical-small-gap-location)` 分别乘回 `d_0` 与 `v`
的 height可得

```math
\boxed{
\max\left\{
\frac1S\log_{10}\frac av,
\frac1S\log_{10}\frac a{d_0}
\right\}
\le-U_*+\frac52\delta+o(1),}
\qquad U_*:=K_*-1=0.691116422381968\ldots.
\tag{Separate-gap-reader-window}
```

因此对任意 fixed

```math
0\le\delta_0<\frac{2U_*}5
=0.276446568952787\ldots,
```

`delta<=delta_0` 的上述 canonical sequence最终满足

```math
\boxed{0<a<\min(d_0,v).}
\tag{Separate-ordinary-gap-locks}
```

此时两个 coprime reader各自都升级成普通整数重构：

```math
\boxed{
a=[\omega c_3A_{12}10^d]_{d_0}
=[-a_3c_3L^{-1}]_v,}
\tag{Separate-ordinary-gap-readers}
```

`[x]_M` 表示 `[0,M)` 中的 least residue。特别地这些 moduli 最终都大于
`1`，两个 residues都必须非零并彼此相等。

这是同一 location estimate的推论，不能把两个 least-residue equality
再当两份 independent lower height。`D0-parent` 与 `V-parent` 消去 `H_0`
只回到既有 exact determinant equation：

```math
\boxed{
c_3\bigl(v\omega A_{12}10^d-d_0a_3\bigr)=(u+v)a.}
\tag{Gap-reader-elimination}
```

因此，仅反复消去这两个 parents 不会产生新的 independent global
obstruction；仍须利用没有包含在该 exact source-gap normalization 中的
full-concat / chosen-orientation 兼容性，才能排除 ordinary-success 支。

<a id="dd-06-detail-src-0174-721-5"></a>
#### 核对与严格边界

机械核对命令：

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

脚本以 symbolic substitution核对 `(10.5)--(10.7)`，以整数幂比较核对
`1/4<alpha<2/3`，并输出 threshold 和 uniform margin；这只是 exact algebra /
常数核对。无界排除来自本节的完整推导及输入定理，不来自有限枚举。

由于 corrected Schmidt 输入含非有效 `o(1)`，本节没有提供可计算的绝对
`S` 上界，没有排除剩余有限例外，也没有排除 small-gap ordinary CRT
representative。一般 DD 的 large-gap dichotomy、ordinary circular-lock
成功支与 DD 全局空性仍须另行处理。

---


来源：`SRC-0174:721–960`。原文保全，当前论证以本节为准。

<a id="dd-07"></a>
### DD-07　unique-five-tail、第二分母至多两位的无界排除

**状态：已严格完成。** b3=5,5∤b1b2,1≤m2≤2,n3≥2；不覆盖 m2≥3 或五进 prefix。

依赖：[DD-05](dd-results.md#dd-05)、[C08](common.md#c08)

核对：`dd-gap-crt`

<a id="dd-07-detail-src-0174-961-1"></a>
#### 一位第三分母的 general source 归约

**状态：已严格完成（公开 necessary denominator condition；在 DD 中完整
关闭 `m_3=1,v>1`，保留 `v=1` 普通 source族）。** 本节允许前两分母和
全部分子位数无界，不使用 canonical、`t_2=1` 或 frozen top-DD。第一项
论证对三个分支统一成立，`n_3>=1` 即可。设 `1<=b_3<=9`，前缀 word 为
`Q=b_1 10^{m_2}+b_2`。原始 source ratio 给

```math
\frac uv=\frac{10Q}{b_3}\quad((u,v)=1),
\qquad
\boxed{v=\frac{b_3}{(10Q,b_3)}\le9.}
\tag{Single-digit-tail-source-denominator}
```

若 `2|v`，写 `e_3=v_2(b_3)>1+v_2(Q)`。原 word denominator
`D=10Q+b_3` 的二进 depth 是 `1+v_2(Q)<e_3`。但
[core.md §27.7](dd-model.md#dd-01) 的整数 sphere
要求最大分母二进 depth `E_2` 唯一，因而 `v_2(R)=-E_2<=-e_3`。
原 word ratio 则给 `v_2(R)>=-v_2(D)>-e_3`，矛盾。又因一位 `b_3`
的 five-depth 至多为一，`5` 不能整除 `v`。

余下任何 `v` 的素因子只能是 `p=3,7`，均为 Gaussian inert prime。
写 `e_i=v_p(b_i)`、`s=v_p(Q)`。因 `p|v`，有 `e_3>s`，故
`v_p(D)=s`。若 `e_1=e_2`，则 `s>=e_1=e_2`，第三分母独占最大值；
若 `e_1!=e_2`，则 `s=min(e_1,e_2)`，最高 depth只能由较大前缀与
第三分母中的一个或两个取得。两坐标同为最高时，其 leading unit
squares不能相消，因为 `-1` 在 `F_p` 中不是平方。因此在所有情况下
sphere均给

```math
v_p(R)=-\max(e_1,e_2,e_3)<-s,
```

与 word ratio的 `v_p(R)>=-v_p(D)=-s` 矛盾。这已排除 `v` 的全部
可能素因子，故

```math
\boxed{m_3=1\Longrightarrow b_3\mid10Q,\qquad v=1.}
\tag{Single-digit-tail-v-one}
```

这是跨分支的 necessary denominator condition，不是某个完整分支的
空性。特别地，在 DD normalization `u/v=kappa/G` 中还给 `gamma=G`。
这里是无界 state 排除，并非有限 prime enumeration 的经验结论：只有
`b_3<=9` 的素支持是有限的，prefix depths 与全部 word lengths均任意。
沿用 §1 的剥离定义可逐项恢复

```math
\omega=(10,b_3),\quad L=10/\omega,\quad
\tau=q=b_3/\omega,\quad d_0=Q/\tau,\quad u=LQ/\tau.
\tag{Single-digit-tail-reduced-source-dictionary}
```

其中 `q` 是 §1 的 reduced source quotient，不是 `q_lcm`。
`(L,tau)=1` 且 `tau|Q`；这一字典不能与 canonical `q_src/xi` 默认混用。
此时 `v`-residue 变为平凡模一条件，仍需处理 ordinary `d_0` / full-word
compatibility；没有由此增加第二份 source height。

<a id="dd-07-detail-src-0174-961-2"></a>
#### `b_3=5` 的 unique-five-tail unit 约束

**状态：已严格完成（必要条件，不是整个 `b_3=5` 子支空性）。** 进一步
假设 `5` 不整除 `b_1b_2`。因第三分母奇，core §27.7 已直接要求
`b_1,b_2` 均奇；不能再把这一二进 parent算成新排除。令
`q_lcm=5c_3`，其中 `c_3` 为 five-unit。原 word 与 integer sphere给

```math
H=\frac{c_3\mathscr A}{2Q+1},\qquad
H^2-y_3^2=y_1^2+y_2^2\equiv0\pmod{25},\qquad
y_3=c_3a_3.
```

第三分母独占 five-depth一，sphere要求 `v_5(R)=-1`。Reducedness使
`mathscr A=a_3 mod5` 为 unit，故 `2Q+1` 也必须是 five-unit。模五
sphere与原 word强迫 `(2Q+1)^2=1 mod5`；因 `Q=b_2!=0 mod5`，只剩

```math
Q\equiv4\pmod5,\qquad H\equiv-y_3\pmod5.
```

所以 `H-y_3` 为 five-unit，`H+y_3` 被 `25` 整除。DD 中 `n_3>=2`，
有 `mathscr A=a_3 mod25`，于是

```math
0\equiv(2Q+1)(H+y_3)
\equiv2c_3(Q+1)a_3\pmod{25}.
```

因 `2c_3a_3` 为 unit，得到

```math
\boxed{Q\equiv24\pmod{25},\qquad b_1,b_2\text{ 均奇}.}
\tag{Single-digit-five-tail-unit-necessary-state}
```

若 `m_2>=2`，这要求 `b_2=49 mod50`；若 `m_2=1`，则必须
`b_2=9,b_1=9 mod10`。这个 negative five-sheet在更高精度仍可兼容。
本节不宣称允许剩余类为空，不把该 unit condition收费为 independent
height budget。§27.7.3 的完整一位三分母证书是更小 denominator 域上的
另一结论，不能替代这里一般前缀分母的剩余证明。

<a id="dd-07-detail-src-0174-961-3"></a>
#### unique-five-tail 且第二分母至多两位的完整 DD state 关闭

**状态：已严格完成（无界 state 为空，无原候选有限枚举）。** 假设

```math
\boxed{b_3=5,\quad5\nmid b_1b_2,\quad1\le m_2\le2,\quad n_3>1.}
\tag{Unique-five-tail-one-digit-second-domain}
```

第一分母与全部分子位数均无界，不使用 canonical 或 frozen top-DD。
由 §11.1，两个 prefix denominators奇且 `Q=24 mod25`，故
`Q=49 mod50`。先设 `m_2=1`。因 `Q=10b_1+b_2`、`b_2` 一位，只剩

```math
b_2=9,\qquad b_1\equiv9\pmod{10},\qquad D=100b_1+95.
```

若 `3|b_1`，第三分母为三进 unit，前两最高三进 denominator depth
由一个或两个坐标取得。`3` inert使其 unit squares不能抵消，sphere
要求 `v_3(R)<0`。但 `D=100b_1+95` 是三进 unit，word要求
`v_3(R)>=0`，矛盾。因此 `(b_1,45)=1`。

对每个 `p^e||b_1`，其它两分母均为 `p`-unit，第一分数独占最高
denominator depth；sphere给 `v_p(R)=-e`，故原 word给 `p^e|D`。
合并所有 prime powers得 `b_1|D`，从而 `b_1|95`。排除五进 support后
只有 `b_1=1,19`，再由 `b_1=9 mod10` 只留 `19`。

最后 `(b_1,b_2,b_3)=(19,9,5)` 时 `D=1995` 的三进 depth为一，第二
分数独占三进 depth二。Sphere要求 `v_3(R)=-2`，word却给
`v_3(R)>=-1`，矛盾，关闭一位第二分母。

再设 `m_2=2`。必要 `b_2=49 mod50` 只留 `b_2=49,99`。

1. **`b_2=49`。** 若 `7|b_1`，前两最高七进 depth由一个或两个坐标
   取得，inert unit squares不能抵消；但 `D=1000b_1+495` 在七进为
   unit，矛盾。因此 `(b_1,245)=1`，逐 prime power unique maximum
   再给 `b_1|D`、`b_1|495`，five-unit使 `b_1|99`。
   `b_2` 独占七进 depth二，word必须 `D=0 mod49`，即
   `20b_1+5=0 mod49`，要求 `b_1=12 mod49`。`99` 的 positive divisors
   `1,3,9,11,33,99` 均不满足，矛盾。
2. **`b_2=99`。** 若 `3` 或 `11` 整除 `b_1`，原 denominator
   `D=1000b_1+995` 分别为该 inert prime的 unit，而 sphere的最高
   depth由一个或两个 prefix坐标取得，仍矛盾。因此 `(b_1,495)=1`。
   再由 unique maximum得 `b_1|995`，five-unit只留 `1,199`。
   `b_2` 独占三进 depth二，word要求 `D=0 mod9`，即 `b_1+5=0 mod9`。
   两个允许值均为 `1 mod9`，矛盾。

因此整个 `(Unique-five-tail-one-digit-second-domain)` 为空。本节只枚举
必要 denominator values / divisors，没有有限枚举 original numerators；
第一分母与分子长度的无界覆盖由上述父式承担。允许 `5|b_1b_2` 或
`m_2>=3` 的其它五进一位尾状态仍待证。

机械核对继续使用 §10.5 的专用脚本；新增部分遍历小样本只核对 source
dictionary 和 `mod5/mod25` unit projection，无界覆盖由以上赋值及
整除推导承担。

---


来源：`SRC-0174:961–1123`。原文保全，当前论证以本节为准。

<a id="dd-08"></a>
### DD-08　denominator entropy 与非循环 joint count

**状态：已严格完成。** fixed delta0<1/2；保留短 suffix 的线性 entropy，条件唯一性不串成 joint 唯一。

依赖：[DD-05](dd-results.md#dd-05)、[DD-B01](dd-canonical.md#dd-b01)、[DD-B02](dd-canonical.md#dd-b02)

核对：`dd-denominator-entropy`、`dd-numerator-count`、`dd-global-sparsity`、`dd-gap-reconstruction`

<a id="dd-08-detail-src-0151-51-1"></a>
#### 记号与 slope window

令

```math
a:=\log_{10}2,
\qquad
\lambda:=\frac{2+a}{1+2a}
=1.436294525872677\ldots,
```

```math
c_*:=2+3\lambda
=6.308883577618031\ldots.
```

对单个 candidate 写

```math
\delta':=c_*-\frac nS\ge0.
```

为便于做统一计数，固定一个常数 `delta_0`，考虑 terminal window

```math
\boxed{0\le\delta'\le\delta_0.}
\tag{1.1}
```

下文所有 `o(S)` 对 fixed `delta_0` 一致理解。

Schmidt/Farey slack 为 `sigma_S`，rough overlap height 为

```math
R:=\frac1S\log_{10}\gamma_0,
\qquad
\gamma=2^{\mathfrak g}5^{g_5}\gamma_0,
\qquad
(\gamma_0,10)=1.
```

quantitative defect theorem 给

```math
\boxed{
\delta'
\ge
\lambda\sigma_S
+(2\lambda-1)R
+\text{其它非负 charged terms}
-o(1).}
\tag{1.2}

```
并且

```math
2\lambda-1
=1.872589051745354\ldots
>\lambda.
\tag{1.3}

```
因此立即有

```math
\boxed{
\sigma_S+R
\le\frac{\delta'}{\lambda}+o(1)
\le\frac{\delta_0}{\lambda}+o(1).}
\tag{Shared-entropy-budget}

```
其中

```math
\boxed{
\frac1\lambda
=\frac{1+2a}{2+a}
=0.696236030971719\ldots.}
\tag{1.4}

```
---

<a id="dd-08-detail-src-0151-51-2"></a>
#### Farey side 只支付 `sigma_S S`

canonical S-unit equation为

```math
\boxed{2^HZ-5^TU=V,}
\tag{2.1}

```
且

```math
(U,Z)=1.
```

`dd-corrected-schmidt-farey-slack-2026-08-22.md` 已证明

```math
\left|\frac ZU-\frac{5^T}{2^H}\right|
=
\frac{10^{\sigma_SS+o(S)}}{U^2}.
\tag{2.2}

```
因此在 fixed smooth/exponent fiber 中，Farey separation 给 projective rational candidates

```math
\boxed{
N_{UZ}
\le10^{\sigma_SS+o(S)}.}
\tag{2.3}

```
这里保留 candidate-specific `sigma_S`，而不先粗化成 `delta_0/lambda`。

`H,T` 以及 terminal 中所有 digit lengths / valuation exponents 都是 `O(S)` 的非负整数；固定有限个这类坐标只产生

```math
S^{O(1)}=10^{o(S)}
```

个 combinatorial/exponent fibers。若 `sigma_S` 在 window 内移动，可按宽 `1/S` 的区间分层；层数仍为 `S^{O(1)}`，不会改变正线性 exponent。

所以 Farey/projective side 的全部正线性 counting cost 就是

```math
\boxed{\sigma_SS.}
\tag{2.4}

```
---

<a id="dd-08-detail-src-0151-51-3"></a>
#### `gamma` 的 candidate entropy 只有 rough part `R S`

写

```math
\boxed{
\gamma=2^{\mathfrak g}5^{g_5}\gamma_0.}
\tag{3.1}

```
对 fixed `S,delta_0`，terminal normalized valuation bounds保证

```math
\mathfrak g,g_5=O(S).
```

所以 smooth exponents `(mathfrak g,g_5)` 只有 `S^{O(1)}` 种。

固定一个 `R`-layer 后，

```math
1\le\gamma_0\le10^{RS+o(S)},
```

故最粗的整数计数已经给

```math
\boxed{
N_{\gamma}
\le10^{RS+o(S)}.}
\tag{3.2}

```
特别地，不应使用

```math
10^{(\log\gamma) }
```

去枚举 `gamma`：其中 `2^{mathfrak g}` 与 `5^{g_5}` 的巨大数值高度来自两个指数坐标，而不是指数多种独立整数选择。

---

<a id="dd-08-detail-src-0151-51-4"></a>
#### 固定 `V,gamma` 后 denominator factorization 只有 `10^{o(S)}` 种

quantitative one-channel decomposition给 exact

```math
\boxed{V=v_1v_2,}
\tag{4.1}

```
其中

```math
v_1\mid b_1,
\qquad
v_2\mid b_2.
```

又 canonical denominator product 为

```math
\boxed{G=b_1b_2=\gamma V.}
\tag{4.2}

```
定义整数

```math
t_1:=b_1/v_1,
\qquad
t_2:=b_2/v_2.
```

由 `(4.1)--(4.2)` exact 地得到

```math
\boxed{t_1t_2=\gamma.}
\tag{4.3}

```
因此固定 `V,gamma` 后，所有可能的 `(b_1,b_2)` 都来自

```math
v_1v_2=V,
\qquad
t_1t_2=\gamma,
```

再令

```math
\boxed{b_1=v_1t_1,
\qquad b_2=v_2t_2.}
\tag{4.4}

ordered factor assignments 的数目至多

```
```math
\tau(V)\tau(\gamma).
```

terminal heights 给

```math
\log V,\log\gamma=O(S).
```

由标准 divisor bound

```math
\log\tau(N)=O\left(\frac{\log N}{\log\log N}\right)
=o(S)
\qquad(N\le10^{O(S)}),
```

所以统一有

```math
\boxed{
\tau(V)\tau(\gamma)=10^{o(S)}.}
\tag{4.5}

```
这一步同时吸收了：

- small/large channel 的 prime assignment；
- `b_2/v_2` 的 cofactor freedom；
- `b_1/v_1` 的 cofactor freedom。

它们不再各自支付 `O(delta S)` 的 raw interval entropy。

---

<a id="dd-08-detail-src-0151-51-5"></a>
#### 其余 denominator/source data 随后被 exact reconstruction 固定

固定 digit lengths，特别是 `m_2` 后，prefix concat 为

```math
\boxed{Q=b_1 10^{m_2}+b_2.}
\tag{5.1}

canonical phase又有

```
```math
\boxed{Q=Uq.}
\tag{5.2}

```
所以固定 `(U,b_1,b_2,m_2)` 后：

- 若 `U` 不整除 `Q`，该 factor assignment 不合法；
- 若整除，则
```math
  \boxed{q=Q/U}
```
  唯一。

同时

```math
\boxed{B=\frac{10^m}{2\cdot5^T}}
\tag{5.3}

```
由 `(m,T)` 唯一，而 exact third-denominator factorization

```math
\boxed{b_3=BVq}
\tag{5.4}

```
进一步唯一恢复 `b_3`。

因此在 fixed combinatorial/exponent fiber 中：

1. Farey candidate `(U,Z)` 决定
```math
   V=2^HZ-5^TU;
```
2. `gamma_0` 与 smooth exponents决定 `gamma`；
3. `(V,gamma)` 只有 `10^{o(S)}` 个 factor assignments；
4. 每个 assignment 之后 `b_1,b_2,Q,q,B,b_3` 全部由 exact formulas 决定或被 integrality/digit-length test 淘汰。

所以 denominator/S-unit data 本身没有其它 positive-linear candidate entropy。

---

<a id="dd-08-detail-src-0151-51-6"></a>
#### denominator / S-unit family 的总 entropy bound

由 §§2--5，在一个 fixed `(sigma_S,R)` layer 内：

```math
N_{\rm den/SU}
\le
10^{(\sigma_S+R)S+o(S)}.
\tag{6.1}

```
再用 `(Shared-entropy-budget)`：

```math
\boxed{
N_{\rm den/SU}(S;\delta_0)
\le
10^{(\delta_0/\lambda)S+o(S)}.}
\tag{Den-SU-entropy}

```
数值即

```math
\boxed{
N_{\rm den/SU}(S;\delta_0)
\le
10^{0.696236030972\,\delta_0 S+o(S)}.}
\tag{6.2}

```
这比逐项把 `gamma`、`v_1`、`b_2/v_2` 的 raw height 都当成独立 entropy 的估计严格更强；关键改进来自 **smooth valuation coordinates 只按指数枚举** 与 **factor assignment 只花 divisor entropy**。

---


<a id="dd-08-detail-src-0140-61-1"></a>
#### constants 与现有 exact periods

令

```math
a:=\log_{10}2,
\qquad b:=1-a,
```

```math
A:=\frac{2(1+2a)}3,
\qquad
\lambda:=\frac{2+a}{1+2a},
```

```math
U_*:=0.691116422381969\ldots,
\qquad
z_*:=1-U_*=0.308883577618031\ldots.
```

固定

```math
\delta:=c_*-\frac nS,
\qquad
\mu:=M_*-\frac mS.
```

`dd-corrected-carry-u-pairmax-crt-2026-08-22.md` 已严格证明：固定 denominator/S-unit data 与 `(R_0,g_0,a_2)` 后，`A_12` 同时满足

```math
A_{12}\equiv\rho_U\pmod U,
\qquad
A_{12}\equiv\rho_V\pmod{v_2},
```

并且

```math
\boxed{(U,v_2)=1.}
```

所以 exact combined period 为

```math
\boxed{M_{UV}=Uv_2.}
\tag{1.1}
```

另一方面 `d_3`-dominant digit simplex 给

```math
\boxed{0<A_{12}<10^{S+2}.}
\tag{1.2}
```

因此只要能够证明

```math
Uv_2>10^{S+2},
```

fixed fiber 中 `A_12` 就至多一个。

---

<a id="dd-08-detail-src-0140-61-2"></a>
#### `Uv_2` 的未粗化 shared-defect lower

`dd-corrected-common-scale-ray-sharp-2026-09-06.md` 已记录

```math
\boxed{
\frac{\log U}{S}-U_*
=
\frac{2b}{3}\mu
-aG_2
-\frac{2b}{3}Q_5
-\frac b3G_5
-\frac b3N_5
-R+o(1),}
\tag{2.1}
```

以及

```math
\boxed{
\frac{\log V}{S}
=1-aG_2-bG_5-R+o(1).}
\tag{2.2}
```

因为

```math
V=v_1v_2,
\qquad
v_1\mid b_1,
\qquad
b_1<10^{m_1},
```

有

```math
\boxed{
\frac{\log v_2}{S}
\ge
\frac{\log V}{S}-\frac{m_1}{S}-o(1).}
\tag{2.3}
```

同一 sharp ledger 还给

```math
\boxed{
\begin{aligned}
\frac{m_1}{S}
\le{}&\frac\delta2
-\left(1-\frac b3\right)\mu
-\frac b3Q_5
+\frac b3G_5\\
&-\frac b6N_5
+\frac R2+o(1),
\end{aligned}}
\tag{m1-sharp}
```

以及

```math
\boxed{
aG_2\le\frac{m_1}{S}+aQ_2+o(1).}
\tag{G2-via-m1}
```

由 `(2.1)--(2.3)`：

```math
\frac{\log(Uv_2)}S-(1+U_*)
\ge
\left(\frac{\log U}{S}-U_*\right)
+\left(\frac{\log V}{S}-1\right)
-\frac{m_1}{S}-o(1).
\tag{2.4}
```

第一次代入 `(m1-sharp)`，再用 `(G2-via-m1)` 处理式中 `-2aG_2`，并第二次代入同一个 `(m1-sharp)`，精确整理得到

```math
\boxed{
\begin{aligned}
\frac{\log(Uv_2)}S-(1+U_*)
\ge{}&-\frac32\delta
+\left(3-\frac b3\right)\mu
-2aQ_2\\
&+\frac b3Q_5
-\frac{7b}{3}G_5
+\frac b6N_5
-\frac72R-o(1).
\end{aligned}}
\tag{Uv2-prebudget}
```

这一步正是旧 `carry-U × pair-max` theorem 中缺失的 sharper reuse：旧证明使用了已经粗化的 `G_2` upper，因此让 `G_5,R` 再次支付了一整份额外 defect。

---

<a id="dd-08-detail-src-0140-61-3"></a>
#### exact `mu` budget 后所有 correction 都非负

继续使用现行 exact normalized identity

```math
\boxed{
A\mu
=\sigma_S
+2aQ_2+aN_2
+\frac b3(2Q_5+4G_5+N_5)
+2R+o(1).}
\tag{Mu-budget}
```

定义

```math
\boxed{
\eta:=\frac{3-b/3}{A}
=\frac{8+a}{2(1+2a)}
=2.590736314681693\ldots.}
\tag{3.1}
```

将 `(Mu-budget)` 代入 `(Uv2-prebudget)`：

```math
\boxed{
\begin{aligned}
\frac{\log(Uv_2)}S
\ge{}&1+U_*-\frac32\delta
+\eta\sigma_S\\
&+2a(\eta-1)Q_2
+a\eta N_2\\
&+\frac{b(2\eta+1)}3Q_5
+\frac{b(4\eta-7)}3G_5\\
&+\frac{b(2\eta+1)}6N_5
+\left(2\eta-\frac72\right)R
-o(1).
\end{aligned}}
\tag{Uv2-sharp-full}
```

因为

```math
\eta>\frac74,
```

所有显示 correction coefficients 都严格为正。因此得到 universal lower：

```math
\boxed{
\frac{\log_{10}(Uv_2)}S
\ge1+U_*-\frac32\delta-o(1).}
\tag{Uv2-sharp}
```

这与  direct source-quotient lock 中出现的 `3/2` loss 来自同一个 shared-defect cancellation，但这里作用于不同的 exact period `Uv_2`。

---

<a id="dd-08-detail-src-0140-61-4"></a>
#### `A_12` uniqueness threshold 扩展到 `0.460744...`

由 `(1.2)` 与 `(Uv2-sharp)`，若

```math
U_*-\frac32\delta>0,
```

则 sufficiently large `S` 上

```math
Uv_2>10^{S+2}.
```

定义

```math
\boxed{
\delta_{UV}^{\sharp}
:=\frac{2U_*}{3}
=0.460744281587979\ldots.}
\tag{4.1}
```

于是

```math
\boxed{
\delta<\delta_{UV}^{\sharp}
\Longrightarrow
\#\{A_{12}\mid R_0,g_0,a_2,\text{fixed denominator/S-unit}\}
\le1.}
\tag{A12-sharp-unique}
```

carry 再唯一恢复 `a_3`；固定 `(n_2,a_2)` 后 `A_12` 也唯一恢复 `a_1`。

旧 threshold

```math
0.238062349248111\ldots
```

因此被严格替换为

```math
0.460744281587979\ldots.
```

---

<a id="dd-08-detail-src-0140-61-5"></a>
#### fixed gap fiber 的 short suffix 在整个 one-channel neighborhood 内唯一

 sharp one-channel lower 为

```math
\boxed{
\frac{\log v_2}{S}\ge1-\delta-o(1).}
\tag{5.1}
```

而 digit polarization 给

```math
\boxed{
\frac{n_2}{S}
\le\kappa_{\rm dig}\delta+o(1),
\qquad
\kappa_{\rm dig}:=\frac{2+a}{3}
=0.767009998554660\ldots.}
\tag{5.2}
```

pair-max short-suffix theorem只在 fixed primitive gap `(R_0,g_0)` 与
orientation `Omega` 下证明

```math
a_2\equiv\rho_{2,\Omega}(R_0/g_0)\pmod{v_2}.
```

若

```math
1-\delta>\kappa_{\rm dig}\delta,
```

则 `v_2>10^{n_2}>a_2`，故每个 fixed gap/orientation fiber至多一个 `a_2`。

对应 threshold 为

```math
\boxed{
\delta<\delta_{a_2}^{\sharp}
:=\frac1{1+\kappa_{\rm dig}}
=0.565927754125872\ldots.}
\tag{5.3}
```

现行 quantitative one-channel theorem 只使用 `delta<=1/2`。因此在它的整个严格内部 `delta<1/2`：

```math
\boxed{
\#\{a_2\mid\Omega,R_0,g_0,\text{fixed denominator/S-unit}\}\le1.}
\tag{a2-global-one-channel}
```

orientation 数量仍只有

```math
2^{\omega(v_2)}=10^{o(S)}.
```

---

<a id="dd-08-detail-src-0140-61-6"></a>
#### gap fraction 在整个 `delta<1/2` one-channel neighborhood 内唯一

已有 gap rational reconstruction 对 fixed denominator/S-unit、orientation `Omega` 与 `a_2` 给

```math
\boxed{
v_2\mid
\Delta_{\rm gap}
:=R_0g_0'-R_0'g_0,}
\tag{6.1}
```

且若两个 reduced fractions不同，则

```math
\boxed{
0<|\Delta_{\rm gap}|
\le10^{\delta S+o(S)}.}
\tag{6.2}
```

利用新的 `(5.1)`，只要

```math
1-\delta>\delta,
```

就有 sufficiently large `S`：

```math
v_2>|\Delta_{\rm gap}|,
```

与 `(6.1)` 对非零 determinant 的整除矛盾。

所以

```math
\boxed{
\delta<\frac12
\Longrightarrow
\#\{(R_0,g_0)\mid\Omega,a_2,\text{fixed denominator/S-unit}\}
\le1.}
\tag{Gap-global-one-channel}
```

旧 gap threshold

```math
0.299845580176277\ldots
```

因此不再是当前 sharp one-channel proof tree 的有效 barrier。

---


<a id="dd-08-detail-src-0140-494-1"></a>
#### 修复：先枚举真正未固定的 `a_2`

固定 denominator/S-unit data、全部 digit lengths及 selected Gaussian
orientations。直接枚举

```math
10^{n_2-1}\le a_2<10^{n_2},
```

至多 `10^{n_2}` 个 integers。对每个 `a_2`，§6 使用的实际 reader是

```math
K_\Omega R_0\equiv a_2c_2g_0\pmod{v_2},
\qquad K_\Omega=2F\iota_\Omega c_3,
\qquad(K_\Omega,v_2)=1.
```

`K_Omega,c_2,v_2` 只依赖已固定的 denominator/S-unit/orientation data；
这里没有固定或引用 `a_1,A_12`。共同 height bound
`P_gap+R<=delta+o(1)` 与 `log_10 v_2/S>=1-delta-o(1)`，严格在 fixed
`delta_0<1/2` 时使该 `a_2` 对应的 reduced gap fraction至多一个。

随后固定该 fraction，使用
[`两-channel period`](../RESEARCH.md#dd-retired)（原始记录 SRC-0143）

```math
P_{\rm 2sh}=Uv_1^2v_2,
\qquad
\frac{\log_{10}P_{\rm 2sh}}S
\ge1+U_*-\delta-o(1),
```

使 `A_12` 至多一个，carry与 prefix splitting随后恢复 `a_3,a_1`。

两 channels的全部 orientation choices最多 `2^{omega(V)}`。因为
`V|G<10^S`，若 `k=omega(V)`，则 `k!<=V`，所以
`k=O(S/log S)`，即 `2^{omega(V)}=10^{o(S)}`。全部 digit / valuation
indices为 `O(S)`，其有限个坐标的选择数为 `S^{O(1)}=10^{o(S)}`。

所以安全的 fixed-denominator bound是

```math
\boxed{
N_{\rm num}(S;\delta)
\le10^{n_2+o(S)}
\le10^{\kappa_{\rm dig}\delta S+o(S)},
\quad \kappa_{\rm dig}=\frac{2+\log_{10}2}{3},
\quad \delta\le\delta_0<\frac12.}
\tag{Noncircular-numerator-bound}
```

范围更正和撤回记录见 [研究审计](../RESEARCH.md#dd-retired)。

---


<a id="dd-08-detail-src-0153-19-1"></a>
#### 真实枚举顺序与范围

令

```math
\alpha:=\log_{10}2,\qquad\beta:=1-\alpha,\qquad
A:=\frac{2(1+2\alpha)}3,\qquad
\lambda:=\frac{2+\alpha}{1+2\alpha},
```

```math
M_*:=\frac3A,\qquad c_*:=2+3\lambda,\qquad
\delta:=c_*-\frac nS,\qquad \mu:=M_*-\frac mS.
```

固定任意 `0<=delta_0<1/2`，考虑 `0<=delta<=delta_0` 的 corrected canonical
candidates。全部 digit lengths和 normalized valuation/slack layers均只有
`S^{O(1)}` 个 combinatorial choices，吸收进 `10^{o(S)}`。

对每个 denominator/S-unit candidate，枚举两-channel Gaussian orientations，
然后直接枚举实际未固定的 `a_2`：

```math
10^{n_2-1}\le a_2<10^{n_2}.
```

Orientation choices至多 `2^{omega(V)}=10^{o(S)}`，因为 `V|G<10^S`。
对每个 fixed `a_2` 与 orientation，reader

```math
2\cdot5^T\iota_\Omega c_3R_0
\equiv a_2c_2g_0\pmod{v_2}
```

不含 `A_12,a_1`，且所有 coefficient由 denominator/S-unit data固定。
Gap Farey determinant的 height至多 `delta S+o(S)`，而
`log_10 v_2/S>=1-delta-o(1)`；因此 `delta<=delta_0<1/2` 时 reduced
`R_0/g_0` 至多一个。

随后 fixed `a_2+gap+两-channel orientations` 的 exact period为

```math
\boxed{P_{\rm 2sh}=Uv_1^2v_2,\qquad
\frac{\log_{10}P_{\rm 2sh}}S\ge1+U_*-\delta-o(1),}
```

其中 `U_*=0.691116422381969...>1/2`。于是 eventually
`P_2sh>10^{S+2}>A_12`，所以 `A_12` 至多一个，carry / prefix splitting
恢复 `a_3,a_1`。

故 **安全的 fixed-denominator bound** 是

```math
\boxed{N_{\rm num}\le10^{n_2+o(S)}.}
\tag{Direct-suffix-enumeration}
```

这仍允许 positive-linear numerator entropy；后续 global proof必须把
`n_2/S` 保留在联合预算中，不能先删成 `o(1)`。

---

<a id="dd-08-detail-src-0153-19-2"></a>
#### denominator entropy与 short-suffix height的未粗化联合式

Denominator-only Farey / rough-core / divisor-assignment proof保持有效。
Common-scale ray的 sharp refinement给每个 `(sigma_S,R)` layer

```math
\boxed{N_{\rm den/SU}\le10^{(\sigma_S+R/2)S+o(S)}.}
\tag{Denominator-scale-entropy}
```

这里 fixed phase/factor split 后 denominator movement仅沿
`gamma=ell^2 bar_gamma` 的 common scale，因此 rough `ell` 的计数只花
`R/2`，不是 `R`。这一步不使用 numerator joint collapse。

Short suffix的未粗化 height与 short denominator同样受 digit polarization
控制。由 `s_1=max(s_1,s_2)`、`n_1>=s_1+1`、`n_1+n_2<=S+2`，有
`n_2/S<=1-s_1/S+o(1)`。保留 digit theorem的 full correction，得到

```math
\boxed{
\frac{n_2}{S}
\le\frac\delta2-\left(1-\frac\beta3\right)\mu
-\frac\beta3Q_5+\frac\beta3G_5
-\frac\beta6N_5+\frac R2+o(1).}
\tag{Suffix-sharp}
```

由 `(Direct-suffix-enumeration)` 与 `(Denominator-scale-entropy)`，需要
控制的是联合 exponent

```math
E:=\sigma_S+\frac R2+\frac{n_2}{S}.
```

代入 `(Suffix-sharp)`：

```math
E\le\frac\delta2+\sigma_S+R
-\left(1-\frac\beta3\right)\mu
-\frac\beta3Q_5+\frac\beta3G_5
-\frac\beta6N_5+o(1).
\tag{Joint-entropy-prebudget}
```

不能分别把 denominator与 suffix各自的最坏 height加起来；二者使用同一份
Schmidt/digit defect budget。

---

<a id="dd-08-detail-src-0153-19-3"></a>
#### exact `Mu-budget` 后所有 rough/valuation corrections为负

使用

```math
A\mu=\sigma_S+2\alpha Q_2+\alpha N_2
+\frac\beta3(2Q_5+4G_5+N_5)+2R+o(1).
\tag{Mu-budget}
```

关键 exact coefficient identity为

```math
\frac{1-\beta/3}{A}=\frac\lambda2.
```

因此 `(Joint-entropy-prebudget)` 精确变成

```math
\boxed{
\begin{aligned}
E\le{}&\frac\delta2+\left(1-\frac\lambda2\right)\sigma_S
-\alpha\lambda Q_2-\frac{\alpha\lambda}2N_2\\
&-\frac{\beta(1+\lambda)}3Q_5
+\frac{\beta(1-2\lambda)}3G_5\\
&-\frac{\beta(1+\lambda)}6N_5
+(1-\lambda)R+o(1).
\end{aligned}}
\tag{Joint-entropy-shared-budget}
```

`1<lambda<2`，所以除 `sigma_S` 外，所有 correction coefficients严格为负。
Quantitative defect给

```math
\lambda\sigma_S\le\delta+o(1).
```

故

```math
\boxed{
E\le\frac\delta2+
\left(1-\frac\lambda2\right)\frac\delta\lambda+o(1)
=\frac\delta\lambda+o(1).}
\tag{Joint-entropy-bound}
```

这是 global count的非循环修复；未把 gap/suffix同源唯一性当独立 payer。

---

<a id="dd-08-detail-src-0153-19-4"></a>
#### 修复后的 global candidate count

对 fixed `delta_0<1/2`，逐 `O(1/S)`-width normalized layers应用上节，再
汇总 polynomial many layers，得到

```math
\boxed{
N_{\rm term}(S;\delta_0)
\le10^{(\delta_0/\lambda)S+o(S)},
\qquad 0\le\delta_0<\frac12.}
\tag{Terminal-sparsity-noncircular}
```

数值 coefficient仍是

```math
\boxed{\lambda^{-1}=0.696236030971719\ldots.}
```

旧 positive-width global exponent被恢复，作用域从
`delta_0<0.460744281587979...` 扩至现行 one-channel的整个严格内部。
不同之处是 surviving fixed-denominator numerators仍允许
`10^{n_2+o(S)}` 个；其 entropy在全局与 denominator entropy共用同一预算，
并没有单独消失。

当 `delta->0` 时，上述安全 numerator和 global bounds都仍给
`10^{o(S)}` 的 equality-scale sparsity。该结论不提供 deterministic
location obstruction、strict slope gap或 effective absolute height bound。

---


来源：`SRC-0151:51–391`；`SRC-0140:61–463`；`SRC-0140:494–551`；`SRC-0153:19–212`。原文保全，当前论证以本节为准。

<a id="dd-09"></a>
### DD-09　ordinary full-word 与 selected sheets 的依赖边界

**状态：已严格完成。** full-concat 恰被原 source-gap determinant 吸收；norm 不自动供新 payer。

依赖：[DD-05](dd-results.md#dd-05)、[DD-08](#dd-08)

核对：`dd-numerator-count`

<a id="dd-09-detail-src-0143-137-1"></a>
#### 统一两个 gap 记号

令 `F=5^T`，并把 canonical source 写成 `q_src`，以区别一般 gcd-normal
reduced source `q_red`。有

```math
u=2FU,\qquad v=V=v_1v_2,\qquad Q=Uq_{\rm src},
\qquad B=\frac{10^m}{2F}.
```

由于 `(U,2FV)=1`，写

```math
\xi:=(2F,q_{\rm src})
```

即得到 exact dictionary

```math
\boxed{
d_0=U\xi,\qquad L=\frac{2F}{\xi},\qquad
q_{\rm red}=\frac{q_{\rm src}}\xi,\qquad
\omega=B\xi,\qquad v=V.}
\tag{Gap-chart-dictionary}
```

注意 `xi` 只含 `2,5`；这里不把它与旧 overlap notation中的 `eta`
混同。`c_i=q_lcm/b_i`，sphere gap为

```math
H_{\rm sph}-y_3=La.
```

旧 primitive gap fraction的定义于是精确等于

```math
\boxed{
\frac{R_0}{g_0}
=\frac{H_{\rm sph}-y_3}{2Fc_3}
=\frac{a}{\xi c_3}.}
\tag{Ordinary-primitive-gap-dictionary}
```

因此令 `h_a=(a,xi c_3)`，则

```math
\boxed{R_0=a/h_a,\qquad g_0=\xi c_3/h_a.}
\tag{Reduced-gap-dictionary}
```

本轮 `a` 的 exponentially small ordinary window约束这个原有 fraction；
它没有引入第二个独立 gap variable。

<a id="dd-09-detail-src-0143-137-2"></a>
#### original full-concat equation恰被 exact gap determinant吸收

完整 decimal words为

```math
\mathsf A=A_{12}10^n+a_3,\qquad
\mathsf B=Q10^m+b_3,
\qquad d=n-m.
```

在 `y_3=a_3c_3`、`b_3=omega tau`、`10^m=omega L` 与
`H_sph-y_3=La` 已建立后，original equality

```math
q_{\rm lcm}\mathsf A=H_{\rm sph}\mathsf B
```

**等价于**

```math
\boxed{q_{\rm lcm}A_{12}10^d-QH_{\rm sph}=\tau a.}
\tag{Full-word-gap-equivalence}
```

两方向都只是乘除 `10^m`：右侧乘 `10^m` 等于
`b_3 La=b_3H_sph-q_lcm a_3`。再代入 gcd-normal data与
`H_sph=VH_0`，便得到原先的两个 parents

```math
\omega c_3 A_{12}10^d=a+d_0H_0,
\qquad VH_0=a_3c_3+La.
```

消去 `H_0` 并代入 `(Gap-chart-dictionary)` 与
`(Ordinary-primitive-gap-dictionary)`，恰恢复 exact carry

```math
\boxed{
Ua_3=BV10^d A_{12}-\Sigma\frac{R_0}{g_0},
\qquad\Sigma=2FU+V.}
\tag{Full-word-carry-dictionary}
```

所以把 ordinary `a` 再代回完整 word 的**代数 equality**，不会产生一个尚未
被 determinant/carry吸收的新 parent。剩余 original constraints是各块实际的
digit intervals、reducedness和 sphere/orientation compatibility；不能把
`(Full-word-gap-equivalence)` 作为第二份 height lower。

<a id="dd-09-detail-src-0143-137-3"></a>
#### 两个 selected Gaussian sheets及其实际 effective periods

对 `i=1,2`，general moving-core sphere theorem给 chosen Gaussian products

```math
N(\Pi_i)=v_i,\qquad \Pi_i^2\mid y_i+i y_3.
\tag{Two-selected-sheets}
```

这里 Gaussian imaginary unit与下标 `i` 区分理解。逐 `p^h||v_i`，equivalent
reader是某个 selected Hensel root `iota_{i,p}`，满足

```math
\iota_{i,p}^2\equiv-1\pmod{p^{2h}},\qquad
c_i a_i+\iota_{i,p}c_3a_3\equiv0\pmod{p^{2h}}.
\tag{Two-sheet-local-readers}
```

这些 target primes均 `p∤10 U c_i c_3 g_0`。将 carry代入，得到 W-free
full-prefix expression

```math
\boxed{
g_0Uc_i a_i
+\iota_{i,p}c_3
\bigl(g_0BV10^dA_{12}-\Sigma R_0\bigr)
\equiv0\pmod{p^{2h}}.}
\tag{Two-sheet-full-prefix}
```

它区分 chosen sheets，但仍属于原 sphere/orientation parent加上 exact carry；
不是一个独立于 sphere的第二 orientation parent。

不过该式可以安全加强**条件重构 period**。固定 denominator/S-unit data、
全部 digit lengths、`a_2`、primitive fraction `(R_0,g_0)`，以及两个 channels
上的 selected Hensel roots。若同一 fiber有两个 candidates，记
`Delta A=A_12'-A_12`。Carry先给

```math
U\Delta a_3=BV10^d\Delta A,\qquad U\mid\Delta A.
\tag{Two-sheet-carry-difference}
```

对 `p^h||v_2`，`a_2` fixed，故 selected sheet相减给

```math
p^{2h}\mid c_3\Delta a_3.
```

使用 `(Two-sheet-carry-difference)` 与 `v_p(V)=h`，得到
`p^h|Delta A`，即原来的 `v_2` period。

对 `p^h||v_1`，因为 `a_1=(A_12-a_2)/10^{n_2}`，相减并乘
`U10^{n_2}` 得

```math
\boxed{
\left(Uc_1+\iota_{1,p}c_3BV10^{d+n_2}\right)\Delta A
\equiv0\pmod{p^{2h}}.}
\tag{First-sheet-unit-coefficient}
```

括号第一项是 p-unit，第二项被 `p^h` 整除，所以整个 coefficient是
p-unit。因此 `p^{2h}|Delta A`，聚合得到

```math
\boxed{v_1^2\mid\Delta A.}
\tag{First-sheet-square-period}
```

`U,v_1,v_2` 两两互素，故这一明写条件的 fiber具有 exact joint period

```math
\boxed{P_{\rm 2sh}:=Uv_1^2v_2=UVv_1\mid\Delta A.}
\tag{Two-sheet-conditional-period}
```

由 common-scale sharp theorem的 `log_10(UV)/S>=1+U_*-delta-o(1)`，
有

```math
\frac{\log_{10}P_{\rm 2sh}}S
\ge1+U_*-\delta-o(1).
```

因为 `U_*=0.691116...>1/2`，整个 fixed `delta_0<1/2` neighborhood中，
eventually `P_2sh>10^{S+2}`。而 `0<A_12<10^{S+2}`，故 fixed
`a_2+gap+two-sheet orientations` 的 `A_12` 至多一个，carry随后唯一恢复
`a_3`。这是 conditional uniqueness，不能自行消除未固定的 `a_2/gap` 联合族。

<a id="dd-09-detail-src-0143-137-4"></a>
#### 机械核对与下一目标

对应 algebra / prime-power / conditional-uniqueness 核对已加入

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

计算只核对字典、full-word equivalence、unit-coefficient depth以及计数修复的
bookkeeping，不承担无界 coverage。下一需要解决的具体对象仍是满足真实
digit intervals的 **joint ordinary gap/suffix/orientation family**；反复对
`(Two-sheet-full-prefix)` 与 raw sphere line作 resultant只会消去同源参数。

<a id="dd-09-detail-src-0143-137-5"></a>
#### denominator-only norm 的实际 selected-sheet 投影

**严格状态：已严格完成（局部 exact projection / 非独立 payer 审计）。**
[`global-framework.md §10.2`](common.md#c06)
从 original full-word plane 与 sphere 得到 denominator-only Gaussian norm。
这里记录其真实 chosen-sheet 接口，不能将一个 norm 条件自动视作第二个
全 `V` orientation endpoint。

写 `n=n_3,m=m_3,d=n-m`，并定义原 decimal coefficients

```math
t_1=b_1 10^{n_2+n},\qquad t_2=b_2 10^n,\qquad t_3=b_3,
\qquad D=Q10^m+b_3.
```

令 `s=H+y_3>0`，则该 Gaussian integer 为

```math
G_{\rm dec}=(D+t_3)(y_1+i y_2)-(t_1+i t_2)s,
\qquad N(G_{\rm dec})=\Delta_{\rm dec}s^2,
\quad \Delta_{\rm dec}=\sum_jt_j^2-D^2.
\tag{Decimal-norm-carrier}
```

它同时是 [core.md §51](common.md#c09) denominator-only circle 的整系数表达；
其中 sphere 与 original coefficient plane 仍是同两个 parents。其 inert-prime
norm obstruction 是有效必要条件，但并未产生一份新的 Archimedean height
预算，尤其不能重新收费 §§1--3 的 sphere-paid depths。

对 `p^h||v_2`，使用
[`pair-max scale quotient`](../RESEARCH.md#dd-orientation)（原始记录 SRC-0141）
的 exact low-baseline `r_p=v_p(q_src)`；令

```math
\ell_2=\prod_{p^h\Vert v_2}p^{r_p},\qquad
b_j^{(2)}=b_j/\ell_2,
\qquad (t_j^{(2)},D^{(2)},G_{\rm dec}^{(2)})
=(t_j,D,G_{\rm dec})/\ell_2.
\tag{Decimal-second-sheet-strip}
```

这是保留原 decimal weights 的 integer scale quotient，ghost coordinates
`H,y_j` 不变。每个 target prime 上

```math
v_p(b_1^{(2)})=0,\qquad
v_p(b_2^{(2)})=v_p(b_3^{(2)})=h,
\quad p^h\mid H,y_1,\quad p\nmid y_2y_3.
```

若 selected `pi^h` 属于 `Pi_2`，则 `pi^{2h}|y_2+i y_3`。所以
`iy_2=y_3 mod pi^{2h}`；在 conjugate sheet 上则
`iy_2=-y_3 mod bar(pi)^{2h}`。代入 `(Decimal-norm-carrier)` 得到

```math
\boxed{G_{\rm dec}^{(2)}\equiv(D^{(2)}-t_1^{(2)})y_3\pmod{\pi^h},}
\quad
\boxed{G_{\rm dec}^{(2)}\equiv-(D^{(2)}+t_1^{(2)})y_3\pmod{\bar\pi^h}.}
\tag{Decimal-second-sheet-projection}
```

令 `k_{12}=n_2+n-m_2-m=s_2+d>0`。因

```math
D^{(2)}\equiv b_1^{(2)}10^{m_2+m}\pmod{p^h},\qquad
t_1^{(2)}=b_1^{(2)}10^{m_2+m}10^{k_{12}},
```

且 `b_1^(2),10,y_3` 均为 p-units，上两式具有 **exact truncated depths**

```math
\boxed{\min\{v_\pi(G_{\rm dec}^{(2)}),h\}
=\min\{v_p(10^{k_{12}}-1),h\},}
\quad
\boxed{\min\{v_{\bar\pi}(G_{\rm dec}^{(2)}),h\}
=\min\{v_p(10^{k_{12}}+1),h\}.}
\tag{Decimal-second-sheet-depths}
```

第一 channel 同理，但应明确剥离的是其自己的 low baseline。对
`p^h||v_1`，pair-max factorization 给

```math
v_p(b_1)=v_p(b_3)=r_p+h,\qquad v_p(b_2)=r_p.
```

令 `ell_1=prod_{p^h||v_1}p^{r_p}` 并定义相同的 `(1)` quotient。这时
`p^h|H,y_2,t_1^(1),t_3^(1)`，且 `b_2^(1),y_1,y_3` 为 p-units。
chosen `pi^{2h}|y_1+i y_3` 于是给

```math
\boxed{G_{\rm dec}^{(1)}\equiv-i(D^{(1)}+t_2^{(1)})y_3\pmod{\pi^h},}
\quad
\boxed{G_{\rm dec}^{(1)}\equiv i(D^{(1)}-t_2^{(1)})y_3\pmod{\bar\pi^h}.}
\tag{Decimal-first-sheet-projection}
```

使用 `D^(1)=b_2^(1)10^m mod p^h` 与
`t_2^(1)=b_2^(1)10^m10^d`，得到

```math
\boxed{\min\{v_\pi(G_{\rm dec}^{(1)}),h\}
=\min\{v_p(10^d+1),h\},}
\quad
\boxed{\min\{v_{\bar\pi}(G_{\rm dec}^{(1)}),h\}
=\min\{v_p(10^d-1),h\}.}
\tag{Decimal-first-sheet-depths}
```

这些 formulas 的实际含义是：若 `p∤10^{2k_12}-1`（第二 channel）或
`p∤10^{2d}-1`（第一 channel），则该 carrier 在两 Gaussian sheets 上都为
units。只有明确 decimal cyclotomic kernels 的 overlap 才产生 chosen-sheet
divisibility；它没有自动提供 `Pi_1` 或 `Pi_2` 的全模数第二 endpoint。
深于 `h` 的 valuation 也不由这些 congruences决定，不能延伸声称更深
Gaussian contact。

对应脚本核对 norm identity、两 sheets 的符号与截断深度。当前已关闭的
是“直接把此 norm carrier 当作全 `V` independent orientation payer”这条
推理路线；普通 small-gap 的 joint family 仍未排除。

<a id="dd-09-detail-src-0143-137-6"></a>
#### `U/Z` 上已有 inert source primes 不再提供 odd-valuation 排除

**严格状态：已严格完成（局部 no-go；不新增空性）。** 在同一 canonical
chart，设 `p=3 mod4` 且 `p|UZ`。由 `(UVZ,10)=1` 与 phase式，
`U,V,Z` 两两互素。写 `t=v_p(q_src)`；`B,F` 为 p-units，并且

```math
\Sigma=2FU+V\equiv
\begin{cases}V&p\mid U,\\FU&p\mid Z\end{cases}\pmod p
```

为 unit。所以原 full denominator `D=Bq_src Sigma` 与 `b_3=BVq_src`
满足 `v_p(D)=v_p(b_3)=t`。

对一个真实 reduced Exact-Lift candidate，必有

```math
\boxed{v_p(b_1),v_p(b_2)\le t.}
\tag{Inert-source-prefix-depth-cap}
```

否则最大 denominator depth `M>t` 只在一个或两个 prefix blocks中取得。
Reducedness使这些主导 rational coordinates 的 p-adic units 非零；一个
平方不能相消，而两个平方在 `p=3 mod4` 下也不能相消。故 sphere
的平方和赋值为 `-2M`，平方根赋值为 `-M`。原 word ratio `A_word/D`
却具有赋值至少 `-t`，矛盾。这里使用了原 full word，是已被 candidate
满足的必要条件，不是一份新 modulus。

令 `r=min(v_p(b_1),v_p(b_2))<=t`。两十进制 weights为 p-units，
inert二平方和律给

```math
v_p(t_1^2+t_2^2)=2r.
```

另一方面 `(Canonical-decimal-norm-expansion)` 的 negative term有

```math
v_p(D^2-b_3^2)=2t+v_p(UZ)>2r.
```

因此没有最低层相消，严格得到

```math
\boxed{v_p(\Delta_{\rm dec})=2r\quad(p=3\bmod4,\ p\mid UZ).}
\tag{Inert-source-decimal-norm-even-depth}
```

所以在真实 source/word parents 已满足后，`U` 或 `Z` 上这些 inert
primes 对 denominator norm 的 even-valuation条件是自动满足的。
不能因为 `U=3 mod4` 必携带 inert prime，就据此再次推断 norm 矛盾。
下一可攻击的 norm primes应来自 `p∤UZ` 的外部 odd-valuation，或
§7.5 中明确的 decimal-kernel overlap；是否能聚合成 height 或定位矛盾
仍待证明。这个结论不影响二进 odd-unit reader的 `Z=1 mod4` 限制。

---


来源：`SRC-0143:137–519`。原文保全，当前论证以本节为准。

<a id="dd-10"></a>
### DD-10　canonical Z=3 mod4 的无界序列排除

**状态：已严格完成。** 同一 corrected canonical delta≤1/2 neighborhood；不排 finite exceptions。

依赖：[DD-06](#dd-06)、[C05](common.md#c05)

<a id="dd-10-detail-src-0158-11-1"></a>
#### 记号

令

```math
a:=\log_{10}2,
\qquad b:=1-a,
\qquad
\lambda:=\frac{2+a}{1+2a},
```

```math
c_*:=2+3\lambda,
\qquad
\delta:=c_*-\frac nS.
```

quantitative defect inequality 中需要的 coefficients 为

```math
c_{Q_2}=2a\lambda,
```

```math
c_{G_5}=\frac{2b(2\lambda-1)}3,
\qquad
c_R=2\lambda-1.
```

又

```math
2\lambda-1=\frac3{1+2a}.
\tag{1.1}
```

`dd-corrected-terminal-digit-polarization-2026-08-22.md` 允许交换前两 prefix labels，使长 denominator 为第二块，并给

```math
m_1,n_2\le\kappa_{\rm dig}\delta S+o(S),
```

```math
m_2,n_1\ge(1-\kappa_{\rm dig}\delta)S-o(S),
```

其中

```math
\boxed{
\kappa_{\rm dig}
=\frac{2+a}{3}
=0.767009998554660\ldots.
}
\tag{1.2}
```

<a id="dd-10-detail-src-0158-11-2"></a>
#### long denominator 的 2-depth 等于 `v_2(Q)`

prefix concat 为

```math
\boxed{Q=b_1 10^{m_2}+b_2.}
\tag{2.1}
```

记

```math
\mathfrak q:=v_2(Q),
\qquad
Q_2:=\mathfrak q/S.
```

quantitative defect给

```math
Q_2\le\frac{\delta}{2a\lambda}+o(1).
\tag{2.2}
```

另一方面

```math
v_2(b_1 10^{m_2})=v_2(b_1)+m_2\ge m_2.
```

若固定 `delta<=1/2`，则

```math
\frac{\delta}{2a\lambda}
<1-\kappa_{\rm dig}\delta
```

有统一正 margin；更一般地该比较在

```math
\delta<
\left(\kappa_{\rm dig}+\frac1{2a\lambda}\right)^{-1}
=0.519903730696\ldots
```

时成立。

所以 sufficiently large `S` 上：

```math
v_2(Q)<v_2(b_1 10^{m_2}).
```

两项 valuation 不等时和的 valuation取较小者，因此 necessarily

```math
\boxed{v_2(b_2)=v_2(Q)=\mathfrak q.}
\tag{Long-2-depth}
```

这把 long denominator 的 2-adic depth直接放回 quantitative defect ledger。

<a id="dd-10-detail-src-0158-11-3"></a>
#### `G_2` 的显式 upper

全局 notation 有

```math
G=b_1b_2.
```

令

```math
G_2:=\frac{v_2(G)}S.
```

短 denominator 满足

```math
b_1<10^{m_1},
```

所以

```math
v_2(b_1)<m_1\log_2 10=\frac{m_1}{a}.
\tag{3.1}
```

先保留 digit defect 中尚未粗化的版本。上一文件证明过程给

```math
2-\frac{s+D_s}{S}
\le
\delta+\frac{2b}{3}G_5+R+o(1).
```

而选定 `s_1=max(s_1,s_2)` 后

```math
\frac{m_1}{S}
\le
1-\frac{s_1}{S}+o(1)
=
\frac12\left(2-\frac{s+D_s}{S}\right)+o(1),
```

故

```math
\boxed{
\frac{m_1}{S}
\le
\frac\delta2+\frac b3G_5+\frac R2+o(1).
}
\tag{3.2}
```

由 `(Long-2-depth)` 与 `(3.1)`：

```math
G_2
\le
\frac1a\frac{m_1}{S}+Q_2+o(1),
```

从而

```math
G_2
\le
\frac{\delta}{2a}
+Q_2
+\frac{b}{3a}G_5
+\frac{R}{2a}
+o(1).
\tag{3.3}
```

quantitative defect 给联合 budget

```math
c_{Q_2}Q_2+c_{G_5}G_5+c_RR\le\delta+o(1).
```

对 `(3.3)` 最后三项作一次线性优化。三个 cost ratio 为

```math
\frac1{c_{Q_2}}=\frac1{2a\lambda},
```

```math
\frac{b/(3a)}{c_{G_5}}
=
\frac1{2a(2\lambda-1)},
```

```math
\frac{1/(2a)}{c_R}
=
\frac1{2a(2\lambda-1)}.
```

因为 `2lambda-1>lambda`，最大者为第一项。因此

```math
\boxed{
G_2
\le
\left(\frac1{2a}+\frac1{2a\lambda}\right)\delta+o(1).
}
\tag{G2-window}
```

即

```math
\boxed{
G_2
\le
\frac{3(1+a)}{2a(2+a)}\,\delta+o(1)
=2.817387063422592\ldots\,\delta+o(1).
}
\tag{3.4}
```

所以 corrected equality 中隐含的 `G_2->0` 现在也获得显式线性 stability。

<a id="dd-10-detail-src-0158-11-4"></a>
#### `U` 的显式 window

canonical S-unit phase为

```math
\kappa=2\gamma5^TU,
\qquad
\gamma=2^{\mathfrak g}5^{g_5}\gamma_0,
```

且 decimal pinning给

```math
\log_{10}\kappa=2S+O(1).
```

因此

```math
\frac{\log_{10}U}{S}
=2-aG_2-bG_5-R-b\frac TS+o(1).
\tag{4.1}
```

又

```math
\frac TS=\frac{2M+2Q_5-2G_5+N_5}{3}.
```

所以

```math
\frac{\log_{10}U}{S}
=2-\frac{2b}{3}M
-aG_2
-\frac{2b}{3}Q_5
-\frac b3G_5
-\frac b3N_5
-R+o(1).
\tag{4.2}
```

令

```math
M_*:=2.808883577618031\ldots,
```

```math
\boxed{
U_*:=2-\frac{2b}{3}M_*
=0.691116422381969\ldots.
}
\tag{4.3}
```

并写

```math
\mu:=M_*-M,
\qquad 0\le\mu\le\delta+o(1).
```

则

```math
\frac{\log U}{S}-U_*
=
\frac{2b}{3}\mu
-aG_2
-\frac{2b}{3}Q_5
-\frac b3G_5
-\frac b3N_5
-R+o(1).
\tag{4.4}
```

<a id="dd-10-detail-src-0158-11-5"></a>
#### upper

丢掉全部负项：

```math
\boxed{
\frac{\log U}{S}
\le
U_*+\frac{2b}{3}\delta+o(1).
}
\tag{U-upper}
```

数值 coefficient为

```math
\frac{2b}{3}=0.465980002890679\ldots.
```

<a id="dd-10-detail-src-0158-11-6"></a>
#### lower

使用 `(3.3)` 而非先使用粗 `(3.4)`：

```math
aG_2
\le
\frac\delta2
+aQ_2+\frac b3G_5+\frac R2+o(1).
```

于是 `(4.4)` 中全部负项至多为

```math
\frac\delta2
+aQ_2
+\frac{2b}{3}Q_5
+\frac{2b}{3}G_5
+\frac b3N_5
+\frac{3R}{2}
+o(1).
```

这些 variables 共用同一 quantitative-defect budget。对应 cost ratio最大值为

```math
\frac{3/2}{c_R}
=
\frac{3}{2(2\lambda-1)}
=\frac{1+2a}{2}.
```

所以

```math
\boxed{
\frac{\log U}{S}
\ge
U_*-\left[\frac12+\frac{1+2a}{2}\right]\delta-o(1).
}
```

即

```math
\boxed{
U_*-(1+a)\delta-o(1)
\le
\frac{\log_{10}U}{S}
\le
U_*+\frac{2b}{3}\delta+o(1).
}
\tag{U-window}
```

数值为

```math
\boxed{
U_*-1.301029995663981\,\delta-o(1)
\le
\frac{\log_{10}U}{S}
\le
U_*+0.465980002890679\,\delta+o(1).
}
```

<a id="dd-10-detail-src-0158-11-7"></a>
#### `Z` 的显式 window

第二条 S-unit phase为

```math
\kappa+2G=2\gamma2^HZ,
```

且

```math
\log_{10}(\kappa+2G)=2S+O(1).
```

2-resonance给

```math
\frac HS=2M+2Q_2+N_2-2G_2+o(1).
```

因此

```math
\begin{aligned}
\frac{\log_{10}Z}{S}
&=2-aG_2-bG_5-R-a\frac HS+o(1)\\
&=2-2aM-2aQ_2-aN_2+aG_2-bG_5-R+o(1).
\end{aligned}
\tag{5.1}
```

令

```math
\boxed{
Z_*:=2-2aM_*
=0.308883577618031\ldots.
}
\tag{5.2}
```

于是

```math
\frac{\log Z}{S}-Z_*
=2a\mu-2aQ_2-aN_2+aG_2-bG_5-R+o(1).
\tag{5.3}
```

<a id="dd-10-detail-src-0158-11-8"></a>
#### lower

丢掉正项 `2a mu+aG_2`，其余负项共用 defect budget。最大 cost ratio为

```math
\frac{b}{c_{G_5}}
=\frac{1+2a}{2}.
```

所以

```math
\boxed{
\frac{\log Z}{S}
\ge
Z_*-
rac{1+2a}{2}\delta-o(1).
}
\tag{Z-lower}
```

即 coefficient

```math
\frac{1+2a}{2}=0.801029995663981\ldots.
```

<a id="dd-10-detail-src-0158-11-9"></a>
#### upper

由 `(3.3)`：

```math
aG_2
\le
\frac\delta2+aQ_2+\frac b3G_5+\frac R2+o(1).
```

代入 `(5.3)` 并丢掉所有负项，可得

```math
\frac{\log Z}{S}-Z_*
\le
2a\delta+\frac\delta2
+aQ_2+\frac b3G_5+\frac R2+o(1).
```

后三项共用 defect budget，最大 cost ratio为

```math
\frac{a}{c_{Q_2}}=\frac1{2\lambda}.
```

因此

```math
\boxed{
\frac{\log Z}{S}
\le
Z_*+\left(2a+\frac12+\frac1{2\lambda}\right)\delta+o(1).
}
\tag{Z-upper}
```

数值 coefficient为

```math
2a+\frac12+\frac1{2\lambda}
=1.450178006813822\ldots.
```

综上

```math
\boxed{
Z_*-0.801029995663981\,\delta-o(1)
\le
\frac{\log_{10}Z}{S}
\le
Z_*+1.450178006813822\,\delta+o(1).
}
\tag{Z-window}
```


<a id="dd-10-detail-src-0158-574-1"></a>
#### original decimal norm 排除 `Z=3 mod4` 的无界 terminal state

**严格状态：已严格完成（exact finite criterion；共享预算下非有效 eventual
exclusion）。** 这条结果读取原 full-word coefficient plane 的二进 odd
unit；此前 `H` 的 resonance 只读取 depth。它不增加独立 height payer，
也不依赖任何 numerator-count 结论。以下在本文 corrected canonical
`t_2=1` chart 中使用原位数 `n=n_3,m=m_3`。

令 `F=5^T`，canonical source 为 `q_src`，且

```math
Q=Uq_{\rm src},\qquad B=\frac{10^m}{2F},\qquad
b_3=BVq_{\rm src},\qquad FU+V=2^HZ.
```

`U,V,Z` 均奇。设整数 depths

```math
\mathfrak q=v_2(Q)=v_2(q_{\rm src}),\qquad
r_1=v_2(b_1),\qquad e_N=v_2(\mathcal N_{12}).
```

这里 `e_N` 不是第二 numerator 的长度 `n_2`；其归一化是本文的
`N_2=e_N/S`。在 `Long-2-depth` 成立时，`v_2(b_2)=mathfrak q`，所以
`mathfrak g=r_1+mathfrak q`。引用 `high-funnel-ledger.md` 的 exact
2-resonance（Schmidt-dual 章节式 (6.3)）：

```math
\boxed{H=2m+2\mathfrak q+e_N-2\mathfrak g-4
=2m+e_N-2r_1-4.}
\tag{Canonical-H-exact-depth}
```

原 decimal weights 为 `t_1=b_1 10^(n_2+n)`、`t_2=b_2 10^n`、
`t_3=b_3` 与 `D=Q10^m+b_3=Bq_src(2FU+V)`。因此

```math
\boxed{
\Delta_{\rm dec}=t_1^2+t_2^2
-4B^2q_{\rm src}^2FU(FU+V).}
\tag{Canonical-decimal-norm-expansion}
```

最后项的 exact two-depth 为

```math
\ell=2m+2\mathfrak q+H.
```

**Exact finite criterion.** 若 `Long-2-depth`、`H>=2` 与

```math
\boxed{\min\{2n+2n_2+2r_1,\ 2n+2\mathfrak q\}\ge\ell+2}
\tag{Canonical-decimal-two-unit-criterion}
```

同时成立，则两个 positive-square terms 除以 `2^ell` 都被四整除。
写 `q_src=2^mathfrak q q_odd`，可得

```math
\boxed{v_2(\Delta_{\rm dec})=\ell,\qquad
\frac{\Delta_{\rm dec}}{2^\ell}\equiv-UZ\pmod4.}
\tag{Canonical-decimal-norm-two-unit}
```

因为 `4B^2=2^(2m)5^(2(m-T))`，其 odd factor与 `q_odd^2` 都为
`1 mod4`；`F=1 mod4`，故上面的 odd unit没有额外系数。
[`global-framework.md §10.2`](common.md#c06)
要求 `Delta_dec` 是有理 Gaussian norm。非零 norm的二进 odd unit为
`1 mod4`，所以 `UZ=3 mod4`。另一方面所有 `V` primes均 `1 mod4`，
故 `V=1 mod4`；`H>=2` 的 phase式给 `U=-V=3 mod4`。最终

```math
\boxed{Z\equiv1\pmod4.}
\tag{Canonical-Z-mod4}
```

**整个 `delta<=1/2` neighborhood 的 eventual coverage.** 由 exact
resonance，两项 depth差分别为

```math
\begin{aligned}
L_1&=(2n+2n_2+2r_1)-\ell
=2n-4m+2n_2+4r_1-2\mathfrak q-e_N+4,\\
L_2&=(2n+2\mathfrak q)-\ell
=2n-4m+2r_1-e_N+4.
\end{aligned}
\tag{Canonical-decimal-two-depth-margins}
```

令 `alpha=log_10 2,beta=1-alpha`、`A=2(1+2alpha)/3`、
`mu=M_*-m/S`。同一份 sharp shared budget为

```math
A\mu=\sigma+2\alpha Q_2+\alpha N_2
+\frac\beta3(2Q_5+4G_5+N_5)+2R+o(1),
\qquad\sigma\ge-o(1).
```

因此 `2Q_2+N_2<=A mu/alpha+o(1)`；
`4-A/alpha>0` 严格等价于 `alpha>1/4`，由 `2^4>10` 成立。
利用 `2c_*-4M_*=2U_*`，上两 margin均满足

```math
\begin{aligned}
\frac{L_i}S
&\ge2U_*-2\delta+4\mu-2Q_2-N_2-o(1)\\
&\ge2U_*-2\delta+(4-A/\alpha)\mu-o(1)\\
&\ge2U_*-1-o(1)
=0.382232844763938\ldots-o(1)>0.
\end{aligned}
\tag{Canonical-decimal-two-depth-shared-margin}
```

故 sufficiently large `S` 上 `(Canonical-decimal-two-unit-criterion)`
成立。同时 `r_1<=m_1/alpha` 与 digit polarization给

```math
\frac HS\ge2M_*-
\left(2+\frac{2\kappa_{\rm dig}}\alpha\right)\delta-o(1)>0
\qquad(\delta\le1/2),
```

所以 `H>=2` 也 eventually 成立。由此 **不存在保持 `Z=3 mod4`、
`delta<=1/2` 的 corrected canonical unbounded sequence**。
Exact criterion 可逐个排除有限 candidate；渐近证明本身没有 effective
`S` cutoff，不能宣称已经排除所有 finite exceptions。`Z=1 mod4` 的
ordinary small-gap family、其 joint chosen-sheet compatibility 与 DD
global emptiness 仍未解决。

计算核对在现有
`research-checks/tail/check_dd_corrected_numerator_collapse_sharp.py`
检查 expansion、exact normalized unit、共享 margin cancellation，以及
明写 bounded canonical-denominator local models。计算不承担无界覆盖。


来源：`SRC-0158:11–552`；`SRC-0158:574–708`。原文保全，当前论证以本节为准。
