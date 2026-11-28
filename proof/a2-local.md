# A2 局部证明与历史修正

[证明目录](../PROOF.md)

<a id="a2-01"></a>
### A2-01　相邻边界与明确 deep-even 子片

**状态：已严格完成。** 相邻位数边界无条件成立；deep-even 后续在 b1=2、a1∈{5,7,9,11,13} 等明确 chart 假设下使用。

依赖：[A2-G01](a2-reduction.md#a2-g01)、[A2-G05](a2-reduction.md#a2-g05)、[C03](common.md#c03)

相邻边界及全部 first-block 绝对界已经在 [A2-G01](a2-reduction.md#a2-g01) 从原式
证明。这里只使用其结论，不再复制该证明。

本节的后续推导使用 `b1=2`、`a1∈{5,7,9,11,13}` 且第二分母
二进主导。[A2-G04–G05](a2-reduction.md#a2-g04) 给这个子片的
尾商和原分母形态。

<a id="a2-01-detail-src-0095-118-1"></a>
#### Deep-even 终端通道

从这里开始仍统一使用全局位数 \(m_2,m_3\)，避免旧稿中 \(M,m\) 的重复记号。

最后危险通道具有

```math
\boxed{
b_2
=
2^{m_2+m_3+t}u,
}
```

```math
\boxed{
b_3
=
2^{m_2+m_3+1}b_{3,0},
}
```

其中

```math
u,\ b_{3,0}
```

均为奇数，且

```math
\boxed{
t\ge3.
}
```

前两分母拼接满足

```math
Q
=
2\cdot10^{m_2}+b_2
=
2^{m_2+1}Q_0,
```

其中

```math
\boxed{
Q_0
=
5^{m_2}
+
2^{m_3+t-1}u.
}
```

第三块正规化尾商被强迫为纯五次幂

```math
\boxed{
L=5^\lambda,
}
```

并且

```math
\boxed{
5^\lambda>2^{m_2+1}.
}
```

将

```math
b_3=\delta_3 b'
```

进一步去二后写成

```math
\boxed{
b'=2^{m_2+1}c.
}
```

于是 \(c\) 为奇数，并处在十倍窗口

```math
\boxed{
\frac{5^\lambda}{10\cdot2^{m_2+1}}
\le c
<
\frac{5^\lambda}{2^{m_2+1}}.
}
```

---

<a id="a2-01-detail-src-0095-118-2"></a>
#### 二进 Hensel 锁

deep-even 通道中的二进抵消深度没有独立自由度，其值由

```math
5^{m_2+\lambda}+c
```

唯一决定：

```math
\boxed{
t
=
1+
v_2(5^{m_2+\lambda}+c).
}
```

因为 \(t\ge3\)，得到

```math
5^{m_2+\lambda}+c
\equiv0\pmod4.
```

而

```math
5^k\equiv1\pmod4,
```

所以

```math
\boxed{
c\equiv3\pmod4.
}
```

于是 \(c\ge3\)，并可把尾商下界加强为

```math
\boxed{
5^\lambda>3\cdot2^{m_2+1}.
}
```

这一结果把二进深度与五进尾商精确耦合起来。

---

<a id="a2-01-detail-src-0095-118-3"></a>
#### \(c=c_Qc_u\) 的来源分解

统一记

```math
\sigma_5=v_5(u).
```

按 \(c\) 的素因子究竟来自前缀 \(Q_0\) 还是来自 \(u\)，存在唯一互素分解

```math
\boxed{
c=c_Qc_u,
}
```

并进一步写成

```math
\boxed{
Q_0
=
5^{\sigma_5}c_Qq_Q,
}
```

```math
\boxed{
u
=
5^{\sigma_5}c_u\rho.
}
```

满足

```math
\gcd(c_Qq_Q,c_u\rho)=1,
```

```math
\gcd(c_Q,c_u)=1,
```

```math
\gcd(c_u,\rho)=1.
```

由二平方局部条件，

```math
p\mid c_u
\Longrightarrow
p\equiv1\pmod4.
```

因此

```math
c_u\equiv1\pmod4.
```

结合

```math
c\equiv3\pmod4
```

得到

```math
\boxed{
c_Q\equiv3\pmod4.
}
```

这一步把原先混杂的“尾分母素数”分成两个来源完全不同的算术库：

- \(c_Q\)：来自 denominator-prefix；
- \(c_u\)：来自 source \(u\)，且只含 \(1\bmod4\) 奇素数。

---

<a id="a2-01-detail-src-0095-118-4"></a>
#### 五进统一参数与三条通道

定义

```math
\boxed{
E_5=\lambda+\sigma_5.
}
```

为了描述 \(5\)-进同步，统一使用

```math
d_5=m_3-E_5,
```

```math
r_5=2E_5-m_3,
```

```math
\nu_5=3E_5-2m_3.
```

满足

```math
2d_5+\nu_5=E_5,
```

```math
r_5+d_5=E_5,
```

```math
E_5+\nu_5=2r_5.
```

合法候选只能处于三条五进通道：

<a id="a2-01-detail-src-0095-118-5"></a>
#### 通道 I：\(\sigma_5>0\)

```math
\boxed{
m_3=\frac32E_5,
}
```

并且 \(E_5\) 必须为偶数。

<a id="a2-01-detail-src-0095-118-6"></a>
#### 通道 II：reflection

```math
\sigma_5=0,
\qquad
\lambda<m_3\le\frac32\lambda.
```

此时

```math
\boxed{
\nu_5=3\lambda-2m_3.
}
```

<a id="a2-01-detail-src-0095-118-7"></a>
#### 通道 III：balance

```math
\sigma_5=0,
\qquad
\lambda=m_3.
```

该支中 \(5\)-进范数至少达到尾长深度，并存在更细的 gap 分类。

这三条通道说明 \(m_3,\lambda,v_5(u)\) 不能独立增长。

---

<a id="a2-01-detail-src-0095-118-8"></a>
#### Hensel 商与 \(\rho\) 的恢复

定义

```math
\boxed{
f=5^{E_5}q_Q+2c_u.
}
```

存在奇整数 \(\omega,\theta\) 使

```math
\boxed{
5^{E_5}q_Q+c_u
=
2^{t-1}\rho\omega,
}
```

```math
\boxed{
5^{m_2+\lambda}+c
=
2^{t-1}\rho\theta.
}
```

二式相减整理得到

```math
\boxed{
c_Q\omega-\theta
=
2^{m_3}5^{E_5}c_u.
}
```

并且

```math
\boxed{
\gcd(\omega,\theta)=1.
}
```

于是

```math
\boxed{
2^{t-1}\rho
=
\gcd(
5^{E_5}q_Q+c_u,\,
5^{m_2+\lambda}+c
).
}
```

因此

```math
\boxed{
\rho
=
\frac{
\gcd(
5^{E_5}q_Q+c_u,\,
5^{m_2+\lambda}+c
)
}{
2^{t-1}
}.
}
```

也就是说 \(\rho\) 同样失去了独立自由度。

---

<a id="a2-01-detail-src-0095-118-9"></a>
#### 完全去二的平方判别式

定义

```math
A_0=a_1 10^{m_2-1},
\qquad
P=A_0+a_2,
```

以及

```math
C_0=\frac{a_1b_2}{2}.
```

定义 deep-even 前两块奇范数

```math
\boxed{
\mathcal N_0=C_0^2+a_2^2.
}
```

它与全局 \(\mathcal N_{12}\) 的关系是

```math
\mathcal N_{12}=4\mathcal N_0
```

因为此时 \(b_1=2\)。

定义

```math
K_0
=
25\cdot2^{2(m_3+t)}u^2P^2
-
Q_0^2\mathcal N_0.
```

判别平方可写成

```math
\boxed{
5^\lambda
\left(
5^\lambda K_0
-
2cQ_0\mathcal N_0
\right)
=
Z^2.
}
```

再令

```math
\boxed{
\mathcal A
=
5^{\lambda+1}2^{m_3+t}uP,
}
```

则完全等价于差平方系统

```math
\boxed{
\mathcal A^2-Z^2
=
5^\lambda Q_0\mathcal N_0
\left(
5^\lambda Q_0+2c
\right).
}
```

所以存在正奇数因子 \(U_-,U_+\) 满足

```math
\boxed{
U_-U_+
=
5^\lambda Q_0\mathcal N_0
(5^\lambda Q_0+2c),
}
```

```math
\boxed{
U_-+U_+
=
2\mathcal A.
}
```

这把 \(A_2\) 的无界问题从混合二进/五进/高斯结构压成了一个纯奇数的“乘积已知 + 和已知”的差平方因子分配问题。

---

<a id="a2-01-detail-src-0095-118-10"></a>
#### 实数十进制窗口

定义

```math
x=\frac{b_2}{10^{m_2}},
\qquad
y=\frac{a_2}{10^{m_2-1}},
\qquad
w=\frac{b_3}{10^{m_3}}.
```

已经得到 core-specific 的严格窗口：

```math
\boxed{
\begin{array}{c|c}
a_1&x\\ \hline
5&27/250<x<3/16\\
7&1/10\le x<7/40\\
9&1/10\le x<3/20\\
11&1/10\le x<1/8\\
13&1/10\le x<11/100
\end{array}
}
```

第二分子被压在其十进制区间顶部：

```math
\boxed{
\begin{array}{c|c}
a_1&y\\ \hline
5&y>0.93\\
7&y>0.84\\
9&y>0.83\\
11&y>0.88\\
13&y>0.95
\end{array}
}
```

第三分母被压在其位数区间顶部：

```math
\boxed{
\begin{array}{c|c}
a_1&w\\ \hline
5&w>20/21\\
7&w>7/8\\
9&w>5/6\\
11&w>5/6\\
13&w>10/11
\end{array}
}
```

而第三分子则被压在其位数区间底部。

这种“第二分子接近上端、第二分母接近下端、第三分母接近上端、第三分子接近下端”的反向挤压，是 \(A_2\) 终端系统中非常重要的实几何刚性。

---

<a id="a2-01-detail-src-0095-118-11"></a>
#### \(A_2\) 的 factor allocation

对差平方两因子做最简分母恢复后，可写

```math
U_-=f\xi,
\qquad
U_+=q_Q\upsilon,
```

并有

```math
\boxed{
\xi\upsilon
=
5^{E_5}c_Q^2\mathcal N_0.
}
```

同时

```math
\boxed{
\upsilon-5^{E_5}\xi
=
2^t5^{2E_5-m_3}\rho a_3.
}
```

若

```math
p^e\Vert c_Q,
```

则该完整素数幂不能分散到两边，必须全部进入 \(\xi\) 或全部进入 \(\upsilon\)。

因此存在唯一互素分解

```math
\boxed{
c_Q=c_-c_+,
\qquad
\gcd(c_-,c_+)=1,
}
```

使去掉共同五进部分后

```math
\boxed{
\xi=c_-^2X,
\qquad
\upsilon=c_+^2Y.
}
```

这叫做 \(c_Q\) 的 square-side allocation。

同类分析也可以对 \(\rho\) 做平方单边分配。

于是原本每个素数幂都有很多组合方式的 factor allocation，被压缩为每个完整 prime power 的二元选择。

---

<a id="a2-01-detail-src-0095-118-12"></a>
#### \(A_2\) 的 Gaussian rectangle 与 prefix defect

这一阶段的目的，是进一步研究差平方终端式中必然出现的 \(3\bmod4\) 奇素数。

定义 source-side 量

```math
U_5=5^{m_2-\sigma_5},
```

以及

```math
D_0=2^{m_3+t-1}\rho,
```

```math
H_s=D_0c_u.
```

由 source split 有

```math
\boxed{
c_Qq_Q=U_5+H_s.
}
```

固定十进制斜率满足

```math
\boxed{
U_5C_0=10H_sA_0.
}
```

定义正交误差

```math
\boxed{
L_0
=
U_5a_2-10H_sC_0.
}
```

实数窗口可以严格证明

```math
\boxed{
L_0<0.
}
```

同时

```math
\boxed{
\gcd(L_0,a_2)
=
\gcd(a_2,5a_1).
}
```

所以能够同时进入 \(L_0\) 与 \(a_2\) 的 \(3\bmod4\) 素数只能来自固定 core 的小素数。

再定义

```math
M_0=U_5C_0+10H_sa_2.
```

由固定斜率，

```math
\boxed{
M_0=10H_sP.
}
```

于是有 Gaussian 乘法恒等式

```math
\boxed{
L_0+iM_0
=
(U_5+10iH_s)(a_2+iC_0).
}
```

因此

```math
\boxed{
L_0^2+M_0^2
=
(U_5^2+100H_s^2)\mathcal N_0.
}
```

这一结构把“十进制固定斜率”直接嵌入高斯整数乘法。

---

<a id="a2-01-detail-src-0095-118-13"></a>
#### Prefix defect

定义

```math
\boxed{
\Delta_{\rm pref}
=
A_0^2+C_0^2-P^2.
}
```

展开为

```math
\Delta_{\rm pref}
=
C_0^2-2A_0a_2-a_2^2.
```

这是纯粹由第一、第二块决定的整数。

第二层 surplus \(E_1\) 可以精确写成

```math
\boxed{
E_1
=
R_*\Delta_{\rm pref}
+
\Sigma a_2^2,
}
```

其中

```math
R_*=100\,5^{E_5}H_s^2
```

而 \(\Sigma\) 是 denominator/source 乘积因子。

关键 gcd 关系是

```math
\boxed{
\gcd(q_Qf,E_1)
=
\gcd(q_Qf,\Delta_{\rm pref}).
}
```

这意味着所有 denominator-side 对 \(E_1\) 的接触，都被同一个纯前缀整数 \(\Delta_{\rm pref}\) 控制。

还得到

```math
\boxed{
\Delta_{\rm pref}\equiv7\pmod8.
}
```

对

```math
a_1=9,11,13
```

可以进一步证明

```math
\boxed{
\Delta_{\rm pref}>0.
}
```

---

<a id="a2-01-detail-src-0095-118-14"></a>
#### Odd inert excess

第二层结构给出

```math
E_1\equiv3\pmod4.
```

另一方面，相关 source norm 与 \(\mathcal N_0\) 中 \(3\bmod4\) 素数的赋值受到二平方和奇偶约束。

因此必然存在某个

```math
p\equiv3\pmod4
```

使第二层产生一个正奇数的“额外赋值”。

统一称其为

```math
\boxed{
\text{odd inert excess}.
}
```

这里描述的是一类机制，并不指定某个固定素数：某个 inert prime 在第二层乘积中比基础二平方赋值多出奇数深度。

当前分析把它分成三类来源：

<a id="a2-01-detail-src-0095-118-15"></a>
#### I. Denominator-prefix excess

```math
p\mid q_Qf.
```

这类接触完全受

```math
\Delta_{\rm pref}
```

控制。

<a id="a2-01-detail-src-0095-118-16"></a>
#### II. Source excess

```math
p\mid \mathfrak n
```

其中 \(\mathfrak n\) 是 source-side 二平方尺度。

这类 prime 与 denominator 已经证明完全分离：

```math
p\nmid q_Qfc_Qu_0.
```

它们的 odd excess 只能通过一种高阶 Hensel 角接触产生。

<a id="a2-01-detail-src-0095-118-17"></a>
#### III. Spontaneous angle excess

```math
p\nmid \mathfrak n q_Qf\mathcal N_0,
\qquad
p\mid E_1.
```

这类 prime 原先不属于 source 或 denominator，只在第二层角度条件中自发出现，目前最难统一排除。

---

<a id="a2-01-detail-src-0095-118-18"></a>
#### \(A_2\) 的 source 双 Hensel 系统

对 source inert prime，可以把原来的复杂二次表达式线性化。

定义

```math
L_+=5^{E_5}D_0+c_Q,
```

```math
L_-=99\,5^{E_5}D_0-2c_Q.
```

source 参数 \(\sigma\) 满足

```math
\boxed{
2\sigma
=
c_uD_0L_-
-
2U_5L_+.
}
```

因此 \(\sigma\) 对纯五次幂

```math
U_5=5^{m_2-\sigma_5}
```

是线性的。

若

```math
p^{2h}\Vert\sigma,
\qquad
p\equiv3\pmod4,
```

则 \(U_5\) 必须以精确深度 \(2h\) 贴近一个显式有理 Hensel 根。

为了与十进制窗口结合，引入归一化变量

```math
x=\frac{b_2}{10^{m_2}},
\qquad
y=\frac{a_2}{10^{m_2-1}},
```

以及一个 source-normalized 变量

```math
z=\frac{5^{E_5}D_0}{c_Q}.
```

其实际实数意义可化为

```math
z=\frac{b_2}{w},
```

而 \(w=b_3/10^{m_3}\) 已经被压在接近 \(1\) 的窄窗口中。

定义第一个 Hensel 多项式

```math
\boxed{
\Phi(x,z)
=
(99x-4)z-2x-4.
}
```

若

```math
p^{2h}\Vert\sigma,
```

则

```math
\boxed{
v_p(\Phi(x,z))=2h.
}
```

于是

```math
z
\equiv
\frac{2x+4}{99x-4}
\pmod{p^{2h}}.
```

再定义第二个 Hensel 多项式

```math
\boxed{
\Psi_{a_1}(y,z)
=
400a_1(z+1)^2
-y(99z-2)^2.
}
```

source odd excess 若存在，还必须满足

```math
\boxed{
v_p(\Psi_{a_1}(y,z))\ge h.
}
```

因此 source odd excess 被压缩为非常特殊的

```math
\boxed{
2h:h
}
```

双 Hensel 接触：

```math
\boxed{
v_p(\Phi)=2h,
\qquad
v_p(\Psi_{a_1})\ge h.
}
```

而 \(x,y,z\) 同时受到窄十进制实数窗口约束。

这已经远强于普通的 Legendre/Jacobi 二次剩余条件。

---


来源：`SRC-0095:118–1141`。原文保全，当前论证以本节为准。

<a id="a2-02"></a>
### A2-02　实数 phase、prefix defect 与真实余数窗

**状态：已严格完成。** deep-even 的既有参数 chart；保留真实 coefficient plane。

依赖：[A2-01](#a2-01)

<a id="a2-02-detail-src-0115-26-1"></a>
#### 记号

沿用 terminal A2：

```math
M=m_2,\qquad m=m_3,\qquad a=a_1\in\{5,7,9,11,13\},
```

```math
x=\frac{b_2}{10^M},\qquad y=\frac{a_2}{10^{M-1}},\qquad w=\frac{b_3}{10^m}.
```

source split：

```math
U=5^{M-\sigma_5},\quad D_0=2^{m+t-1}\rho,\quad H_s=D_0c_u,
```

```math
c_Qq=U+H_s,\qquad Ux=2H_s.
```

定义

```math
E=E_5,\qquad z=\frac{5^ED_0}{c_Q},
```

```math
\Phi(x,z)=(99x-4)z-2x-4,
```

```math
f=5^Eq+2c_u,\qquad \Sigma=c_Q^2qf,
```

以及 source norm scale

```math
n=2c_u\sigma.
```

canonical discriminant / Gaussian companion 使用

```math
A=10H_s5^dP,
```

```math
A^2-T^2=\Sigma\mathcal N,
\qquad
T^2+J^2=n\mathcal N.
```

同时

```math
J=-5^dL_0>0,
\qquad
L_0=-U10^{M-1}(25ax^2-y).
```

---

<a id="a2-02-detail-src-0115-26-2"></a>
#### `已严格完成`：第三块实尺度给出精确的 source normalized `z`

由 deep-even 第三分母正规形

```math
b_3=2^{m+M+1}5^{m-\lambda}c,
\qquad c=c_Qc_u,
```

有

```math
w=\frac{b_3}{10^m}
=\frac{2^{M+1}c_Qc_u}{5^\lambda}.
```

另一方面

```math
D_0=\frac{Ux}{2c_u}=\frac{5^{M-\sigma_5}x}{2c_u}.
```

因此

```math
\begin{aligned}
z
&=\frac{5^{\lambda+\sigma_5}D_0}{c_Q}\\
&=\frac{5^{M+\lambda}x}{2c_uc_Q}\\
&=\frac{10^M x}{w}.
\end{aligned}
```

即

```math
\boxed{z=\frac{10^Mx}{w}=\frac{b_2}{w}.}
```

所以 \(z\) 不是新的无界自由尺度；一旦 \((M,b_2,b_3)\) 固定，它由真实十进制 phase 精确确定。

---

<a id="a2-02-detail-src-0115-26-3"></a>
#### `已严格完成`：`n/Sigma` 的完全尺度消去

由前一研究文件的精确恒等式

```math
4\sigma=Uc_Q\Phi(x,z)
```

以及

```math
c_u=\frac{Ux}{2D_0}
```

得到

```math
n=2c_u\sigma
=\frac{U^2xc_Q}{4D_0}\Phi(x,z).
```

另一方面

```math
q=\frac{U(x+2)}{2c_Q}.
```

又

```math
\begin{aligned}
f
&=5^Eq+2c_u\\
&=\frac{U}{2D_0}\left(z(x+2)+2x\right).
\end{aligned}
```

因此

```math
\Sigma=c_Q^2qf
=\frac{c_QU^2}{4D_0}(x+2)\left(z(x+2)+2x\right).
```

两式相除：

```math
\boxed{
\frac n\Sigma
=
\frac{x\Phi(x,z)}{(x+2)(z(x+2)+2x)}.
}
\tag{3.1}
```

所有 \(U,D_0,c_Q,c_u,q,f\) 尺度全部消失。

再用恒等式

```math
x\Phi(x,z)+(x+2)(z(x+2)+2x)
=4z(25x^2+1),
```

可把 (3.1) 写成

```math
\boxed{
\frac n\Sigma
=
\frac{x(99x-4)}{(x+2)^2}
-
\frac{8x(25x^2+1)}{(x+2)^2\bigl(z(x+2)+2x\bigr)}.
}
\tag{3.2}
```

因 terminal window 中 \(x>0,z>0\)，第二项严格为正。故

```math
\boxed{
0<\frac n\Sigma
<r_0(x):=\frac{x(99x-4)}{(x+2)^2}.
}
\tag{3.3}
```

这里正性来自 \(n,\Sigma>0\)。特别地，它还重新推出

```math
\Phi(x,z)>0.
```

由于 \(z=10^Mx/w\)，(3.2) 的误差是显式 \(O(10^{-M})\)；也就是说 source/denominator 比例被真实第二块十进制 phase 指数级贴近于单变量曲线 \(r_0(x)\)。

---

<a id="a2-02-detail-src-0115-26-4"></a>
#### `已严格完成`：Gaussian angle 完全进入 `(x,y)` 窗口

由

```math
J=-5^dL_0
=5^dU10^{M-1}(25ax^2-y)
```

和

```math
A=10H_s5^dP,
\qquad H_s=\frac{Ux}{2},
\qquad P=10^{M-1}(a+y),
```

得到精确无尺度比值

```math
\boxed{
\frac JA
=\frac{25ax^2-y}{5x(a+y)}.
}
\tag{4.1}
```

记

```math
r=\frac n\Sigma,\qquad
\tau=\frac TA,\qquad
\jmath=\frac JA.
```

由

```math
T^2+J^2=n\mathcal N,
\qquad
A^2-T^2=\Sigma\mathcal N
```

相除得到

```math
r=\frac{\tau^2+\jmath^2}{1-\tau^2},
```

从而

```math
\boxed{
\tau^2=\frac{r-\jmath^2}{1+r}.
}
\tag{4.2}
```

结合 \(r<r_0(x)\)，并注意右端关于 \(r\) 严格递增，得到

```math
\boxed{
\left(\frac TA\right)^2
<
H_a(x,y)
:=
\frac{r_0(x)-\left(\frac{25ax^2-y}{5x(a+y)}\right)^2}
{1+r_0(x)}.
}
\tag{4.3}
```

在全部合法 core window 中已有 \(25ax^2-y>0\)。直接求导可见

```math
\frac{\partial}{\partial y}
\frac{25ax^2-y}{5x(a+y)}
<0,
```

故 \(H_a(x,y)\) 关于 \(y\) 递增。由于 \(y<1\)，

```math
H_a(x,y)<H_a(x,1).
```

而后者惊人地化成

```math
\boxed{
H_a(x,1)
=-\frac{
25a^2x^4+100a^2x^3-(200a+99)x^2+4x+4
}{100x^2(a+1)^2}.
}
\tag{4.4}
```

并有

```math
\boxed{
\frac{d}{dx}H_a(x,1)
=-\frac{(x+2)(25a^2x^3-2)}{50x^3(a+1)^2}.
}
\tag{4.5}
```

因此每个 core 的最大值只有一个可能内临界点；不存在复杂的二维连续优化。

---

<a id="a2-02-detail-src-0115-26-5"></a>
#### `已严格完成`：五个 core 的显式 angle cap

在 `core.md` 的严格实窗口上，(4.4)–(4.5) 给出：

```math
\boxed{
\begin{array}{c|c}
a&T/A\\ \hline
5&<3/8\\
7&<31/100\\
9&<13/50\\
11&<21/100\\
13&<1/6
\end{array}}
\tag{5.1}
```

说明：对 \(a=5,7\)，唯一临界点由 \(25a^2x^3=2\) 给出；对 \(a=9,11,13\)，该临界点已经落在合法 \(x\)-窗口左侧，所以最大值在 \(x=1/10\) 端点。附带 checker 使用精确有理 Sturm root count 验证对应阈值多项式在整个闭区间无零点且为正，因此 (5.1) 不依赖浮点数。

---

<a id="a2-02-detail-src-0115-26-6"></a>
#### `已严格完成`：Gaussian divisor 必须处于窄乘法窗

canonical mixed signs 给出

```math
fZ=A-T,
\qquad
qW=A+T.
```

因此

```math
\frac{fZ}{qW}=\frac{1-T/A}{1+T/A}.
```

由 (5.1) 得到严格下界：

```math
\boxed{
\begin{array}{c|c}
a&\displaystyle \frac{fZ}{qW}\\ \hline
5&>5/11\\
7&>69/131\\
9&>37/63\\
11&>79/121\\
13&>5/7
\end{array}}
\tag{6.1}
```

同时 \(T>0\) 给出

```math
\frac{fZ}{qW}<1.
```

也就是说合法 Gaussian allocation 不允许两个 mixed-sign 因子发生任意大的乘法失衡。特别是高 core 越大，窗口越窄：\(a=13\) 时

```math
\boxed{
\frac57<\frac{fZ}{qW}<1.
}
```

若再代入

```math
Z=c_-^2X,\qquad W=c_+^2Y,\qquad XY=\mathcal N,
```

则每一种 \(c_Q=c_-c_+\) 的平方单边 allocation 都必须满足

```math
\boxed{
\eta_a
<
\frac{f c_-^2X}{q c_+^2Y}
<1,
}
\tag{6.2}
```

其中 \(\eta_a\) 为 (6.1) 左栏对应常数。

这正是后续把连续 ellipse 与离散 \(c_Q\)-allocation、\(q/f\) singular lift、2/5-adic phase 联立所需的 multiplicative window。

---

<a id="a2-02-detail-src-0115-26-7"></a>
#### 证明边界

本节严格完成的是：

1. \(z\) 与真实 decimal phase 的精确恢复；
2. \(n/\Sigma\) 的完全 scale-free 化；
3. \(J/A\) 的完全 scale-free 化；
4. 五个 core 的显式 \(T/A\) 上界；
5. 因而得到 Gaussian mixed-sign factors 的 core-dependent 窄乘法窗。

这些结论排除了“Gaussian divisor 可以任意失衡”的剩余自由度，但尚未单独证明所有离散 allocation 均不落入 (6.2)。下一步必须把 (6.2) 与已有的平方单边 allocation、finite defect / CRT 唯一代表直接联立；继续单独追 source prime 不会增加约束。

---

<a id="a2-02-detail-src-0115-26-8"></a>
#### `A_2` ellipse-to-defect remainder window


> 分支：`agent/a2-hensel-resultant-progress`
> 状态：**严格结构推进；连续 canonical ellipse 已直接限制 finite-defect 余量。**
> 依赖：[`phase-and-defect.md`](#a2-02) 与旧 terminal factor / finite-defect 正规形。

本文把 canonical signed-square angle 的新实数窄窗与旧 finite-defect

```math
c_-^2X=kD+R,\qquad 0<R<D
```

直接联立。所得结论第一次把连续 ellipse 约束变成 \(R/D\) 的显式下界。

---

<a id="a2-02-detail-src-0115-26-9"></a>
#### 两套第三坐标因子的精确对应

terminal factor system 有

```math
H_0-Y_3=5^E c_-^2X,
\qquad
H_0+Y_3=c_+^2Y.
\tag{1.1}
```

finite-defect 记号满足

```math
5^ED=g10^m,
\qquad
J_{\rm def}:=\frac{c_-^2X}{D}=k+\frac RD.
\tag{1.2}
```

于是

```math
H_0-Y_3=g10^mJ_{\rm def}.
```

旧 k-free 恒等式又给出

```math
H_0=g(a_3+10^mJ_{\rm def}),
```

故

```math
\boxed{
\frac{H_0-Y_3}{H_0+Y_3}
=
\frac{J_{\rm def}}{J_{\rm def}+2\zeta},
\qquad
\zeta:=\frac{a_3}{10^m}.
}
\tag{1.3}
```

真实第三分子窗口给出

```math
1<\zeta<
\begin{cases}
21/20,&a=5,\\
8/7,&a=7,\\
6/5,&a=9,11,\\
11/10,&a=13.
\end{cases}
\tag{1.4}
```

其中左端严格：若 \(a_3=10^m\)，则 \(a_3\) 为偶数，而 terminal deep-even 的 \(b_3\) 也是偶数，违背 \(\gcd(a_3,b_3)=1\)。

---

<a id="a2-02-detail-src-0115-26-10"></a>
#### Canonical mixed-sign ratio 与 sphere ratio 的校正因子

canonical discriminant factorization 写成

```math
fZ=A-T,
\qquad
qW=A+T,
```

且

```math
Z=c_-^2X,
\qquad
W=c_+^2Y.
```

所以

```math
\frac{fZ}{qW}
=
\frac{f}{5^Eq}
\frac{H_0-Y_3}{H_0+Y_3}.
\tag{2.1}
```

这里不能把两种 ratio 直接认成同一个量；差别正是 \(f/(5^Eq)\)。

由 source normalization

```math
q=\frac{U(x+2)}{2c_Q},
```

```math
f=\frac{U}{2D_0}\bigl(z(x+2)+2x\bigr),
```

以及

```math
z=\frac{10^Mx}{w},
```

得到

```math
\boxed{
\vartheta:=\frac{5^Eq}{f}
=
\frac{z(x+2)}{z(x+2)+2x}
=
\frac{10^M(x+2)}{10^M(x+2)+2w}.
}
\tag{2.2}
```

因为 \(x>0\) 且 \(0<w<1\)，

```math
\boxed{
\vartheta>
rac{10^M}{10^M+1}.
}
\tag{2.3}
```

在当前开放范围 \(M\ge11\) 中统一有

```math
\boxed{
\vartheta>
artheta_{11}:=
rac{10^{11}}{10^{11}+1}.
}
\tag{2.4}
```

这说明 canonical ratio 到 sphere ratio 的校正只有十进制指数级小量。

---

<a id="a2-02-detail-src-0115-26-11"></a>
#### `已严格完成`：finite-defect 商的 core-dependent 下界

前一文件得到

```math
\frac{fZ}{qW}>\eta_a,
```

其中

```math
\eta_5=\frac5{11},\qquad
\eta_7=\frac{69}{131},\qquad
\eta_9=\frac{37}{63},\qquad
\eta_{11}=\frac{79}{121},\qquad
\eta_{13}=\frac57.
\tag{3.1}
```

由 (2.1)–(2.4)，

```math
\frac{H_0-Y_3}{H_0+Y_3}
>\eta_a\vartheta_{11}.
```

再代入 (1.3)，得到

```math
\boxed{
J_{\rm def}
>
\frac{2\eta_a\vartheta_{11}}
{1-\eta_a\vartheta_{11}}\,\zeta.
}
\tag{3.2}
```

因为 \(\zeta>1\)，可去掉第三分子的连续参数：

```math
\boxed{
J_{\rm def}>C_a,
}
\tag{3.3}
```

其中精确常数为

```math
\begin{array}{c|c|c}
a&C_a&\text{数值}\ \hline
5&\dfrac{10^{12}}{600000000011}&1.666666666636\ldots\\[2mm]
7&\dfrac{600000000000}{269565217397}&2.225806451565\ldots\\[2mm]
9&\dfrac{7400000000000}{2600000000063}&2.846153846084\ldots\\[2mm]
11&\dfrac{15800000000000}{4200000000121}&3.761904761796\ldots\\[2mm]
13&\dfrac{10^{12}}{200000000007}&4.999999999825\ldots
\end{array}
\tag{3.4}
```

---

<a id="a2-02-detail-src-0115-26-12"></a>
#### `已严格完成`：七个 defect 状态中的四个获得真余量下界

由于

```math
J_{\rm def}=k+\frac RD,
\qquad 0<\frac RD<1,
```

旧 defect 状态为

```math
k\in
\begin{cases}
\{1\},&a=5,\\
\{2\},&a=7,\\
\{2,3\},&a=9,\\
\{3,4\},&a=11,\\
\{5\},&a=13.
\end{cases}
```

(3.3) 对低商状态给出：

```math
\boxed{
\begin{array}{c|c|c}
a&k& R/D\ \hline
5&1&>33/50\\
7&2&>11/50\\
9&2&>21/25\\
11&3&>19/25
\end{array}}
\tag{4.1}
```

这些是故意取弱后的干净有理界；均严格弱于 (3.4) 的精确值，因此无需浮点判断。

特别是两个此前仍有整段 \((0,D)\) 自由度的状态被压到顶端薄层：

```math
\boxed{
a=9,\ k=2\Longrightarrow \frac RD>\frac{21}{25},}
```

```math
\boxed{
a=11,\ k=3\Longrightarrow \frac RD>\frac{19}{25}.}
```

也就是说相应 CRT 唯一代表若存在，只能落在区间最后的 \(16\%\) 或 \(24\%\)。

对 \((a,k)=(9,3),(11,4),(13,5)\)，当前 lower angle cap 尚不足以超过商的整数基线，因此本节不宣称新余量下界。

---

<a id="a2-02-detail-src-0115-26-13"></a>
#### 与统一平方深度 CRT 的直接组合

固定 core、\(k\)、二进相位以及 \(c_Q,\rho\) 的平方单边分配后，已有统一模数

```math
\mathfrak L
=2^{2t-1}c_u\rho^2\operatorname{lcm}(q,c_Q^2),
```

使 \(R\) 落在模 \(\mathfrak L\) 的至多一个兼容类。

在平衡支已有 \(\mathfrak L>D\)，所以 \(0<R<D\) 中至多一个代表。现在 (4.1) 进一步要求这个唯一代表还必须落在

```math
\left(\frac{33}{50}D,D\right),
\quad
\left(\frac{11}{50}D,D\right),
\quad
\left(\frac{21}{25}D,D\right),
\quad
\left(\frac{19}{25}D,D\right)
```

之一（依 core / defect 而定）。

研究目标见 [路线记录](../RESEARCH.md)。

---

<a id="a2-02-detail-src-0115-26-14"></a>
#### 当前证明边界

本文新增的是严格的 bridge

```math
\boxed{
\text{decimal ellipse angle}
\Longrightarrow
\text{sphere distance ratio}
\Longrightarrow
J_{\rm def}=k+R/D
\Longrightarrow
\text{CRT remainder interval}.
}
```

它没有单独关闭全部 A2，但已把连续几何约束真正送入最后的离散 CRT representative，而不是停留在独立的实数估计。

---


来源：`SRC-0115:26–776`。原文保全，当前论证以本节为准。

<a id="a2-03"></a>
### A2-03　端点整数、high/low m 与首个有限 slot

**状态：已严格完成。** 明确 finite-defect 状态；high-2 allocation 中线排除及相对长度约束。

依赖：[A2-02](#a2-02)

<a id="a2-03-detail-src-0099-9-1"></a>
#### 记号与 finite-defect 补余量

沿用 terminal A2：

```math
M=m_2,\qquad m=m_3,\qquad a=a_1\in\{5,7,9,11,13\},
```

```math
x=\frac{b_2}{10^M},\qquad y=\frac{a_2}{10^{M-1}},\qquad
w=\frac{b_3}{10^m},\qquad \zeta=\frac{a_3}{10^m}.
```

记 exact lift 的值为

```math
\mathcal R=\frac{a+y+10^{-M}\zeta}{2+x+10^{-M}w}.
```

旧 finite-defect 正规形写成

```math
c_-^2X=kD+R,\qquad 0<R<D,
```

并定义

```math
J_{\rm def}:=\frac{c_-^2X}{D}=k+\frac RD.
```

本轮对低商状态更方便的变量是顶部补余量

```math
\boxed{C:=D-R},\qquad 0<C<D,
```

以及

```math
j:=k+1,\qquad J_{\rm def}=j-\frac CD.
```

---

<a id="a2-03-detail-src-0099-9-2"></a>
#### 第一部分：纯十进制 endpoint shell

<a id="a2-03-detail-src-0099-9-3"></a>
#### `已严格完成`：`J_def` 的直接十进制恢复

第三坐标为

```math
r_3=\frac\zeta w.
```

由旧 third-distance ratio 与拼接式直接消元，可得到

```math
\boxed{
J_{\rm def}=w(\mathcal R-r_3).
}
\tag{2.1}
```

把拼接式代入，亦即

```math
\boxed{
J_{\rm def}
=\frac{w(a+y)-(2+x)\zeta}{2+x+10^{-M}w}.
}
\tag{2.2}
```

这一步把 finite-defect 商从 factor-allocation 对象恢复成真实十进制变量。

另一方面球面关系为

```math
\mathcal R^2
=\frac{a^2}{4}+\frac{y^2}{100x^2}+\frac{\zeta^2}{w^2}.
```

令

```math
S_a(x,y):=\frac{a^2}{4}+\frac{y^2}{100x^2}.
```

由 \(w\mathcal R=J_{\rm def}+\zeta\) 得到精确 shell：

```math
\boxed{
J_{\rm def}(J_{\rm def}+2\zeta)
=w^2S_a(x,y).
}
\tag{2.3}
```

因此 finite-defect 的整数带编号，本质上是一个纯四变量球面壳层条件。

---

<a id="a2-03-detail-src-0099-9-4"></a>
#### `已严格完成`：消去 `w,zeta,M` 后的纯前缀 barrier

由拼接式和 (2.1)，

```math
(2+x)\mathcal R+10^{-M}J_{\rm def}=a+y.
```

定义

```math
q_*:=1+\frac{J_{\rm def}}\zeta.
```

因为 \(\zeta/w=\mathcal R/q_*\)，球面式化为

```math
\boxed{
(2+x)^2S_a(x,y)q_*^2
=
(a+y-10^{-M}J_{\rm def})^2(q_*^2-1).
}
\tag{3.1}
```

由于右边系数满足

```math
0<a+y-10^{-M}J_{\rm def}<a+y,
```

可定义

```math
\boxed{
q_0(x,y):=
\frac{a+y}{
\sqrt{(a+y)^2-(2+x)^2S_a(x,y)}}
}
\tag{3.2}
```

并严格得到

```math
\boxed{q_*>q_0(x,y).}
\tag{3.3}
```

若 defect 商为 \(k\)，则

```math
J_{\rm def}<k+1,\qquad \zeta>1,
```

故

```math
q_*<k+2.
```

于是得到纯前缀必要条件

```math
\boxed{q_0(x,y)<k+2.}
\tag{3.4}
```

同时

```math
J_{\rm def}=\zeta(q_*-1)>q_0(x,y)-1,
```

所以

```math
\boxed{
\frac RD>q_0(x,y)-(k+1).
}
\tag{3.5}
```

这比仅通过 canonical angle 间接限制 \(R/D\) 更直接。

---

<a id="a2-03-detail-src-0099-9-5"></a>
#### `已严格完成`：七个 finite-defect 状态全部进入固定余量带

把 (3.5) 与既有 core window 联立，再用 (2.3) 的粗上界，得到：

```math
\boxed{
\begin{array}{c|c|c}
a&k&R/D\\ \hline
5&1&\dfrac23<R/D<\dfrac{17}{20}\\[1mm]
7&2&\dfrac{31}{100}<R/D<\dfrac{31}{40}\\[1mm]
9&2&\dfrac{247}{250}<R/D<1\\[1mm]
9&3&0<R/D<\dfrac{18}{25}\\[1mm]
11&3&\dfrac{103}{125}<R/D<1\\[1mm]
11&4&0<R/D<\dfrac{17}{25}\\[1mm]
13&5&\dfrac9{100}<R/D<\dfrac{33}{50}
\end{array}}
\tag{4.1}
```

其中 `a=5,7` 的新 lower bound 用精确 Sturm root count 验证 `q0(x,1)` 在完整 core interval 上分别严格大于 `8/3` 与 `331/100`；`a=9,11,13` 则在左端点直接得到

```math
q_0(1/10,1)^2=
\frac{8000}{503},\quad
\frac{256}{11},\quad
\frac{1600}{43}.
```

上界只用

```math
J_{\rm def}<\sqrt{1+S_a(x,y)}-1
```

与已有 digit window。

因此旧的七个 `k` 状态不再对应整个 `(0,D)`，而都落在固定的 remainder band 中。

---

<a id="a2-03-detail-src-0099-9-6"></a>
#### 第二部分：最危险 `(a,k)=(9,2)` 的 endpoint core

<a id="a2-03-detail-src-0099-9-7"></a>
#### `已严格完成`：`x,y,zeta,w,C` 同时进入端点薄层

从此固定

```math
\boxed{a=9,\qquad k=2,\qquad j=3.}
```

由 (4.1)，

```math
\boxed{0<C<\frac3{250}D.}
\tag{5.1}
```

又因 `q0<4`，而在该 core 中

```math
\frac{\partial}{\partial x}\frac1{q_0^2}<0,
\qquad
\frac{\partial}{\partial y}\frac1{q_0^2}>0,
```

所以 `q0` 对 `x` 严格增、对 `y` 严格减。两个精确端点为

```math
q_0(2/19,1)^2
=16+\frac1{564}>16,
```

```math
q_0(1/10,249/250)^2
=16+\frac{258}{44237}>16.
```

因此

```math
\boxed{
\frac1{10}<x<\frac2{19},
\qquad
\frac{249}{250}<y<1.
}
\tag{5.2}
```

再由

```math
q_0(x,y)>\sqrt{\frac{8000}{503}},
\qquad J_{\rm def}<3,
```

得到

```math
\boxed{
1<\zeta<
\frac3{\sqrt{8000/503}-1}
<\frac{251}{250}.
}
\tag{5.3}
```

由 shell (2.3) 又有

```math
\boxed{
\frac{42}{\sqrt{2515}}<w<\frac{843}{1000}.
}
\tag{5.4}
```

为后续整数化，定义四个真实十进制 endpoint defect：

```math
\boxed{
b_2=10^{M-1}+2^{M-1}H,}
```

```math
\boxed{a_2=10^{M-1}-e,}
```

```math
\boxed{a_3=10^m+h,}
```

以及前述 `C=D-R`。由 (5.1)–(5.3)，

```math
\boxed{
0<H<\frac{5^{M-1}}{19},
\qquad
0<e<\frac{10^{M-1}}{250},
\qquad
0<h<\frac{10^m}{250},
\qquad
0<C<\frac{3D}{250}.
}
\tag{5.5}
```

也就是说最危险状态已经变成四个同时很小的整数缺口 `(H,e,h,C)`。

---

<a id="a2-03-detail-src-0099-9-8"></a>
#### `已严格完成`：第三坐标球面因子的统一短窗

primitive sphere 中沿用

```math
H_0-Y_3=5^Ec_-^2X,
\qquad
H_0+Y_3=c_+^2Y,
```

以及第二坐标 `Y_2`。在当前 core，精确有

```math
\frac{H_0}{g10^m}=3+\zeta-\frac CD,
\qquad
\frac{Y_2}{g10^m}=\frac{yw}{10x},
```

其中

```math
g=2^{t-1}\rho.
```

由 (5.2)–(5.4)，

```math
\boxed{
\frac{99}{125}
<\frac{yw}{10x}
<\frac{843}{1000}.
}
\tag{6.1}
```

所以两个正因子进入固定短窗：

```math
\boxed{
\frac{393}{125}
<\frac{H_0-Y_2}{g10^m}
<\frac{1607}{500},
}
\tag{6.2-}
```

```math
\boxed{
\frac{2389}{500}
<\frac{H_0+Y_2}{g10^m}
<\frac{606}{125}.
}
\tag{6.2+}
```

这两个区间会在后面的 `rho^2` square-side allocation 中提供 Archimedean 量化。

---

<a id="a2-03-detail-src-0099-9-9"></a>
#### 第三部分：新的整数接口

<a id="a2-03-detail-src-0099-9-10"></a>
#### `已严格完成`：`J_def` 满足纯整数四次式，`C | F(j)`

令

```math
T=10^m,
\qquad
Q=2\cdot10^M+b_2,
\qquad
P=9\cdot10^{M-1}+a_2,
```

```math
C_0=\frac{9b_2}{2},
\qquad
N_0=C_0^2+a_2^2.
```

从 shell 与拼接 relation 消去 `w`，可得到

```math
\boxed{
F(J):=
 b_2^2T\,J(TJ+2a_3)(10P-J)^2
-Q^2N_0(TJ+a_3)^2=0
}
\tag{7.1}
```

在 full finite-defect 状态中

```math
J=j-\frac CD,
\qquad \gcd(C,D)=1.
```

把 `F(j-X)` 看作整数系数多项式，`X=C/D` 是其既约有理根。由 rational-root theorem，

```math
\boxed{C\mid F(j).}
\tag{7.2}
```

特别地对当前 `j=3`，顶部补余量 `C` 必须整除一个完全由十进制 prefix 与 `a_3` 构成的显式整数。本文暂不把 (7.2) 宣称为 closure；它是后续与 prefix defect / Gaussian allocation 联立的新整数接口。

---

<a id="a2-03-detail-src-0099-9-11"></a>
#### `已严格完成`：独立的线性 `2^m` phase

沿用 source split：

```math
U=5^{M-s},
\qquad E=\lambda+s,
\qquad d=m-E,
```

```math
5^{M+\lambda}+c=g\theta,
```

以及 finite-defect 补余量形式

```math
\alpha_0q=C_jD+C,
\qquad
\alpha_0c_u=gA_j-5^EC,
```

其中

```math
A_j=a_3+j10^m,
\qquad
C_j=10P-j.
```

与

```math
c_Qq=U+g2^mc_u
```

一起消元，得到精确恒等式

```math
\boxed{
C\theta-UA_j
=
2^mc_u\left(
\alpha_0c_u-5^dc_QC_j
\right).
}
\tag{8.1}
```

因此

```math
\boxed{
C\theta\equiv UA_j\pmod{2^mc_u},
}
\tag{8.2}
```

特别地

```math
\boxed{
C\theta\equiv Ua_3\pmod{2^m}.
}
\tag{8.3}
```

这条 phase 与旧 `2^{2t-1}` square-depth phase 来源不同；目前把它保留为严格 compatibility，不宣称它单独给出空性。

---

<a id="a2-03-detail-src-0099-9-12"></a>
#### `已严格完成`：Hensel 商落入统一 `19–20` slot

定义

```math
L_*:=2^m5^Ec_u.
```

由 Hensel 商

```math
5^Eq+c_u=g\omega,
\qquad
5^{M+\lambda}+c=g\theta,
```

与

```math
c_Q\omega-\theta=L_*,
```

可精确化为

```math
\boxed{
\frac\theta{L_*}
=\frac{2+10^{-M}w}{x},
}
\tag{9.1}
```

```math
\boxed{
\frac{c_Q\omega}{L_*}
=\frac{x+2+10^{-M}w}{x}.
}
\tag{9.2}
```

在 `(a,k)=(9,2)` endpoint core 中，`H>=1` 与 (5.2) 保证

```math
\boxed{
19L_*<\theta<20L_*,
}
\tag{9.3}
```

```math
\boxed{
20L_*<c_Q\omega<21L_*.
}
\tag{9.4}
```

所以存在唯一

```math
\boxed{\varrho:=20L_*-\theta}
```

满足

```math
0<\varrho<L_*,
\qquad
\theta=20L_*-\varrho,
\qquad
c_Q\omega=21L_*-\varrho.
```

又因为 `theta` 与 `2,5,c_u` 均互素，

```math
\boxed{\gcd(\varrho,L_*)=1.}
\tag{9.5}
```

因此三个五进 channel 在这个 endpoint core 中共享同一个长度为 `L_*` 的 Hensel slot。

---

<a id="a2-03-detail-src-0099-9-13"></a>
#### 第四部分：真正产生 pruning 的 height split

<a id="a2-03-detail-src-0099-9-14"></a>
#### `已严格完成`：high-`m` / low-`m` 二分

记

```math
u_0=c_u\rho,
\qquad
K_\rho:=2^{m+t-1}5^m.
```

由 `x` 的定义有精确式

```math
\boxed{
\frac{u_0}{K_\rho}
=
\frac{2x}{4^t}\,
\frac{5^{M-s}}{20^m}.
}
\tag{10.1}
```

由于 `x<2/19`、`t>=3`，若

```math
m>\frac{6M}{11},
```

则 `20^6>5^11` 给出

```math
\boxed{
\frac{u_0}{K_\rho}<\frac1{304}.
}
\tag{10.2}
```

另一方面旧 tail bound

```math
5^\lambda>3\cdot2^{M+1}>2^M
```

与 `5^3<2^7` 给出

```math
\boxed{\lambda>\frac{3M}{7}.}
\tag{10.3}
```

source channel `s>0` 满足

```math
m=\frac32(\lambda+s)>\frac{9M}{14}>\frac{6M}{11},
```

因此它全部落入 (10.2) 的 small-source cone。

若

```math
m\le\frac{6M}{11},
```

则 source channel 不可能发生，故

```math
\boxed{s=0,}
```

只剩 balance / reflection，并有

```math
\boxed{
\frac{3M}{7}<\lambda\le m\le\frac{6M}{11}.
}
\tag{10.4}
```

reflection 的

```math
d=m-\lambda
```

进一步满足

```math
\boxed{0<d<\frac{9M}{77}.}
\tag{10.5}
```

于是最危险核被切成两个性质完全不同的无界锥：

```math
\boxed{
\begin{array}{ll}
m>6M/11:&u_0/K_\rho<1/304,\\[1mm]
m\le6M/11:&s=0,\quad 3M/7<\lambda\le m.
\end{array}}
\tag{10.6}
```

---

<a id="a2-03-detail-src-0099-9-15"></a>
#### `已严格完成`：low-`m` cone 强迫深 `5`-进前缀范数

沿用旧高阶 tail certificate

```math
10^m\mid b_3^4\cdot4N_0.
```

因为

```math
v_5(b_3)=m-\lambda,
```

所以

```math
\boxed{v_5(N_0)\ge4\lambda-3m.}
\tag{11.1}
```

在 low-`m` cone 中由 (10.4)：

```math
\boxed{v_5(N_0)>\frac{6M}{77}.}
\tag{11.2}
```

reflection 还有旧五进同步的精确深度

```math
v_5(N_0)=3\lambda-2m,
```

从而

```math
\boxed{
\text{reflection:}\quad
v_5(N_0)>\frac{15M}{77}.
}
\tag{11.3}
```

balance 则有

```math
\boxed{
\text{balance:}\quad
v_5(N_0)\ge m=\lambda>\frac{3M}{7}.
}
\tag{11.4}
```

因此 low-`m` cone 不是普通浅同余：`N_0=C_0^2+a_2^2` 必须承担随 `M` 线性增长的完整 `5`-进深度。

例如令

```math
\nu:=\left\lfloor\frac{6M}{77}\right\rfloor+1.
```

因为 `s=0` 时 `C_0` 为 `5`-进单位，存在两种 `sqrt(-1)` phase 之一 `iota_nu` 使

```math
a_2\equiv\iota_\nu C_0\pmod{5^\nu}.
```

代入 endpoint defects，得到

```math
\boxed{
e\equiv-9\cdot2^{M-2}\iota_\nu H\pmod{5^\nu}.}
\tag{11.5}
```

这把两个真实 prefix defects `H,e` 直接绑在深 `5`-进两相位上。

---

<a id="a2-03-detail-src-0099-9-16"></a>
#### `已严格完成`：low-`m` 中基础 square-depth 模数已经远大于 `C`

仍在 `s=0`。由

```math
5^{M-1}+H=2^{m+t+1}u_0
```

定义最基础的 square-depth 尺度

```math
\mathfrak L_0:=2^{2t-1}u_0^2.
```

`u_0` 可被完全消去：

```math
\boxed{
\mathfrak L_0
=\frac{(5^{M-1}+H)^2}{2^{2m+3}}.
}
\tag{12.1}
```

另一方面

```math
D=\frac{(5^{M-1}+H)5^d}{4c_u},
```

故

```math
\boxed{
\frac{\mathfrak L_0}{D}
=\frac{c_u(5^{M-1}+H)}{2^{2m+1}5^d}.
}
\tag{12.2}
```

由

```math
m+d=2m-\lambda<\frac{51M}{77},
\qquad M\ge11,
```

只用 `4^m<5^m` 就得到

```math
\boxed{\frac{\mathfrak L_0}{D}>\frac{25}{2}.}
\tag{12.3}
```

结合 `C/D<3/250`：

```math
\boxed{\mathfrak L_0>1000C.}
\tag{12.4}
```

这里仍需强调逻辑边界：`modulus >> C` 只提供极强 scale separation，不能单独推出 CRT representative 为空。后续还要控制其自然代表。

---

<a id="a2-03-detail-src-0099-9-17"></a>
#### 第五部分：`rho^2` Gaussian allocation 的 Archimedean 量化

<a id="a2-03-detail-src-0099-9-18"></a>
#### `已严格完成`：二进高/低因子的赋值完全固定

primitive sphere 给出

```math
H_0^2-Y_2^2=Y_1^2+Y_3^2.
```

在 deep-even terminal 中

```math
v_2(Y_3)=t-1,
```

而 `Y_1` 的二进深度严格更高，所以

```math
\boxed{v_2(H_0^2-Y_2^2)=2t-2.}
\tag{13.1}
```

`H_0,Y_2` 均为奇数，因此两个正因子

```math
H_0-Y_2,\qquad H_0+Y_2
```

中恰有一个满足

```math
\boxed{v_2=1,}
```

另一个满足

```math
\boxed{v_2=2t-3.}
\tag{13.2}
```

称后者为 **high-2 factor**。

若 `rho^2` 被 square-side allocation 到 high-2 factor `F_h`，则存在正奇数 `k_h` 使

```math
\boxed{F_h=2^{2t-3}\rho^2k_h.}
\tag{13.3}
```

因为

```math
2^{2t-3}\rho^2=\frac{g^2}{2},
```

令

```math
G:=\frac g{10^m},
```

并结合 (6.2±)，得到离散 Archimedean slots：

```math
\boxed{
G\in
\left(
\frac{786}{125k_h},
\frac{1607}{250k_h}
\right)
}
\tag{13.4-}
```

或

```math
\boxed{
G\in
\left(
\frac{2389}{250k_h},
\frac{1212}{125k_h}
\right),
\qquad k_h\text{ odd}.
}
\tag{13.4+}
```

这把 `rho^2` 的 Gaussian side choice 从纯素数分配提升成了一串彼此分离的实数槽。

任意一侧若只知道 `rho^2 | H_0±Y_2`，由 (6.2) 还得到粗高度界

```math
\boxed{
\rho<\frac{606}{125}\,2^{t-1}10^m.
}
\tag{13.5}
```

而在 high-`m` small-source cone 中，若令

```math
n_\rho:=\frac{H_0\pm Y_2}{\rho^2},
```

则 `n_rho` 为正偶数，并由 `rho<=u_0`、(10.2)、(6.2) 得到

```math
\boxed{n_\rho\ge956.}
\tag{13.6}
```

所以 high-`m` source 方向中的 `rho^2` quotient 被强制推到很深的离散层。

---

<a id="a2-03-detail-src-0099-9-19"></a>
#### `已严格完成`：low-`m` 中 high-2 allocation 迫使 `m` 接近 `M/2`

仍在 `s=0` low-`m` cone。若 `rho^2` 落到 high-2 factor，则由 (13.3) 与 (6.2) 得到

```math
2^t\rho<20\cdot10^m.
```

再使用

```math
5^{M-1}+H=4c_u2^mg,
```

和

```math
w=\frac{2^{M+1}c_Qc_u}{5^\lambda}<1,
\qquad \lambda\le m,
```

可推出

```math
\boxed{m>\frac{M-2}{2}.}
\tag{14.1}
```

所以

```math
\boxed{
m\le\frac{M-2}{2}
\Longrightarrow
\rho^2\text{ 不能进入 high-2 factor}.}
\tag{14.2}
```

这已经把原本自由的 Gaussian side choice 在 low-`m` cone 的一大块区域中强制定向到 `v2=1` 的低因子。

---

<a id="a2-03-detail-src-0099-9-20"></a>
#### `已严格完成`：reflection 精确中线 `M=2m` 的 high-2 分配全排除

现在进一步固定 reflection 且

```math
\boxed{M=2m.}
```

记

```math
d=m-\lambda>0.
```

由 `s=0` 的真实 denominator scale，

```math
\boxed{
G
=\frac{c_Q(1+H/5^{M-1})}{2w}\,5^{d-1}.
}
\tag{15.1}
```

另一方面 high-2 allocation 必须满足 (13.4±)，特别有

```math
G<\frac{1212}{125}.
```

由 `c_Q>=3`、`w<843/1000`，若 `d>=3`，(15.1) 的下界已经超过 `1212/125`，故

```math
\boxed{d\le2.}
\tag{15.2}
```

<a id="a2-03-detail-src-0099-9-21"></a>
#### `d=1`

此时

```math
G=\frac{c_Q(1+H/5^{M-1})}{2w}.
```

`c_Q≡3 (mod 4)`、`5∤c_Q` 与 `G<1212/125` 只留下

```math
\boxed{c_Q\in\{3,7,11\}.}
```

使用

```math
w<843/1000,
\qquad
w>837/1000,
\qquad
1<1+H/5^{M-1}<20/19,
```

得到三个连续区间：

```math
\frac{1500}{843}<G<\frac{30000}{15903},
```

```math
\frac{3500}{843}<G<\frac{70000}{15903},
```

```math
\frac{5500}{843}<G<\frac{110000}{15903}.
```

它们分别严格落在 (13.4±) 的相邻奇数 `k_h` slots 之间，因此都无交。

<a id="a2-03-detail-src-0099-9-22"></a>
#### `d=2`

此时

```math
G=\frac{5c_Q(1+H/5^{M-1})}{2w}.
```

`G<1212/125` 已经强迫

```math
\boxed{c_Q=3.}
```

并有

```math
\frac{7500}{843}<G<\frac{150000}{15903}.
```

该区间严格位于 `k_h=1` 的 low slot 上方、高 slot 下方；所有 `k_h>=3` slots 更低。因此同样无交。

综上：

```math
\boxed{
\text{reflection},\ a=9,k=2,\ M=2m
\Longrightarrow
\rho^2\text{ 不可能进入 high-2 factor}.
}
\tag{15.3}
```

所以在这一整个可无界增长的精确中线子族中，`rho^2` 的 Gaussian side 被强制唯一：

```math
\boxed{\rho^2\text{ 只能进入 }v_2=1\text{ 的低因子}.}
\tag{15.4}
```

这是本轮首次利用 endpoint 量化真正关闭一个无界 Gaussian-allocation 子族。

---


来源：`SRC-0099:9–1142`。原文保全，当前论证以本节为准。

<a id="a2-04"></a>
### A2-04　primitive source 支持、共同 gcd 与预算边界

**状态：已严格完成。** 既有 q/f/height 交集定理；同源 shadow 不构成第二份预算。

依赖：[A2-02](#a2-02)

<a id="a2-04-detail-src-0117-9-1"></a>
#### `已严格完成`：`W_q` 与 sphere height 之间存在全局整数恒等式

§16.72 已得到

```math
2c_uW_q=c_+^2Y+5^\lambda c_-^2X.
\tag{1.1}
```

而 reflection 的 canonical factor allocation 早已有

```math
H_0-Y_3=5^\lambda c_-^2X,
\qquad
H_0+Y_3=c_+^2Y.
\tag{1.2}
```

把 (1.2) 两式相加：

```math
2H_0=c_+^2Y+5^\lambda c_-^2X.
```

与 (1.1) 比较，得到此前只在逐素数层出现、但实际上更强的全局恒等式

```math
\boxed{H_0=c_uW_q.}
\tag{1.3}
```

因此 §16.73 的

```math
v_r(W_q)=v_r(H_0)
```

对任何 `r\nmid c_u` 都只是 (1.3) 的逐素数投影；并不需要再次从 rational-root equation 逐素数恢复。

---

<a id="a2-04-detail-src-0117-9-2"></a>
#### `已严格完成`：`W_q` 就是旧 Hensel quotient `alpha_0`，也是 `gcd(alpha,H_0)`

§16.15 已从真实 concatenation plane 得到

```math
\alpha=\omega\alpha_0,
\qquad
H_0=c_u\alpha_0,
\qquad
\gcd(\omega,c_u)=1.
\tag{2.1}
```

与 (1.3) 比较立刻有

```math
\boxed{W_q=\alpha_0.}
\tag{2.2}
```

所以

```math
\boxed{
\alpha=\omega W_q,
\qquad
H_0=c_uW_q.
}
\tag{2.3}
```

由于 `gcd(omega,c_u)=1`，

```math
\boxed{W_q=\gcd(\alpha,H_0).}
\tag{2.4}
```

这给 `W_q` 一个完全 canonical 的含义：它不是 rational-root 后来新出现的自由 quotient，而是**原拼接分子与整数球面高度的最大公因子**。

当前 endpoint 为 `a_1=9`，第二分子有 `M-1` 位、第三分子有 `m+1` 位。令

```math
T=10^m,
\qquad
P=9\cdot10^{M-1}+a_2,
\qquad
K=10P,
```

则原拼接分子精确为

```math
\alpha
=9\cdot10^{M+m}+a_2\cdot10^{m+1}+a_3
=TK+a_3.
\tag{2.5}
```

故还可写成

```math
\boxed{TK+a_3=\omega W_q.}
\tag{2.6}
```

---

<a id="a2-04-detail-src-0117-9-3"></a>
#### `已严格完成`：`omega` 是拼接分子/分母的完整 gcd，`W_q` 是 reduced numerator

§16.15 的 LCM 为

```math
q_{\rm lcm}=b_2c_Q5^d=b_3g,
```

且原整数平面在约去公共尺度后给出

```math
q_{\rm lcm}\omega=c_u\beta.
\tag{3.1}
```

定义

```math
S:=\frac{q_{\rm lcm}}{c_u}.
\tag{3.2}
```

reflection 中

```math
b_2=2^{M+m+1}c_ug,
```

所以

```math
\boxed{S=2^{M+m+1}gc_Q5^d.}
\tag{3.3}
```

接下来证明

```math
\boxed{\gcd(W_q,S)=1.}
\tag{3.4}
```

逐个 prime source 检查即可：

1. §16.72 已给 `W_q mod 4`，故 `W_q` 为奇数；
2. (1.1) 模 `5` 时第二项消失，而 `c_u,c_+,Y` 都是 `5`-进单位，故 `5\nmid W_q`；
3. §16.30 有 `gcd(H_0,g)=1`，结合 (1.3) 得 `gcd(W_q,g)=1`；
4. 若 `p\mid c_+`，由 `H_0+Y_3=c_+^2Y` 得 `H_0\equiv-Y_3 (mod p)`；若 `p\mid c_-`，则由另一式得 `H_0\equiv Y_3 (mod p)`。因为 `c_Q\mid b_3`、`gcd(a_3,b_3)=1` 且 `gcd(g,c_Q)=1`，两种情形都有 `p\nmid Y_3=ga_3`。故 `gcd(H_0,c_Q)=1`，再由 (1.3) 得 `gcd(W_q,c_Q)=1`。

这证明 (3.4)。

由 (3.1) 有

```math
\beta=S\omega.
\tag{3.5}
```

结合 `alpha=omega W_q` 与 (3.4)：

```math
\boxed{
\gcd(\alpha,\beta)=\omega.
}
\tag{3.6}
```

所以原十进制拼接分数的最低项表示被完全识别：

```math
\boxed{
\frac{\alpha}{\beta}
=\frac{W_q}{S},
\qquad
\gcd(W_q,S)=1.
}
\tag{3.7}
```

同时由

```math
H_0=c_uW_q,
\qquad
q_{\rm lcm}=c_uS
```
还得到对 sphere lift 的对称 primitive recovery：

```math
\boxed{
\gcd(H_0,q_{\rm lcm})=c_u.
}
\tag{3.8}
```

因此四个此前分散的量其实是两个最简分数的同一套 gcd 数据：

```math
\boxed{
\omega=\gcd(\alpha,\beta),
\qquad
c_u=\gcd(H_0,q_{\rm lcm}),
\qquad
W_q=\frac{\alpha}{\omega}=\frac{H_0}{c_u}.
}
\tag{3.9}
```

---

<a id="a2-04-detail-src-0117-9-4"></a>
#### `已严格完成 / 审计降级`：height channel 的 `N_0` 非剩余 character 是自动 shadow

设

```math
r\ne3,
\qquad
r\equiv3\pmod4,
\qquad
r\mid W_q.
\tag{4.1}
```

由 (1.3)，`r\mid H_0`。§16.73 已证明这种 `r` 与 `5gc_QXY` 互素；也可从 §16.45 的本原性逐项恢复。

把 (1.2) 相乘并模 `r`：

```math
(H_0-Y_3)(H_0+Y_3)
=5^\lambda c_Q^2XY.
```

因为 `H_0\equiv0 (mod r)`、`Y_3=ga_3`，

```math
-g^2a_3^2
\equiv
5^\lambda c_Q^2XY
\pmod r.
\tag{4.2}
```

又

```math
N_0=5^{\nu_5}XY,
\qquad
\nu_5-\lambda=-2d,
```
故

```math
\boxed{
N_0
\equiv
-\left(
\frac{ga_3}{c_Q5^d}
\right)^2
\pmod r.
}
\tag{4.3}
```

由于 `r=3 mod 4`，`-1` 为非平方，于是

```math
\boxed{
\left(\frac{N_0}{r}\right)=-1.
}
\tag{4.4}
```

因此 `prime-source.md` 与 §16.73 中记录的 height character (4.4) **不是独立 obstruction**：一旦 `r\mid W_q`，它已经由 canonical factor equality 自动推出。

后续不得再把

```math
r\mid H_0
\quad\text{和}\quad
\left(\frac{N_0}{r}\right)=-1
```

当作两条独立局部条件收费。真正新增的 global input 必须来自 `W_q` 作为 reduced numerator 的十进制/prime-flow 结构，或来自它与 `widehat{T}_2` excess carrier 的进一步连接。

---

<a id="a2-04-detail-src-0117-9-5"></a>
#### `已严格完成`：任意 saturation-height 交集都强迫 `2K-9=0`

设非 `3` inert prime `p` 同时满足

```math
p\mid W_q,
\qquad
p\mid\mathscr L_{23}.
\tag{5.1}
```

第二式等价于

```math
2a_3+9T\equiv0\pmod p.
\tag{5.2}
```

另一方面由 (2.6)，`p\mid W_q` 给出

```math
TK+a_3\equiv0\pmod p.
\tag{5.3}
```

当前 `p\nmid10`，故 `T` 是单位。把 (5.2) 代入 (5.3)：

```math
K-\frac92\equiv0\pmod p.
```

即

```math
\boxed{2K-9\equiv0\pmod p.}
\tag{5.4}
```

这是 denominator saturation 与 sphere-height/reduced-numerator channel 的**统一交集 resultant**；它不依赖 `q/f` 侧别。

---

<a id="a2-04-detail-src-0117-9-6"></a>
#### `已严格完成`：q-carrier 与 height channel 的交集只可能是 special `23`

若 (5.1) 中的 `p` 同时还是 q-side additive carrier，则 §16.67 给出

```math
K^2\equiv26\pmod p.
\tag{6.1}
```

而 (5.4) 给出 `K=9/2`，故

```math
\frac{81}{4}\equiv26\pmod p,
```
即

```math
p\mid(104-81)=23.
```

因此

```math
\boxed{
q\text{-carrier}\cap\text{height channel}
\Longrightarrow p=23.
}
\tag{6.2}
```

这把 `prime-source.md` 的 special `23` 重新解释为：它不是随意出现的 fixed exception，而是 **q-side saturation 与 reduced-numerator height channel 的唯一可能交点**。

这一结论还清理了 generic `c_Q` overlap。对 `p\ne11,23` 的 q-carrier，§16.72/16.73 已有

```math
v_p(W_q)=v_p(c_Q).
\tag{6.3}
```

但 (3.4) 已证明 `gcd(W_q,c_Q)=1`，所以

```math
\boxed{
v_p(W_q)=v_p(c_Q)=0
\qquad(p\ne11,23,\ p\text{ q-carrier}).}
\tag{6.4}
```

因此 generic q-carrier 的 `c_Q` overlap 实际全部消失。唯一 `c_Q`-overlap 是 `prime-source.md` 已识别的 special `11`，而该点满足 `11\nmid W_q`；special `23` 则满足 `23\nmid c_Q`。

所以 q-side 的 prime-source 图现在是严格三分：

```math
\boxed{
\begin{array}{ll}
\text{generic }p\ne11,23:& p\nmid c_QW_q,\\
\text{special }11:& 11\mid c_+,\ 11\nmid W_q,\\
\text{special }23:& 23\nmid c_Q,\ \text{且它是唯一可能的 height overlap}.
\end{array}}
\tag{6.5}
```

---

<a id="a2-04-detail-src-0117-9-7"></a>
#### `已严格完成`：f-carrier 若进入 height channel，必须满足两条独立 reciprocity 签名

现在设 `p` 是 f-side saturation carrier，并同时满足 `p\mid W_q`。由 (3.4) 有 `p\nmid c_Q`，所以 §16.67 的 generic f-side law 适用：

```math
K^2-26
\equiv
\left(\frac{2c_Q}{2^m5^\lambda g}\right)^2N_0
\pmod p.
\tag{7.1}
```

由 (5.4)，`K=9/2`，故

```math
K^2-26=-\frac{23}{4}.
```

再用 (4.4)：

```math
\left(\frac{-23}{p}\right)
=
\left(\frac{N_0}{p}\right)
=-1.
\tag{7.2}
```

对 `p=3 mod 4`，二次互反律给出

```math
\left(\frac{-23}{p}\right)
=
\left(\frac p{23}\right).
```

所以

```math
\boxed{\left(\frac p{23}\right)=-1.}
\tag{7.3}
```

特别地 `p\ne23`。

还可以把 §16.50 的 curvature character 化成另一个固定签名。saturation 下

```math
a_3\equiv-\frac92T\pmod p,
```
故

```math
\mathscr R_{23}
=2a_3^2+9Ta_3+13T^2
\equiv13T^2\pmod p.
\tag{7.4}
```

另一方面由 (4.2)

```math
XY
\equiv
-\frac{g^2a_3^2}{5^\lambda c_Q^2}
\equiv
-\frac{81}{4}\frac{g^2T^2}{5^\lambda c_Q^2}
\pmod p.
\tag{7.5}
```

在

```math
\mathscr R_{23,f}
=2^m5^dg^2\mathscr R_{23}+2Tc_Q^2XY
```
中使用

```math
2^m5^d=\frac{T}{5^\lambda}
```
得到

```math
\boxed{
\mathscr R_{23,f}
\equiv
-\frac{55}{2}\frac{g^2T^3}{5^\lambda}
\pmod p.
}
\tag{7.6}
```

若 `p\mid\mathscr R_{23,f}`，因右侧所有其他量均为单位，只可能 `p=11`。但 §16.50 的 double-root law 此时给出

```math
K\equiv9+2a_3T^{-1}\equiv0\pmod{11},
```
而 (5.4) 给出 `K=9/2\not\equiv0 (mod 11)`，矛盾。因此

```math
\boxed{p\ne11,23,\qquad p\nmid\mathscr R_{23,f}.}
\tag{7.7}
```

于是 §16.50 的 simple-root curvature character 必须成立：

```math
\left(\frac{\mathscr R_{23,f}}p\right)
=
\left(\frac2p\right)^{m+3}
\left(\frac5p\right)^d.
\tag{7.8}
```

把 (7.6) 代入，使用 `T=2^m5^m` 与 `d=m-\lambda`。两边相除后全部 `m,lambda,d` 指数消去，恰剩

```math
\boxed{\left(\frac{-55}{p}\right)=1.}
\tag{7.9}
```

对于 `p=3 mod 4`，再次用二次互反律：

```math
\boxed{
\left(\frac p5\right)
\left(\frac p{11}\right)=1.
}
\tag{7.10}
```

因此 f-side saturation 与 height channel 若相交，必须同时满足

```math
\boxed{
\begin{gathered}
p\equiv3\pmod4,
\qquad p\notin\{3,5,11,23\},\\
2K\equiv9\pmod p,\\
\left(\frac p{23}\right)=-1,
\qquad
\left(\frac p5\right)
\left(\frac p{11}\right)=1.
\end{gathered}}
\tag{7.11}
```

这没有把 f-height intersection 全部排空，但已经把它从“任意 endpoint-external inert prime”压成一个固定的三二次域 reciprocity signature。

---

<a id="a2-04-detail-src-0117-9-8"></a>
#### `已严格完成`：去掉 balanced `3` 后，`W_q` 的 non-`3` inert parity 总体为偶

§16.57、16.58 给出

```math
W_q\equiv3Z\pmod4,
\qquad
\delta=1\iff Z\equiv1\pmod4,
\qquad
\delta=0\iff Z\equiv3\pmod4.
\tag{8.1}
```

当 `delta=1` 时，§16.11 还给出 `v_3(H_0)=1`；`3\nmid c_u`，所以由 (1.3)

```math
v_3(W_q)=1.
\tag{8.2}
```

定义

```math
W_q^{\rm prim}:=\frac{W_q}{3^\delta}.
\tag{8.3}
```

若 `delta=0`，(8.1) 直接给 `W_q\equiv1 (mod 4)`；若 `delta=1`，则 `W_q\equiv3 (mod 4)` 且恰约去一份 `3`。两种情形统一得到

```math
\boxed{W_q^{\rm prim}\equiv1\pmod4.}
\tag{8.4}
```

因此 `W_q` 中除 balanced `3` 以外的所有 `3 mod 4` 素数，其**奇赋值 carrier 的总数必为偶数**：

```math
\boxed{
\sum_{\substack{r\ne3\\r\equiv3\ (4)}}v_r(W_q)
\equiv0\pmod2.
}
\tag{8.5}
```

这里的和只需按模 `2` 理解。它不能推出每个 `v_r(W_q)` 都为偶数，但它说明任何 non-`3` height odd carrier 都不能作为唯一的未配对 inert source 出现。

---

<a id="a2-04-detail-src-0117-9-9"></a>
#### 更新后的逻辑边界

本轮最重要的审计结论是：此前把 height channel 写成

```math
r\mid H_0,
\qquad
\left(\frac{N_0}{r}\right)=-1
```

会让它看起来像“两条条件”。严格地说，第二条只是第一条通过 canonical factor equality 的 quadratic shadow。真正的新结构是

```math
\boxed{W_q=\gcd(\alpha,H_0)}
```

以及 saturation-height 交集律

```math
\boxed{p\mid W_q,\ p\mid\mathscr L_{23}\Longrightarrow2K-9\equiv0\pmod p.}
```

由此：

1. q-side 与 height 的交集只可能是 `23`；
2. generic q-carrier 的 `c_Q` overlap 全部消失；
3. f-side 与 height 的交集必须满足 (7.11) 的固定 reciprocity signature；
4. height character `(N_0/r)=-1` 不得重复计作独立 obstruction；
5. non-`3` height odd carriers 在 `W_q/3^delta` 中必须成总体偶 parity。

研究目标见 [路线记录](../RESEARCH.md)。

- 把 `W_q` 作为**最低项拼接分子的 reduced numerator**，与 `widehat{\mathcal T}_2` 的 endpoint-external excess prime 建立逐 prime-power 的赋值桥；
- 对仍可能存在的 f-height intersection，把 (7.11) 与纯 prefix resultant `Psi_f` 的完整 `p^e` 深度联立，尝试把三个二次域 signature 提升成一个真正的 Hensel/resultant 矛盾。

---

<a id="a2-04-detail-src-0117-9-10"></a>
#### `已严格完成`：f-height intersection 精确塌缩到固定素数 `7,43`，且不存在共同二阶深接触

§9 的第二个后续方向可以直接推进一步。仍设 `p` 是非 `3` 的 inert f-side saturation carrier，并且

```math
p\mid W_q.
\tag{10.1}
```

由 (3.4)，`p\nmid c_Q`，因此 generic f-side law (7.1) 可用。关键是这里不再只取 Legendre symbol，而保留 (4.3) 的**完整剩余类**。

先把 canonical factor equality (1.2) 相乘：

```math
H_0^2-g^2a_3^2=5^\lambda c_Q^2XY.
```

由于

```math
N_0=5^{\nu_5}XY,
\qquad
\nu_5-\lambda=-2d,
```
实际存在精确有理恒等式

```math
\boxed{
N_0=
\left(\frac{H_0}{c_Q5^d}\right)^2
-
\left(\frac{ga_3}{c_Q5^d}\right)^2.
}
\tag{10.2}
```

在当前 `p` 上所有分母都是 `p`-进单位，而 `H_0=c_uW_q`，故 (10.2) 模 `p` 正好恢复

```math
N_0\equiv-
\left(\frac{ga_3}{c_Q5^d}\right)^2
\pmod p.
\tag{10.3}
```

把 (10.3) **直接**代入 f-side law (7.1)，并用 `lambda+d=m`：

```math
\begin{aligned}
K^2-26
&\equiv
-\left(
\frac{2c_Q}{2^m5^\lambda g}
\frac{ga_3}{c_Q5^d}
\right)^2\\
&=-\left(\frac{2a_3}{T}\right)^2
\pmod p.
\end{aligned}
\tag{10.4}
```

另一方面 saturation `p\mid\mathscr L_{23}` 给出

```math
\frac{2a_3}{T}\equiv-9\pmod p,
\tag{10.5}
```

而 height/saturation intersection (5.4) 给出

```math
K\equiv\frac92\pmod p.
\tag{10.6}
```

于是 (10.4) 的两边分别变成

```math
K^2-26\equiv-\frac{23}{4},
\qquad
-\left(\frac{2a_3}{T}\right)^2\equiv-81.
```

故

```math
\boxed{301\equiv0\pmod p.}
\tag{10.7}
```

因为

```math
301=7\cdot43,
```
得到严格固定素数塌缩

```math
\boxed{
p\in\{7,43\}.}
\tag{10.8}
```

这比 (7.11) 强得多：旧的三二次域 signature 只给 residue class 条件，而 (10.8) 把整个无界 f-height prime support 压成两个固定素数。两者确实都满足 (7.11)，所以这里仍不是空性；验证脚本也显式检查了这一点。

还可以把同一计算提升到 prime-power 深度。写

```math
e:=v_p(f),
\qquad
h:=v_p(W_q)=v_p(H_0),
\qquad
\tau:=v_p(\widehat{\mathcal T}_2),
\tag{10.9}
```

并假设完整 saturation

```math
p^e\mid\mathscr L_{23}.
\tag{10.10}
```

由 §16.69 的截断赋值律，令

```math
s:=\min\{\tau,e\},
```
则

```math
p^s\mid\Psi_f.
\tag{10.11}
```

同时 `f=g\omega+c_u`，且 `p\mid f`、`p\nmid gc_u`，所以 `p\nmid\omega`。由 `alpha=omega W_q` 得

```math
v_p(\alpha)=h.
\tag{10.12}
```

又

```math
\alpha-\mathscr L_{23}
=T\left(K-\frac92\right),
```
故在

```math
t:=\min\{s,h\}=\min\{\tau,e,h\}
\tag{10.13}
```

的深度上有

```math
K\equiv\frac92\pmod{p^t},
\qquad
\frac{2a_3}{T}\equiv-9\pmod{p^t}.
\tag{10.14}
```

另一方面 (10.2) 给出

```math
N_0\equiv-
\left(\frac{ga_3}{c_Q5^d}\right)^2
\pmod{p^{2h}},
\tag{10.15}
```

而 §16.69 的 `Psi_f` 同余与 `p^e\mid f` 把 (7.1) 同样提升到模 `p^s`。因此在共同深度 `t` 上，(10.4)–(10.7) 原样成立，得到

```math
\boxed{p^t\mid301.}
\tag{10.16}
```

但 `301=7\cdot43` 在两个剩余素数上都只有一次赋值，所以

```math
\boxed{
\min\left\{
 v_p(\widehat{\mathcal T}_2),
 v_p(f),
 v_p(W_q)
\right\}=1.
}
\tag{10.17}
```

这给出真正的 Hensel transversality：f-denominator saturation、height/reduced-numerator 深度和 odd-excess 深度**不能三者同时进入二阶**。特别地：

- 若 `v_p(f)>=2` 且 `v_p(W_q)>=2`，则必有 `v_p(widehat{T}_2)=1`；
- 若 odd excess 深度与 height 深度都至少为 `2`，则 `v_p(f)=1`；
- 若 odd excess 深度与 denominator 深度都至少为 `2`，则 `v_p(W_q)=1`。

因此 f-height intersection 的剩余核心已经从“任意素数、任意 Hensel 深度”压成固定 `7/43` 的**一阶横截或单侧浅层**问题。下一步应分别审计 `p=7` 与 `p=43` 的唯一 Hensel 轨道，并尝试与 `W_q^{\rm prim}\equiv1 (mod 4)` 的配对约束及 prefix digit phase 联立；不能再把 (7.11) 当作无界 prime family 处理。


来源：`SRC-0117:9–848`。原文保全，当前论证以本节为准。
