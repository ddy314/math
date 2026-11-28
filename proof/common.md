# 公共论证

[证明目录](../PROOF.md)

<a id="common"></a>

<a id="c01"></a>
### C01　原问题、carrier 与三个穷尽分支

**状态：已严格完成。** 所有正既约整数块；只把主目标归约为三个异常分支。

依赖：定义与正权平均。

<a id="c01-detail-src-0202-8-1"></a>
#### 基本数据

对 \(i=1,2,3\)，令

```math
r_i=\frac{a_i}{b_i}>0,
\qquad
\gcd(a_i,b_i)=1,
```

其中 \(a_i,b_i\) 均为无前导零的正整数。

统一记

```math
n_i=\operatorname{digits}(a_i),
\qquad
m_i=\operatorname{digits}(b_i),
```

以及分子、分母位数差

```math
\boxed{s_i=n_i-m_i.}
```

三个分子与三个分母的十进制拼接分别为

```math
\boxed{
\alpha
=
a_1 10^{n_2+n_3}
+a_2 10^{n_3}
+a_3,
}
```

```math
\boxed{
\beta
=
b_1 10^{m_2+m_3}
+b_2 10^{m_3}
+b_3.
}
```

目标命题是

```math
\boxed{
\text{不存在正既约有理数三元组使 }
\frac{\alpha}{\beta}
=
\sqrt{r_1^2+r_2^2+r_3^2}.
}
```

本文把右侧欧氏长度统一记为

```math
\boxed{
\mathcal R
:=
\sqrt{r_1^2+r_2^2+r_3^2}.
}
```

---

<a id="c01-detail-src-0202-8-2"></a>
#### 十进制权重与 carrier 放大因子

定义三个分母位置权重

```math
B_1=10^{m_2+m_3},
\qquad
B_2=10^{m_3},
\qquad
B_3=1,
```

以及正权

```math
w_i=B_i b_i.
```

定义十进制放大因子

```math
\Lambda_1=10^{s_2+s_3},
\qquad
\Lambda_2=10^{s_3},
\qquad
\Lambda_3=1.
```

则拼接式恒等地写成

```math
\alpha
=
\sum_{i=1}^3 w_i\Lambda_i r_i,
\qquad
\beta
=
\sum_{i=1}^3w_i.
```

因此 exact lift 等式等价于

```math
\boxed{
\mathcal R
=
\frac{
w_1\Lambda_1r_1
+w_2\Lambda_2r_2
+w_3r_3
}{
w_1+w_2+w_3
}.
}
```

右端是三个数

```math
\Lambda_1r_1,\qquad
\Lambda_2r_2,\qquad
r_3
```

的严格正权平均。

由于

```math
\mathcal R>r_i
```

对所有 \(i\) 都成立，第三坐标

```math
\Lambda_3r_3=r_3
```

永远不可能达到 \(\mathcal R\)。因此若 exact lift 存在，第一、第二坐标至少有一个必须满足

```math
\Lambda_i r_i\ge \mathcal R.
```

这就是整个分支理论的 carrier 原理。

---

<a id="c01-detail-src-0202-8-3"></a>
#### Carrier 几何与三个异常分支

如果

```math
s_3\le0,
\qquad
s_2+s_3\le0,
```

则

```math
\Lambda_1\le1,
\qquad
\Lambda_2\le1.
```

于是

```math
\Lambda_1r_1<\mathcal R,\qquad
\Lambda_2r_2<\mathcal R,\qquad
r_3<\mathcal R,
```

三个正权平均项全部小于 \(\mathcal R\)，矛盾。

因此正常位数区域被严格排除。

所有可能候选恰好处于以下三个异常 chamber：

| 分支 | 位数条件 | 可能承担 carrier 的坐标 |
|---|---|---|
| \(A_2\)-only | \(s_3>0,\ s_2+s_3\le0\) | 第二坐标 |
| double-deficit（DD） | \(s_3>0,\ s_2+s_3>0\) | 第一、第二坐标 |
| \(A_1\)-only | \(s_3\le0,\ s_2+s_3>0\) | 第一坐标 |

所以主命题已经严格化为：

```math
\boxed{
\text{分别证明 }A_2\text{-only、DD、}A_1\text{-only 三个分支均为空。}
}
```


来源：`SRC-0202:8–211`。原文保全，当前论证以本节为准。

<a id="c02"></a>
### C02　整数球面与逐坐标唯一恢复

**状态：已严格完成。** q=lcm(bi)，sphere 与原 word 同时成立；全体球面不等于原解。

