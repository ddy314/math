# A1 均衡分母与完整子域证书

[证明目录](../PROOF.md)

<a id="a1-k01"></a>
### A1-K01　最低层 significand 严格递增

**状态：已严格完成。** d=-1，tau2≤tau1（特别是 b2 为十进制幂）无界为空。

依赖：[A1-02](a1-contact.md#a1-02)、[C05](common.md#c05)

核对：`a1-kernels`

<a id="a1-k01-detail-src-0089-5064-1"></a>
#### 最低层的分母 significand 必须严格递增

令 `d=s1-g=-1`，`k=s2-g>=1`，并写
```math
\tau_i=b_i/10^{m_i-1}\in[1,10),\qquad i=1,2.
```
因为 `n1=m1+g-1`、`n2=m2+k+g`，原位数范围给出
```math
r_1<10^g/\tau_1,
\qquad r_2\ge10^{k+g}/\tau_2.
```
第一块严格承担 carrier，故 `10^k r1>r2`。因此
```math
\boxed{d=-1\Longrightarrow\tau_2>\tau_1.}
\tag{LK1}
```
这严格关闭全部 `d=-1,tau2<=tau1` 的无界子域。特别地
```math
\boxed{d=-1,\quad b_2=10^{m_2-1}\Longrightarrow\varnothing,}
\tag{LK2}
```
无论第一分母、第三块和六块位数如何增长。它只是一个最低层
endpoint kernel，不排除 `tau2>tau1` 的完整最低层。


来源：`SRC-0089:5064–5087`。原文保全，当前论证以本节为准。

<a id="a1-k02"></a>
### A1-K02　balanced 且前缀深度不等的 g=0 子域

**状态：已严格完成。** 三个分母 balanced、g=0、a≠b；一般 g 的 c>b+g 子片同样排除。

依赖：[A1-02](a1-contact.md#a1-02)、[C05](common.md#c05)

核对：`a1-kernels`

<a id="a1-k02-detail-src-0089-5088-1"></a>
#### `g=0` 的 balanced-denominator / unequal-prefix-depth state 为空

设
```math
b_1=10^a u_1,\qquad b_2=10^b u_2,\qquad
b_3=10^c j,\qquad (j,10)=1,
\qquad (u_1,10)=(u_2,10)=1,
\qquad a,b,c\ge0,\quad u_1,u_2,j\ge1.
\tag{LK3}
```
这恰好表示三个分母都满足 `v2(bi)=v5(bi)`，其三个 `10`-unit
因子都无界。记 `m3=c+digits(j)`、`D2=digits(u2)`。
本节证明
```math
\boxed{g=0,\quad a\ne b,\quad\text{(LK3)}
\Longrightarrow\varnothing.}
\tag{LK4}
```
这是跨全部四层 `d=-1,0,1,2` 的无界排除；并非固定参数搜索。
更一般，当 `g>=0` 且 `c>b+g` 时，同一证明排除 (LK3) 的
`a!=b` 子域。

<a id="a1-k02-detail-src-0089-5088-2"></a>
#### 真正第三块必须同时最深

令 `q=lcm(b1,b2,b3)`、`yi=ai q/bi`、`H=q alpha/beta`。
原 exact lift 的 sphere 保证 `H` 是正整数，且
```math
H^2=y_1^2+y_2^2+y_3^2,\qquad q\alpha=H\beta.
```
第三分母的两个深度均为 `c`，原始分母拼接精确为
```math
\beta=10^{m_3+b}Q0+10^c j,
\qquad Q0=u_1 10^{a+D2}+u_2.
\tag{LK5}
```
因为 `m3>=c+1`，且 `Q0` 为 `2/5` unit，有
`v2(beta)=v5(beta)=c`。

令 `E=max(a,b,c)`。在 `a!=b` 下 `max(a,b)>=1`。若 `c<E`，
且第一或第二分母唯一达到 `E`，该 sphere 坐标为奇数，其余为偶数，
所以 `H` 为奇数。于是 `q alpha=H beta` 的左端 `2` 深度至少为
`E`，右端恰为 `c`，矛盾。若有两个分母达到正的 `E`，sphere
右端为 `2 mod4`，也矛盾。由此必有
```math
\boxed{c>\max(a,b),\qquad q=10^c l,\qquad y_3=a_3 l/j,}
\qquad l=\operatorname{lcm}(u_1,u_2,j).
\tag{LK6}
```
这一步允许 `a=0` 或 `b=0`；只在正的最大分母深度上用既约性
推出相应分子为奇数，不假定分母 `1` 的分子为 `2/5` unit。

<a id="a1-k02-detail-src-0089-5088-3"></a>
#### 同一个 word gap 的两个素数深度互相冲突

令 `A12=a1 10^n2+a2`，以及
```math
L=m_3+b-c\ge1.
```
由 (LK5) 和 `q alpha=H beta` 得精确恒等式
```math
\boxed{j(H-y_3)=l A12\,10^{n_3}-H Q0\,10^L.}
\tag{LK7}
```
由 (LK6)，`H`、`y3`、`j`、`l`、`Q0` 都为 `2/5` unit。
若 `c>b+g`，则 `n3=m3-g>L`，所以右端第二项严格较浅，得到
```math
v_2(H-y_3)=v_5(H-y_3)=L.
\tag{LK8}
```
在 `g=0` 时，这个严格范围由 `c>b` 自动成立。

令 `E0=max(a,b)`、`delta=c-E0>=1`。因为 `a!=b`，两个 sphere
坐标中，只有与较深的第一或第二分母对应的坐标在去掉
`10^delta` 后仍为 `2/5` unit；`l/u1,l/u2` 也均为 unit。因此
```math
v_2(y_1^2+y_2^2)=v_5(y_1^2+y_2^2)=2\delta.
\tag{LK9}
```
sphere gap 给 `(H-y3)(H+y3)=y1^2+y2^2`。由 (LK8)，
`H=y3 mod5`，所以 `H+y3` 为 `5` unit，故
```math
L=2\delta\ge2.
```
现在 `H-y3=0 mod4` 且两者为奇数，故 `v2(H+y3)=1`。
同一 gap 的 `2` 深度随后给
```math
L+1=2\delta,
```
矛盾。这证明 (LK4) 及其显式一般化范围。


来源：`SRC-0089:5088–5176`。原文保全，当前论证以本节为准。

<a id="a1-k03"></a>
### A1-K03　等深 word corridor 与公共模九边界

**状态：已严格完成。** equal-prefix e≥1，c>e+g 的严格 word corridor；只是必要形状。

依赖：[A1-02](a1-contact.md#a1-02)、[C05](common.md#c05)

核对：`a1-kernels`

<a id="a1-k03-detail-src-0089-5177-1"></a>
#### 剩余边界与公共模九过滤

三个分母都为十进制幂的更窄状态，已由
[global-framework §10.1](../RESEARCH.md#common-model)（原始记录 SRC-0199）
整体关闭：三个分母都是 `1 mod9`，违反公共分母条件 (D9)。
本节 (LK4) 更宽。例如分母 `(10,100,13000)` 满足 (LK3)，
而其模九类为 `(1,1,4)`，通过 (D9)；它仍被这里的实际 word/sphere
深度矛盾排除。这只是说明两项过滤的覆盖差异，不声称该分母能支持
原 exact lift。

当 `a=b=e>=1` 且 `c>e+g` 时，上面的同深比较不矛盾，而只给
```math
\boxed{m_3=3(c-e),\qquad v_5(a_1^2u_2^2+a_2^2u_1^2)=0.}
\tag{LK10}
```
具体地，此时 sphere 的 `2` 深度为 `2(c-e)+1`，(LK8) 先由
`5` 深度说明 `L>=2`，然后 `2` 深度强迫 `L=2(c-e)`。
这一 equal-prefix-depth / 非纯十进制分母状态仍开放；`e=0` 的两个分子
不自动为 unit，必须另列而不能沿用 (LK10)。对 `g>=1,c<=b+g`
的状态，(LK7) 的两项次序可能交换或等深，也不在 (LK4) 范围内。
完整 `g=0` 和完整 `d=-1,0,1` 仍待证。


来源：`SRC-0089:5177–5198`。原文保全，当前论证以本节为准。

<a id="a1-k04"></a>
### A1-K04　g=1 的 unequal-prefix-depth 排除

**状态：已严格完成。** 三个分母 balanced、g=1、a≠b，unit 因子任意。

依赖：[A1-02](a1-contact.md#a1-02)、[C05](common.md#c05)

核对：`a1-kernels`

<a id="a1-k04-detail-src-0089-5199-1"></a>
#### 不等首深度的 word resonance 与 `g=1` 该状态排除

继续 (LK3)，设 `a!=b`，并假设 `b>=1`；更一般只需
`gcd(a2,10)=1`。于是 `A12` 也是 `2/5` unit。由 (LK6) 已有
`c>max(a,b)`。若 `n3!=L`，(LK7) 两项中的较浅项在两个素数上
都是 unit，故 `H-y3` 的两个深度同时为 `min(n3,L)`。
与 (LK9) 联立后仍得到 `L'=2delta` 与 `L'+1=2delta` 的矛盾。
因此全部非等深 word 状态已经关闭，剩余必须满足
```math
\boxed{c-b=g,\qquad n_3=L\le2\delta-2,
\qquad\delta=c-\max(a,b).}
\tag{LK11}
```
最后的强界不是只用球面给出的弱高度界。在等深时，
```math
j(H-y_3)=10^{n_3}(l A12-H Q0).
```
括号是两个奇数之差，故 `v2(H-y3)>=n3+1>=2`。
真实 sphere gap 随后给 `v2(H+y3)=1`、
`v2(H-y3)=2delta-1`，证明 `n3<=2delta-2`。
相应精确 cancellation 条件为
```math
v_2(l A12-H Q0)=2\delta-1-n_3\ge1,
\quad
v_5(l A12-H Q0)=2\delta-n_3\ge2.
```
这里 `5` 深度由 `H=y3 mod5` 后的正 minus gap 得出；两个符号
都由同一个原始 gap 确定。

当 `g=1,b>=1` 时，(LK11) 给 `c=b+1`、`delta<=1`，与
`n3>=1` 冲突。当 `g=1,b=0` 时，`a>=1`、`c>a` 强迫
`c>=2>b+g`，直接落入 (LK4) 的已闭 strict 范围，无需假设
第二分子是 unit。因此
```math
\boxed{0\le g\le1,\quad a\ne b,\quad\text{(LK3)}
\Longrightarrow\varnothing.}
\tag{LK12}
```
这跨全部四层关闭新的无界子域。一般 `g>=2` 的等深
(LK11) corridor 仍开放；`b=0,gcd(a2,10)!=1` 时不能自动推广
其中关于较浅第一项的 unit 论证。


来源：`SRC-0089:5199–5240`。原文保全，当前论证以本节为准。

<a id="a1-k05"></a>
### A1-K05　实际 product 的分段条件

**状态：已严格完成。** g=0 或 delta≥g+2 为 11/19 mod20；delta=g+1 且 g≥1 为 1/9。

依赖：[A1-02](a1-contact.md#a1-02)、[C05](common.md#c05)

核对：`a1-kernels`

<a id="a1-k05-detail-src-0089-5241-1"></a>
#### `g=0` 的 unit product 与一般 `g` 的首 strict 边界

设 `g=0,a=b=e>=1`。正的 `2` 最大分母深度必须唯一取得，故
`c>e`，从而 (LK10) 自动适用。写 `delta=c-e>=1`、
`m3=3delta`，并令
```math
U=(H-y_3)/10^{2\delta}.
```
由 (LK8)/(LK10)，`U` 为 `2/5` unit，且原 word 与 sphere 精确给
```math
jU=l A12\,10^\delta-H Q0,
\qquad
U(2y_3+10^{2\delta}U)=l^2 S,
\quad S=(a_1/u_1)^2+(a_2/u_2)^2.
```
模五中 `Q0=u2`、`H=y3=a3 l/j`。因此
```math
S\equiv-2a_3^2u_2/j^3\pmod5.
```
`S` 是两个非零平方之和且为 unit，故其剩余类只能 `2` 或 `3`。
这强迫 `u2/j^3` 为模五平方，也即 `u2 j=1` 或 `4 mod5`。

模八中 `l² S=2`。令 `I=1` 当 `delta=1`、否则 `I=0`。
因 `e+digits(u2)>=2`，word 模四和 sphere 模八分别给
```math
Uy_3\equiv2I-u_2/j\pmod4,
\qquad Uy_3\equiv1-2I\pmod4.
```
这里 `delta=1` 时，sphere 的 `10²U²=4 mod8` 与 word 的
`10l A12=2 mod4` 都必须保留；两项在联立后恰好抵消。
所以任意 `delta>=1` 都强迫 `u2 j=3 mod4`。合并两素数得
```math
\boxed{g=0,a=b=e\ge1\Longrightarrow
u_2j\equiv11\text{ 或 }19\pmod{20}.}
\tag{LK13}
```
另外六个单位 product 类整片为空。例如分母 `(10,10,300)` 的
模九 class `(1,1,3)` 通过公共 (D9-general)，但 product `3 mod20`
违反 (LK13)。允许的两个 product 类仍不是存在性结论，也没有据此
关闭整个 equal-prefix-depth state。对于一般 `g>=0,c>e+g`，
(LK10) 仍成立，但除去 gap 深度后的 word 第一项是
`l A12 10^(delta-g)`，不能改成 `10^delta`。令 `Iword=1` 当
`delta-g=1`、否则为零，`Isphere=1` 当 `delta=1`、否则为零，
则精确模四关系为
```math
u_2j\equiv2Iword+2Isphere-1\pmod4.
```
模五平方条件不变。因此 `g>=1,delta=g+1` 必须是
`product=1` 或 `9 mod20`；`delta>=g+2` 才必须 `11` 或 `19 mod20`。
`g=0` 的两个 extra term 同时出现，故 (LK13) 原范围完全保留。
**审计状态：失效/降级。** 此前把 `11/19 mod20` 延伸到所有
`c>e+g` 的推断遗漏 `delta=g+1` 的一阶 word 项，现撤回该扩张；
上面的分段条件是当前有效范围。


来源：`SRC-0089:5241–5294`。原文保全，当前论证以本节为准。

<a id="a1-k06"></a>
### A1-K06　equal-prefix 三层与 g=1 resonance

**状态：已严格完成。** equal-prefix e≥1 的 delta>g / <g / =g；g=1,delta=1 为空。

依赖：[A1-02](a1-contact.md#a1-02)、[C05](common.md#c05)

核对：`a1-kernels`

<a id="a1-k06-detail-src-0089-5295-1"></a>
#### Equal-prefix-depth 的三层 source 与 `g=1` resonance 排除

在 (LK3) 中设 `a=b=e>=1`，仍令 `delta=c-e`。
正的 `2` 最大分母深度唯一性先给 `delta>=1`。
两个 sphere 坐标同为浅坐标，故
```math
v_2(y_1^2+y_2^2)=2\delta+1,
\qquad v_5(y_1^2+y_2^2)\ge2\delta.
```
与 (LK7) 两项的真实次序比较，得到完整必要表：

| 范围 | 原 word 的较浅 source | 必须满足的形状 |
| --- | --- | --- |
| `delta>g` | `H Q0 10^L` | `m3=3delta`，(LK10) 的 `5`-unit 条件及上述分段 product 过滤 |
| `delta<g` | `l A12 10^n3` | `n3=2delta,m3=g+2delta`，(LK10) 的 `5`-unit 条件 |
| `delta=g` | 两项同深 | `n3<=2g-1`，即 `e+digits(j)<=2g-1` |

第一行已在 (LK10)/(LK13) 证明。第二行中，word 先给
`v2(H-y3)=v5(H-y3)=n3`。sphere 的 `5` 深度先迫 `n3>=2delta>=2`，
所以 `v2(H+y3)=1`，随后 `n3+1=2delta+1` 迫 `n3=2delta`；
`5` 深度也迫两个归一化浅坐标的平方和为 unit。
第三行中，word 括号是 odd−odd，故 `v2(H-y3)>=n3+1>=2`；
真实 sphere 再给 `v2(H-y3)=2g`，证明该界。

特别地，`g=1,delta=1` 的第三行给 `n3<=1`，但是
`n3=m3-g=e+digits(j)>=2`。因此
```math
\boxed{g=1,\quad a=b=e\ge1,\quad c=e+1,
\quad\text{(LK3)}\Longrightarrow\varnothing.}
\tag{LK14}
```
与 (LK12) 合并，`g=1` 且至少一个第一/第二分母的共同 `2/5`
深度为正时，所有 balanced-denominator 候选只余
```math
a=b=e\ge1,\quad \delta\ge2,\quad m_3=3\delta,
\quad
\begin{cases}
u_2j=1\text{ 或 }9\pmod{20},&\delta=2,\\
u_2j=11\text{ 或 }19\pmod{20},&\delta\ge3.
\end{cases}
```
这仍是一个开放的无界系统；两个首分母深度都为零、非 balanced
分母与其他位数层也没有据此关闭。


来源：`SRC-0089:5295–5338`。原文保全，当前论证以本节为准。

<a id="a1-k07"></a>
### A1-K07　纯等前缀 j|Q0 与奇数深度排除

**状态：已严格完成。** 纯等前缀、balanced tail 的 j|Q0；g=0 奇数 e 及 strict 指定范围为空。

依赖：[A1-K06](#a1-k06)

<a id="a1-k07-detail-src-0089-5339-1"></a>
#### Pure equal-prefix 的完整 prime supply 与奇数首深度排除

在 `g=0,a=b=e>=1` 中进一步限制 `u1=u2=1`，即
`b1=b2=10^e`。记 `Q0=10^(e+1)+1`。
此时 `q=b3=10^(e+delta)j`、`y1=j10^delta a1`、
`y2=j10^delta a2`、`y3=a3`。对任意 `p|j`，sphere 模 `p`
给 `H²=a3²`，而既约性给 `p not|a3`，故 `p not|H`。
所以 `gcd(H,j)=1`。原始 word 精确为
```math
j\alpha=H(10^{2\delta}Q0+j),
```
于是 `j|H 10^(2delta)Q0`，直接得到完整素数幂深度的整除
```math
\boxed{j\mid Q0.}
\tag{LK15}
```
这比 [universal denominator funnel](a1-contact.md#a1-01) 只给的
`j|Q0²` 更强，没有把同余过滤当作整数 recovery。
整除结论也适用于任意 `g` 的 pure equal-prefix / balanced-tail：
正首深度时，最大 `2` 深度唯一性仍迫 `c>e`，故 `q=b3`；原 word 为
`j alpha=H[Q0 10^(m3-delta)+j]`，其中 `m3-delta=e+digits(j)>=1`。
同一个 `gcd(H,j)=1` 直接给 `j|Q0`，不使用 contact 的 `P` 或错误的
(LK17G) 推广。这里不能把 balanced-tail 条件删去。

若 `e` 为奇数，则 `Q0=X²+1`，其中 `X=10^((e+1)/2)`。
任何 `p=3 mod4` 若整除 `X²+1`，二平方和局部引理会迫
`p|X` 且 `p|1`，矛盾。因此 `Q0` 的所有素因子都是 `1 mod4`，
其所有正因子 `j` 也都是 `1 mod4`。这与 (LK13) 的 `j=3 mod4`
冲突。故全部奇数 `e` 的 pure equal-prefix / balanced-tail 状态为空。
`g=1,delta>=3` 的 strict 子域同样被这个奇数 `e` 论证排除。
`g=1,delta=2` 的 product 却为 `1` 或 `9 mod20`，与 `j=1 mod4`
相容；不能从此推出该边界为空。更一般 `g>=1,delta=g+1`
必须保留这一独立状态。

在 `g=0` 的剩余中，`digits(j)=2delta-e>=1` 且 `j<=Q0`，先给
`delta<=e+1`。若 `delta=e+1`，`j` 和 `Q0` 都有 `e+2` 位；
所有 proper divisor 不超过 `Q0/2<10^(e+1)`，故只能 `j=Q0`，
再次与 `j=3 mod4` 矛盾。因此必要条件收紧到
```math
\boxed{e\text{ 为偶数},\quad e\ge2,\quad
e/2+1\le\delta\le e,\quad j\mid Q0,
\quad j=11\text{ 或 }19\pmod{20}.}
\tag{LK16}
```
这是无界 `e` 上的严格相对界，不是有限全局盒。
例如 `e=2` 只余 `delta=2,j in {11,91}`。


来源：`SRC-0089:5339–5385`。原文保全，当前论证以本节为准。

<a id="a1-k08"></a>
### A1-K08　纯等前缀 g=0,d=1 的深 k 排除

**状态：已严格完成。** g=0,d=1,b1=b2=10^e,e≥1,2k≥e+2；第三分母任意。

依赖：[A1-K06](#a1-k06)

<a id="a1-k08-detail-src-0089-5386-1"></a>
#### `g=0,d=1` 的 pure equal-prefix deep-`k` 状态为空

本段使用 actual carrier/contact 和分子位数，不要求第三分母 balanced。
设 `g=0,d=1,b1=b2=10^e,e>=1`。令
```math
E=10^e\ge10,\quad T=10^k\ge10,\quad
Q=E(10E+1),\quad\lambda=1/(10E+1),\quad\xi=Q/(Q+1).
```
由 actual 位数和既约性，
```math
10+1/E\le r_1<100,\qquad
T\le r_2\le10T-1/E,\qquad0<r_3<10.
```
原 contact 的必要条件为
```math
R>\xi P,\qquad P=(1-\lambda)Tr_1+\lambda r_2.
```
考虑 `Phi=R-xi P`。其对 `r1` 的偏导小于
`1-xi(1-lambda)T<0`；对 `r2` 的偏导严格大于
`1/12-lambda>0`，因为 `r2/R>r2/(r2+110)>=1/12`。
它也对 `r3` 严格递增。因此最大允许值由如下角点控制：
```math
r_1^*=10+1/E,\quad r_2^*=10T-1/E,\quad r_3^*=10.
```
记 `L=xi P*`。精确展开给
```math
L-r_2^*
=\frac{10T(E-1)+10E+1/E}{Q+1}
>\frac{4T}{5E},
\qquad r_2^*>9T.
```
若 `2k>=e+2`，则 `T²/E>=100`，于是
```math
L^2-(r_2^*)^2>\frac{72}{5}\frac{T^2}{E}\ge1440,
\quad (r_1^*)^2+100\le(101/10)^2+100<203.
```
所以 `L>R*`，与 `Phi>0` 冲突，证明
```math
\boxed{g=0,d=1,b_1=b_2=10^e,e\ge1,
\quad2k\ge e+2\Longrightarrow\varnothing.}
\tag{LK17}
```
特别是 (LK16) 的偶数 `e` 中，`d=1` 只余 `k<=e/2`。
这仍不关闭 `d=0` 或上述较浅 `k` 的系统。


来源：`SRC-0089:5386–5430`。原文保全，当前论证以本节为准。

<a id="a1-k09"></a>
### A1-K09　原 numerator quadratic、norm 允许点与纯等前缀 d=2 排除

**状态：已严格完成。** 原恢复方程及全部 g≥0,d=2,b1=b2=10^e；norm 允许点不证明解。

依赖：[A1-K07](#a1-k07)、[A1-K08](#a1-k08)

<a id="a1-k09-detail-src-0089-5452-1"></a>
#### 回到 original numerator quadratic 的剩余核心

在 (LK16) 中令 `h0=Q0/j`、`T=10^delta`、`F0=1+T²h0`。
原 word 是 `alpha=H F0`。写 `H-a3=T²U`，则完整 tail recovery 为
```math
\boxed{a_3=(T A12-F0 U)/h0,}
\quad
\boxed{(2+T^2h0)U^2-2T A12\,U
+h0 j^2(a_1^2+a_2^2)=0.}
\tag{LK18}
```
还必须同时满足 `U>0,gcd(U,10)=1`、
`10^(3delta-1)<=a3<10^(3delta)`、`gcd(a3,10^(e+delta)j)=1`，
以及原 `a1,a2` 位数、既约与 `10^k a1>a2`。
这是一条真实 numerator quadratic 和 integer recovery，不是
Gaussian flip 后的新 coefficient plane。

单独再使用 actual denominator norm 也不能直接关闭整个余核。
例如 `e=2,delta=2,j=11,k=1` 的分母为 `(100,100,110000)`，
有 `n2=4,n3=m3=6`、`j|Q0=1001`、product `11 mod20`，
公共模九类 `(1,1,2)` 的 pair-sum 为 `5`，允许。实际 coefficients 为
```math
t_1=10^{12},\quad t_2=10^8,\quad t_3=110000,
\quad\beta=100100110000.
```
其 original decimal norm 精确满足
```math
\Delta_{\rm dec}=989979977978000000000000
=977355748928^2+186428855104^2.
```
这是 **已严格完成的投影路线边界见证**，没有给出任何分子，
不声称满足 (LK18)、完整 sphere/word、位数或既约 recovery。
较早 `e=1,j=111/119` 的 norm-only 允许点则被新的 `j|Q0`
排除；它们不属于这里的新余核，不作为完整必要条件的允许点。
下一步必须继续 (LK18)，不能将允许的 norm/squareclass 等同于解。

<a id="a1-k09-detail-src-0089-5452-2"></a>
#### 正确的第二坐标 gap 与 `e=2` 完整有限末端

令 `Z=10^k`、`M=10^delta`、`C=10^(2delta+e+1)`，并保留
`F0=1+M²Q0/j`。真实 carrier 与 sphere 给
```math
J=Za_1-a_2\ge1,\qquad V=H-jMa_2=q(R-r_2)>0.
```
原始 word 精确消元为
```math
\boxed{a_3=M[jZa_1-(C+j)J]+F0V.}
\tag{LK19}
```

对 `d=0`，`q=b3<10^(3delta)`、`r1<10,r3<10,r2>=10^k`，故
```math
1\le V<\frac{100q}{10^k}<10^{3\delta+2-k}.
```
因此 `k<=3delta+1`。`d=-1` 已由 (LK2) 排除。
`d=2` 的 pure equal-prefix 直接为空，且可覆盖全部 `g>=0`、
`e>=0`，无需第三分母 balanced。原位数给
`r1>=10^(g+2),r2<10^(g+1)Z,r3<10^(1-g),Z>=10`，所以
```math
\left(\frac R{Zr_1}\right)^2
<\frac1{Z^2}+\frac1{100}+\frac{10^{-4g-2}}{Z^2}
\le\frac{201}{10000}<\left(\frac56\right)^2.
```
另一方面 `xi(1-lambda)=10E²/(10E²+E+1)>=5/6`（`E>=1`），
`P>(1-lambda)Zr1`，与 actual `R>xi P` 矛盾。这证明
```math
\boxed{g\ge0,d=2,b_1=b_2=10^e,e\ge0
\Longrightarrow\varnothing.}
\tag{LK19G}
```
该范围允许第三分母任意；并未移植最高层的 `p+q` 或 endpoint 窗口。


来源：`SRC-0089:5452–5526`。原文保全，当前论证以本节为准。

<a id="a1-f02"></a>
### A1-F02　g=0,e=2 的完整有限末端

**状态：有限证书。** b1=b2=100，第三分母 balanced；(delta,j) 与全部原分子窗口在 A1-K09 给出。

依赖：[A1-K09](#a1-k09)

核对：`a1-e2`

本節从 A1-K09 的正确符号与 contact 出发，给出完整参数界、原 quadratic 和证书：5050 个合法 prefix、219101 个合法 J，0 个平方判别式；没有为 e≥6 给出上界。

当 `e=2`，(LK16) 先给 `delta=2`，`1001=7*11*13` 的两位
divisors 经 product 过滤只留下 `j=11,91`。
因此 `d=0` 只需 `1<=k<=7`，`d=1` 经 (LK17) 只需 `k=1`。
这已是完全有界的末端，下面的整数核验覆盖全部余核。

令 `E=M=100`，`C=10^7`、`xi=100100/100101`、`lambda=1/1001`，
`q=10000j`、`amin=100000`、`amax=999999`。contact 先给严格 bound
```math
a_1^2<\frac{E^2(100Z^2+100)}{\xi^2(1-\lambda)^2Z^2-1}.
```
对每个满足原位数和既约性的 `a1`，sphere 给
```math
V<\frac{q[(a_1/E)^2+100]}{2Z};
```
令 `vmax` 为此严格 rational 上界之下的最大整数。
写 `base=M jZ a1`、`den=M(C+j)`，(LK19) 与 tail digit box 给完整窗口
```math
\begin{aligned}
J_{\rm lo}&=\max\left(1,Za_1-a_{2,\max},
\left\lceil\frac{base-amax+F0}{den}\right\rceil\right),\\
J_{\rm hi}&=\min\left(Za_1-a_{2,\min},
\left\lfloor\frac{base-amin+F0\,vmax}{den}\right\rfloor\right).
\end{aligned}
```
这里 `a2min=10^(e+k)`、`a2max=10^(e+k+1)-1`，`a2=Za1-J`。
对每个窗口内的合法 `J`，令 `B=base-den J`。原 sphere 与 (LK19)
精确等价于
```math
(F0^2-1)V^2+2(F0B-jMa_2)V+B^2+j^2M^2a_1^2=0.
\tag{LK20}
```
任何整数根都要求
`(F0B-jMa2)^2-(F0²-1)(B²+j²M²a1²)` 为非负整数平方。

**状态：有限证书（完整覆盖上述明示 `e=2` 子域）。** 程序穷尽
`5050` 个 `(d,k,j,a1)` prefix 与 `219101` 个满足第二分子既约性的
`J`，平方 discriminant 数为零。因此
```math
\boxed{g=0,b_1=b_2=100,v_2(b_3)=v_5(b_3)
\Longrightarrow\varnothing.}
\tag{LK21}
```
运行命令：

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

上面的 norm 允许点也被这项真实 integer recovery 证书排除，说明
仅有 norm 投影的局部兼容远远不够。下面继续关闭 `e=4`；
更高的偶数首深度仍无界，
`d=0` 只有 `k<=3delta+1`，`d=1` 只有 (LK17) 的相对界；没有恢复
被撤回的整 `d=1` 或全局 `k` 下界。


来源：`SRC-0089:5527–5580`。原文保全，当前论证以本节为准。

<a id="a1-f04"></a>
### A1-F04　g=0,e=4 的完整有限末端

**状态：有限证书。** b1=b2=10^4，第三分母 balanced；两个 (delta,j) 状态，全部合法 k。

依赖：[A1-K09](#a1-k09)

核对：`a1-e4`、`cpp-a1-e4`

<a id="a1-f04-detail-src-0089-5581-1"></a>
#### `e=4` 的完整有限证书

**命题 (LK22)，状态：有限证书。** 在 `g=0,b1=b2=10^4` 且
`v2(b3)=v5(b3)` 的全部四层中，没有原 exact lift。
(LK16) 与 `100001=11*9091` 先把第三分母压成两种状态：

| `delta,j` | `d=0` 的全部剩余 `k` | `d=1` 的全部剩余 `k` |
| --- | --- | --- |
| `3,11` | `1..10` | `1..2` |
| `4,9091` | `1..13` | `1..2` |

`d=-1,2` 已由上述无界推导排除。每个表内状态沿用 (LK19)--(LK20)
以及相同 contact cap，但用真实第三分子上界加强 `V` 的窗口。
写 `M=10^delta,E=10^4,q=EMj`；由 `a3<M³` 与 `a2>0`，
```math
0<V=q(R-r_2)<\frac{M(j^2a_1^2+M^4)}{2j a_2}.
```
令 `vn=M(j²a1²+M⁴)`，先用 `a2>=ZE` 给
`vmax=floor((vn-1)/(2jZE))`。在已给出的 `Jlo..Jhi` 上，必要条件还包括
```math
2j(Za_1-J)(amin-base+den\,J)<F0\,vn.
```
左侧除去正因子 `2j` 后的导数恰为
```math
M(C+2j)Za_1-2M(C+j)J-amin.
```
程序对每个非空有限窗口精确验证其在 `Jhi` 非负，因此整段单调，
可以用整数二分进一步缩短窗口；这项断言只用于本证书的明示范围。

原 quadratic discriminant 有精确平方因子分解
```math
\begin{aligned}
D_{\rm original}&=M^4D_n,\\
D_n&=M^2\bigl[(Q0Za_1-J)^2-Q0^2(a_1^2+a_2^2)\bigr]
-2jQ0(a_1^2+a_2^2).
\end{aligned}
\tag{LK22}
```
其中必须使用 `C=M²(Q0-1)`。所以整数 `V` 必须使 `Dn` 为非负
整数平方。C++ 先在 `17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97`
上筛平方余类，全部包含零；随后对筛后候选使用精确整数平方根。
输出为 `828814` 个合法 prefix、`262115848` 个合法 `J`、
`1377` 个筛后候选、`0` 个平方 `Dn`、`0` 个原整数根。
Python 逐一独立重算全部 `1377` 个候选的十九个素数条件、`Dn` 与
`Doriginal=M⁴Dn`，同时核对 `100001` 的完整因子分解。二者都不给
浮点平方判断；所有生成物保存在临时目录。

**整数宽度。** 原生整数计算统一满足 `Z<=10^13,a1<2*10^5,j<=10^4,
M<=10^4,F0<10^10,vn<10^23`。`J<=Za1` 给
`base,den*J` 与导数绝对值小于 `2*10^36`。窗口还给
`amin-F0*vmax<=B<=amax-F0`，故 `|F0B|<5*10^36`，
`|lin|=|F0B-jMa2|<6*10^36`。非负 discriminant 时
`sqrt(Doriginal)<|lin|`，所以根分子小于 `1.2*10^37<2^127`。
`qa=F0²-1<10^20`。`possible(J)` 的乘积正负两侧均小于 `10^35`：
正侧利用 `vmax<=vn/(2jZE)` 约去 `Z`，负侧利用 `B<=amax<M³`。
`k<=3` 的 `Dn` 各项小于 `10^35`，程序另以 256 位数逐 prefix
断言其逐项绝对上界小于 `2^127`；其余 `k` 的各项小于 `10^56<2^255`，
直接以 256 位计算。完整 UBSan 重跑也得到相同计数，未发现未定义行为。

复核命令：

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

**剩余系统。** 在 `g=0` 的纯等前缀 balanced-tail 中，现在只余偶数 `e>=6`，
`e/2+1<=delta<=e`、`digits(j)=2delta-e`、`j|10^(e+1)+1`、
`j=11/19 mod20`；仅需 `d=0,1`，分别有 `k<=3delta+1`、`k<=e/2`。
必须继续解 (LK18) 或 (LK19)--(LK20) 的原整数 recovery，且满足
全部 digit/reducedness。这里没有给 `e` 的绝对上界，不能把两份有限
证书提升为整个纯等前缀、整个 `g=0` 或整个 A1 的闭合。


来源：`SRC-0089:5581–5654`。原文保全，当前论证以本节为准。

<a id="a1-f12"></a>
### A1-F12　g=1 首 strict 边界与单位前缀的完整末端

**状态：有限证书。** g=1,delta=2,e≥1 balanced-tail；g=0,b1=b2=1 balanced-tail。

依赖：[A1-K07](#a1-k07)、[A1-K09](#a1-k09)

核对：`a1-first-strict`、`a1-unit-prefix`

<a id="a1-f12-detail-src-0089-5655-1"></a>
#### `g=1` 的 pure equal-prefix 首 strict 边界

**命题 (LK23)，状态：已严格完成（精确归约接完整有限末端）。**
设 `g=1,b1=b2=10^e,e>=1`，第三分母 balanced，且 `delta=2`。
由 (LK14) 有 `m3=6,c=e+2`，故 `digits(j)=4-e`、`1<=e<=3`。
(LK15) 的完整整除仍给 `j|10^(e+1)+1`。该边界的 product 是
`j=1/9 mod20`，不能使用 strict 更深层的 `11/19` 条件。
当 `e=2`，两个两位 divisors `11,91` 都被该 product 排除。
当 `e=3`，一位 divisor 只有 `j=1`，三个分母都为十进制幂，
由公共 (D9) 排除。因此仅剩
```math
e=1,j=101,\quad b_3=q=101000,\quad n_3=5,
\quad M=100,F0=10001,\quad\alpha=F0H.
```
`d=-1` 已由 (LK2) 排除，`d=2` 已由 (LK19G) 排除。
两层中 `V=q(R-r2)>=1` 都是整数，且原位数给
```math
V<\begin{cases}
\displaystyle\frac{101000(10000+1)}{20\,10^k},&d=0,\\
\displaystyle\frac{101000(1000000+1)}{20\,10^k},&d=1.
\end{cases}
```
故 `d=0` 只余 `1<=k<=7`，`d=1` 只余 `1<=k<=9`。
没有沿用上面的失效 (LK17G) 角点排除。contact cap 只使用
`P>(1-lambda)Zr1`，仍可安全收紧第一分子范围。
原 word 的正确第二坐标 recovery 为
```math
a_3=910100\,Za_1-100910100\,J+10001\,V,
\quad J=Za_1-a_2\ge1.
\tag{LK23}
```
用与 (LK20) 相同的 sphere quadratic，程序完整检查 `2566` prefix、
`30923` 合法 `J`。唯一平方 discriminant 投影是
`d=0,k=1,a1=981,J=489,a2=9321`。两根分别给
`V=6741178441/1667`（非整数），以及 `V=4038687`、
`a3=-26049213`（不在正的五位 tail digit box）。故原合法 root 与解均为零。

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

结合 (LK14)--(LK16)，这还关闭 `g=1` 的全部正奇数 `e` pure equal-prefix /
balanced-tail 状态：`delta=1` 已空，`delta=2` 由本命题排除，
`delta>=3` 的 product 与奇数 `e` 的 divisor `1 mod4` 冲突。
`g=1,e=2` 也全部关闭：`delta=2` 已空，唯一更深合法位数 `delta=3`
会迫 `j=Q0=1001=1 mod4`，同样违反 `11/19 mod20`。
一般 `g=1` 偶数 `e>=4,delta>=3` 的 pure equal-prefix 状态仍开放。

<a id="a1-f12-detail-src-0089-5655-2"></a>
#### `g=0`、两个整数首块的 balanced-tail 状态

**命题 (LK24)，状态：已严格完成（无界五进深度排除接完整有限末端）。**
设 `g=0,b1=b2=1`、`b3=10^c j`、`c>=0,gcd(j,10)=1`。
这里第一、第二分子可以是任意正整数，不能假定它们为 `2/5` unit。
仍有 `q=b3`，且对所有 `p|j`，sphere 与第三分数既约性给 `p not|H`。
原 word 于是给 `j|11`。`j=1` 已由公共 (D9) 排除，所以
```math
b_3=11\,10^c,\quad m_3=n_3=c+2,\quad\beta/q=101,
\quad\alpha=101H.
```
若 `c>=2`，则 `H,a3` 为 `5` unit，word 模五给 `H=a3 mod5`。
真实 sphere gap 给
```math
v_5(H-a_3)=2c+v_5(a_1^2+a_2^2)\ge2c\ge4.
```
但同一个 word 等价于
```math
A12\,10^{c+2}=100a_3+101(H-a_3),
```
左端深度至少四，右端精确深度二，矛盾。因此必有 `c=0,1`。
`d=-1` 时 `n1=0` 不可能，`d=2` 由 (LK19G) 排除。
在其余两层，正整数 `V=H-q a2=q(R-r2)` 满足
```math
V<\begin{cases}
(1991/2)10^{c-k},&d=0\quad(r1\le9,r3<10),\\
55550\,10^{c-k},&d=1\quad(r1<100,r3<10).
\end{cases}
```
所以 `d=0` 只余 `k<=2+c`，`d=1` 只余 `k<=4+c`。
原 recovery 精确为
```math
a_3=qZa_1-1011\,10^cJ+101V,\quad
J=Za_1-a_2\ge1.
\tag{LK24}
```
程序完整覆盖 `c=0,1`、上述所有 `d,k`、第一分子 `1..9` 或 `10..99`，
以及全部合法 `J` 和原 tail digits/reducedness。输出 `855` prefix、
`161` 个 `J`、`0` 个平方 discriminant、`0` 个原 root 和解。

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

该命题关闭全部无界 `c` 的明示 state；它没有关闭 `g>=1,e=0`、
一般首分母 unit 因子或非 balanced 第三分母。


来源：`SRC-0089:5655–5749`。原文保全，当前论证以本节为准。
