# A2 素数提升与真实整数恢复

[证明目录](../PROOF.md)

<a id="a2-05"></a>
### A2-05　实际减向四阶 transport 与 terminal character

**状态：已严格完成。** 实际 F=U(J0−J)、L=(R0−R)/K²；strict terminal 条件 (26/p)=+1。

依赖：[A2-02](a2-local.md#a2-02)

核对：`a2-quartic`、`a2-third-order`、`a2-terminal-character`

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
所以在这些非退化假设下这是精确的 character gate。它不是全 pool 的空性。

每一层若未达到下一饱和阈值，就由该层的非零初项决定深度；若达到阈值，
才移入下一层。次数四保证递推在第四层停止，但 terminal 的额外 cancellation
深度仍可变化。所有层都是同一个 `M` 的展开，不能各算一个独立 parent。

在实际 parent box `0≤1/K≤1/1000,0≤zeta/K≤1/1000,0≤X/Y≤1/23`，
有界矩形上的 Bernstein 系数逐项给 `H1<0,H2<0,H3>0`；三阶的最小
Bernstein 系数为 `77742383923>0`。清分母的上下界使四阶 remainder
不足以改变所需实数符号。这里的计算是有限个有理系数对整个矩形的证明，
不是在矩形中有限抽样。

物理二进类型 `X` 为奇数、`v2(Y)=m+t−1` 时，三阶唯一浅项是
`−8800610472 X³ zeta²`，其系数为 `−2³3⁸·107·1567`。
逐项比较斜率后，正 primitive 的 `N3=3 mod4`；四阶唯一浅项是
`2·3^12·13 X⁴`，同样解析给物理 positive primitive 的 orientation。
此范围不能推广到任意两个 odd parents。完整系数表与逐项比较由
`a2-quartic` 从上述定义独立生成和核对。


<a id="a2-06"></a>
### A2-06　固定 outer 例外与 terminal recycling

**状态：已严格完成。** pC 的共同深度一层及 exact triple-saturation 边界；不推出整个 pool 独立。

依赖：[A2-04](a2-local.md#a2-04)、[A2-05](#a2-05)

核对：`a2-outer-root`、`a2-outer-exception`

<a id="a2-06-detail-src-0114-457-1"></a>
#### actual transport 方向审计与严格 terminal 条件

本节以 [`crt-descent-ledger.md` 的方向审计](../RESEARCH.md#a2-transport)（原始记录 SRC-0096）
为准。真实 root 与 ratio 满足
```math
J=J_0-F_\Delta/(2K-9),\qquad R=R_0-K^2\mathscr L_{\rm proj}.
```
因此 actual transport 是 `Phi(J0,R0)-Phi(J0-F/U,R0-K²L)`。
旧 high-order checker 在 approximation 上用了加向；它给出的
`26[27(X_d+Y_d)]^4+[55Y_d]^4` 与 character `(26/p)=-1`
均为 **失效/降级**。旧本专题引用 `(-26/p)=-1` 虽恰匹配 actual
符号，却不能由旧 ledger 的加号四阶系数证明。本轮从 exact 原式重新建立
```math
\boxed{\mathcal H_4=26[27(X_d+Y_d)]^4-[55Y_d]^4,}
```
故 strict-lower-block terminal overdepth 必须满足
```math
\boxed{\left(\frac{26}{p}\right)=+1,
\qquad\left(\frac{-26}{p}\right)=-1.}
\tag{9.4}
```
而精确核对给 `p_C` 的 `(26/p_C)=-1`，所以该 **strict sector** 为空。
这不删除 lower block 恰为 `4h` 的 boundary cancellation。

此外 `ord_{p_C}(10)=p_C-1`，单纯 decimal orbit 仍不能排除 first-layer payment。

<a id="a2-06-detail-src-0114-457-2"></a>
#### `已严格完成`：四对象在 `p_C` 上的共同深度恰为一层

在 §§4–8 的 genuine external `Q_4 / r=3` 子支，定义

```math
t_C:=\min\{v_{p_C}(\Xi_-),v_{p_C}(\Xi_+),
                 v_{p_C}(G_\Delta),v_{p_C}(C)\}.
\tag{9.5}
```

上述 first-layer 假设已经保证 `t_C>=1`。若 `t_C>=2`，additive gcd
interface 将 coefficient lock 提升到模 `p_C^2`；`D`、`T`、`b_2`
均为单位，而 `p_C^2|C` 将真实 root 提升为 `r=3 mod p_C^2`。
因此 (8.2) 和两个 outer equations 都必须同时在模 `p_C^2` 上消失。

在 (8.7) 的 first-layer 点，`(P_2,P_4)` 关于 `(K,zeta)` 的 Jacobian
determinant 精确为

```math
\boxed{3212002394182\not\equiv0\pmod{p_C}.}
\tag{9.6}
```

其唯一二阶 lift 写为
`K=K_C+p_C u,zeta=zeta_C+p_C v`，则

```math
\boxed{(u,v)=(17757405664989,19804620386067)\pmod{p_C}.}
\tag{9.7}
```

直接代入 (8.2) 的左边 `F_{D,C=0}`，得到

```math
\boxed{
\frac{F_{D,C=0}}{p_C}
\equiv2979046557878\not\equiv0\pmod{p_C}.}
\tag{9.8}
```

所以不存在三方程共同的二阶 lift，严格得到

```math
\boxed{t_C=1.}
\tag{9.9}
```

也可由 (8.4) 中 `p_C` 的 resultant exponent 恰为 `1` 得到同一
截断。此结论不保证四个 individual valuations 全部为 `1`；它只保证
至少一个对象停止在第一层，不能据此删除 first-layer payment。

<a id="a2-06-detail-src-0114-457-3"></a>
#### `已严格完成`：实际 parent ratio 排除 strict-lower-block terminal sector

采用 [`crt-descent-ledger.md` 的 balance-tail](../RESEARCH.md#a2-transport)（原始记录 SRC-0096）
和 finite quartic hierarchy 的记号

```math
X=5^\lambda\mathscr R_{63}^\star,
\qquad Y=g2^m\widehat{\mathscr D}_{63},
\qquad h=v_{p_C}(G_\Delta)\ge1.
\tag{9.10}
```

在 (8.7) 的固定 residue，first-order 两个 coefficient gates 给出

```math
\boxed{
\mathcal G_<\equiv9320260449125,
\qquad
\mathcal G_>\equiv13624230293838
\pmod{p_C}.}
\tag{9.11}
```

两者均为单位。因此 unequal parent depth 的两条 linear-tail recycling
路线上，唯一最低系数不会消失；若继续 same-prime recycling，必须进入
equal parent depth `v_{p_C}(X)=v_{p_C}(Y)=h`。写
`X=p_C^h X_0,Y=p_C^h Y_0`，first balance 使唯一 ratio 为

```math
\boxed{
\frac{X_0}{Y_0}
\equiv\chi_{geom}
:=-\frac{2\mathcal G_>}{81\mathcal G_<}
\equiv5130679962854\pmod{p_C}.}
\tag{9.12}
```

把该实际 ratio 代入 quartic coefficient，而不只检查 character，得到

```math
\boxed{
\mathcal H_4(\chi_{geom},1)
=26[27(\chi_{geom}+1)]^4-55^4
\equiv16192417895792\not\equiv0\pmod{p_C}.}
\tag{9.13}
```

故在该 first-recycling 子支上 `v_{p_C}(M^{(4)})=4h`。
若进一步满足 terminal-character theorem 的明确假设

```math
v_{p_C}(M^{(1)}+M^{(2)}+M^{(3)})>4h,
\tag{9.14}
```

则最低层只有 quartic block，严格得到

```math
\boxed{v_{p_C}(M)=4h.}
\tag{9.15}
```

于是 **(9.14) 下的** terminal overdepth `v_{p_C}(M)>4h` 被排除。
这是独立于旧反号论证的实际 coefficient 排除，适用于任意 `h>=1`。
若 lower block 的深度恰为 `4h`，它仍可与 quartic block 发生 normalized
cancellation；(9.13) 不排除这一 boundary regime，也不关闭全 A2。

<a id="a2-06-detail-src-0114-457-4"></a>
#### `已严格完成`：`p_C` 若继续 terminal recycling，只能 exact triple saturation

同一 canonical reconstruction 还给出实际 parent ratio 上的其它
primitive homogeneous coefficients：

```math
\boxed{
\begin{array}{c|rrrr}
n&1&2&3&4\\\hline
\mathcal H_n(\chi_{geom},1)\bmod p_C
&0&2328839710684&18611479848870&16192417895792
\end{array}}
\tag{9.16}
```

其中 `H_1` 的零点正是 first balance，后三项均为单位。采用
finite quartic hierarchy 的 ordinary tail depths

```math
\rho=v_{p_C}(B_{63}),\quad
\sigma=v_{p_C}(C_{63}^{(2)}),\quad
\tau=v_{p_C}(C_{63}^{(3)}).
\tag{9.17}
```

则任意 same-prime common label 的 terminal overdepth 都必须满足

```math
\boxed{v_{p_C}(M)>4h\Longrightarrow\rho=\sigma=\tau=h.}
\tag{9.18}
```

证明逐层使用 exact hierarchy 的最低赋值：`rho<h` 时已经停在
`h+rho<2h`；`rho>h` 时 quadratic block 的单位独占 `2h`。
因此越过 `2h` 只能 `rho=h`。进入该子支后，`sigma<h` 时停在
`2h+sigma<3h`，`sigma>h` 时 cubic 单位独占 `3h`；故越过 `3h`
只能 `sigma=h`。再以 quartic 单位重复一步，越过 `4h` 只能 `tau=h`。
各显示 rational scales 在 `p_C` 上都是单位，故无隐藏 content 修正。

所以该 fixed exception 无法使用 strict `P_110`、`P_148` 或 strict
quartic coefficient-zero sector 来继续；全部 deeper recycling 被压到
三个 exact baseline collisions。依赖
[`crt-descent-ledger.md` 的 third-order parity spill](../RESEARCH.md#a2-transport)（原始记录 SRC-0096），
在 (9.18) 下第三阶 parent 的深度恰为 `4h`，是偶数。因此 `p_C` 对
该 parent 的 odd-inert parity 中性；第三阶 positive carrier 仍需
terminal recycling pool 之外的 supplier。这里不能直接说该 supplier
与所有其它 old/external pools 都不同。尤其正确 transport 已撤回旧 generic fixed-`3` depth `6/10`，故 fixed `3` 仍是可能补给；其全局排除仍为 `待证`。

---


<a id="a2-06-detail-src-0119-21-1"></a>
#### 较弱 elimination 留下的 fixed prime

令

```math
\zeta=a_3/T,
\qquad
K\equiv55/18
```

来自 source-common line。把 shared-outer free-ratio gate代入得到

```math
G_S(\zeta)=217\zeta^3+219\zeta^2-1728\zeta-1152.
```

把 universal descendant cubic在同一 `K=55/18` 上清分母得到 primitive cubic `E_S(\zeta)`。checker 验证

```math
\begin{aligned}
\left|\operatorname{Res}_\zeta(G_S,E_S)\right|
={}&41\cdot64217\cdot72238473017\\
&\cdot2679539349324345019093\\
&\cdot740759498168792879433565547.
\end{aligned}
```

前四枚 prime 都是 `1 mod4`，唯一 inert factor 是 `p_*`。并且

```math
\gcd_{\mathbf F_{p_*}[\zeta]}(G_S,E_S)
=
\zeta-121854543490110025177920950,
```

所以它确实是该**较弱系统**的真实 first-layer `F_p` 交点，而非扩域伪根。

 素性审计：checker 为这五个 factors 加入完整 Lucas `n-1`
证书，41 个非基节点全部递归到素数 `2`。每个节点精确核对 `n-1`
的完整因子乘积、`a^(n-1)=1 mod n`，以及对每个已证明素因子 `q`
都有 `gcd(a^((n-1)/q)-1,n)=1`。于是任何 `n` 的素因子都必须承载
阶 `n-1`，只能等于 `n`，给出无条件素性证明。
两枚大于 `2^64` 的顶层 factors 分别使用 witness `a=6` 与 `a=2`；
其 `n-1` 因子表及全依赖链在 checker 内固定保存。这里的完整
prime-support 结论不再依赖单独的 probable-prime 检查。

此外 checker 记录

```math
\left(\frac{55}{p_*}\right)=1,
\qquad
\left(\frac{-26}{p_*}\right)=-1,
```

两条均兼容 actual source/strict-terminal characters。 的
[方向审计](../RESEARCH.md#a2-transport)（原始记录 SRC-0096） 证明实际四阶系数
为 `26[27(X_d+Y_d)]^4-[55Y_d]^4`，其 strict terminal 条件是
`(26/p)=+1`，等价 `(-26/p)=-1`。旧加号 compact form 导致的相反条件
失效；这里不靠 character 删除 `p_*`。整个 `p_*` shared-reuse candidate
仍由下节的 additive lock 独立排除。

---

<a id="a2-06-detail-src-0119-21-2"></a>
#### 后续 additive lock 为什么删除 `p_*`

较弱系统漏掉了一条后来才显式接上的信息：若 prime 属于 descendant common gcd `G_Delta`，新的 gcd theorem 同时强迫

```math
p\mid\widehat{\mathcal T}_2.
```

于是 rational-root quartic 中原本被交叉消掉的 coefficient ratio 实际必须满足

```math
\frac{Q^2N_0}{b_2^2}
\equiv
R_0(K,\zeta)
:=K^2-(18+4\zeta)K+18\zeta+55
\pmod p.
```

因此 shared outer supplier必须满足更强的

```math
\Phi_0(2)=\Phi_0(4)=0.
```

[`outer-descendant-additive-lock.md`](../RESEARCH.md#a2-transport)（原始记录 SRC-0113） 对这两个式子完成 exact elimination，并证明再与 `18K-55=0` 相交后 odd primes 只剩

```math
13,\qquad1350049,
```

且两者都为 `1 mod4`。所以

```math
\boxed{
\text{genuine source-common shared outer/descendant inert pool}=\varnothing.
}
```

特别地，在旧 `p_*` residue上直接有

```math
\Phi_0(2)\not\equiv0,
\qquad
\Phi_0(4)\not\equiv0
\pmod{p_*}.
```

故 `p_*` 已严格删除，不再属于当前 A2 frontier。

---


来源：`SRC-0114:457–650`；`SRC-0119:21–134`。原文保全，当前论证以本节为准。

<a id="a2-07"></a>
### A2-07　fixed 3 的实际 depth 8/12

**状态：已严格完成。** 真实 source/sphere/plane；a2-shallow f-unit 与全部 a3-shallow，包含更深 central。

依赖：[A2-05](#a2-05)

核对：`a2-fixed3-depths`

<a id="a2-07-detail-src-0109-19-1"></a>
#### endpoint fixed-`3` dichotomy

在 `Z≡1 mod4` orientation，`endpoint-lattice.md` 已证明

```math
\boxed{
\begin{cases}
v_3(a_3)=1,\quad v_3(a_2)\ge2,\\
\text{or}\\
v_3(a_2)=1,\quad v_3(a_3)\ge2,
\end{cases}}
\tag{1.1}
```

同时

```math
3\nmid g,
\qquad
3\nmid c_u,
\qquad
3\nmid c_Q,
\qquad
3\nmid\beta.
\tag{1.2}
```

而 `primitive-reduction.md` 给

```math
\alpha=\omega W_q,
\qquad
H_0=c_uW_q,
\qquad
\beta=S\omega,
\tag{1.3}
```

其中 `3∤S` 于当前 odd-`3` channels 成立。因此

```math
\boxed{3\nmid\omega.}
\tag{1.4}
```

又由 (1.1)，原拼接分子

```math
\alpha=TK+a_3
```

恰含一个 `3`，所以

```math
\boxed{v_3(W_q)=v_3(H_0)=1.}
\tag{1.5}
```

此外 `endpoint-lattice.md` §16.58 已给

```math
\boxed{3\nmid\widehat{\mathcal T}_2.}
\tag{1.6}
```

---

<a id="a2-07-detail-src-0109-19-2"></a>
#### descendant parent 与一个新的 exact source identity

为避免与 endpoint Gaussian factors `X,Y` 混淆，本节把 descendant parent coordinates 记为

```math
\boxed{
X_d:=5^\lambda\mathscr R_{63}^\star,
\qquad
Y_d:=g2^m\widehat{\mathscr D}_{63}.}
\tag{2.1}
```

则

```math
\widehat{\mathcal T}_2=X_d+Y_d.
\tag{2.2}
```

历史 descended quotient formula 是

```math
\widehat{\mathscr D}_{63}
=c_u^2\mathscr F_{63},
\tag{2.3}
```

```math
\mathscr F_{63}
=(2K-9)B_\Delta
-\frac{63}{16}gTK^2,
\tag{2.4}
```

其中

```math
B_\Delta=g((2K-9)T-a_3)-H_0.
\tag{2.5}
```

利用

```math
H_0=c_u\frac{TK+a_3}{\omega},
\qquad
f=g\omega+c_u,
```

可得到本文使用的 exact identity：

```math
\boxed{
\omega B_\Delta
=f((2K-9)T-a_3)
-3c_u(K-3)T.}
\tag{2.6}
```

证明只是展开：

```math
\begin{aligned}
\omega B_\Delta
&=g\omega((2K-9)T-a_3)-c_u(TK+a_3)\\
&=(f-c_u)((2K-9)T-a_3)-c_u(TK+a_3)\\
&=f((2K-9)T-a_3)-3c_u(K-3)T.
\end{aligned}
```

这条式子把 fixed-`3` descendant depth 与旧 denominator factor `f` 直接接起来。

---


<a id="a2-07-detail-src-0109-481-1"></a>
#### `已严格完成`：exact sphere/plane 的新 depth `8/12`

本节使用真实减向 transport 的 `H2,H3`，完全重建上一节失效后的下一层。
记 `zeta=a3/T`，引入 `3`-unit 的有理尺度

```math
\vartheta:=\frac{c_u}{g\omega},\qquad
a:=2^mc_u^2g^2T,\qquad t:=2^{2M+2}.
```

`a` 只在本节作归一化尺度；不与 numerator digits `a2,a3` 混用。
由原 sphere、primitive plane 和 source rows，

```math
H_0^2-g^2a_3^2=c_Q^2 5^{2d}N_0,\qquad
H_0=\frac{c_uT(K+\zeta)}\omega,\qquad
Q_0=c_Qq,\qquad 5^\lambda q=g\omega-c_u,\qquad\lambda+d=m.
```

此外 endpoint (16.291) 配合 `XY=5^{-nu5}N0`、`nu5=m-3d` 给
`That_2=aR0-5^m Q0^2 N0`。于是

```math
\frac{5^mQ_0^2N_0}{a}
=\frac{(g\omega-c_u)^2}{c_u^2g^2}
 \left[\frac{c_u^2(K+\zeta)^2}{\omega^2}-g^2\zeta^2\right]
=(1-\vartheta)^2(K+\zeta)^2
 -\left(\frac{1-\vartheta}{\vartheta}\right)^2\zeta^2.
```

这条等式已经使用真实 sphere，不能换成互不相关的 parent units。
从 (2.4)–(2.5) 同时得到

```math
y:=Y_d/a=U[U-\zeta-\vartheta(K+\zeta)]-\frac{63}{16}K^2,\qquad U=2K-9,
```

```math
w:=(X_d+Y_d)/a
=R_0-(1-\vartheta)^2(K+\zeta)^2
 +\left(\frac{1-\vartheta}{\vartheta}\right)^2\zeta^2,\qquad x:=X_d/a=w-y.
```

同一归一化还直接恢复 actual quartic point：

```math
J=J_0-y/U=\vartheta(K+\zeta)-\zeta,\qquad
R=R_0-w=(1-\vartheta)^2(K+\zeta)^2
 -\left(\frac{1-\vartheta}{\vartheta}\right)^2\zeta^2.
```

代入 `Phi=J(J+2zeta)(K-J)^2-R(J+zeta)^2` 精确为零：两项都等于

```math
[\vartheta^2(K+\zeta)^2-\zeta^2]\,(1-\vartheta)^2(K+\zeta)^2.
```

因此这里的 `x,y`、四阶 hierarchy 与原十进制 coefficient plane 同源。

真实第三阶整数的同源系数为

```math
A=5^mB^2=ta,\qquad C=2^{2M+10}5^2 11=70400t,\qquad
D=2^{4M+17}5^2 11^2=24780800t^2.
```

因此定义下列整数系数多项式（checker 独立检验其 `350` 项皆在 `Z`）：

```math
P_3(K,\zeta,\vartheta):=\vartheta^6
\left[64(81xG_<+2yG_>)+70400\mathcal H_2(x,y)+24780800\mathcal H_3(x,y)\right].
```

homogeneity 给出 exact identity

```math
\mathscr N_{63}^{(3)}=T^6t^2a^3\vartheta^{-6}P_3.
```

右侧除 `P3` 外全部为 `3`-unit，故 `v3(N3)=v3(P3)`。
这只重写同一个 `N3` parent，没有新增一份独立 inert budget。

**`a2`-shallow、`3∤f`。** 此时 `K=3k`、`zeta=9z`，`k` 为 unit，
而 `f=g omega+cu` 为 unit 等价于 `vartheta=1+3h`。符号全系数核对给

```math
P_3(3k,9z,1+3h)\in3^8\mathbf Z[k,z,h],\qquad
\frac{P_3(3k,9z,1+3h)}{3^8}\equiv-k^8\pmod3.
```

`k` 为 unit 使该初项非零，因此严格得到

```math
\boxed{v_3(\mathscr N_{63}^{(3)})=8.}
```

这对任意更深 `a3` 都成立，不能用旧失效 depth `6` 替代这份重建。

**全部 `a3`-shallow。** 写 `K=9k`、`zeta=3z`，`z` 为 unit。
`k` 允许任意 residue，故包含 generic 和 deeper-central。
`3∤f` 时写 `vartheta=1+3h`，符号核对给

```math
P_3(9k,3z,1+3h)\in3^{12}\mathbf Z[k,z,h],\qquad
\frac{P_3(9k,3z,1+3h)}{3^{12}}\equiv(k+1)^4z^4+1\pmod3.
```

若 `k=-1 mod3`，右侧为 `1`；其它两类为 `2`，都非零。
`3|f` 时写 `vartheta=-1+3h`，同样有

```math
P_3(9k,3z,-1+3h)\in3^{12}\mathbf Z[k,z,h],\qquad
\frac{P_3(9k,3z,-1+3h)}{3^{12}}\equiv1\pmod3.
```

所以两种 `f` 类型统一满足

```math
\boxed{v_3(\mathscr N_{63}^{(3)})=12\quad\text{on every a3-shallow channel}.}
```

上述 `k,z,h` 的求值允许在 `Z_(3)={r/s:3∤s}`：例如 `z=a3/(9T)`、
`h=(vartheta-1)/3` 或 `(vartheta+1)/3` 通常不是普通整数。
全系数多项式恒等式、整除与 modulo `3` 初项在这个域直接保持有效。
这些是无界参数的符号多项式证明。最后只枚举 `k,z` 的三个/两个
residue 来确认显式初项非零，并未用 bounded decimal search 替代证明。


来源：`SRC-0109:19–159`；`SRC-0109:481–607`。原文保全，当前论证以本节为准。

<a id="a2-08"></a>
### A2-08　fixed 3 contact 的 orientation、eta=1 与八型

**状态：已严格完成。** eta=1 contact 排除；eta=2,e3=1 八个 positive slot；不是全候选集。

依赖：[A2-07](#a2-07)、[A2-03](a2-local.md#a2-03)

核对：`a2-fixed3-exceptions`、`a2-contact-slots`

<a id="a2-08-detail-src-0107-16-1"></a>
#### 记号与 third recursion

沿用 `fixed3-terminal-spill.md` 的 descendant parent coordinates

```math
X_d:=5^\lambda\mathscr R_{63}^\star,
\qquad
Y_d:=g2^m\widehat{\mathscr D}_{63},
\qquad
\widehat{\mathcal T}_2=X_d+Y_d.
\tag{1.1}
```

历史 canonical recursion 可写成

```math
\mathscr N_{63}^{(3)}=T^6\mathscr E_3,
\tag{1.2}
```

其中 `T=10^m` 为 `3`-进单位，而

```math
\boxed{
\mathscr E_3
=64A^2(81X_d\mathfrak G_<+2Y_d\mathfrak G_>)
+AC\,\mathcal H_2(X_d,Y_d;K,\zeta)
+D\,\mathcal H_3(X_d,Y_d;K,\zeta),
}
\tag{1.3}
```

这里

```math
A:=5^mB^2,
\qquad B=2^{M+m+1}c_ug,
\tag{1.4}
```

```math
C:=2^{2M+10}5^2\cdot11,
\qquad
D:=2^{4M+17}5^2\cdot11^2,
\tag{1.5}
```

而 `G_<,G_>,H_2,H_3` 均为历史 checker canonical 重建的 primitive integer forms。

因为

```math
T^6\equiv1\pmod3,
\tag{1.6}
```

`N_63^(3)` 与 `E_3` 有相同 `3`-进赋值及相同最终 normalized first digit。

---

<a id="a2-08-detail-src-0107-16-2"></a>
#### `a_3`-shallow deeper-central 时自动有 `81|Y_d`

固定

```math
\boxed{
v_3(a_3)=1,
\qquad
v_3(a_2)\ge2,
\qquad
v_3(2K-9)\ge3.}
\tag{2.1}
```

写

```math
2K-9=27r,
\qquad
\zeta:=\frac{a_3}{T}=3z,
\qquad 3\nmid z.
\tag{2.2}
```

于是

```math
K=\frac{9+27r}{2}=9\frac{1+3r}{2},
\tag{2.3}
```

所以无论 `r` 是否再被 `3` 整除，始终有

```math
\boxed{v_3(K)=2.}
\tag{2.4}
```

沿用 exact bridge

```math
\omega B_\Delta
=f((2K-9)T-a_3)-3c_u(K-3)T.
\tag{2.5}
```

由 (2.2)：

```math
(2K-9)T-a_3
=3T(9r-z),
\tag{2.6}
```

其赋值恰为 `1`；同时

```math
K-3=3\frac{1+9r}{2}
\tag{2.7}
```

也恰含一份 `3`。因此无论 `3|f` 与否，至少有

```math
\boxed{v_3(B_\Delta)\ge1.}
\tag{2.8}
```

再看

```math
\mathscr F_{63}
=(2K-9)B_\Delta-\frac{63}{16}gTK^2.
\tag{2.9}
```

第一项至少含 `3^4`；第二项中

```math
v_3(63)+2v_3(K)=2+4=6.
```

所以

```math
\boxed{v_3(\mathscr F_{63})\ge4.}
\tag{2.10}
```

进而

```math
\boxed{81\mid Y_d.}
\tag{2.11}
```

注意这里**没有**使用 `3\nmid f`。因此旧 frontier 中的 `f`-contact 与 deeper-central 一旦同时发生，仍落入同一个四层以上的 parent divisibility box。

---

<a id="a2-08-detail-src-0107-16-3"></a>
#### 关键模 `27` collapse

令

```math
X_d=x,
\qquad
Y_d=81y,
\qquad
2K-9=27r,
\qquad
\zeta=3z.
\tag{3.1}
```

把 (3.1) 直接代入 canonical forms `G_<,G_>,H_2,H_3` 与 (1.3)。checker 对全部 monomials 做 exact coefficient audit，得到：

```math
3^{10}\mid\mathscr E_3.
\tag{3.2}
```

更关键的是，除以 `3^10` 后并不是留下一个庞大的多项式。先记

```math
t:=2^{2M+2}.
\tag{3.3}
```

本通道有三个纯 source-unit congruences。

首先，因为 `81|Y_d`，模 `27` 时

```math
x\equiv\widehat{\mathcal T}_2\pmod{27}.
\tag{3.4}
```

而

```math
\widehat{\mathcal T}_2
=2^mc_u^2g^2\mathscr S_0-5^mQ_0^2N_0.
\tag{3.5}
```

当前 `v_3(a_2)>=2`，且 `C_0` 本身含 `3^2`，所以

```math
81\mid N_0=C_0^2+a_2^2.
\tag{3.6}
```

另一方面，由 `K=(9+27r)/2` 与 `a_3=3Tz`：

```math
K^2-6K+1\equiv1\pmod{27},
\qquad
18-4K\equiv0\pmod{27}.
```

于是

```math
\boxed{\mathscr S_0\equiv T\pmod{27}.}
\tag{3.7}
```

故

```math
\boxed{x\equiv2^m(c_ug)^2T\pmod{27}.}
\tag{3.8}
```

现在由 `T=2^m5^m` 与 (1.4)：

```math
A
=5^m2^{2M+2m+2}(c_ug)^2
\equiv t x\pmod{27}.
\tag{3.9}
```

另外直接计算固定系数：

```math
2^8\cdot5^2\cdot11\equiv11\pmod{27},
\tag{3.10}
```

```math
2^{13}\cdot5^2\cdot11^2\equiv11\pmod{27}.
\tag{3.11}
```

所以

```math
\boxed{C\equiv11t,\qquad D\equiv11t^2\pmod{27}.}
\tag{3.12}
```

把 (3.9)、(3.12) 一次代入 checker 重建的完整 depth-`10` normalized polynomial，125 个原 monomials 在模 `27` 下坍缩成**唯一单项式**：

```math
\boxed{
\frac{\mathscr E_3}{3^{10}}
\equiv9t^2x^3\pmod{27}.}
\tag{3.13}
```

因此

```math
\boxed{
\frac{\mathscr N_{63}^{(3)}}{3^{12}}
\equiv t^2x^3\pmod3.}
\tag{3.14}
```

而 `t` 为单位，`t^2≡1 mod3`；(3.8) 又给

```math
x\equiv2^m\equiv(-1)^m\pmod3.
\tag{3.15}
```

故最终

```math
\boxed{
\frac{\mathscr N_{63}^{(3)}}{3^{12}}
\equiv(-1)^m\not\equiv0\pmod3.}
\tag{3.16}
```

即

```math
\boxed{v_3(\mathscr N_{63}^{(3)})=12.}
\tag{3.17}
```

这是 exact equality，不是 `>=12`。

因此：

```math
\boxed{
\begin{array}{c}
v_3(a_3)=1,\ v_3(a_2)\ge2,\ v_3(2K-9)\ge3\\[1mm]
\Longrightarrow\\[1mm]
v_3(\mathscr N_{63}^{(3)})=12,
\end{array}}
\tag{3.18}
```

并且结论与 `v_3(f)` 完全无关。deeper-central fixed `3` 对 third-order positive parent只贡献偶 parity。

deeper-central 片的这个 exact even-depth 结论独立保留。旧 generic
central-depth-`2` 的 `v3(N3)=10` 已失效。新
[`fixed3-terminal-spill.md` §5](../RESEARCH.md#a2-fixed3)（原始记录 SRC-0109）
独立将全部 `a3`-shallow 的赋值重建为 `12`，覆盖 central exact-depth `2`，
但不使用旧 depth `10` 路线。

---

<a id="a2-08-detail-src-0107-16-4"></a>
#### `eta=1` 唯一 odd-`3` type 中 `a_2`-shallow f-contact 不存在

这一节只处理 `eta=1`，不把它误写成任意 `eta` 的结论。

`endpoint-lattice.md` 的 Gaussian-support classification 在 `eta=1` 最终只留下五型，其中 `v_3(k_h)` 为奇数的唯一类型是

```math
\boxed{(d,c_Q,k_h,\mathrm{slot})=(2,7,3,-).}
\tag{4.1}
```

因此若再处于 `a_2`-shallow channel：

```math
v_3(a_2)=1,
\qquad
v_3(a_3)\ge2,
\tag{4.2}
```

写

```math
a:=a_2/3\in\mathbf Z_3^\times.
\tag{4.3}
```

反设

```math
3\mid f.
\tag{4.4}
```

由

```math
f=5^\lambda q+2c_u,
\qquad
Q_0=c_Qq=5^M+2^mgc_u,
\tag{4.5}
```

以及

```math
M=2m-1,
\qquad
\lambda=m-d=m-2,
\tag{4.6}
```

令

```math
s:=(-1)^m.
```

模 `3` 时 (4.4) 给

```math
q\equiv s c_u.
\tag{4.7}
```

而 `c_Q=7≡1`、`M` 为奇数，所以 (4.5) 的 `Q_0` identity 给

```math
s c_u=-1+s g c_u.
```

也即

```math
\boxed{s c_u(1-g)=-1\pmod3.}
\tag{4.8}
```

若 `g≡1`，左边为零，立即矛盾；因此

```math
\boxed{g\equiv-1\pmod3.}
\tag{4.9}
```

另一方面，negative high slot 的 exact factor equality 是

```math
\boxed{H_0-Y_2=\frac{3g^2}{2},}
\tag{4.10}
```

其中

```math
Y_2=a_2c_Q5^d.
\tag{4.11}
```

现在除以 `3` 并模 `3`。原拼接分子

```math
\alpha=TK+a_3
```

在 (4.2) 下满足

```math
\frac\alpha3\equiv a\pmod3.
\tag{4.12}
```

又

```math
H_0=c_u\frac\alpha\omega,
\qquad
f=g\omega+c_u.
```

由 (4.4)、(4.9)：

```math
\frac{c_u}{\omega}\equiv-g\equiv1\pmod3.
```

所以

```math
\boxed{H_0/3\equiv a\pmod3.}
\tag{4.13}
```

同时 `c_Q5^d=7\cdot25≡1 mod3`：

```math
\boxed{Y_2/3\equiv a\pmod3.}
\tag{4.14}
```

于是 (4.10) 除以 `3` 后左边模 `3` 为零；右边却是

```math
\frac{g^2}{2}\equiv\frac12\equiv2\pmod3.
\tag{4.15}
```

矛盾。

因此严格得到

```math
\boxed{
\eta=1,\ (d,c_Q,k_h,slot)=(2,7,3,-),\ v_3(a_2)=1
\Longrightarrow
3\nmid f.}
\tag{4.16}
```

范围更正和撤回记录见 [研究审计](../RESEARCH.md#a2-retired)。

---


<a id="a2-08-detail-src-0108-9-1"></a>
#### `a_2`-shallow odd-`3` channel

固定 `Z≡1 mod4` orientation 的第二个 odd-`3` endpoint channel：

```math
\boxed{
v_3(a_2)=1,
\qquad
v_3(a_3)\ge2.}
\tag{1.1}
```

写

```math
a_2=3a,
\qquad 3\nmid a.
\tag{1.2}
```

`endpoint-lattice.md` §16.11 已严格证明

```math
\boxed{
e_3:=v_3(k_h)\in\{1,3\},}
\tag{1.3}
```

同时 sphere norm 的总 `3`-depth为 `4`。令 high-2 factor 的方向为

```math
\boxed{
H_0+\varepsilon Y_2=\frac{g^2k_h}{2},
\qquad
\varepsilon\in\{-1,+1\},}
\tag{1.4}
```

以及

```math
Y_2=a_2c_Q5^d.
\tag{1.5}
```

则另一个 low-2 factor 是 `H_0-epsilon Y_2`，两者 `3`-进深度精确为

```math
\boxed{
\bigl(v_3(H_0+\varepsilon Y_2),
      v_3(H_0-\varepsilon Y_2)\bigr)
=(e_3,4-e_3).}
\tag{1.6}
```

---

<a id="a2-08-detail-src-0108-9-2"></a>
#### 假设 `3|f` 后的两个 normalized units

现在进入旧 fixed sheet

```math
\boxed{3\mid f.}
\tag{2.1}
```

由 `primitive-reduction.md`

```math
H_0=c_uW_q,
\qquad
\alpha=\omega W_q,
\qquad
f=g\omega+c_u.
\tag{2.2}
```

当前 `a_2`-shallow channel 中

```math
\alpha=TK+a_3,
\qquad
\frac\alpha3\equiv a\pmod3,
\tag{2.3}
```

因为 `K≡a_2 mod9`、`a_3` 至少含 `3^2`，且 `T=10^m≡1 mod3`。

由 (2.1),(2.2)，`g,omega,c_u` 都是 `3`-units 且

```math
\frac{c_u}{\omega}\equiv-g\pmod3.
\tag{2.4}
```

所以

```math
\boxed{
\frac{H_0}{3}\equiv-ag\pmod3.}
\tag{2.5}
```

定义

```math
\boxed{B:=c_Q5^d.}
\tag{2.6}
```

则

```math
\boxed{
\frac{Y_2}{3}\equiv aB\pmod3.}
\tag{2.7}
```

这里 `B` 是 unit，因为 odd-`3` channel 已有 `3∤c_Q`。

---

<a id="a2-08-detail-src-0108-9-3"></a>
#### exact factor depths 决定 `epsilon B/g`

<a id="a2-08-detail-src-0108-9-4"></a>
#### `e_3=1`

此时 high-2 factor 深度为 `1`，另一个 factor 深度为 `3`。因此

```math
3^2\mid
\frac{H_0-\varepsilon Y_2}{3}.
```

特别地模 `3`：

```math
-ag-\varepsilon aB\equiv0.
```

约去 unit `a`：

```math
\boxed{\varepsilon B\equiv-g\pmod3.}
\tag{3.1}
```

<a id="a2-08-detail-src-0108-9-5"></a>
#### `e_3=3`

现在 high-2 factor 本身深度为 `3`，所以

```math
3^2\mid
\frac{H_0+\varepsilon Y_2}{3}.
```

由 (2.5),(2.7)：

```math
-ag+\varepsilon aB\equiv0,
```

即

```math
\boxed{\varepsilon B\equiv g\pmod3.}
\tag{3.2}
```

为统一记号，令

```math
\sigma=
\begin{cases}
-1,&e_3=1,\\
+1,&e_3=3.
\end{cases}
```

则 (3.1),(3.2) 可写成

```math
\boxed{\varepsilon B\equiv\sigma g\pmod3.}
\tag{3.3}
```

---

<a id="a2-08-detail-src-0108-9-6"></a>
#### source `Q_0` identity 强迫唯一 orientation

另一方面，source split 给

```math
f=5^\lambda q+2c_u,
\qquad
Q_0=c_Qq=5^M+2^mgc_u,
\qquad
\lambda=m-d.
\tag{4.1}
```

由 `3|f`：

```math
q\equiv(-1)^\lambda c_u\pmod3.
\tag{4.2}
```

代入第二式：

```math
c_Q(-1)^\lambda c_u
\equiv
(-1)^M+(-1)^mgc_u
\pmod3.
```

约去 `c_u`，再用 `lambda=m-d` 与 `B=c_Q(-1)^d`：

```math
\boxed{
B\equiv g+\delta c_u^{-1}\pmod3,}
\tag{4.3}
```

其中

```math
\boxed{
\delta:=(-1)^{M+m}=(-1)^{m-\eta},
\qquad
\eta=2m-M.}
\tag{4.4}
```

把 (3.3) 写成

```math
B\equiv\sigma\varepsilon g.
```

与 (4.3) 比较：

```math
\delta c_u^{-1}
\equiv
(\sigma\varepsilon-1)g.
\tag{4.5}
```

左边是 unit，因此右边不能为零。于是

```math
\boxed{\sigma\varepsilon=-1.}
\tag{4.6}
```

这立即给出本文主 selector：

```math
\boxed{
\begin{array}{c|c}
e_3&\varepsilon\\ \hline
1&+1\\
3&-1
\end{array}}
\tag{4.7}
```

也即

```math
\boxed{
e_3=1\Longrightarrow\text{positive high-2 slot},}
\tag{4.8}
```

```math
\boxed{
e_3=3\Longrightarrow\text{negative high-2 slot}.}
\tag{4.9}
```

所以 `f`-contact 并不是一个可同时出现在两张 Gaussian sheets 上的自由异常；它严格选中其中一张。

---

<a id="a2-08-detail-src-0108-9-7"></a>
#### 同时固定三个 source-unit phases

由 (4.6)，`sigma epsilon=-1`，所以 (3.3) 进一步给

```math
\boxed{B\equiv-g\pmod3.}
\tag{5.1}
```

而 (4.5) 化成

```math
\delta c_u^{-1}\equiv g,
```
故

```math
\boxed{gc_u\equiv\delta=(-1)^{m-\eta}\pmod3.}
\tag{5.2}
```

再由 `f=gomega+c_u≡0 mod3`：

```math
\boxed{
\omega\equiv-\delta
=(-1)^{m-\eta+1}\pmod3.}
\tag{5.3}
```

因此 general `a_2`-shallow `f`-contact 不仅选择 slot，还把

```math
(c_Q5^d,\ gc_u,\ \omega)
```

的全部 first `3`-adic unit phase固定下来。

用 `S=2^{M+m+1}gc_Q5^d`、`beta=Somega` 还可校验

```math
S\equiv\delta,
\qquad
\boxed{\beta\equiv-1\pmod3.}
\tag{5.4}
```

这与 §16.11 已有 `3∤beta` 完全一致，而不是新的矛盾；故本文不把 (5.4) 误写成 closure。

---

<a id="a2-08-detail-src-0108-9-8"></a>
#### `eta=1` 旧异常成为立即推论

`fixed3-exception-collapse.md` 中 `eta=1` 唯一 odd-`3` survivor 是

```math
(d,c_Q,k_h,slot)=(2,7,3,-).
\tag{6.1}
```

这里

```math
e_3=v_3(k_h)=1,
\qquad
\varepsilon=-1.
```

但 (4.7) 对 `e_3=1` 强迫 `epsilon=+1`。矛盾。

因此旧结论

```math
\boxed{
\eta=1,\ a_2\text{-shallow}
\Longrightarrow 3\nmid f}
\tag{6.2}
```

现在不再依赖该单点的专门 high-factor 数值 `3g^2/2`；它只是 general orientation selector 的一个特例。

---


<a id="a2-08-detail-src-0108-417-1"></a>
#### `已严格完成`：`eta=2` contact 只剩八个 positive slot 类型

固定 `eta=2m-M=2`，`m,M` 不设上界。endpoint (16.1) 给

```math
G=\frac{c_Q\chi}{w}\,2^{-3}5^{d-3},\qquad
\chi=1+H/5^{M-1}>1.
```

若 `d>=5`，由 `cQ>=3,w<843/1000` 得
`G>(3/8)5^2/(843/1000)>1212/125`，超过全部 high-2 slots，故 `d<=4`。
对 `d=1,...,4`，(16.2) 给以下严格有界的奇整数 product：

```math
16\,5^{3-d}\,s_\pm\frac{837}{1000}\frac{19}{20}
<c_Qk_h<
16\,5^{3-d}\,s_\pm\frac{843}{1000},
```

其中下/上界分别取 endpoint 的 `s±` 下/上端点：
`s- in (393/125,1607/500)`、`s+ in (2389/500,606/125)`。
逐个因子分解这些有界 products，先施加 `cQ=3 mod4`、`3∤cQ`、`5∤cQ`、
`kh` 奇与 `v3(kh) in {1,3}`，共有 `27` 个粗类型。
再施加 Gaussian norm 的严格支持条件 `5∤kh`、
`p|kh,p=3 mod4 =>p=3`，以及本文 selector，恰剩

| `d` | `(cQ,kh,slot)` |
| --- | --- |
| `1` | `(7,219,+)`, `(31,51,+)`, `(511,3,+)`, `(523,3,+)`, `(527,3,+)`, `(539,3,+)` |
| `2` | `(103,3,+)`, `(107,3,+)` |

所以这个完整无界 source family 满足

```math
\boxed{\eta=2,\ a_2\text{-shallow},\ 3\mid f
\Longrightarrow d\le2,\quad v_3(k_h)=1,\quad\varepsilon=+1.}
```

特别地，`eta=2` 的全部 negative high-2 / `e3=3` contact sheets 与全部
`d>=3` contact 已严格排除。八型的 `N3` 最终 parity、其它 `eta` 与 non-`3`
supplier 仍待证；这是有限 slot 分类覆盖无界 `m,M`，不是原候选有限枚举。


来源：`SRC-0107:16–509`；`SRC-0108:9–377`；`SRC-0108:417–460`。原文保全，当前论证以本节为准。

<a id="a2-09"></a>
### A2-09　实际 A3、shared 7 与唯一整数余数恢复

**状态：已严格完成。** 列明子片的 inert label、gcd≤11、两型真实整数核；局部 lift 可无限存在。

依赖：[A2-06](#a2-06)、[A2-08](#a2-08)

核对：`a2-contact-orientation`

<a id="a2-09-detail-src-0108-475-1"></a>
#### 作用域与唯一实际归一化

所有结果沿用 `Z=1`、`a2`-shallow f-contact 与真实 high-2 allocation；
仅 §9.5 起专门限制为 `eta=2` shared-`7` 的两个 surviving slots。
`A3` 始终指正 source 整数 `Ug omega-Kcu`，不与第三分子 `a3` 混用。

`theta=cu/(g omega)`、`a=2^m cu²g²T` 及 actual `x,y,w,J,R,P3`
的唯一完整推导在 [`fixed3-terminal-spill.md` §5](../RESEARCH.md#a2-fixed3)（原始记录 SRC-0109）。
特别是 `J=J0-y/U,R=R0-w`；本文所有 prime-power evaluations 均使用该减向。
旧 plus-transport 的高阶 parity 链已降级，不能借其旧 `6/10` 初项或
quartic positive-carrier orientation 补上本节缺口，见
[`crt-descent-ledger.md` 方向审计](../RESEARCH.md#a2-transport)（原始记录 SRC-0096）。
下文整数 `Theta_H=(5^(3m-3)+cQ cu)/g` 与这个有理 `theta` 是不同对象。
所有 parent 与 source carrier 都接回同一十进制 coefficient plane；
没有因改写 hierarchy 而新增独立高度预算。

<a id="a2-09-detail-src-0108-475-2"></a>
#### source 奇数因子及与 `pC` 的分离

沿用 `fixed3-terminal-spill.md` 的正整数
`A3=Ug omega-Kcu`，本节仍在 `Z=1`、`a2`-shallow f-contact 及真实 high-2 allocation。
原 endpoint 的 `Wq=3Z mod4`、`H0=cu Wq`、`cu=1 mod4` 给 `H0=3 mod4`。
又 `B=cQ5^d=3 mod4`，而 high factor `H0+epsilon Y2=g^2 kh/2` 被 `8` 整除，
所以

```math
e_3=1,\ \varepsilon=+1\Longrightarrow a_2\equiv3\pmod4,\qquad
e_3=3,\ \varepsilon=-1\Longrightarrow a_2\equiv1\pmod4.
```

`omega` 为 odd，因为它整除 odd 拼接分子 `alpha=TK+a3`。
`K=9*10^M+10a2`、`M>=11` 给 `K/2=a2 mod4`，`U=3 mod4`。
`g=2^(t-1)rho`、`t>=3` 给 `v2(g)>=2`。因此

```math
\frac{\mathscr A_3}{2}
\equiv U\frac g2\omega-\frac K2c_u\pmod4
\in\{1,3\},\qquad v_2(\mathscr A_3)=1.
```

它等于 `3 mod4` 恰在以下两片：

```math
\bigl(v_2(g)=2,\ e_3=1,\varepsilon=+1\bigr)
\quad\text{or}\quad
\bigl(v_2(g)\ge3,\ e_3=3,\varepsilon=-1\bigr).
```

设其中一片还满足 `v3(A3)` 为偶数。除去全部 binary 与 `3` content 的正整数

```math
\mathscr A_3^\circ:=\frac{\mathscr A_3}{2\,3^{v_3(\mathscr A_3)}}
\equiv3\pmod4,\qquad\gcd(\mathscr A_3^\circ,6)=1
```

必含某枚 `r!=3,r=3 mod4` 到奇数次。这是一个实际 source carrier 的
parity consequence。特别在 `v3(A3)=2` 时，`N3` 的 depth `9` 可由 fixed `3`
支付，但上述片仍另外强迫一枚 non-`3` inert supplier。`eta=2` 的八型中全为
`e3=1/+`，所以 `v2(g)=2,v3(A3)=2` 给这一完整无界子片的 surcharge。
没有把 `N3` 和 `A3` 自动视为两份独立高度预算。

**与 `pC` 分离。** 在 genuine external shared-outer / descendant 的唯一
`pC=24303427940647` 点，
`K=21805672591624,zeta=9250192938088 mod pC`。
真实 `F=0` 给 `J=J0`；上一专题的 actual source identity 给

```math
\vartheta=\frac{J_0+\zeta}{K+\zeta}
\equiv18367788003561\pmod{p_C},\qquad
\frac{\mathscr A_3}{g\omega}=U-K\vartheta
\equiv11023269555785\not\equiv0\pmod{p_C}.
```

checker 同时核对该 `vartheta` 在真实 `y,w` 归一化上为零。
依赖 [`outer-external-q4-root-split.md`](#a2-06)
的共同点唯一性与 genuine unit 假设，严格得到 `pC∤A3`。
因此本节强迫的 `r` 必与 terminal label `pC` 不同；尚未证明它与全部其它 old pools 分离。

<a id="a2-09-detail-src-0108-475-3"></a>
#### prime-power gcd 与 height 接口

primitive source 已给
`gcd(cu,qf g omega)=1`。令 `D3=2g omega-cu`，则

```math
\begin{aligned}
\gcd(\mathscr A_3,q)&=\gcd(q,K-9),\\
\gcd(\mathscr A_3,f)&=\gcd(f,3(K-3)),\\
\gcd(\mathscr A_3,\omega)&=\gcd(\omega,K),\\
\gcd(\mathscr A_3,g)&=\gcd(g,K).
\end{aligned}
```

第一式用 `g omega=5^lambda q+cu`；第二式用 `g omega=f-cu`；
后两式直接模 `omega,g`。这些是完整 prime-power gcd 等式。
还有

```math
\mathscr A_3=KD_3-9g\omega,\qquad
\gcd(D_3,g\omega)=1,\qquad
\gcd(\mathscr A_3,D_3)=\gcd(9,D_3)\mid9.
```

令 third-block 整数 `H_A=9Tg omega+D3 a3`；exact Euclidean identity 为

```math
D_3\alpha-T\mathscr A_3=\mathscr H_A.
```

所以对每个 `p∤30`，`D3,T` 在 `p|A3` 时均为 units，

```math
\min\{v_p(\mathscr A_3),v_p(\alpha)\}
=\min\{v_p(\mathscr A_3),v_p(\mathscr H_A)\}.
```

任何 non-`3` inert height prime `r|Wq,A3` 还满足 `r∤omega`：
否则第三个 gcd 式给 `r|K`，`alpha=omega Wq` 给 `r|a3`，`H0=cu Wq` 与
sphere 给 `r|N0`；惰性 norm 再给 `r|b2`，与 height theorem 的
`r∤gcu cQ` 矛盾。因此这里的 height overlap 被同一个 `H_A` 逐 prime-power 读取。

<a id="a2-09-detail-src-0108-475-4"></a>
#### 固定支持界

<a id="a2-09-detail-src-0108-475-5"></a>
#### 共同 saturation 的单层 `11` 上界

本节的实际 source normalization
还给出一个覆盖无界参数的完整 gcd 结论。令

```math
G_A:=\gcd(\mathscr A_3,\widehat{\mathcal T}_2,\mathscr L_{23},qf),
\qquad \mathscr L_{23}=9T/2+a_3.
```

在当前 `Z=1,a2`-shallow f-contact 中，primitive additive carrier
`That2` 为 `2,5` 单位；`K,zeta=0 mod3` 与 `theta=-1 mod3` 又使
`w=That2/a=55=1 mod3`。因此 `gcd(G_A,30)=1`。
对任意 `p∤30`，设 `p^j|G_A`。primitive 假设使
`a=2^m cu²g²T`、`g omega`、`cu` 均为 `p`-进单位。
由于 `gcd(q,f)=1`，完整 `p^j` 必落在其中一侧。
`q` 侧给 `theta=1 mod p^j,K=9 mod p^j`；`f` 侧给
`theta=-1 mod p^j,K=3 mod p^j`。真实减向表达式满足

```math
\begin{aligned}
w(K,\zeta,1)=-26-18\zeta+(K-9)(K-9-4\zeta),\\
w(K,\zeta,-1)=-26-18\zeta-3(K-3)(K+9+4\zeta).
\end{aligned}
```

`p^j|L23` 给 `zeta=-9/2 mod p^j`，而 `p^j|That2` 给 `w=0`。
两侧都得到 `p^j|55`。故

```math
\boxed{G_A\mid11.}
```

这只限制所列四对象的共同 saturation，不是整个 `qf` 池的支持结论。
该唯一一层还不能进入 descendant common：在两种 `11` 点，真实
`y=Yd/a` 分别等于

```math
y(9,-9/2,1)=-3^4\,47/16\equiv2\pmod{11},\qquad
y(3,-9/2,-1)=-3^4\,7/16\equiv1\pmod{11}.
```

上述 `16,a,g omega,cu,T` 在 `11` 上均为单位；
`GDelta|widehat D63`、`Yd=g 2^m widehat D63` 因而与这些单位值矛盾。
结合 `GDelta|That2`，严格得到

```math
\boxed{\gcd(\mathscr A_3,\mathscr L_{23},qf,G_\Delta)=1.}
```

所以本文 source surcharge 的 non-`3` supplier 无法同时复用完整
denominator saturation 与 descendant common。未饱和的 `q/f` 接触、
仅单侧 outer、height overlap 等仍不受这个四对象结论自动排除。

<a id="a2-09-detail-src-0108-475-6"></a>
#### 未饱和 denominator / descendant 交集

不加 `L23` 条件仍有严格
的固定支持上界。若 `p∤30`、`p^j|A3,q,GDelta`，上述单位推导使
`K=9,theta=1 mod p^j`。由 `GDelta|That2,Yd`，真实 `w,y` 都为零，
而它们的差在该 source sheet 上恒为

```math
y(9,\zeta,1)-w(9,\zeta,1)=-4687/16=-43\cdot109/16.
```

若 `p^j|A3,f,GDelta`，则 `K=3,theta=-1 mod p^j`，
`y(3,zeta,-1)=-567/16=-3^4\cdot7/16`。结合当前 `GDelta` 为 `30` 单位，得

```math
\boxed{\gcd(A3,q,G_\Delta)\mid43\cdot109,\qquad
       \gcd(A3,f,G_\Delta)\mid7.}
```

两侧 surviving depth 都至多一层。`109=1 mod4` 不供应 inert parity。
`q` 侧还由 `w=0` 得 `zeta=-13/9`；此时 `R0=0`，实际 outer evaluations 为

```math
\Phi_2=-784/9,\qquad \Phi_4=1000/9.
```

它们在 `43,109` 上都为单位。因此 `A3` 的 `q`-side descendant overlap
不能同时支付任何一侧 outer cofactor。`f` 侧的 `7` 点为
`(K,zeta,theta)=(3,4,-1) mod7`；两 outer values 确实都为零。
这只是必要源值兼容，不能把该点写成 Exact Lift 解，也不能套用旧
fixed-`7` label 的 `K=1` 排除；它是不同的 residue sheet。

<a id="a2-09-detail-src-0108-475-7"></a>
#### 真实 height / descendant 交集

只对本文强迫的 non-`3` inert prime
读取 height。设
`j=min(vp(A3),vp(Wq),vp(GDelta))>=1`。
前述 height lemma 已给 `p∤omega`，且 `p∤30gcu`，所以
`alpha=omega Wq` 使 `zeta=-K mod p^j`。
`A3=0` 给 `theta=U/K mod p^j`；`K,U` 也都是单位。
在真实 source sheet 上精确有

```math
y(K,-K,U/K)=\frac3{16}\mathcal Y_A(K),\qquad
w(K,-K,U/K)=\frac{\mathcal W_A(K)}{U^2},
```

```math
\begin{aligned}
\mathcal Y_A&=11K^2-240K+432,\\
\mathcal W_A&=21K^4-342K^3+2002K^2-4896K+4455.
\end{aligned}
```

两者的整数 Bezout identity 为

```math
\begin{aligned}
&(1999434528K^3-28611870921K^2+133944686430K-202282077546)\mathcal Y_A\\
&\quad +(20781450135-1047322848K)\mathcal W_A
=3^{10}\cdot7\cdot12569471.
\end{aligned}
```

因此完整 prime-power 共深度只可能为 `p=7` 或 `p=12569471`，且 `j<=1`；
后者也是 `3 mod4` 的素数，checker 在确定性范围内核验素性。
在 `12569471` 的唯一共同点，`K=-267471,zeta=267471`，`U` 为单位，
`Phi2=12143998,Phi4=4798615 mod p`，故它不能支付任一 outer cofactor。
在 `7` 的唯一共同点仍是上述 `(3,4,-1)`，局部源值兼容而未关闭。
这些结论只限制 inert part 的 `A3/Wq/GDelta` 共同层；不能对所有
`p|alpha` 忽略 `omega` content，也不排除只有 height、没有 descendant
的 supplier。把 source、height、descendant 及 outer 两侧同时复用的
剩余必要标签现已压成该单层 `7` sheet，不能据此新增一份高度预算。

<a id="a2-09-detail-src-0108-475-8"></a>
#### 允许的 shared-`7` sheet

<a id="a2-09-detail-src-0108-475-9"></a>
#### `eta=2` 的两个 slot

将上述实际
`K=3,zeta=4,theta=-1 mod7` 与原 prefix、sphere 和 high-factor rows
联立。所有幂的模 `7` 周期整除 `6`，所以只需完整审计
`m mod6` 以及 `cu,g` 的全部 `7`-进单位。令 `M=2m-2,lambda=m-d`，
使用的必要原式是

```math
\begin{gathered}
a_2=(3-9\,10^M)/10,\qquad a_3=-3\,10^m,\qquad
b_2=2^{M+m+1}c_ug,\\
q=-2c_u5^{-\lambda},\qquad
c_Qq=5^M+2^mc_ug,\\
(c_Q5^d)^2[(9b_2/2)^2+a_2^2]+g^2a_3^2=0,\qquad
c_Q5^d a_2=g^2k_h/2\pmod7.
\end{gathered}
```

其中最后一式用 `eta=2` 已证明的 positive high-2 orientation；
球面式用 `H0=cu Wq=0`。对 §8 的八个 slot，这个完整单位审计
只剩以下四个必要 states（所有表项除 `m` 外均为模 `7`）：

| `(d,cQ,kh)` | `m mod6` | `(cu,g,a2,a3)` |
| --- | --- | --- |
| `(1,31,51)` | `2` | `(4,4,2,1)` |
| `(1,31,51)` | `5` | `(3,3,2,6)` |
| `(1,527,3)` | `2` | `(6,5,2,1)` |
| `(1,527,3)` | `5` | `(1,2,2,6)` |

所以其余六个 `eta=2` contact slot 以及这两型的 `m!=2 mod3`，
都不能复用 `A3/Wq/GDelta` 的单层 `7` 来同时支付 outer parity。
这是周期性必要条件覆盖无界 `m,M`，不是完整 Exact Lift 解枚举。
四个 remaining local states 和不作此共同复用的 carriers 仍待证。

<a id="a2-09-detail-src-0108-475-10"></a>
#### 原 source 的无限 `7`-进 lift

这个
边界可以用无界局部构造证明。固定两种 surviving slot 与任意
`m>=7,m=2 mod3`，取 `M=2m-2`、`B=cQ5^d`，并把 positive high-factor
代入原式，得到三个整数多项式

```math
\begin{aligned}
F_Q&=B(g\omega-c_u)-5^{M+m}-10^mc_ug,\\
F_P&=\omega(g^2k_h-2Ba_2)-2c_u[10^mK+a_3],\\
F_S&=(g^2k_h-2Ba_2)^2-4g^2a_3^2-B^2(81b_2^2+4a_2^2),
\end{aligned}
```

这里 `K=9*10^M+10a2,b2=2^(M+m+1)cu g`。
固定 `cu,g` 为各自允许的 `7`-进单位，以 `(omega,a2,a3)` 为未知。
上述四个 base states 的 Jacobian determinant 分别为 `3,3,4,4 mod7`；
故多变量 Hensel lemma 给每个 base state 唯一的无限 source lift。

checker 还完整审计 `m mod42`（全部模 `49` 幂的周期）及
`cu=cv+7dc,g=gv+7dg` 的 `49` 对首 lift digits。每个 slot / exponent phase
都至少有 `17` 个 lifts，使

```math
v_7(A3)=v_7(Wq)=v_7(That2)=v_7(Yd)
=v_7(\Phi_2^{actual})=v_7(\Phi_4^{actual})=1.
```

`Phi_j^actual` 此处使用真实 `R=R0-w`，不是把 `R0` 继续代到模 `49`。
单位尺度使 `v7(GDelta)=1`；`Jsource=3 mod7` 又给 `C=0 mod7`，
而 `D=2^m5^d g` 为单位，所以两个 outer denominators `D±C` 也为单位。
因此这些 lifts 同时保持真实两个 outer cofactors 的 `7` 深度为奇数 `1`。
同一光滑 chart 可无限提升，所有已经核验的 depth-`1` 值在提升后仍为 `1`。
这证明单独的 `7`-进 source/sphere/plane 与这些 carrier parity
相容，不证明正整数 decimal window、全局 prime support 或 Exact Lift 解存在。
若要关闭这张 sheet，必须再使用这些局部条件尚未控制的真实整数/位数或
其它 source allocation；不能把单层共深度或下一字层枚举改写成不存在性。

<a id="a2-09-detail-src-0108-475-11"></a>
#### 同源 `N3` 的下一字层与 odd-depth lift

使用 `fixed3-terminal-spill.md` §5 的唯一
实际 `P3`，令

```math
K=3+7k_7,\qquad\zeta=4+7z_7,\qquad\vartheta=-1+7h_7,\qquad
V_7:=k_7+z_7+1=\frac{\alpha}{7T}\pmod7.
```

在本节单位范围内 `N3` 与 `P3` 的 prefactors 均为 `7` 单位。
完整整数多项式展开严格给

```math
P3/7^2\equiv h_7^2-2V_7^2
=(h_7-3V_7)(h_7+3V_7)\pmod7.
```

两种 `eta=2` slot 的完整 source 三行首阶展开又给
`h7-3V7=5m mod7`；checker 对全部 `m mod42` 先作符号线性化，
然后审计所有 free first digits。因此

```math
\boxed{P3/7^2\equiv2m(V_7+2m)\pmod7.}
```

若 `7∤m` 且 `V7!=-2m mod7`，就有 exact depth `v7(N3)=2`，
该完整无界 word 子片不由 `7` 支付 third parity。
若 `7|m` 或 `V7=-2m`，仅凭这个初项得到 depth 至少 `3`；
不能把 zero digit 当作 odd 或 even。`V7` 是真实 height word，
没有为它新增独立预算。局部 `7` source compatibility 与全局整数关闭
仍必须区分。

进一步对完整 source 行作下一次 Hensel lift，得一个严格的局部奇数深度证书。
设 `m=14 mod21`，即当前允许相位且 `7|m`。checker 遍历 powers 模 `343`
的完整共同周期 `m mod294`，每型的 `14` 个 exponent phases，以及
`cu=cv+7dc,g=gv+7dg` 的 `49` 对首 digits；更高 free digits 暂取零，
三个 implicit variables 唯一提升到模 `343`。每型、每相位有
`12`–`17` 个已核验点同时满足

```math
v_7(A3)=v_7(Wq)=v_7(That2)=v_7(Yd)
=v_7(\Phi_2^{actual})=v_7(\Phi_4^{actual})=1,
\qquad v_7(N3)=3.
```

最后的 exact `3` 来自完整 `350` 项 `P3` 模 `2401` 的非零值，
不是首项为零后的 parity 猜测。由于 universal sheet expansion 整除 `49`，
`(K,zeta,theta)` 的模 `343` 值已确定 `P3 mod2401`：三个 sheet coordinates
模 `49` 的更高变化给 `P3` 的变化整除 `49²`。因此这些点的无限 source
Hensel extensions 保持上述全部 exact depths。这里显示 `7` 确可在当前
source chart 局部承担 odd third parity；仍未控制全局正窗口、整数恢复和
prime support，不能据此宣称 Exact Lift 解存在。

<a id="a2-09-detail-src-0108-475-12"></a>
#### 剩余两型的真实整数核

这一步只专门化既有 source identities，
不增加 product budget。两型均为 `d=1,cQ kh=1581`。给定 `m,cu`，

```math
M=2m-2,\quad T=10^m,\quad N=10^M,\quad B=5c_Q,
\quad b_3=B\,2^{3m-1}c_u,
```

```math
\frac{2(837/1000)}{5c_Q}(5/4)^m<c_u
<\frac{2(843/1000)}{5c_Q}(5/4)^m.
```

原整数 source quotient（不同于 `vartheta=cu/(g omega)`）为

```math
\Theta_H=\frac{5^{3m-3}+c_Qc_u}{g}\in\mathbb Z_{>0},\qquad
\omega=\frac{\Theta_H+2^m5^{m-1}c_u}{c_Q}\in\mathbb Z_{>0}.
```

所以只需考虑 `5^(3m-3)+cQ cu` 的正除数 `g`，并核对 `omega` 的整性。
`b2=2^(3m-1)cu g`；实际 positive high-factor window 还给
`2389/(250kh)<g/T<1212/(125kh)`。
令两个实际整数

```math
\mathcal L:=B\omega+10c_uT,\qquad
\mathcal E:=\frac{\omega g^2k_h}{2}-9c_uTN.
```

直接展开原 concatenation plane 得
`E-L a2=cu a3`，符号为减号。
source 的 `20<cQ omega/(2^m5^(m-1)cu)<21` 又给
`30cuT<L<31cuT`。把 `E-cuT` 作普通 Euclidean division：

```math
\mathcal E-c_uT=\mathcal L Q_E+R_E,\qquad 0\le R_E<\mathcal L.
```

真实 `1<a3/T<251/250` 严格等价于本次恢复所需的

```math
\boxed{a_2=Q_E,\quad 0<R_E<c_uT/250,\quad c_u\mid R_E,
\quad a_3=T+R_E/c_u.}
```

若 quotient 不等于 `a2`，相邻整数会把 `a3` 移动超过 `30T`，
所以没有第二个 numerator candidate。sphere 剩下一个精确整数核对：

```math
\boxed{k_h^2g^2=81b_3^2+4a_3^2+4k_hBa_2.}
```

最后仍须检查 numerator/denominator digit windows、既约性和本节
carrier valuations。每个 `(m,cu,g)` 至多恢复一组 `(a2,a3)`；
`m` 无上界，不能因每个固定参数只有有限 candidates 就宣称 A2 有限或为空。

在实际 surcharge 子片 `v2(g)=2`，source mod `8` 给
`cu=5^m mod8`。联立已证明的 `3` 与 `7` phase 后，完整必要 CRT 表为

| `(cQ,kh)` | `m mod6` | `cu mod168` | `g mod168` |
| --- | --- | --- | --- |
| `(31,51)` | `2` | `25` | `4` |
| `(31,51)` | `5` | `101` | `52` |
| `(527,3)` | `2` | `41` | `68` |
| `(527,3)` | `5` | `85` | `44` |

这个表与严格 `cu` interval、`5∤cu` 及 `cu` 只含 `1 mod4` 素因子相交，
给有限参数证书：第一型所有 `7<=m<68`、第二型所有 `7<=m<80`
都没有可能的 `cu`。首个 interval/unit survivors 分别是
`(m,cu)=(68,42193)` 与 `(80,35993),(80,36161)`；它们尚未通过上述
divisor、remainder、sphere 等检查，不能称为 Exact Lift candidates。
这个 lower-length certificate 不为无界 `m` 提供上界。

<a id="a2-09-detail-src-0108-475-13"></a>
#### 实际 fixed-`3` word 与剩余 parity 供应

上述精确 sphere 取消式
还控制真实 shallow prefix。写 `kh=3kappa,a2=3A2`，并用 `9|a3`；
除去共同 `9` 后模 `3` 得

```math
\kappa^2g^2=\kappa BA_2\pmod3.
```

对 `(31,51)` 与 `(527,3)`，均有 `kappa B=1 mod3`，且 `g²=1 mod3`，
所以严格强迫

```math
\boxed{k_3:=K/3\equiv a_2/3\equiv1\pmod3.}
```

这不是重新分配一份 source budget。将这个真实 prefix word 代入
`fixed3-terminal-spill.md` §6 已核验的 collision form，令
`r3=A3/(27g omega)`，两型的完整 fixed-`3` 状态为

| 实际 `A3` 状态 | `v3(N3)` | `3` 能否供应 odd parity |
| --- | --- | --- |
| `v3(A3)=2` | `9` | 可以 |
| `v3(A3)=3,r3=2 mod3` | `10` | 不可以 |
| `v3(A3)=3,r3=1 mod3` | 由下一初项决定 | 见下式 |
| `v3(A3)>=4` | `10` | 不可以 |

理由是 corrected depth-`10` 初项在 `k3=1` 时就是 `1-r3`，与
`a3/(9T)` 的更深 word 无关。在 `r3=1 mod3` 上写
`k3=1+3j,r3=1+3s,z=a3/(9T)`，同源完整 `P3` 再给

```math
N_3/3^{11}=\text{unit}\cdot[1-s+z(j-1)]\pmod3.
```

括号非零时 exact depth 为 `11`，仍供应 odd parity；为零时只能记
`v3(N3)>=12`。完整全系数推导集中在
[`fixed3-terminal-spill.md` §6](../RESEARCH.md#a2-fixed3)（原始记录 SRC-0109）。
特别地，完整无界子片

```math
v_3(A3)\ge4,\qquad7\nmid m,\qquad V_7\not\equiv-2m\pmod7
```

同时有 `v3(N3)=10,v7(N3)=2`。方向审计已证明正第三阶 carrier
`-N3` 去除 binary/`5` content 后为 `3 mod4`；这些偶数 `3,7` 深度
不能支付它的 inert parity。因此该子片必有一枚
`ell=3 mod4,ell!=3,7` 到奇数次。它是与 shared-`7` 不同的供应标签，
尚未证明与全部其它 pools 分离，也不自动新增独立 height budget。

<a id="a2-09-detail-src-0108-475-14"></a>
#### 原 source 的无限 `3`-进 lift

只对这两个 `d=1` 型，
写 `a2=3A,a3=9Z,kh=3kappa,B=5cQ`，原 §9 的三行精确约成

```math
\begin{aligned}
B(g\omega-c_u)-5^{3m-2}-Tc_ug&=0,\\
\omega(\kappa g^2-2BA)-2c_u[T(3N+10A)+3Z]&=0,\\
\kappa^2g^2-4\kappa BA-9b_3^2-36Z^2&=0,\qquad
b_3=B2^{3m-1}c_u.
\end{aligned}
```

第二行从原 plane 除 `3` 得到，第三行从原 sphere 除 `9g²` 得到，
不是独立的 projective approximation。模 `3` 的唯一单位 base 为
`g=-B,cu=(-1)^m/g,omega=-(-1)^m,A=1`，而 `Z` 自由。
固定 `(g,Z)`、以 `(omega,A,cu)` 为 implicit variables 时，Jacobian 为

```math
\begin{pmatrix}-1&0&0\\-B&(-1)^mB&1\\0&-1&0\end{pmatrix}\pmod3,
\qquad\det=-1.
```

因此每个已核验 source 点均能 Hensel 提升到任意 `3`-进深度。
checker 完整遍历 `m mod18` 的六个允许相位、`g mod81` 的 `27` 个
允许类以及 `Z mod81` 的 `81` 类；原 powers 模 `81` 的共同周期为 `18`。
每个型、每个相位的 `2187` 个 source 点均分为

| 实际 `N3` 初项状态 | 数量 |
| --- | ---: |
| exact depth `9` | `1458` |
| exact depth `10` | `486` |
| depth-`11` 初项为 `1` | `81` |
| depth-`11` 初项为 `2` | `81` |
| depth 至少 `12` | `81` |

这证明上述原 source 行的 `3`-进必要条件不能统一消去 fixed-`3` odd supplier。
它只给局部 source 兼容点，未满足十进制正窗口、global prime support、
整数 divisor/remainder 等条件，不能称为 Exact Lift 解。

<a id="a2-09-detail-src-0108-475-15"></a>
#### 尚未关闭的核心

这些接口把新 supplier 接回 q/f/content/height 的真实对象，但不使它们自动为空。
`H_A` 的定义本身不提供统一 height drop 或额外 product budget。
尚缺这些 carriers 的 source support 或 product-height 的统一排除；A2 仍为 `待证`。


来源：`SRC-0108:475–1027`。原文保全，当前论证以本节为准。
