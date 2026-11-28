# DD 分支的原系统

[证明目录](../PROOF.md)

<a id="dd"></a>

<a id="dd-01"></a>
### DD-01　原 DD gap、surplus 与相对尾长基线

**状态：已严格完成。** DD 原 word/sphere 的必要系统；不把相对锥误作全局有限盒。

依赖：[C01](common.md#c01)、[C03](common.md#c03)

<a id="dd-01-detail-src-0122-12-1"></a>
#### Double-deficit 分支：公共商正规化

DD 统一记

```math
\boxed{
d_3=s_3>0,
\qquad
k_{12}=s_2+s_3>0.
}
```

令

```math
T=10^{m_3},
```

```math
A=10^{m_2}b_1,
\qquad
B=b_2,
```

以及球面 gap

```math
\boxed{
e=H-y_3>0.
}
```

定义前两 ghost 平方和

```math
\boxed{
\mathcal S_{12}=y_1^2+y_2^2.
}
```

定义 DD 线性组合

```math
\mathcal M
=
10^{k_{12}}Ay_1
+
10^{d_3}By_2,
```

以及

```math
\mathcal G
=
\mathcal M-(A+B)H.
```

exact balance 可化为

```math
\boxed{
T\mathcal G=b_3e.
}
```

令

```math
\omega=\gcd(T,b_3),
\qquad
L=T/\omega,
\qquad
\tau=b_3/\omega.
```

则存在唯一正整数 \(a\) 使

```math
\boxed{
e=La,
\qquad
\mathcal G=\tau a.
}
```

由于球面恒等式

```math
(H-y_3)(H+y_3)
=
\mathcal S_{12},
```

有

```math
\boxed{
La\mid\mathcal S_{12},
}
```

并且

```math
\boxed{
H
=
\frac12
\left(
La+\frac{\mathcal S_{12}}{La}
\right),
}
```

```math
\boxed{
y_3
=
\frac12
\left(
\frac{\mathcal S_{12}}{La}
-La
\right).
}
```

因此固定 ghost \((y_1,y_2)\) 与正规化参数后，第三坐标只可能来自 \(\mathcal S_{12}\) 的有限除数。

这解决了“第三块是否还存在独立连续缩放自由度”的问题：没有。

真正的无界性来自前两 ghost 本身。

---

<a id="dd-01-detail-src-0122-12-2"></a>
#### DD 的判别平方与斜率锁

DD 的恢复方程可整理出平方判别条件

```math
\boxed{
LJ=W^2.
}
```

实际根甚至进一步满足

```math
\boxed{
W=L\Xi,
\qquad
J=L\Xi^2,
}
```

其中

```math
\Xi=
|\mathcal M-C_0a|
```

为显式整数。

另一方面由

```math
\frac{\mathcal G}{e}
=
\frac{\tau}{L}
```

得到斜率锁

```math
\boxed{
\frac1{10}
\le
\frac{\tau}{L}
<1.
}
```

这说明 DD 的尾 gap 与尾分母始终处在一个固定十倍窗口。

---

<a id="dd-01-detail-src-0122-12-3"></a>
#### DD 的 surplus simplex

定义总前两分母位数尺度

```math
\boxed{
S_{12}=m_1+m_2.
}
```

利用第一 denominator weight 在总权重中的固定占比，对 exact weighted average 做尺度比较，可以得到

```math
\boxed{
s_1+s_2+d_3
-
\max(s_1,s_2,d_3)
\le2.
}
```

因此 DD 被切成三个很薄的扇区：

```math
\boxed{
\begin{array}{c|c}
s_1=\max&s_2+d_3\le2\\
s_2=\max&s_1+d_3\le2\\
d_3=\max&s_1+s_2\le2
\end{array}
}
```

两个非 \(d_3\)-dominant 扇区都满足

```math
\boxed{
n_3\le7S_{12}+4.
}
```

所以一旦

```math
n_3>7S_{12}+4,
```

就必须进入

```math
\boxed{
d_3=\max(s_1,s_2,d_3).
}
```

这把真正可能无界的 DD 候选集中到第三分子 surplus 主导的一个扇区。

---

<a id="dd-01-detail-src-0122-12-4"></a>
#### DD 的 near-square 结构

定义普通前两分子拼接

```math
\boxed{
A_{12}
=
a_1 10^{n_2}+a_2.
}
```

从 exact lift 关于 \(a_3\) 的二次方程出发，其判别平方可写成

```math
\boxed{
Y^2
=
X^2
-
\mathcal N_{12}
10^{m_3}Q
\left(
10^{m_3}Q+2b_3
\right),
}
```

其中

```math
\boxed{
X=GA_{12}10^{n_3}.
}
```

所以

```math
\boxed{
(X-Y)(X+Y)
=
\mathcal N_{12}
10^{m_3}Q
(10^{m_3}Q+2b_3).
}
```

由于 \(X,Y\) 为正整数，两个不同平方之间至少相差

```math
2X-1.
```

因此得到

```math
\boxed{
2GA_{12}10^{n_3}-1
\le
\mathcal N_{12}
10^{m_3}Q
(10^{m_3}Q+2b_3).
}
```

粗化后得到

```math
\boxed{
n_3
\le
2m_3
+
3S_{12}
+
|s_1-s_2|
+1.
}
```

从而

```math
\boxed{
d_3
\le
m_3
+
3S_{12}
+
|s_1-s_2|
+1.
}
```

---

<a id="dd-01-detail-src-0122-12-5"></a>
#### DD 的 squarefree gap 加强

写

```math
\kappa=s_\kappa q_\square^2,
```

其中 \(s_\kappa\) 为平方自由部分。

统一判别平方要求 \(W\) 被 \(q_\square\) 整除。因此小平方差因子不能只用“至少为 1”，而至少包含平方部分带来的额外离散尺度。

由此可加强为

```math
\boxed{
10^{d_3}A_{12}
<
40Q^2\mathcal N_{12}.
}
```

按位数估计：

```math
\boxed{
d_3
\le
3S_{12}
+
|s_1-s_2|
+2.
}
```

在 \(d_3\)-dominant 扇区中

```math
|s_1-s_2|
\le
2(S_{12}-1),
```

所以

```math
\boxed{
d_3\le5S_{12}.
}
```

结合统一 denominator-tail cone，

```math
m_3\le6S_{12}+3,
```

得到

```math
\boxed{
n_3=m_3+d_3
\le11S_{12}+3.
}
```

这已经把 DD 的所有第三块位数压入一个显式线性锥。

---

<a id="dd-01-detail-src-0122-12-6"></a>
#### DD 的 \(2\)-进与 \(5\)-进双 resonance

near-square 的两个正因子可以写成

```math
F_-=
\frac{2(\kappa+2G)\mu^2}{G_0},
```

```math
F_+=
\frac{2\kappa\mathcal N_{12}\nu^2}{G_0},
```

并且

```math
\boxed{
F_-+F_+
=
2GA_{12}10^{n_3}.
}
```

对 \(p=2,5\)，若记

```math
r_p=v_p(\mu),
\qquad
s_p=v_p(\nu),
```

```math
k_p=v_p(\kappa),
\qquad
f_p=v_p(\kappa+2G),
```

```math
n_p=v_p(\mathcal N_{12}),
\qquad
c_p=v_p(G_0),
```

则

```math
v_p(F_-)
=
v_p(2)+f_p+2r_p-c_p,
```

```math
v_p(F_+)
=
v_p(2)+k_p+n_p+2s_p-c_p.
```

如果两边赋值不同，那么和的 \(p\)-进深度只能等于较小者，无法支持极长的十进制尾零。

因此足够大的 \(n_3\) 必须发生精确 resonance：

```math
\boxed{
f_p+2r_p
=
k_p+n_p+2s_p.
}
```

具体已经得到：

```math
\boxed{
d_3=\max,\ n_3\ge9S_{12}+2
\Longrightarrow
5\text{-adic resonance},
}
```

以及

```math
\boxed{
d_3=\max,\ n_3\ge10S_{12}+11
\Longrightarrow
2\text{-adic resonance}.
}
```

所以在最顶部区域

```math
\boxed{
n_3\ge10S_{12}+11
}
```

时，\(2\) 与 \(5\) 两处必须同时 resonance。

约掉共同赋值以后，还会留下深 Hensel 相位

```math
\boxed{
\mu_p
\equiv
\pm\rho_p\nu_p
\pmod{p^{R_p}}.
}
```

特别是 \(5\)-进剩余深度满足近似下界

```math
R_5>1.415S_{12}+9.
```

这意味着模数

```math
5^{R_5}
```

已经接近十进制尺度 \(10^{S_{12}}\)。

---

<a id="dd-01-detail-src-0122-12-7"></a>
#### DD 的 near-\(S\)-unit 化

若

```math
n_3\ge10S_{12}+11,
```

由

```math
d_3\le5S_{12}
```

可得

```math
m_3\ge5S_{12}+11.
```

定义

```math
\boxed{
\mathscr T
=
\frac{
\kappa^2(\kappa+2G)
}{
10^{m_3}
}
\in\mathbf Z_{>0}.
}
```

统一尾权区间给出

```math
\boxed{
1\le\mathscr T<10^{S_{12}-7}.
}
```

写

```math
\kappa=2^a5^bu,
\qquad
\gcd(u,10)=1,
```

```math
\kappa+2G=2^c5^ev,
\qquad
\gcd(v,10)=1.
```

则

```math
u^2\mid\mathscr T,
\qquad
v\mid\mathscr T.
```

所以

```math
\boxed{
u<10^{(S_{12}-7)/2},
}
```

```math
\boxed{
v<10^{S_{12}-7}.
}
```

相对于

```math
\kappa,\kappa+2G
\asymp QG
```

的整体尺度，其去掉 \(2,5\) 后的奇部分已经非常小。

因此最顶部 DD 候选必然满足：

```math
\boxed{
\kappa
\text{ 与 }
\kappa+2G
\text{ 同时接近 }2,5\text{-smooth}.
}
```

---

<a id="dd-01-detail-src-0122-12-8"></a>
#### DD 的 square-part 上下界夹逼与极端不对称

由统一终端式可以构造 \(\kappa\) 平方部分 \(q_\square\) 的上界。

一方面得到

```math
q_\square
<
1.92\times10^6
\,
10^{
9S_{12}
+
|s_1-s_2|
-
n_3
}.
```

另一方面 \(5\)-进深尾给出

```math
\log_{10}q_\square
>
0.1747425\,m_3
-\frac{S_{12}}2
-0.619281.
```

消元可得

```math
\boxed{
n_3
<
8.533128S_{12}
+
|s_1-s_2|
+
6.173325.
}
```

如果仍在顶部

```math
n_3\ge10S_{12}+11,
```

则必须有

```math
\boxed{
|s_1-s_2|
>
1.466872S_{12}
+
4.826675.
}
```

利用 digit window 再转化为分母位数不对称：

```math
\boxed{
|m_1-m_2|
>
0.466872S_{12}
+
4.826675.
}
```

所以一个前两分母块必须占据总位数的约 \(73.3\%\) 以上，另一个则低于约 \(26.7\%\)。

若长的一侧对应 \(s_1>s_2\)，还可得到短 numerator block 的估计

```math
\boxed{
n_2
<
0.266564S_{12}
-2.413.
}
```

交换 \(1,2\) 可得对称结论。

因此 DD 的顶部空间已经从多参数无界族压成：

```math
\boxed{
\text{极端 denominator 不对称}
+
\text{一个极短 numerator block}
+
2/5\text{-adic 双 resonance}
+
\text{near-}S\text{-unit}.
}
```

---

<a id="dd-01-detail-src-0122-12-9"></a>
#### DD 最大 denominator-tail 层已排除

若

```math
m_3=6S_{12}+3,
```

则

```math
\mathscr T=1,
```

即

```math
\kappa^2(\kappa+2G)=10^{6S_{12}+3}.
```

于是

```math
\kappa,\kappa+2G
```

只能含素数 \(2,5\)。

利用有理 \(2,5\)-单位之间距离 \(1\) 的最小间距，可以得到

```math
\frac{2G}{\kappa}
\ge5^{-S_{12}}.
```

但尾权区间给出

```math
\frac{2G}{\kappa}
<
\frac2Q
\le
20\cdot10^{-S_{12}}.
```

当

```math
S_{12}\ge5
```

时两者矛盾。

因此

```math
\boxed{
S_{12}\ge5
\Longrightarrow
m_3\ne6S_{12}+3,
}
```

从而加强为

```math
\boxed{
m_3\le6S_{12}+2.
}
```

---

<a id="dd-01-detail-src-0122-12-10"></a>
#### DD 的双 resonance 终端尖角

把目前的上界和 resonance 阈值合并，DD 的最顶层为

```math
\boxed{
10S_{12}+11
\le
n_3
\le
11S_{12}+3.
}
```

并同时满足

```math
\boxed{
d_3=\max(s_1,s_2,d_3),
}
```

```math
\boxed{
d_3\le5S_{12},
}
```

```math
\boxed{
m_3\le6S_{12}+2,
}
```

```math
\boxed{
2\text{-adic 与 }5\text{-adic 同时 resonance},
}
```

```math
\boxed{
|s_1-s_2|
>
1.466872S_{12}
+
4.826675,
}
```

```math
\boxed{
|m_1-m_2|
>
0.466872S_{12}
+
4.826675.
}
```

这是同时发生 \(2\)-进与 \(5\)-进 resonance 的终端尖角。需要注意，上述性质在本节之前只描述“如果候选进入该顶层，它必须长成什么样”；它们本身并没有排除随 \(S_{12}\) 一起增长的中低层线性锥。

---

<a id="dd-01-detail-src-0122-12-11"></a>
#### DD 双 resonance 尖角的严格排除

这一节给出一个新的 prefix-uniform 矛盾。它不再需要猜测判别式最接近哪个平方，而是把十进制拼接 gap 的赋值与一个显式高度直接比较。

<a id="dd-01-detail-src-0122-12-12"></a>
#### 拼接行列式 gap

定义

```math
\boxed{
E
=
b_3A_{12}10^{d_3}-a_3Q.
}
```

由 \(\mathcal R>r_3\) 以及拼接差的直接展开，

```math
\mathcal R-r_3
=
\frac{
10^{m_3}E
}{
b_3(10^{m_3}Q+b_3)
},
```

因此

```math
\boxed{E\in\mathbf Z_{>0}.}
```

利用

```math
b_3=\frac{10^{m_3}QG}{\kappa},
```

可将统一球面 gap 精确写为

```math
\boxed{
\frac{\mu}{\nu}
=
G(\mathcal R-r_3)
=
\frac{
E\kappa^2
}{
10^{m_3}Q^2(\kappa+G)
},
}
```

右端再约分成互素的 \(\mu,\nu\)。

<a id="dd-01-detail-src-0122-12-13"></a>
#### resonance 的赋值转移

对 \(p\in\{2,5\}\) 记

```math
e_p=v_p(E),
\quad
q_p=v_p(Q),
\quad
k_p=v_p(\kappa),
```

```math
h_p=v_p(\kappa+G),
\quad
f_p=v_p(\kappa+2G),
\quad
n_p=v_p(\mathcal N_{12}).
```

由上式约分前后的赋值差，

```math
\boxed{
r_p-s_p
=
e_p+2k_p-m_3-2q_p-h_p.
}
```

而 \(p\)-进 resonance 正是

```math
f_p+2r_p
=
k_p+n_p+2s_p.
```

消去 \(r_p,s_p\) 得到精确恒等式

```math
\boxed{
3k_p+f_p
=
2m_3+4q_p+2h_p+n_p-2e_p.
}
```

如果

```math
p\mid b_3,
\qquad
d_3+v_p(b_3)+v_p(A_{12})>q_p,
```

则由 \(\gcd(a_3,b_3)=1\)，

```math
v_p(a_3Q)=q_p
<
v_p(b_3A_{12}10^{d_3}),
```

所以

```math
\boxed{e_p=q_p.}
```

代回 resonance 恒等式即得

```math
\boxed{
v_p\!\left(\kappa^3(\kappa+2G)\right)
=
3k_p+f_p
=
2m_3+2q_p+2h_p+n_p
\ge2m_3.
}
```

这是尖角排除的核心赋值放大。

<a id="dd-01-detail-src-0122-12-14"></a>
#### 非 resonance 的两条精确支

同一个 gap 恒等式也能把非 resonance 情形从“赋值不相等”加强为两条显式线性恒等式。再记

```math
\lambda_p=v_p(2),
\qquad
g_p=v_p(G),
\qquad
a_p=v_p(A_{12}),
```

并定义两个 near-square 因子的赋值差

```math
\Delta_p
=
v_p(F_-)-v_p(F_+)
=
f_p+2r_p-k_p-n_p-2s_p.
```

由

```math
F_-+F_+=2GA_{12}10^{n_3}
```

及

```math
v_p(F_-F_+)
=
2m_3+2q_p+f_p-k_p+n_p,
```

当 \(\Delta_p\ne0\) 时，和的赋值等于两项中的较小者。把上述各式消元得到

```math
\boxed{
n_3
=
\begin{cases}
2m_3+3q_p+h_p+n_p-e_p-2k_p-\lambda_p-g_p-a_p,
&\Delta_p>0,\\[0.4em]
e_p+f_p+k_p-q_p-h_p-\lambda_p-g_p-a_p,
&\Delta_p<0.
\end{cases}
}
```

这两式尚未单独给出绝对高度界，但它们已经把 DD 的剩余中低层精确分成 resonance、\(\Delta_p>0\) 与 \(\Delta_p<0\) 三种可逐支估计的状态，不再只有一个粗阈值。

<a id="dd-01-detail-src-0122-12-15"></a>
#### 统一阿基米德上界

令

```math
S=S_{12},
\qquad
N=10^S.
```

\(Q\) 是恰有 \(S\) 位的前两分母拼接，并且 \(G=b_1b_2\)，因此

```math
Q<N,
\qquad
G<N.
```

再由 \(\kappa\le10QG\)，

```math
\begin{aligned}
\kappa^3(\kappa+2G)
&\le
(10QG)^3G(10Q+2)\\
&=
10^4Q^3G^4\left(Q+\frac15\right)\\
&<
10^4N^8.
\end{aligned}
```

于是得到严格高度上界

```math
\boxed{
\kappa^3(\kappa+2G)
<
10^{8S_{12}+4}.
}
```

<a id="dd-01-detail-src-0122-12-16"></a>
#### 排除整个双 resonance 顶部

反设存在第 26 节的候选。由

```math
n_3\ge10S+11,
\qquad
d_3\le5S,
```

有

```math
\boxed{m_3\ge5S+11.}
```

又由统一尾长锥 \(m_3\le6S+3\)，

```math
d_3=n_3-m_3\ge4S+8.
```

因此对 \(p=2,5\) 都有

```math
d_3>v_p(Q),
```

因为 \(Q<10^S\)。

首先必有

```math
\boxed{5\mid b_3.}
```

否则由 \(\kappa=10^{m_3}QG/b_3\)，

```math
v_5(\kappa)
=
m_3+v_5(Q)+v_5(G)
\ge m_3,
```

从而

```math
\kappa\ge5^{m_3}
\ge5^{5S+11}
>10^{2S+1}
>\kappa,
```

矛盾。这里最后一个上界来自

```math
\kappa\le10QG<10^{2S+1}.
```

现在分两种奇偶性。

<a id="dd-01-detail-src-0122-12-17"></a>
#### 情形 I：\(2\mid b_3\)

对 \(p=2,5\)，上述深度不等式都成立，所以双 resonance 给出

```math
2^{2m_3}5^{2m_3}
=
10^{2m_3}
\mid
\kappa^3(\kappa+2G).
```

因而

```math
\kappa^3(\kappa+2G)
\ge10^{2m_3}
\ge10^{10S+22},
```

与 \(10^{8S+4}\) 的上界矛盾。

<a id="dd-01-detail-src-0122-12-18"></a>
#### 情形 II：\(2\nmid b_3\)

此时

```math
v_2(\kappa)
=
m_3+v_2(Q)+v_2(G)
\ge m_3.
```

另一方面，\(5\mid b_3\) 且顶部的 \(5\)-进 resonance 已经给出

```math
v_5\!\left(\kappa^3(\kappa+2G)\right)
\ge2m_3.
```

所以

```math
200^{m_3}
=
2^{3m_3}5^{2m_3}
\mid
\kappa^3(\kappa+2G).
```

特别地

```math
\kappa^3(\kappa+2G)
\ge200^{m_3}
>10^{2m_3}
\ge10^{10S+22},
```

同样矛盾。

因此得到：

```math
\boxed{
\text{DD 中不存在 }
10S_{12}+11
\le n_3\le
11S_{12}+3
\text{ 的候选}.
}
```

同一论证还给出一个对剩余中高层有用的奇偶锁。若

```math
d_3=\max(s_1,s_2,d_3),
\qquad
n_3\ge9S+2,
```

则 \(5\)-进 resonance 已被强制，且由 \(d_3\le5S\) 有

```math
m_3\ge4S+2.
```

此时还有 \(d_3\ge3S-1>v_5(Q)\)，并且 \(5^{4S+2}>10^{2S+1}\)。因此与上面完全相同地，先得到 \(5\mid b_3\) 与

```math
5^{2m_3}\mid\kappa^3(\kappa+2G).
```

如果 \(b_3\) 为奇数，则还有 \(v_2(\kappa)\ge m_3\)，从而

```math
200^{m_3}\mid\kappa^3(\kappa+2G).
```

但

```math
200^{m_3}
>10^{2m_3}
\ge10^{8S+4},
```

与高度上界矛盾。所以

```math
\boxed{
d_3=\max(s_1,s_2,d_3),\ n_3\ge9S_{12}+2
\Longrightarrow
10\mid b_3.
}
```

在这个剩余中高层带中，五进相对位置还能被完全固定。记

```math
B_5=v_5(b_3),
\qquad
k_5=v_5(\kappa),
\qquad
g_5=v_5(G).
```

已知 \(e_5=q_5\)。若 \(k_5<g_5\)，则超距性给出

```math
h_5=f_5=k_5.
```

五进 resonance 恒等式因而化为

```math
2k_5=2m_3+2q_5+n_5,
```

所以 \(k_5\ge m_3\)。但 \(k_5<g_5\) 意味着

```math
5^{m_3}
\le5^{k_5}
<5^{g_5}
\le G
<10^S,
```

这与 \(m_3\ge4S+2\) 矛盾。

若 \(k_5=g_5\)，则 resonance 给出

```math
3g_5+f_5\ge2m_3.
```

因此

```math
5^{2m_3}
\le
5^{3g_5+f_5}
\le
G^3(\kappa+2G)
<
11\cdot10^{5S}.
```

可是

```math
5^{2m_3}
\ge
5^{8S+4}
>
11\cdot10^{5S},
```

再次矛盾。因而只剩

```math
\boxed{k_5>g_5.}
```

此时超距性给出

```math
h_5=f_5=g_5.
```

五进 resonance 与 \(\kappa=10^{m_3}QG/b_3\) 分别化为

```math
\boxed{
3k_5
=
2m_3+2q_5+g_5+n_5,
}
```

以及

```math
\boxed{
3B_5
=
m_3+q_5+2g_5-n_5.
}
```

所以只发生五进 resonance 的中高层，已被压成一条唯一的五进线性正规形，并自动带有两条模 \(3\) 整除条件。

这条正规形还能恢复 \(\mu,\nu,G_0,F_\pm\) 的全部五进深度。为避免与全局位数混淆，本段仍以 \(r_5=v_5(\mu)\)、\(s_5=v_5(\nu)\)、\(n_5=v_5(\mathcal N_{12})\) 表示赋值。由 gap 赋值差与五进正规形，

```math
r_5-s_5
=
\frac{m_3+q_5-g_5+2n_5}{3}
>0.
```

因为 \(\gcd(\mu,\nu)=1\)，必有

```math
\boxed{
s_5=0,
\qquad
r_5=\frac{m_3+q_5-g_5+2n_5}{3}.
}
```

还有两个精确差值

```math
2r_5-n_5=k_5-g_5>0,
```

```math
g_5+r_5-n_5=B_5>0.
```

因此在

```math
G_0
=
\gcd(
\mathcal N_{12}\nu^2-\mu^2,
2G\mu\nu
)
```

中，第一个参数的五进赋值恰为 \(n_5\)，第二个则为 \(n_5+B_5\)。所以

```math
\boxed{v_5(G_0)=n_5.}
```

代回 \(F_-,F_+\) 的定义，两个因子的五进赋值不仅相等，而且都恰为

```math
\boxed{
v_5(F_-)=v_5(F_+)=k_5.
}
```

记 \(a_5=v_5(A_{12})\)，则约去 \(5^{k_5}\) 后的两个五进单位在和中发生深度

```math
\boxed{
\mathscr R_5
=
n_3+g_5+a_5-k_5
}
```

的精确抵消。由 \(n_3\ge9S+2\) 与 \(\kappa<10^{2S+1}\)，

```math
\boxed{
\mathscr R_5
>
\left(9-2\log_5 10\right)S
+2-\log_5 10
>
6.1386S+0.569.
}
```

所以剩余中高层必须同时承担一个随 \(S\) 线性增长的超深五进单位抵消；这是后续做 rational reconstruction 或线性形下界时应直接攻击的目标。

五进正规形与阿基米德大小还会立即产生一次新的线性锥收缩。记

```math
L_5=\log_5 10.
```

由 \(\kappa<10^{2S+1}\)，

```math
k_5<(2S+1)L_5.
```

代入

```math
3k_5=2m_3+2q_5+g_5+n_5
```

先得到

```math
\boxed{
m_3
<
3L_5S+\frac32L_5.
}
```

再结合 \(d_3\le5S\)，对该中高层有

```math
\boxed{
n_3
<
\left(5+3L_5\right)S
+\frac32L_5.
}
```

在未达到五进 resonance 阈值时本来就有 \(n_3\le9S+1\)，而非 \(d_3\)-dominant 扇区有 \(n_3\le7S+4\)。因此这一上界对全部 DD 候选都成立：

```math
\boxed{
n_3
<
\left(5+3\log_5 10\right)S_{12}
+\frac32\log_5 10
<
9.29203S_{12}+2.14602.
}
```

这比先前的 \(n_3\le10S_{12}+10\) 真正降低了线性主系数。

还可以把这个新上界反代回 squarefree gap。在剩余中高层中，

```math
n_3\ge9S+2
```

与 \(m_3<3L_5S+\frac32L_5\) 给出

```math
d_3
>
\left(9-3L_5\right)S
+2-\frac32L_5.
```

第 21 节的界

```math
d_3
\le
3S+|s_1-s_2|+2
```

因而加强为

```math
\boxed{
|s_1-s_2|
>
\left(6-3L_5\right)S
-\frac32L_5
>
1.70797S-2.14602.
}
```

由 \(s_1+s_2\le2\) 且

```math
|n_1-n_2|
\le
n_1+n_2-2
\le S,
```

得到分母位数不对称

```math
\boxed{
|m_1-m_2|
>
\left(5-3L_5\right)S
-\frac32L_5
>
0.70797S-2.14602.
}
```

例如若 \(s_1>s_2\)，则第二分母块是长块，并且

```math
\boxed{
m_2
>
\left(3-\frac32L_5\right)S
-\frac34L_5
>
0.85398S-1.07301,
}
```

```math
\boxed{
n_2
<
\left(\frac32L_5-2\right)S
+\frac34L_5
<
0.14602S+1.07301.
}
```

交换 \(1,2\) 得到对称结论。这使

```math
\mathcal N_{12}=X_0^2+\varepsilon^2
```

的 near-square 误差得到新的指数级界。确实，选取 \(X_0\) 为较大的 \(a_1b_2,a_2b_1\) 之一，则十进制位数窗口给出

```math
\frac{|\varepsilon|}{X_0}
<
10^{2-|s_1-s_2|}.
```

因而：

```math
\boxed{
0<\frac{|\varepsilon|}{X_0}
<
10^{
-\left(6-3L_5\right)S
+2+\frac32L_5
}
<
10^{-1.70797S+4.14602}.
}
```

而且这里不只有相对误差小。在 \(s_1>s_2\) 时，短块正是 \(a_2\) 与 \(b_1\)，因而

```math
|\varepsilon|=a_2b_1.
```

由上述 \(n_2,m_1\) 界，

```math
\boxed{
0<|\varepsilon|
<
10^{
\left(3L_5-4\right)S
+\frac32L_5
}
<
10^{0.29203S+2.14602},
}
```

```math
\boxed{
\varepsilon^2
<
10^{
\left(6L_5-8\right)S
+3L_5
}
<
10^{0.58406S+4.29203}.
}
```

对称方向完全相同。

因而原先只在更高顶部出现的“极短 numerator block + near-square”现在已经下降到整个剩余单 resonance 薄带。

同时，由 \(m_3\ge4S+2\)，

```math
\boxed{
2q_5+g_5+n_5
<
\left(6L_5-8\right)S
+3L_5-4
<
0.58406S+0.29203.
}
```

再代入

```math
3B_5=m_3+q_5+2g_5-n_5
```

得到第三个统一挤压：

```math
\boxed{
B_5
>
\left(2-L_5\right)(2S+1)
>
1.13864S+0.569.
}
```

因而剩余中高层同时具有：极小的前缀五进赋值预算、线性深度的 \(5\mid b_3\)，以及超深五进单位抵消。

还可以把 \(\kappa\) 本身的非五进核直接压小。写

```math
\kappa=5^{k_5}u_5,
\qquad
5\nmid u_5.
```

由五进正规形与 \(m_3\ge4S+2\)，

```math
k_5
\ge
\frac{2m_3}{3}
\ge
\frac{8S+4}{3}.
```

再用 \(\kappa<10^{2S+1}\)，

```math
\boxed{
u_5
<
10^{
\left(2-\frac83\log_{10}5\right)S
+1-\frac43\log_{10}5
}
<
10^{0.13609S+0.06805}.
}
```

特别地，\(\mathfrak k=v_2(\kappa)=v_2(u_5)\)，所以

```math
\boxed{
\mathfrak k
<
0.45205S+0.22603.
}
```

由

```math
\mathfrak b
=
m_3+\mathfrak q+\mathfrak g-\mathfrak k
```

又得

```math
\boxed{
\mathfrak b
>
3.54795S+1.77397.
}
```

也就是说，剩余中高层不仅有深五进尾，还必须有更深的二进尾；与此同时，\(\kappa\) 除去五次幂后的整个核只能占前缀高度约 \(13.61\%\) 的十进制位数。

二进侧也可以做出精确分支。为避免与全局位数 \(n_2\) 混淆，局部记

```math
\mathfrak b=v_2(b_3),
\quad
\mathfrak q=v_2(Q),
\quad
\mathfrak g=v_2(G),
\quad
\mathfrak n=v_2(\mathcal N_{12}),
```

```math
\mathfrak a=v_2(A_{12}),
\quad
\mathfrak k=v_2(\kappa),
\quad
\mathfrak h=v_2(\kappa+G),
\quad
\mathfrak f=v_2(\kappa+2G).
```

先证明在该中高层中必有

```math
\boxed{v_2(E)=\mathfrak q.}
```

否则必须有

```math
\mathfrak b+d_3+\mathfrak a\le\mathfrak q.
```

但由

```math
\mathfrak k
=
m_3+\mathfrak q+\mathfrak g-\mathfrak b
```

就会得到

```math
\mathfrak k
\ge
m_3+d_3+\mathfrak a+\mathfrak g
\ge n_3.
```

于是

```math
\kappa
\ge2^{n_3}
\ge2^{9S+2}
>10^{2S+1},
```

与 \(\kappa<10^{2S+1}\) 矛盾。因此二进拼接 gap 中不可能发生比 \(Q\) 更深的额外抵消。

其次，二进侧不可能 resonance。否则 \(v_2(E)=\mathfrak q\) 给出

```math
2^{2m_3}\mid\kappa^3(\kappa+2G),
```

而五进 resonance 已给出

```math
5^{2m_3}\mid\kappa^3(\kappa+2G).
```

这会导致

```math
10^{2m_3}
\mid
\kappa^3(\kappa+2G),
\qquad
m_3\ge4S+2,
```

再次与严格上界 \(10^{8S+4}\) 矛盾。

最后，在二进非 resonance 中还必有

```math
\boxed{\Delta_2>0.}
```

确实，若 \(\Delta_2<0\)，则第 27.2 节的第二条恒等式化为

```math
n_3
=
\mathfrak f+\mathfrak k-\mathfrak h-1-\mathfrak g-\mathfrak a.
```

对 \(\mathfrak k<\mathfrak g\)、\(\mathfrak k=\mathfrak g\)、\(\mathfrak k>\mathfrak g\) 分别使用超距性：

- \(\mathfrak k<\mathfrak g\) 时 \(\mathfrak f=\mathfrak h=\mathfrak k\)，右端为负；
- \(\mathfrak k=\mathfrak g\) 时 \(\mathfrak f=\mathfrak g\) 且 \(\mathfrak h\ge\mathfrak g+1\)，右端仍为负；
- \(\mathfrak k\ge\mathfrak g+2\) 时 \(\mathfrak h=\mathfrak g\)、\(\mathfrak f=\mathfrak g+1\)，从而 \(n_3\le\mathfrak k<\log_2(10^{2S+1})<9S+2\)；
- \(\mathfrak k=\mathfrak g+1\) 时 \(\mathfrak h=\mathfrak g\)，并且 \(n_3\le\mathfrak f\le\log_2(\kappa+2G)<\log_2(11\cdot10^{2S})<9S+2\).

四种情形均矛盾。所以中高层的二进侧只能落在 \(\Delta_2>0\) 支。把第 27.2 节的第一条恒等式与

```math
\mathfrak k=m_3+\mathfrak q+\mathfrak g-\mathfrak b
```

合并，最终得到三条显式正规形：

```math
\boxed{
n_3
=
\begin{cases}
m_3+\mathfrak q+\mathfrak b+\mathfrak n-2\mathfrak g-1-\mathfrak a,
&\mathfrak k<\mathfrak g,\\[0.4em]
2\mathfrak b+\mathfrak h+\mathfrak n-3\mathfrak g-1-\mathfrak a,
&\mathfrak k=\mathfrak g,\\[0.4em]
2\mathfrak b-2\mathfrak g+\mathfrak n-1-\mathfrak a,
&\mathfrak k>\mathfrak g.
\end{cases}
}
```

至此，原来的“单五进 resonance 中高层”已被改写为：一条唯一五进正规形，加上三条互斥的二进正规形。

特别地，五进正规形本身先给出统一相对上界

```math
\boxed{
n_3
<
\left(5+3\log_5 10\right)S_{12}
+\frac32\log_5 10.
}
```

<a id="dd-01-detail-src-0122-12-19"></a>
#### 二进主导项关闭整个单五进 resonance 带

上面的三条二进正规形实际上还能继续闭合。关键不是再估计其中每一项，而是回到有理球面恒等式

```math
(\mathcal R-r_3)(\mathcal R+r_3)
=
r_1^2+r_2^2
=
\frac{\mathcal N_{12}}{G^2}.
```

仍处在

```math
d_3=\max(s_1,s_2,d_3),
\qquad
n_3\ge9S+2
```

的剩余中高层。沿用二进记号

```math
\mathfrak b=v_2(b_3),
\quad
\mathfrak q=v_2(Q),
\quad
\mathfrak g=v_2(G),
\quad
\mathfrak k=v_2(\kappa).
```

第 27.4 节已经给出

```math
\mathfrak b>3.54795S+1.77397.
```

另一方面，对 \(i=1,2\)，

```math
v_2(b_i)
<
m_i\log_2 10
\le
(S-1)\log_2 10
<
\mathfrak b.
```

所以 \(b_3\) 的二进分母指数严格独占最大值。又因 \(2\mid b_3\) 与 \(\gcd(a_3,b_3)=1\)，\(a_3\) 为奇数，从而 \(r_3^2\) 是

```math
r_1^2+r_2^2+r_3^2=\mathcal R^2
```

中唯一具有最小二进赋值的一项。因此

```math
v_2(\mathcal R)=-\mathfrak b.
```

拼接分子

```math
\alpha=10^{n_3}A_{12}+a_3
```

也是奇数，于是 exact lift 强迫

```math
v_2(\beta)=\mathfrak b.
```

由

```math
\beta
=
10^{m_3}Q+b_3
=
10^{m_3}Q\frac{\kappa+G}{\kappa}
```

以及

```math
\mathfrak b
=
m_3+\mathfrak q+\mathfrak g-\mathfrak k,
```

得到

```math
\mathfrak h=v_2(\kappa+G)=\mathfrak g.
```

若 \(\mathfrak k<\mathfrak g\)，则超距性给出 \(\mathfrak h=\mathfrak k\)；若 \(\mathfrak k=\mathfrak g\)，则 \(\mathfrak h\ge\mathfrak g+1\)。两者都不可能。因此三条二进正规形中前两条自动消失，并且

```math
\boxed{
\mathfrak k>\mathfrak g,
\qquad
\mathfrak h=\mathfrak g.
}
```

现在记

```math
\delta=\mathcal R-r_3>0.
```

由拼接 gap 赋值式 \(v_2(E)=\mathfrak q\)，

```math
v_2(\delta)
=
2\mathfrak k-m_3-\mathfrak q-2\mathfrak g.
```

而

```math
v_2(2r_3)
=
1-\mathfrak b
=
1-m_3-\mathfrak q-\mathfrak g+\mathfrak k.
```

两者之差恰为

```math
v_2(\delta)-v_2(2r_3)
=
\mathfrak k-\mathfrak g-1.
```

若 \(\mathfrak k\ge\mathfrak g+2\)，则 \(2r_3\) 在

```math
\mathcal R+r_3=2r_3+\delta
```

中严格主导。对球面差分取二进赋值便得到

```math
\mathfrak n-2\mathfrak g
=
v_2(\delta)+v_2(2r_3),
```

即

```math
\mathfrak n
=
3\mathfrak k
-2m_3
-2\mathfrak q
-\mathfrak g
+1.
```

但第 27.4 节的非五进核估计可以精确写成

```math
\mathfrak k
<
\eta S+\eta_0,
\qquad
\eta=\frac{8-2\log_2 10}{3}<0.452048,
\qquad
\eta_0=\frac{4-\log_2 10}{3}<0.226024.
```

结合 \(m_3\ge4S+2\) 与 \(\mathfrak q,\mathfrak g\ge0\)，上式右端满足

```math
\mathfrak n
<
(3\eta-8)S+3\eta_0-3
<0,
```

与 \(\mathfrak n\ge0\) 矛盾。故只能有

```math
\boxed{\mathfrak k=\mathfrak g+1.}
```

为避免与全局的第二个有理数 \(r_2\) 及位数差 \(s_2\) 混淆，改记

```math
\rho_2=v_2(\mu),
\qquad
\sigma_2=v_2(\nu).
```

由 gap 赋值差

```math
\rho_2-\sigma_2
=
\mathfrak g+2-m_3-\mathfrak q
<
(\eta-4)S+\eta_0-1
<0
```

且右端严格为负，所以互素性给出

```math
\rho_2=0,
\qquad
\sigma_2=m_3+\mathfrak q-\mathfrak g-2.
```

于是已证的 \(\Delta_2>0\) 化为

```math
0<\Delta_2
=
\mathfrak f+\mathfrak g+3
-\mathfrak n-2m_3-2\mathfrak q.
```

因此

```math
\mathfrak f
\ge
2m_3+2\mathfrak q+\mathfrak n-\mathfrak g-2
\ge
8S+2-\mathfrak g.
```

另一方面，\(\mathfrak g=\mathfrak k-1<\eta S+\eta_0-1\)，所以

```math
\mathfrak f
>
(8-\eta)S+3-\eta_0.
```

可是统一高度窗口给出

```math
2^{\mathfrak f}
\le
\kappa+2G
<
11\cdot10^{2S},
```

即

```math
\mathfrak f
<
2S\log_2 10+\log_2 11.
```

两条界的差至少为

```math
\left(8-\eta-2\log_2 10\right)S
+3-\eta_0-\log_2 11
>
0.90409S-0.68546
>0,
```

这里 \(S=m_1+m_2\ge2\)。矛盾。

所以单五进 resonance 的整个中高层带也是空的：

```math
\boxed{
d_3=\max(s_1,s_2,d_3),\quad
n_3\ge9S_{12}+2
\Longrightarrow
\text{无候选}.
}
```

与两个非 \(d_3\)-dominant 扇区的 \(n_3\le7S_{12}+4\) 合并，得到这一阶段的 DD 统一相对界

```math
\boxed{
n_3\le9S_{12}+1.
}
```

<a id="dd-01-detail-src-0122-12-20"></a>
#### 阈值以下上层的五进入口

虽然强制五进 resonance 的整带已经排除，但同一个方法还能把剩余区域的上层先压成两个精确状态。仍令

```math
L_5=\log_5 10.
```

首先，若 \(d_3\)-dominant 候选满足 \(5\nmid b_3\)，则

```math
k_5
=
m_3+q_5+g_5
\ge
m_3.
```

由 \(\kappa<10^{2S+1}\) 与 \(d_3\le5S\)，

```math
\boxed{
5\nmid b_3
\Longrightarrow
n_3
<
(5+2L_5)S+L_5
<
7.86136S+1.43068.
}
```

所以

```math
n_3\ge(5+2L_5)S+L_5
```

时必有 \(5\mid b_3\)。

其次，若

```math
n_3>(6+L_5)S+3,
```

则由 \(m_3\le6S+3\) 得

```math
d_3>L_5S>q_5.
```

在 \(5\mid b_3\) 时，\(\gcd(a_3,b_3)=1\) 给出 \(5\nmid a_3\)，故拼接行列式的第一项具有更深五进赋值，并且

```math
\boxed{e_5=q_5.}
```

当 \(S\ge4\) 时，

```math
(5+2L_5)S+L_5
>
(6+L_5)S+3.
```

对剩余的 \(S=2,3\)，整数性分别给出

```math
\begin{array}{c|c|c}
S&d_3\text{ 的下界}&q_5\text{ 的上界}\\
\hline
2&3&2\\
3&5&4
\end{array}
```

所以仍有 \(d_3>q_5\)。因此对所有 \(S=m_1+m_2\ge2\)，只要进入

```math
\boxed{
n_3\ge(5+2L_5)S+L_5,
}
```

就同时有

```math
\boxed{
5\mid b_3,
\qquad
e_5=q_5.
}
```

在这个上层，五进的 \(\Delta_5<0\) 支不可能发生。事实上，第 27.2 节的第二条恒等式化为

```math
n_3=f_5+k_5-h_5-g_5-a_5.
```

按 \(k_5\) 与 \(g_5\) 的相对大小分类：

- 若 \(k_5<g_5\)，则 \(h_5=f_5=k_5\)，右端为 \(k_5-g_5-a_5<0\)；
- 若 \(k_5>g_5\)，则 \(h_5=f_5=g_5\)，从而
```math
  n_3=k_5-g_5-a_5<k_5<(2S+1)L_5;
```
- 若 \(k_5=g_5\)，则
```math
  n_3=f_5-h_5-a_5
  \le f_5
  <
  2L_5S+\log_5 11.
```

三种情形都到不了 \((5+2L_5)S+L_5\)。所以

```math
\boxed{\Delta_5<0\text{ 在该上层为空}.}
```

若该上层发生五进 resonance，则同样只能有 \(k_5>g_5\)。确实：

- \(k_5<g_5\) 时 resonance 化为
```math
  2k_5=2m_3+2q_5+n_5,
```
  因而 \(k_5\ge m_3\)，但上层给出
```math
  m_3\ge n_3-d_3\ge2L_5S+L_5>g_5>k_5,
```
  矛盾；
- \(k_5=g_5\) 时 resonance 给出
```math
  g_5+f_5\ge2m_3.
```
  于是
```math
  5^{2m_3}
  \le
  G(\kappa+2G)
  <
  11\cdot10^{3S},
```
  但 \(m_3\ge2L_5S+L_5\) 又使左端至少为 \(10^{4S+2}\)，仍然矛盾。

故 resonance 情形重新落入唯一五进正规形

```math
\boxed{
k_5>g_5,
\qquad
3k_5=2m_3+2q_5+g_5+n_5.
}
```

\(\Delta_5>0\) 支也能化成唯一正规形。先排除 \(k_5<g_5\)。此时

```math
B_5
=
m_3+q_5+g_5-k_5
>
m_3
\ge
2L_5S+L_5.
```

而对 \(i=1,2\)，

```math
v_5(b_i)
<
m_iL_5
\le
(S-1)L_5
<
B_5.
```

所以 \(b_3\) 独占最大五进分母指数。与第 27.5 节的二进论证相同，\(r_3^2\) 是球面和中唯一具有最小五进赋值的一项；又因拼接分子是五进单位，exact lift 强迫

```math
v_5(\beta)=B_5.
```

由

```math
v_5(\beta)
=
m_3+q_5+h_5-k_5
```

与 \(B_5=m_3+q_5+g_5-k_5\)，得到 \(h_5=g_5\)。但 \(k_5<g_5\) 时超距性给出 \(h_5=k_5\)，矛盾。因此

```math
k_5\ge g_5.
```

若 \(k_5>g_5\)，超距性直接给出 \(h_5=g_5\)；若 \(k_5=g_5\)，上面的 unique-max 论证仍给出同一结论。于是 \(\Delta_5>0\) 的第一条精确恒等式统一化为

```math
\boxed{
k_5\ge g_5,
\qquad
h_5=g_5,
\qquad
n_3
=
2m_3+2q_5+n_5-2k_5-a_5.
}
```

因此阈值以下的剩余上层已经从三种五进状态压成两条显式正规形：

```math
\boxed{
\begin{array}{ll}
\text{resonance:}
&
k_5>g_5,\quad
3k_5=2m_3+2q_5+g_5+n_5,
\\[0.4em]
\Delta_5>0:
&
k_5\ge g_5,\quad
n_3=2m_3+2q_5+n_5-2k_5-a_5.
\end{array}
}
```

这一区域仍未排除，但新的精确攻关带已从 \(9S+2\) 下移到约 \(7.86136S+1.43068\)。

<a id="dd-01-detail-src-0122-12-21"></a>
#### 二进分母主导位置与全奇分母锥

剩余 DD 还可以按三个分母的二进最高指数来自何处做全局切分。记

```math
e_i^{(2)}=v_2(b_i),
\qquad
E_2=\max_i e_i^{(2)}.
```

若 \(E_2>0\)，整数球面模 \(4\) 与 primitive recovery 表明 \(E_2\) 必须唯一取得。exact lift 又进一步限制了这个唯一最大值的位置。

若 \(b_3\) 为奇数而 \(E_2>0\)，则拼接分母 \(\beta\) 为奇数，所以

```math
v_2(\alpha/\beta)\ge0.
```

但球面和中唯一拥有最大二进分母指数的坐标会给出

```math
v_2(\mathcal R)=-E_2<0,
```

矛盾。因此只要某个分母为偶数，就必有 \(2\mid b_3\)，从而 \(a_3\) 与拼接分子 \(\alpha\) 都是奇数。

沿用

```math
\mathfrak b=v_2(b_3),
\quad
\mathfrak g=v_2(G),
\quad
\mathfrak k=v_2(\kappa),
\quad
\mathfrak h=v_2(\kappa+G),
```

由 \(v_2(\mathcal R)=-E_2\) 及 exact lift，

```math
v_2(\beta)=E_2.
```

又

```math
v_2(\beta)-\mathfrak b
=
\mathfrak h-\mathfrak g.
```

因此出现严格二分：

```math
\boxed{
\begin{array}{c|c}
\mathfrak b>\max(e_1^{(2)},e_2^{(2)})
&
\mathfrak k>\mathfrak g,\quad
\mathfrak h=\mathfrak g
\\[0.4em]
\max(e_1^{(2)},e_2^{(2)})>\mathfrak b
&
\mathfrak k=\mathfrak g,\quad
\mathfrak h>\mathfrak g.
\end{array}
}
```

第二行还能给出第三尾长的显式前缀界。若唯一最大值来自 \(b_1\)，则

```math
\mathfrak q=e_2^{(2)},
\qquad
\mathfrak b=m_3+e_2^{(2)},
\qquad
e_1^{(2)}>m_3+e_2^{(2)},
```

所以

```math
\boxed{m_3<e_1^{(2)}-e_2^{(2)}<m_1\log_2 10.}
```

若唯一最大值来自 \(b_2\)，则必须先有

```math
e_2^{(2)}>e_1^{(2)}+m_2,
\qquad
\mathfrak q=e_1^{(2)}+m_2,
```

并进一步有

```math
e_2^{(2)}>m_3+e_1^{(2)}+m_2.
```

所以

```math
\boxed{
m_3
<
e_2^{(2)}-e_1^{(2)}-m_2
<
(\log_2 10-1)m_2.
}
```

特别地，二进最高分母指数来自前缀时，总有

```math
\boxed{
n_3
<
(5+\log_2 10)S_{12}-\log_2 10.
}
```

某些方向还能更强。若 \(s_1>s_2\)，则 \(b_1\) 是短 denominator block；如果此时二进唯一最大值恰来自 \(b_1\)，squarefree gap 给出

```math
\boxed{
n_3
<
(3+\log_2 10)S_{12}
+4-\log_2 10
<
6.32193S_{12}+0.67808.
}
```

最后处理

```math
e_1^{(2)}=e_2^{(2)}=\mathfrak b=0,
```

即三个分母全部为奇数的锥。此时

```math
\mathfrak q=\mathfrak g=0,
\qquad
\mathfrak k=m_3,
\qquad
\mathfrak h=0.
```

记 \(e=v_2(E)\)。拼接 gap 赋值差给出

```math
v_2(\mu)-v_2(\nu)=m_3+e>0.
```

由 \(\gcd(\mu,\nu)=1\)，

```math
v_2(\mu)=m_3+e,
\qquad
v_2(\nu)=0.
```

再对 primitive recovery

```math
10^{m_3}QG_0=2\kappa\mu\nu
```

取二进赋值，得到

```math
v_2(G_0)=m_3+e+1.
```

由于

```math
G_0
=
\gcd(
\mathcal N_{12}\nu^2-\mu^2,\,
2G\mu\nu
),
```

且 \(\mu^2\) 已被 \(2^{2(m_3+e)}\) 整除，必有

```math
\boxed{
v_2(\mathcal N_{12})\ge m_3+e+1.
}
```

写 \(u_i=v_2(a_i)\)。因 \(b_1,b_2\) 为奇数，二平方和的二进赋值律给出

```math
\min(u_1,u_2)
\ge
\frac{m_3+e}{2}.
```

所以两个前缀分子都必须含有至少约 \(2^{m_3/2}\) 的公共二进尺度。结合

```math
n_1+n_2=S+s_1+s_2\le S+2
```

先得到

```math
m_3<(S+2)\log_2 10.
```

再令 \(D_s=|s_1-s_2|\)。较短的 numerator block 满足

```math
n_{\rm short}\le S-\frac{D_s}{2},
```

而 squarefree gap 给出

```math
D_s\ge d_3-3S-2.
```

把 \(m_3/2<(\log_2 10)n_{\rm short}\) 代入并消去 \(D_s\)，得到

```math
d_3
<
5S+2-\frac{m_3}{\log_2 10}.
```

最终：

```math
\boxed{
\text{三个分母全奇}
\Longrightarrow
n_3
<
(4+\log_2 10)S_{12}
+2\log_2 10
<
7.32193S_{12}+6.64386.
}
```

这些界尚未排除整个低层，但已证明 DD 的真正最危险锥必须让 \(b_3\) 承担二进唯一最大值，或落入“\(b_1\) 为长 denominator block 且独占二进最大”的定向前缀锥。


来源：`SRC-0122:12–2715`。原文保全，当前论证以本节为准。