依赖：[C01](#c01)

对三个正既约有理数

```math
r_i=\frac{a_i}{b_i},\qquad \gcd(a_i,b_i)=1,
```

令

```math
\boxed{q=\operatorname{lcm}(b_1,b_2,b_3)},
\qquad
\boxed{y_i=\frac{qa_i}{b_i}}.
```

若 exact lift 成立，则存在正整数 \(H\) 使

```math
\boxed{y_1^2+y_2^2+y_3^2=H^2},
\qquad
\boxed{q\alpha=H\beta},
```

其中 \(\alpha,\beta\) 为完整 numerator / denominator decimal words。

逐坐标有精确恢复恒等式

```math
\boxed{\gcd(q,y_i)=\frac q{b_i}}.
```

因此令

```math
d_i=\gcd(q,y_i),
```

即可唯一恢复

```math
\boxed{a_i=\frac{y_i}{d_i},\qquad b_i=\frac q{d_i}}.
```

所以完整候选可放在 canonical spine

```math
\boxed{(y_1,y_2,y_3,q)}
```

上理解。给定该 spine 后，\(H\)、六个 reduced blocks、digit lengths、valuations 与后续 Exact-Lift coefficient data 都是确定性投影。Gap root、tail root、判别平方根符号、Hensel/Gaussian 标签若只是这些数据的消元表示，不能重复计作新的 original-candidate freedom。

注意：\(q=\operatorname{lcm}(b_i)\) 不自动保证 \((y_1,y_2,y_3,H)\) 整体本原；需要 primitive core 时必须显式再除公共 content。


来源：`SRC-0199:7–57`。原文保全，当前论证以本节为准。

<a id="c03"></a>
### C03　公共 prefix、gap 与 tail 必要系统

**状态：已严格完成。** 全部三个异常分支的公共必要系统。

依赖：[C02](#c02)、[C04](#c04)。A2 的专用系数与相对界使用
[A2-G01](a2-reduction.md#a2-g01)。

统一定义

```math
\boxed{Q=b_1 10^{m_2}+b_2},
\qquad
\boxed{G=b_1b_2},
```

```math
\boxed{\mathcal N_{12}=(a_1b_2)^2+(a_2b_1)^2=G^2(r_1^2+r_2^2)}.
```

三个异常分支使用统一 coefficient pair \((C,D)\)：

```math
(C,D)=
\begin{cases}
\left(a_1 10^{m_2}+10a_2,\ Q\right),&A_2,\\[0.4em]
\left(10^{m_2+k_{12}}a_1+10^{d_3}a_2,\ Q\right),&DD,\\[0.4em]
\left(10^{g+k_{12}+m_2}a_1+a_2,\ 10^gQ\right),&A_1.
\end{cases}
```

DD 中

```math
d_3=s_3>0,\qquad k_{12}=s_2+s_3>0,
```

A1 中

```math
g=-s_3\ge0,\qquad k_{12}=s_2+s_3\ge1.
```

统一写法是 \(\alpha=C10^\ell+a_3\)、\(\beta=D10^\ell+b_3\)，其中
\(\ell=\min(n_3,m_3)\)。A2 的专用系数使用 G01 的 \(s_2=-1,s_3=1\)。

---

<a id="c03-detail-src-0199-63-1"></a>
#### 第三尾正规化与 denominator–decimal trace

定义有效尾长

```math
\ell=
\begin{cases}
m_3,&A_2,DD,\\m_3-g,&A_1,
\end{cases}
```

以及

```math
\boxed{\delta_3=\gcd(10^\ell,b_3)},
\qquad
\boxed{L=\frac{10^\ell}{\delta_3}},
\qquad
\boxed{\tau=\frac{b_3}{\delta_3}},
```

故

```math
\gcd(L,\tau)=1.
```

分母参数可由以下两种等价数据恢复：

```math
\boxed{T_{\rm blk}=(b_1,b_2,b_3,10^\ell)},
```

或等价的 segmented word 形式

```math
\boxed{T_{\rm word}=(\beta,10^{m_2},10^{m_3},10^\ell)}.
```

给定这些数据，\(q,Q,G,\delta_3,L,\tau\) 均确定。

---

<a id="c03-detail-src-0199-63-2"></a>
#### 三分支统一尾权 \(\kappa\)

三个分支的尾权可以统一写成同一个 branch-free 恒等式：

```math
\boxed{\kappa=\frac{10^{m_3}QG}{b_3}\in\mathbf Z_{>0}}.
```

由 C04，\(b_3\mid\operatorname{lcm}(b_1,b_2,Q10^{m_3})\)，
故 \(b_3\mid QG10^{m_3}\)。各分支的尾商写法由代入得出：

- A2/DD 有 \(\ell=m_3\)，故 \(L/\tau=10^{m_3}/b_3\)；
- A1 有 \(\ell=m_3-g\)，故 \(10^gL/\tau=10^{m_3}/b_3\)。

因此旧的两种写法

```math
\kappa=\frac{LQG}{\tau}\quad(A_2,DD),
\qquad
\kappa=\frac{10^gLQG}{\tau}\quad(A_1)
```

只是同一恒等式的 chamber-specific 展开。

公共窗口仍为

```math
\boxed{QG<\kappa\le10QG}.
```

---

<a id="c03-detail-src-0199-63-3"></a>
#### Gap quadratic 与判别平方

令统一 gap 参数满足

```math
G(\mathcal R-r_3)=\frac\mu\nu,
\qquad \gcd(\mu,\nu)=1.
```

令 \(x=\mu/\nu\)。原拼接恒等式给
\(\mathcal R=C/D-x/\kappa\)，故
\(\mathcal R+r_3=2C/D-(1/G+2/\kappa)x\)。
代入 \((\mathcal R-r_3)(\mathcal R+r_3)=\mathcal N_{12}/G^2\)，得

```math
\boxed{
D(\kappa+2G)\mu^2
-2G\kappa C\mu\nu
+\kappa D\mathcal N_{12}\nu^2=0.
}
```

于是必要整除为

```math
\boxed{\nu\mid D(\kappa+2G)},
\qquad
\boxed{\mu\mid\kappa D\mathcal N_{12}}.
```

定义

```math
\boxed{K_{C,D}=G^2C^2-D^2\mathcal N_{12}}.
```

存在有理 gap root 的必要条件是

```math
\boxed{
\kappa\bigl(\kappa K_{C,D}-2GD^2\mathcal N_{12}\bigr)=W^2
}
```

对某个整数 \(W\)。

这类 quadratic / discriminant 条件是 exact candidate 的投影证书。若在某个更完整的 recovery chart 中它们由同一 exact reconstruction 自动推出，就不能作为额外独立 obstruction 再次收费；具体独立性由对应分支 dependency audit 决定。

定义

```math
G_0=\gcd(\mathcal N_{12}\nu^2-\mu^2,2G\mu\nu).
```

已有公共结果

```math
\boxed{G_0\mid2G\mathcal N_{12}},
```

因为 \(\gcd(\mathcal N_{12}\nu^2-\mu^2,\mu\nu)=\gcd(\mathcal N_{12},\mu)\)，
而把第二个最大公因数参数乘以 \(2G\) 后，最大公因数最多多出 \(2G\) 的因子。

---

<a id="c03-detail-src-0199-63-4"></a>
#### Tail quadratic 与 denominator-tail certificate

所有三个分支都满足

```math
\boxed{10^\ell\mid\kappa^2(\kappa+2G)}.
```

令 \(T=10^\ell\)。由定义 \(b_3=TDG/\kappa\)。将此值代入原方程的平方形式再清除分母，得到

```math
\begin{aligned}
0={}&\kappa^3(\kappa+2G)a_3^2-2G^2\kappa^2 T C a_3\\
&+T^2\bigl((\kappa+G)^2 D^2\mathcal N_{12}- G^2\kappa^2 C^2\bigr).
\end{aligned}
```

对 \(p=2,5\)，记 \(t=v_p(T)\)、\(u=v_p(\kappa)\)。若 \(u\ge t\)，
目标整除已成立。若 \(u<t\)，则 \(v_p(b_3)=t+v_p(DG)-u>0\)，
所以 \(a_3\) 是 \(p\) 进单位。后两项各有赋值至少 \(t+u\)，
因为 \(2u+t\ge t+u\) 且 \(2t>t+u\)。于是第一项给
\(3u+v_p(\kappa+2G)\ge t+u\)。这正是目标整除。

这个证书完全由

```math
(b_1,b_2,b_3,10^\ell)
```

决定。

令

```math
S_{12}=m_1+m_2.
```

由

```math
Q,G<10^{S_{12}}
```

以及 \(QG<\kappa\le10QG\)，得到公共粗尾长锥

```math
\boxed{\ell\le6S_{12}+3}.
```

于是 A2/DD 有

```math
\boxed{m_3\le6S_{12}+3},
```

A1 有

```math
\boxed{m_3-g\le6S_{12}+3}.
```

对 A2，还可令 \(T_2=10^{m_2}\)、\(B=b_1\)、\(x=b_2/T_2\)。G01 的
\((2B+x)(1+100x^2)<100x\) 给 \(x<1/(2B)\)，所以 \(G<T_2/2\)。
若 \(B=1\)，则 \(Q<3T_2/2\)、\(b_3>10^{m_3}/2\)；若 \(B=2\)，则
\(Q<9T_2/4\)、\(b_3>5\cdot10^{m_3}/6\)。所以两种情形均有
\(\kappa<3T_2^2/2\)，而 \(T_2\ge100\) 给
\(\kappa+2G<151T_2^2/100\)。于是
\(10^{m_3}\le\kappa^2(\kappa+2G)<10 T_2^6\)，即 A2 满足
\(m_3\le 6m_2\)。

---


来源：`SRC-0199:63–291`。原文保全，当前论证以本节为准。

<a id="c04"></a>
### C04　完整素幂 denominator complement

**状态：已严格完成。** 任意分母、位数及既约分子。

依赖：[C02](#c02)

<a id="c04-detail-src-0199-681-1"></a>
#### Denominator recovery 的完整素幂整除

**状态：已严格完成（必要条件）。** 令

```math
C_1=b_2 10^{m_3}+b_3,\quad
C_2=b_1 10^{m_2+m_3}+b_3,\quad
C_3=(b_1 10^{m_2}+b_2)10^{m_3}.
```

任意原 exact lift 必满足

```math
\boxed{b_i\mid\operatorname{lcm}(b_j,b_k,C_i)
\quad(\{i,j,k\}=\{1,2,3\}).}
```

逐素数证明：若 `ei>max(ej,ek)`，则该 sphere 坐标独占分母最大深度，
其 `yi` 为单位而另外两个为 `p` 的倍数，所以 `H²=yi²!=0 modp`，
`H` 为单位。原 word 给 `vp(beta)=ei+vp(alpha)>=ei`；
`beta-Ci` 是该分母乘十进制整数权重，亦含完整 `p^ei`，故
`vp(Ci)>=ei`。若最大值未独占，则其他分母已承载所需深度。
因此整除保留每个素数幂，不仅是 radical 支持。

特别地

```math
\boxed{b_1\mid\operatorname{lcm}(b_2,b_3,b_2 10^{m_3}+b_3).}
```

右端由最后两个分母确定，因而固定这两个分母后，第一分母的候选
可有效穷尽。对 `1<=b2,b3<=9`，粗界为 `b1<=9*9*99=8019`。
这不是无界后缀的统一上界。`C2,C3` 还含相应分母的位数，不能
照搬第一分母的有效有限性到全部三分母的并集。

对于 `p∤10`，第三项还给 tail 非十进制部分的深度界
`v_p(b3)<=max(v_p(b1),v_p(b2),v_p(Q))`。
这些整除均来自同一原 sphere/word，不构成额外高度预算。

---


来源：`SRC-0199:681–720`。原文保全，当前论证以本节为准。

<a id="c05"></a>
### C05　原 coefficient plane 的 norm 与二进分母条件

**状态：已严格完成。** 任意共同 content；D-norm 和正二进最大深度必要条件。

依赖：[C02](#c02)

核对：`norm-mod9`

对任意素数 \(p\)，记

```math
e_i=v_p(b_i),\qquad E=\max(e_1,e_2,e_3).
```

逐坐标 recovery

```math
v_p(\gcd(q,y_i))=E-e_i
```

把 denominator exponent pattern 精确送入整数球面。

对于奇素数 \(p\ne2,5\)，若最大赋值只在一块出现，则 complementary denominator relation 强迫另外两块的 \(p\)-进指数相等；pair-max 情形结合二平方和局部条件，会对 \(p\bmod4\) 产生严格限制。所有更细的 unique-max / pair-max 结论必须引用相应分支的已审计 lemma，不能从这张 skeleton 自动外推全局关闭。

对 \(p=2\)，必须区分 \(E_2=\max_i v_2(b_i)>0\) 与三个分母全奇。
若 \(E_2>0\)，在达到最大值的坐标上，既约性保证 \(a_i\) 为奇数，
故至少一个 \(y_i\) 为奇数。整数球面模 \(4\) 给出 \(H\) 为奇数，
且三个 \(y_i\) 中恰有一个奇数。因此

```math
\boxed{E_2>0\Longrightarrow\max_i v_2(b_i)\text{ 必须唯一取得}.}
```

若 \(E_2=0\)，不能直接断言 \(H\) 为奇数，也不能断言最大值唯一。
例如全偶球面坐标不被模 \(4\) 排除。DD 的全奇分母另见 [DD-02](dd-results.md#dd-02)。

若 `E2>=2`，模八还给出一个 denominator-only 必要条件：另外两块中
深度恰为 `E2-1` 的分母数量必须为偶数（零或二）。这些深度为正，
既约性使对应分子为奇数，故其 `yi²=4 mod8`；更浅分母的坐标平方
为零，最大深度坐标与 `H` 的奇平方都为一。因此单独一块相差一层
会给 `1=1+4 mod8`，矛盾。`E2=1` 时其他分子的奇偶自由，不能只数
分母。DD 对一位偶尾的完整应用见
[third-2-dominant 低层排除](../RESEARCH.md#dd-model)（原始记录 SRC-0122）。

原 word equation 还给出一个更直接的接口：若 `b3` 为奇数，则完整
`beta=Q*10^m3+b3` 为奇数。假如 `E2>0`，上面的 sphere 条件使 `H`
为奇数，而 `q alpha` 为偶数，违反 `q alpha=H beta`。因此
```math
\boxed{b_3\text{ 奇}\Longrightarrow b_1,b_2,b_3\text{ 全奇}.}
```
这里仍不推断全奇分母下的 `H` 奇偶；它只排除奇尾分母与偶前缀分母
同时出现的无界状态。

<a id="c05-detail-src-0199-451-1"></a>
#### 原始 coefficient plane 的分母 norm 阻碍

**状态：已严格完成（跨分支必要条件与无界剩余类排除）。** 本节不要求
三个分母有相同三进赋值。仍使用原始六个十进制块，定义
```math
(t_1,t_2,t_3)
=(b_1 10^{n_2+n_3},b_2 10^{n_3},b_3),\qquad D=\beta,
```
```math
\boxed{\Delta_{\rm dec}=t_1^2+t_2^2+t_3^2-D^2.}
```
这里 `Delta_dec` 由三个分母和六块的位数决定，不含分子的数值。
若 exact lift 成立，则
```math
\boxed{\Delta_{\rm dec}\ge0,\qquad
\Delta_{\rm dec}\text{ 是两个有理平方之和}.}
\tag{D-norm}
```
特别地，若 `Delta_dec!=0`，每个 `p=3 mod4` 的赋值都必须为偶数。
这是一条原 sphere/word equation 的必要投影，不是额外独立的高度预算。

<a id="c05-detail-src-0199-451-2"></a>
#### 精确 Gaussian identity

由 [C02](#c02)，原线性等式可写成
```math
DH=t_1y_1+t_2y_2+t_3y_3.
```
令 `s=H+y3>0`，以及
```math
G_{\rm dec}=(D+t_3)(y_1+iy_2)-(t_1+it_2)s.
```
直接展开得到恒等式
```math
\begin{aligned}
N(G_{\rm dec})-\Delta_{\rm dec}s^2
={}&-(D+t_3)^2(H^2-y_1^2-y_2^2-y_3^2)\\
&+2(D+t_3)s(DH-t_1y_1-t_2y_2-t_3y_3).
\end{aligned}
\tag{D-norm-identity}
```
两括号由 sphere 与原 coefficient plane 同时为零。因此
`Delta_dec=N(G_dec/s)`，证明 (D-norm)，包括 `Delta_dec=0` 的情形。
对 `p=3 mod4`，两个整数平方之和若被 `p` 整除，则两个整数都被 `p`
整除；除尽共同 `p` content 后，该和的赋值为零。清除有理分母只改变
偶数赋值，故非零有理 norm 的 `p` 赋值必为偶数。

<a id="c05-detail-src-0199-451-3"></a>
#### 任意共同三进 content 下的模九排除

令
```math
j=\min_i v_3(b_i),\qquad c_i=b_i/3^j.
```
至少一个 `ci` 为三进单位。所有十进制权重为 `1 mod9`，所以
```math
\frac{\Delta_{\rm dec}}{3^{2j}}
\equiv\sum_i c_i^2-\left(\sum_i c_i\right)^2
=-2(c_1c_2+c_1c_3+c_2c_3)\pmod9.
```
若 pair sum 为 `3` 或 `6 mod9`，右侧恰被三整除而不被九整除，
故 `v3(Delta_dec)=2j+1`，与 (D-norm) 矛盾。因此得到无界排除
```math
\boxed{c_1c_2+c_1c_3+c_2c_3\equiv3\text{ 或 }6\pmod9
\Longrightarrow\varnothing.}
\tag{D9-general}
```
这覆盖任意分子、任意位数和任意三个分母的三进赋值差。
例如 `ci=(1,3,3) mod9` 已被排除，超出 §10.1 的共同赋值范围。
当 `ci` 同为单位且同模三符号时，`sum ci=0 mod3`，此条件恰与
§10.1 的 (D9) 相同；`(1,1,4) mod9` 是允许类，不能误报为空。

同一核对脚本穷尽 702 个至少含一个三进单位的模九系数类，144 类
因 (D9-general) 被排除；其余 558 类在本原 sphere/plane 模九投影上
有允许点。这些允许点不证明有原 exact-lift 解。脚本另以符号展开核对
(D-norm-identity)。对其他 inert primes 的偶赋值要求仍只是一条必要条件，
本节没有从它推出任一完整分支关闭。


来源：`SRC-0199:310–360`；`SRC-0199:451–528`。原文保全，当前论证以本节为准。

<a id="c06"></a>
### C06　模九无界排除及十进制幂分母推论

**状态：已严格完成。** 共同三进单位与一般 pair-sum 3/6 阻碍；允许类仍不是解。

依赖：[C05](#c05)

核对：`norm-mod9`

<a id="c06-detail-src-0199-363-1"></a>
#### 同三进赋值分母的模九阻碍

**状态：已严格完成（跨分支必要条件与无界子域排除）。** 假设
```math
v_3(b_1)=v_3(b_2)=v_3(b_3)=E\ge0,\qquad
c_i:=b_i/3^E\equiv c\pmod3\quad(i=1,2,3),
```
其中选取 `c=1` 或 `c=-1`。若原 exact lift 成立，则必须有
```math
\boxed{c_1^2+c_2^2+c_3^2\equiv0\pmod9,}
\qquad
\boxed{c_1+c_2+c_3\equiv6c\pmod9.}
\tag{D9}
```
两条件在上述同剩余类假设下等价。因此违反 (D9) 的整个分母子域为空，
无论三个分子和六个块的位数如何增长。它不覆盖不同三进赋值或不同
`c_i mod3` 的状态，也不证明通过 (D9) 的状态存在。

<a id="c06-detail-src-0199-363-2"></a>
#### 固定十进制权重上的三进正规化

使用 [C02](#c02) 的整数球面与原线性等式。令
```math
q=3^E q',\qquad q'=\operatorname{lcm}(c_1,c_2,c_3),
\qquad y_i=q'a_i/c_i.
```
把 `q alpha=H beta` 除以 `3^E` 得到精确线性式
```math
\sum_i c_i X_i y_i=H\sum_i c_i Y_i,
```
其中 `(X_1,X_2,X_3)=(10^{n_2+n_3},10^{n_3},1)`，
`(Y_1,Y_2,Y_3)=(10^{m_2+m_3},10^{m_3},1)`。

取 `t=min(v3(y1),v3(y2),v3(y3),v3(H))`，令 `z_i=y_i/3^t`、`h=H/3^t`。
球面与这条**固定权重**线性式都可同时除以 `3^t`；这里不声称
正规化后的坐标仍恢复原十进制块，也不构造 decimal descent。
于是至少一个 `(z1,z2,z3,h)` 是三进单位，并有
```math
\sum_i z_i^2=h^2,\qquad
\sum_i c_i z_i\equiv h\sum_i c_i\pmod9,
\tag{D9-spine}
```
因为所有 `X_i,Y_i` 均为 `1 mod9`。

若 `3 not|h`，球面模三说明恰有一个 `z_i` 为单位；线性式模三却要求
`sum z_i=0`，矛盾。因此 `3|h`。球面模三与三进本原性随后说明
三个 `z_i` 都为单位；它们的和为零又强迫三者同为 `sigma mod3`，
其中 `sigma=1` 或 `sigma=-1`。

写
```math
z_i=\sigma+3t_i,\qquad c_i=c+3u_i.
```
球面模九给出
```math
3+6\sigma\sum_i t_i\equiv0\pmod9,
\qquad\sum_i t_i\equiv\sigma\pmod3.
```
另一方面 `3|h` 且 `3|sum c_i`，所以 (D9-spine) 的右端为零模九。
代回左端并除以三，得到
```math
c\sigma+c\sum_i t_i+\sigma\sum_i u_i\equiv0\pmod3,
\qquad\sum_i u_i\equiv c\pmod3.
```
因此 `sum c_i=3c+3 sum u_i=6c mod9`，且
`sum c_i^2=3+6c sum u_i=0 mod9`，证明 (D9)。

**推论。** 若 `c_1=c_2=c_3`，则 `sum c_i^2=3c_1^2 not=0 mod9`，
故所有等分母候选为空。这重新在公共框架中给出了等分母排除，
同时把它扩展到许多不相等的分母；它不借用外部 DD closure 前提。
更一般，若 `c1,c2,c3` 具有同一模九单位剩余类，也同样为空。
因此对任意正整数 `b` 与非负整数 `e1,e2,e3`，整个
`(b1,b2,b3)=(b*10^e1,b*10^e2,b*10^e3)` 十进制分母射线均被排除；
特别地三个分母都是十进制幂的状态已全部关闭，不留 equal-prefix 例外。

<a id="c06-detail-src-0199-363-3"></a>
#### 有限局部证书与边界

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

 核对：穷尽模九的 540 个三进本原球面剩余类，以及 54 个
`c_i` 为单位且同模三符号的有序分母剩余类；其中 36 类没有满足线性式
的本原点，18 类只在这个局部投影上允许点。脚本还核对 (D9) 两种
写法等价与等分母推论。有限证书只核对完整模九投影；上面的无界
排除来自对任意原候选的严格约化，不是把有界整数枚举外推。


来源：`SRC-0199:363–449`。原文保全，当前论证以本节为准。

<a id="c07"></a>
### C07　单位前缀与一位尾分母排除

**状态：已严格完成。** b1=b2=1，1≤b3≤9，全部正分子。

依赖：[C05](#c05)、[C04](#c04)

核对：`dd-unit-prefix`

<a id="c07-detail-src-0199-529-1"></a>
#### 单位前缀分母与一位第三分母全部排除

**状态：已严格完成（整个无界分母子域）。** 假设
```math
\boxed{b_1=b_2=1,\qquad1\le b_3\le9.}
```
对任意正整数 `a1,a2,a3` 及任意三分子位数，均不存在原 exact lift。
本节没有限制分子的高度，也不依赖有界搜索。

由 §3，`q=b3`，故
```math
(y_1,y_2,y_3)=(b_3a_1,b_3a_2,a_3),\qquad
H^2=y_1^2+y_2^2+y_3^2,\qquad b_3\alpha=H(110+b_3),
```
其中 `H` 是正整数，`gcd(a3,b3)=1`。按第三分母作穷尽分支：

1. `b3=1`：三个分母相等，由 §10.1 排除。
2. `b3=3,6,9`：取 `p=3`；`b3=7`：取 `p=7`。球面模 `p` 给
   `H²=a3²!=0 modp`，所以 `H` 是 `p`-unit；但 `110+b3` 也是
   `p`-unit，而 `b3 alpha` 被 `p` 整除。整数 word equation 矛盾。
3. `b3=2,4,6,8`：既约性使 `a3` 奇，球面使 `H` 奇，原分子 word
   `alpha=A12*10^n3+a3` 也奇。若 `v2(b3)=1`，`110+b3` 被四整除；
   若 `v2(b3)>=2`，`110+b3` 恰含一个二。两种情况都使 word equation
   的两端二进赋值不同。与上一项重叠的 `b3=6` 不影响穷尽性。
4. `b3=5`：word equation 给 `H=alpha/23`，故
   `H=2a3 mod5`，因为 `alpha=a3 mod5`。球面却给 `H²=a3² mod5`。
   于是 `4a3²=a3² mod5`，与 `5 not|a3` 矛盾。

这些情形覆盖全部一位正分母，证明命题。DD 中 `m3=1,n3>1` 的
单位前缀 slice 是本节的一个完整推论，见
[DD 低层记录](dd-results.md#dd-02)。它不覆盖一般前缀分母，
也不把 DD、A2 或 A1 任何完整分支提升为已关闭。


来源：`SRC-0199:529–562`。原文保全，当前论证以本节为准。

<a id="c08"></a>
### C08　一位尾分母的 prefix 整除

**状态：已严格完成。** b3≤9；一般位数上 b3|10Q，unique-five-tail 的单位范围逐项保留。

依赖：[C04](#c04)

<a id="c08-detail-src-0199-648-1"></a>
#### 一位第三分母的无界 prefix 整除

**状态：已严格完成（必要条件，不是该子域空性）。** 令
`Q=b1*10^m2+b2`。不论三个分子位数及分支为何，只要 `1<=b3<=9`，
原 exact lift 必满足

```math
\boxed{b_3\mid10Q.}
```

这里两个前缀分母可任意大。依赖 §3 的 `q alpha=beta H`、整数球面，
以及 §10 已证明的正二进最大分母深度唯一性。证明如下。
若结论失败，取素数 `p` 满足
`e3=v_p(b3)>t=v_p(10Q)`。因 `beta=10Q+b3`，`v_p(beta)=t`。
原 word equation 给 `v_p(R)=v_p(alpha)-t>=-t`。

- `p=5` 不可能：一位 `b3` 的五进深度至多一，而 `10Q` 至少含一个五。
- `p=2` 时，正最大深度 `E=max_i v2(bi)>=e3` 唯一取得，球面中仅一个
  `yi` 为奇数，故 `H` 奇、`v2(R)=-E<=-e3<-t`，矛盾。
- 其余可能只有 `p=3,7`，均为 inert prime。三个分母不能同时达到最大
  深度 `E`：若同时达到，则 `e3=E` 且 `v_p(Q)>=E`，与 `e3>t` 矛盾。
  因此球面最浅层至多有两个单位坐标。一个单位平方不会为零；两个
  单位平方之和也不会在 `p=3 mod4` 上为零。所以 `H` 为单位，
  `v_p(R)=-E<=-e3<-t`，仍矛盾。

穷尽一位分母的素因子即得结论。DD 中此条件等价于 gcd-normal
`v=b3/gcd(10Q,b3)=1`，其真实恢复字典见
[一位 tail 的 v=1 reader](dd-asymptotics.md#dd-06)。
它关闭的是违反该整除的整个无界前缀状态；通过整除者仍须满足原
分子 word、球面、位数与既约性，不能因此称整个一位 tail 分支为空。


来源：`SRC-0199:648–679`。原文保全，当前论证以本节为准。

<a id="c09"></a>
### C09　后两分母一位的完整子域

**状态：有限证书。** b1 任意、b2,b3≤9、三个正分子任意；全部参数归约后有限末端。

依赖：[C01](#c01)、[C04](#c04)、[C05](#c05)、[C08](#c08)

核对：`suffix-tail-one`、`suffix-tail-one-factored`、`dd-suffix`、`dd-suffix-factored`、`cpp-tail-one`、`cpp-tail-one-factored`、`cpp-suffix`、`cpp-suffix-factored`

本命题将尾分子一位与至少两位两片接在同一个 denominator projection 后。后面的 DD 原变量只用于 n3≥2 的证明。

<a id="c09-detail-src-0199-724-1"></a>
#### 后两分母为一位的完整子域

**状态：有限证书（先证明全部高度归约，完整覆盖指定子域）。**
任意 `b1>=1`、`1<=b2,b3<=9` 和任意正既约分子均不可能给出原
exact lift。第一分母与三个分子没有预设搜索上界。本节合并
`n3>=2` 的 [DD 完整证书](dd-results.md#dd-03)
与以下 `n3=1` 证书；不覆盖多位第二或第三分母。

<a id="c09-detail-src-0199-724-2"></a>
#### 分母投影与其必要条件

此时 `m2=m3=1`，`Q=10b1+b2`、`D=100b1+10b2+b3`。
§10.6 的完整素幂整除先给
`b1|lcm(b2,b3,10b2+b3)`，共 **994** 个分母三元组，最大第一分母
为 `6408`。再应用以下来自原 word/sphere 的必要条件：

1. §10.5 的 `b3|10Q`。
2. 正二进最大深度 `E` 唯一；`E>0` 时尾分母必须偶，尾分子既约
   为奇，从而 `v2(D)=E`。若 `E>=2`，其他分母中恰有一个深度为
   `E-1` 会在 sphere 模八产生 `H²=5 mod8`，必须排除。
3. 任一素数的最大深度独占时，或 inert prime 的最大深度只由两个
   分母取得时，最浅 sphere 层不能为零，故 `vp(D)>=E`。
4. §10.2 的分母 norm：剥去共同三进深度后，三个单位化分母的
   pair-product sum 不得为 `3/6 mod9`。
5. 若 `b3=5` 且 `5∤b1b2`，则 `Q=4 mod5`。确实，写 `q=5q0`，
   原 word 给 `q0*a3=(2Q+1)H mod5`，sphere 给
   `H²=(q0*a3)² mod5`；单位平方消去得 `(2Q+1)²=1 mod5`。
   `Q=b2!=0 mod5` 排除 `Q=0`，只余 `Q=4`。这里没有使用仅适用于
   `n3>=2` 的更强模二十五条件。

这些条件适用于任意分子位数。其完整投影正好留下 **19** 个三元组：

```text
(11,1,1) (5,1,5) (15,1,5) (7,2,8) (33,3,3)
(5,5,1) (15,5,1) (85,5,1) (255,5,1) (265,5,3)
(1,5,5) (11,5,5) (55,5,5) (40,5,6) (280,5,6)
(1,6,8) (15,7,5) (77,7,7) (99,9,9)
```

它们只是必要条件投影，尚未判为原解。DD 的模二十五投影恰好留下
同一列表；完整子域结论仍须以下分子重构证书。

<a id="c09-detail-src-0199-724-3"></a>
#### `n3=1` 的全部分子高度归约

固定上述分母，令 `q=lcm(b1,b2,b3)`、`X=10^n2`；尾分子
`1<=a3<=9`。若 `n2>=2`，原拼接与三角不等式给

```math
\frac{10Xa_1}{D}<R<\frac{a_1}{b_1}+\frac{X}{b_2}+\frac9{b_3},
\qquad
a_1< F(X):=\frac{X/b_2+9/b_3}{10X/D-1/b_1}.
```

`D/b1<=199`，所以 `X>=100` 时分母严格正。`F(X)` 的导数严格负，
故 `a1<=A1=ceil(F(100))-1`，在这 19 组中 `A1<=823`。
整数 sphere 中 `H-(q/b2)a2` 为正整数，因而

```math
a_2<\frac{qb_2}{2}
\left[\left(\frac{A_1}{b_1}\right)^2+
      \left(\frac9{b_3}\right)^2\right].
```

取严格整数上界后，全部 19 组都满足 `n2<=5`。程序针对实际 `X`
再取 `ceil(F(X))-1`，枚举 `a1,a3` 并恢复所有正整数 `a2`。
若 `n2=1`，仅枚举 `1<=a2,a3<=9`，直接恢复**全部**正整数 `a1`，
不对它作高度截断。两片均从原式
`q² alpha²=D² sum((q/bi ai)²)` 生成二次方程；标准和 factored
reader 穷尽所有正整数根，包括二次项为零的线性退化，并检查实际
位数、既约性和原方程。

<a id="c09-detail-src-0199-724-4"></a>
#### 精确证书与独立核对

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

`n3=1` 的两种 Python reader 各核对 **45,015** 行，`n3>=2` 的两种
reader 各核对 **3,759,479** 行，均为零个原解。独立 C++ 程序重新
生成全部分母、精确有理边界和二次方程，两种判别式逐组得到相同
计数。C++ 使用有溢出检查的 256 位整数，所有判别式在正文归约盒
中小于 `2^190`；超出算术范围会直接报错。所有原生 `uint64` 边界
乘式的粗上界为 `70,701,190,630,418,880<2^56`。本子域二次项不会
退化：恢复 `a3` 时 `D>b3`；恢复 `a2` 时 `D` 末位非零而
`10^n3*b2` 末位为零；尾一位的两个恢复则分别有 `D>10b2`、
`D>100b1`。C++ 对此直接断言，Python 另具通用线性退化处理。
完整 UBSan 四模式复算没有诊断。单次标准或 factored
覆盖合计 **3,804,494** 行。

这里的有限计算闭合来自已证明的全部参数归约，绝不把截断搜索
当作无界证明。三个完整异常分支仍有多位分母的无界核心。

---


<a id="c09-detail-src-0122-3232-1"></a>
#### 最后两个分母均一位、第一分母无界的完整 DD 层关闭

**状态：已严格完成（无界 denominator 归约 + 全局 numerator bounds +
精确有限证书）。** 本节完整关闭

```math
\boxed{1\le b_2,b_3\le9,\qquad b_1\ge1,\qquad n_3>m_3=1.}
\tag{Last-two-single-digit-DD-domain}
```

全部分子与第一分母最初无界。因 `m_2=m_3=1,n_2>=1,n_3>=2`，
`k_12=n_2+n_3-2>0` 自动成立。本节扩大 §27.7.3 的作用域，不使用
canonical、frozen top-DD 或任何渐近高度预算。`n_3=1`、两位以上的
第二或第三分母不属于本结论。

**公开 first-denominator divisor bound。** 对任意完整 Exact-Lift
候选（不限本节的 denominator digit lengths），令

```math
\beta=b_1 10^{m_2+m_3}+C,\qquad C=b_2 10^{m_3}+b_3.
```

对每个素数 `p`，写 `e_i=v_p(b_i)`、`c=v_p(C)`。若
`e_1>max(e_2,e_3,c)`，第一分数独占最高 denominator depth，sphere
给 `v_p(R)=-e_1`；而 `v_p(b_1 10^{m_2+m_3})>=e_1>c`，故
`v_p(beta)=c<e_1`，原 word `R=alpha/beta` 给 `v_p(R)>=-c`，矛盾。
因此逐 prime power合并得到

```math
\boxed{b_1\mid\operatorname{lcm}(b_2,b_3,b_2 10^{m_3}+b_3).}
\tag{Public-first-denominator-divisor-bound}
```

这个是 denominator-only necessary condition，对三个分支统一成立，
既不是独立 height payer，也不直接关闭一般分母族。本节 `m_2=m_3=1`
时，它将任意 `b_1` 完整归约为

```math
b_1\mid\operatorname{lcm}(b_2,b_3,10b_2+b_3).
```

遍历九乘九个 `(b_2,b_3)` 的全部 positive divisors，得到 `994` 个
triples，最大 `b_1=6408`。这是有证明 bound之后的完整有限 denominator
表，仍需 numerator height归约才能关闭原候选。

**确定性 denominator filters。** 对每个 divisor triple令
`Q=10b_1+b_2,D=10Q+b_3`，依次只使用以下 necessary conditions：

1. [gcd-normal §11](dd-asymptotics.md#dd-06)
   的公开一位尾条件 `b_3|10Q`。
2. §27.7 的 positive二进 max唯一；奇尾时两个前缀必须奇，偶尾时
   reduced `a_3` 与 numerator word奇，故 `v_2(D)=max_i v_2(b_i)`。
3. §27.7.4 的 `E_2>=2` 时不能恰有一个 denominator位于 `E_2-1`。
   `E_2=1` 不套用这个 denominator计数。
4. 对每个 `p|lcm(b_i)`，若最高 denominator depth `E_p` 唯一，sphere
   给 `v_p(R)=-E_p`；若恰两个坐标取得最高且 `p=3 mod4`，其 leading
   unit squares不能抵消，仍给同样结论。因此这两类都必须
   `v_p(D)>=E_p`。其它 multiple-max状态不按这个条件擅自排除。
5. [原 denominator norm](#c06)
   的 min-three-content条件：令 `r=min_i v_3(b_i)`、`c_i=b_i/3^r`。
   因所有 decimal weights模九为一，
   `Delta_dec/3^(2r)=-2(c_1c_2+c_2c_3+c_3c_1) mod9`。若 pair sum为
   `3` 或 `6 mod9`，则 `v_3(Delta_dec)=2r+1` 为奇数，违反非零
   rational Gaussian norm，故排除。这不要求三个 `c_i` 同 mod3。
6. [gcd-normal §11.1](dd-asymptotics.md#dd-07)
   的 `b_3=5,5∤b_1b_2,n_3>=2 => Q=24 mod25`。

完整确定性 projection留下下面十九个 triples。没有对 denominator
允许状态作 emptiness推断，也不依赖其它低层 slice已经关闭；下一步对
全部十九个状态统一作 numerator归约和精确证书。

**高 tail 归约。** 固定一个 triple，写
`q=lcm(b_i),X=10^(n_2),Y=10^(n_3)`。原 parents为

```math
q\mathscr A=DH,\quad H^2=\sum_i(q a_i/b_i)^2,\quad
\mathscr A=a_1XY+a_2Y+a_3.
\tag{Last-two-single-digit-original-parents}
```

令 `N=min{j>=2:10^j b_2>D}`、`Y_0=10^N`。对 `n_3>=N`，严格
triangle `R<sum_i a_i/b_i` 给

```math
a_1(XY-D/b_1)+a_2(Y-D/b_2)<a_3(D/b_3-1)<YD/b_3.
```

这里 `Y-D/b_2>0`，故

```math
\boxed{a_1\left(X-\frac D{b_1Y}\right)<\frac D{b_3}.}
\tag{Last-two-digit-high-tail-triangle}
```

分母 `X-D/(b_1Y)` 为正：`Y>=Y_0>D/b_2` 且 `b_2<=9,b_1>=1`，
故 `D/(b_1Y)<9<X`。于是 `a_1>=1` 先给完整 `X` bound
`X<D/b_3+D/(b_1Y_0)`。令 `J_h` 为满足该 strict bound的最大
`n_2`，则 `a_2<=10^(J_h)-1`；令

```math
A_h=\left\lceil\frac{D/b_3}{10-D/(b_1Y_0)}\right\rceil-1.
```

对所有高 tail `a_1<=A_h`。Integer sphere的 `H-y_3>=1`、
`H+y_3>2y_3` 再给

```math
a_3<\frac{b_3q}{2}
\left((A_h/b_1)^2+((10^{J_h}-1)/b_2)^2\right)=:B_h.
\tag{Last-two-digit-high-tail-sphere-bound}
```

取 `floor_strict(B_h)=ceil(B_h)-1` 的实际 digit length作 `K_h`，则
`N<=n_3<=K_h`。在有限 certificate中，对每个实际 `X,Y` 还用
`a_1<(D/b_3)/(X-D/(b_1Y))`，避免将同一个 uniform `A_h` 无必要地
复制到所有 `n_2`。这只是tightening已证明的 bound，不增加筛除假设。

**短 tail 归约。** 对每个 `n_3=2,...,N-1` 固定 `Y=10^(n_3)`，从
原 word lower与实际 triangle得到

```math
\boxed{a_1<\frac{X/b_2+(Y-1)/b_3}{XY/D-1/b_1}=:B_1(X,Y).}
\tag{Last-two-digit-short-tail-triangle}
```

分母对 `X>=10,Y>=100` 始终为正，因为
`D/b_1=100+(10b_2+b_3)/b_1<=199<1000<=XY`。`B_1` 随 `X` 严格
递减，其导数的 numerator为
`-1/(b_1b_2)-Y(Y-1)/(Db_3)<0`。因此
`A_Y=ceil(B_1(10,Y))-1` 给全部 `n_2` 的 uniform `a_1` bound。
Integer sphere的 `H-y_2>=1` 再给

```math
a_2<\frac{b_2q}{2}\left((A_Y/b_1)^2+((Y-1)/b_3)^2\right)=:B_Y.
\tag{Last-two-digit-short-tail-sphere-bound}
```

`floor_strict(B_Y)` 的 digit length给 `J_Y`，故 `1<=n_2<=J_Y`。
在 certificate中每个实际 `X` 继续使用 `floor_strict(B_1(X,Y))`。
这完成所有十九个 triple、所有 `n_3>=2` 与所有原始 numerator lengths
的完整归约；没有任意设置的 first-numerator cutoff。

**参数盒与 exact certificate。** 下表的高盒记为 `(J_h,K_h,A_h)`；
短盒记为 `n_3:(J_Y,A_Y)`。所有 caps由上述 exact rational expressions
计算，`--show-bounds` 还输出完整 `a_2/a_3` integer caps。

| `(b_1,b_2,b_3)` | `N` | 高盒 | 短盒 | quadratic rows |
|---|---:|---|---|---:|
| `(11,1,1)` | 4 | `(3,7,111)` | `2:(5,134); 3:(7,113)` | 134406 |
| `(5,1,5)` | 3 | `(2,6,10)` | `2:(4,17)` | 2592 |
| `(15,1,5)` | 4 | `(2,6,30)` | `2:(4,50); 3:(6,32)` | 22788 |
| `(7,2,8)` | 3 | `(1,4,9)` | `2:(4,14)` | 1070 |
| `(33,3,3)` | 4 | `(3,7,111)` | `2:(5,134); 3:(7,113)` | 61848 |
| `(5,5,1)` | 3 | `(2,4,55)` | `2:(6,62)` | 6590 |
| `(15,5,1)` | 3 | `(3,6,156)` | `2:(6,174)` | 17920 |
| `(85,5,1)` | 4 | `(3,7,855)` | `2:(7,960); 3:(9,864)` | 797290 |
| `(255,5,1)` | 4 | `(4,9,2557)` | `2:(7,2868); 3:(9,2583)` | 1726988 |
| `(265,5,3)` | 4 | `(3,8,885)` | `2:(7,1032); 3:(9,898)` | 636680 |
| `(1,5,5)` | 2 | `(1,3,3)` | — | 48 |
| `(11,5,5)` | 3 | `(2,5,23)` | `2:(5,28)` | 3528 |
| `(55,5,5)` | 4 | `(3,7,111)` | `2:(5,134); 3:(7,113)` | 88344 |
| `(40,5,6)` | 3 | `(2,6,68)` | `2:(5,83)` | 2910 |
| `(280,5,6)` | 4 | `(3,9,468)` | `2:(6,576); 3:(8,477)` | 91110 |
| `(1,6,8)` | 2 | `(1,3,2)` | — | 12 |
| `(15,7,5)` | 3 | `(2,5,31)` | `2:(6,37)` | 3102 |
| `(77,7,7)` | 4 | `(3,7,111)` | `2:(5,134); 3:(7,113)` | 100405 |
| `(99,9,9)` | 4 | `(3,7,111)` | `2:(5,134); 3:(7,113)` | 61848 |

使用 §27.7.3 从原 `qmathscr A=DH` 与 sphere直接消元所得的 exact
quadratic reader。高盒枚举 `a_1,a_2`、重构 `a_3`；短盒枚举
`a_1,a_3`、重构 `a_2`，两盒都核对实际 digit interval与全部
reducedness。Unknown `a_3` 的 leading coefficient非零，因为 `D>b_3`；
unknown `a_2` 的 leading coefficient非零，因为 `D` 的末位非零，不能
等于 `10^(n_3)b_2`。

两个独立 discriminant readers均对全部十九个状态给
`3,759,479` 个 quadratic rows、零个 exact解。Numerator证书不再加
额外 norm/length预筛；denominator投影的每一项已在上文证明为 necessary。

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

独立 C++ certificate重新生成 `994` 个 divisor triples、十九个 states与
全部 exact rational bounds。它使用 checked 256-bit整数；在上表更粗的
uniform boxes中，高盒 `K<2^55,W<2^151`，discriminant `4D^2W<2^183`，
短盒更小，故统一 `<2^190` 的保守界确保全部运算处于所选整数宽度内。
Python standard / factored与独立 C++ standard / factored四次运行的
各状态 row counts完全一致，均总计 `3,759,479` 行、零个 exact解。

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

因此 `(Last-two-single-digit-DD-domain)` 整层为空。这里有限证书有明确的
全局 denominator / numerator归约承担无界覆盖；不能将有限程序空表
直接外推到两位以上的第二或第三分母，DD全局分支仍开放。


来源：`SRC-0199:724–824`；`SRC-0122:3232–3437`。原文保全，当前论证以本节为准。

<a id="c10"></a>
### C10　三个一位分母的独立复核

**状态：有限证书。** b1,b2,b3≤9；作为 C09 的子域推论及独立 reader 验证。

依赖：[C09](#c09)

核对：`all-single-digits`、`all-single-digits-factored`、`dd-single-digits`

<a id="c10-detail-src-0199-564-1"></a>
#### 三个一位分母的完整高度归约与有限证书

**状态：有限证书（经证明的高度归约覆盖整个指定分母子域）。**
对任意正既约分子，若 `1<=b1,b2,b3<=9`，则原 exact lift 不存在。
这里分子的高度没有作为输入假设；以下推导先覆盖全部分子位数，
再进行有限精确计算。一般的多位分母仍不在结论中。

使用 [C02](#c02) 的整数球面与原线性等式。令
`q=lcm(b1,b2,b3)<=729`、`ci=q/bi`、`D=100b1+10b2+b3<=999`，
以及 `X=10^n2,Y=10^n3`。若有原解，则

```math
\alpha=(a_1X+a_2)Y+a_3,
\qquad q\alpha=DH,
\qquad H^2=\sum_i(c_i a_i)^2,\quad H\in\mathbf Z_{>0}.
```

三个比值均正，故严格三角界给 `alpha<D(a1+a2+a3)`。
另对任一坐标 `yi=ci ai`，正整数 `H-yi>=1` 给出统一 gap 界

```math
a_i<\frac{q b_i}{2}\sum_{j\ne i}(a_j/b_j)^2.
\tag{SD-gap}
```

这是因为 `sum_{j!=i} yj²=(H-yi)(H+yi)>2yi`。
以下五个互不重叠的情形覆盖全部正整数 `n2,n3`。

| 位数情形 | 有限枚举的已知分子 | 精确重构的分子 |
| --- | --- | --- |
| `3<=n3<=8,n2=1,2` | `1<=a1<=110`，`a2` 为 `n2` 位 | `a3` |
| `n3=2,2<=n2<=8` | `1<=a1<=22,10<=a3<=99` | `a2` |
| `n3=2,n2=1` | `1<=a2<=9,10<=a3<=99` | 任意高度的 `a1` |
| `n3=1,3<=n2<=8` | `1<=a1<=111,1<=a3<=9` | `a2` |
| `n3=1,n2=1,2` | `a2` 为 `n2` 位，`1<=a3<=9` | 任意高度的 `a1` |

**第一行的无界归约。** 当 `n3>=3`，`Y>=1000>D`。三角界改写为
`a1(XY-D)<(D-Y)a2+(D-1)a3<(D-1)Y`，所以
`a1(X-D/Y)<D-1<=998`。`X>=1000` 时左侧至少 `999.001`，矛盾；
因此 `n2<=2,a2<=99`。又 `X-D/Y>=9.001`，故
`a1<998/9.001<111`。由 (SD-gap)，
`a3<6561*(110²+99²)/2<10^8`，所以 `n3<=8`。

**第二行的无界归约。** 当 `n3=2,n2>=2`，三角界给
`a1<999(X+99)/(100X-999)`。右侧随 `X` 递减，在 `X=100` 时为
`198801/9001<23`，故 `a1<=22`。再由 (SD-gap)，
`a2<6561*(22²+99²)/2<10^8`，故 `n2<=8`。

**第四行的无界归约。** 当 `n3=1,n2>=3`，同理
`a1<999(X+9)/(10X-999)`。在 `X>=1000` 上右侧递减且不超过
`1007991/9001<112`，故 `a1<=111`。由 (SD-gap)，
`a2<6561*(111²+9²)/2<10^8`，故 `n2<=8`。
其余两行只枚举已知的短分子，不截断第一分子的高度。

**精确整数二次重构。** 固定一行中的两个已知分子后，记未知分子为
`x`、其 word coefficient 为 `Cx`、其 sphere coefficient 为 `cx`，
并写 `alpha=Cx*x+K`、其余 sphere 平方和为 `S`。原方程恰为

```math
A x^2+B x+C=0,
\quad A=q^2 C_x^2-D^2 c_x^2,\quad
B=2q^2 C_xK,\quad C=q^2K^2-D^2S.
```

脚本用标准整数判别式 `B²-4AC` 穷尽所有正整数根，逐个检查实际
位数、既约性与原方程。`A=0` 时按 `B>0` 的线性方程处理，不跳过
退化情形。另一 reader 独立使用恒等式
`B²-4AC=4D²(q² cx² K²+A S)`；两种 reader 都使用整数平方根，
没有浮点容差，也不依赖模类或 norm 预筛。

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

两次运行均覆盖 **26,836,101** 个既约已知分子二次重构行，五行计数
依次为 `20,104,038 / 4,258,548 / 259,380 / 1,927,530 / 286,605`，
原解数均为 **0**。`n3>=2` 的前三行另由
[DD 专用证书](../RESEARCH.md#dd-model)（原始记录 SRC-0122）
独立核对。这一完整有限证书只关闭指定的一位分母子域；它没有给
多位分母统一上界，不能由此推出三个异常分支已关闭。


来源：`SRC-0199:564–647`。原文保全，当前论证以本节为准。

<a id="c11"></a>
### C11　固定后两分母的统一有效高度界

**状态：已严格完成。** 适用于全部三个异常分支和任意正既约分母。设
\(M=\max(m_1,m_2,m_3)\)；所有原解都满足 \(n_i\le6M+4\)。进一步，
只给定后两分母的位数，所有六块已经有显式位数界。

依赖：[C01](#c01)、[C02](#c02)、[C04](#c04)。

取 \(i\) 使 \(s_i=n_i-m_i\) 最大，另外两下标为 \(j,k\)。完整拼接的
整数位数分别为 \(n_1+n_2+n_3\) 和 \(m_1+m_2+m_3\)，故

```math
10^{s_1+s_2+s_3-1}<\frac{\alpha}{\beta}
=\mathcal R<\sqrt3\,10^{s_i+1}<10^{s_i+2}.
```

于是 \(s_j+s_k\le2\)，等价于 \(n_j+n_k\le m_j+m_k+2\)。特别地，
\(n_j,n_k\le m_j+m_k+1\)，且 \(r_j<10^{m_k+2}\)、
\(r_k<10^{m_j+2}\)。另一方面，在 C02 的整数球面上，
\(H-y_i\) 为正整数，所以

```math
q^2(r_j^2+r_k^2)=(H-y_i)(H+y_i)>2y_i=2q a_i/b_i.
```

因此

```math
 a_i<\frac{q b_i}{2}(r_j^2+r_k^2)<10^{6M+4},
```

其中 \(q\le b_1b_2b_3\)、\(q b_i<10^{4M}\)。这连同 \(j,k\) 的
位数界即得结论。全程只使用正整数 gap，无需对最大分子预设上界。

最后，C04 给 \(b_1\mid\operatorname{lcm}(b_2,b_3,b_2 10^{m_3}+b_3)\)。
设 \(S=m_2+m_3\)，则右侧小于 \(10^{2S}\)，因为 \(b_2b_3<10^S\)，
且 \(b_2 10^{m_3}+b_3\) 是 \(S\) 位整数。因此

```math
m_1\le 2(m_2+m_3),\qquad n_i\le12(m_2+m_3)+4\quad (i=1,2,3).
```

对任何指定的 \((m_2,m_3)\)，遍历后两分母、C04 的第一分母因子以及
上述有界分子，保留位数和逐块既约性，最后用 C02 的整数等式检验，
即得该子域全部原解。这里没有约束所有 \((m_2,m_3)\) 的范围。

来源：拼接位数比较与整数半径 gap 的联合推导。
