# 公共归约与全局必要条件

本文建立三块十进制拼接 Exact Lift 问题的基本归约与跨分支必要条件。正权平均将全部候选穷尽划分为 **A2**、**DD**、**A1** 三个异常分支；通过整数球面与拼接线性方程的联合恢复、完整素幂补因子整除、十进制高斯范数及模九障碍，所有后续分支均在同一精确参数体系上推进，且固定后两分母位数 $(m_2,m_3)$ 时存在一致的有效高度上界。

---

<a id="c01"></a>
### C01　原问题、carrier 与三个穷尽分支

**状态：已严格完成。** 对所有正既约整数块成立，将主目标归约为 A2、DD、A1 三个异常分支。

依赖：定义与正权平均。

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

<a id="c02"></a>
### C02　整数球面与逐坐标唯一恢复

**状态：已严格完成。** $q=\operatorname{lcm}(b_i)$，整数球面与原拼接式须同时成立。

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

<a id="c04"></a>
### C04　完整素幂 denominator complement

**状态：已严格完成。** 任意分母、位数及既约分子。

依赖：[C02](#c02)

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

<a id="c05"></a>
### C05　原 coefficient plane 的 norm 与二进分母条件

**状态：已严格完成。** 任意共同 content；D-norm 和正二进最大深度必要条件。

依赖：[C02](#c02)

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
例如全偶球面坐标不被模 \(4\) 排除。DD 的全奇分母另见 [DD 全奇分母规范排除](dd.md)。

若 `E2>=2`，模八还给出一个 denominator-only 必要条件：另外两块中
深度恰为 `E2-1` 的分母数量必须为偶数（零或二）。这些深度为正，
既约性使对应分子为奇数，故其 `yi²=4 mod8`；更浅分母的坐标平方
为零，最大深度坐标与 `H` 的奇平方都为一。因此单独一块相差一层
会给 `1=1+4 mod8`，矛盾。`E2=1` 时其他分子的奇偶自由，不能只数
分母。DD 对一位偶尾的完整应用见
[DD 一位偶尾闭域](dd.md)。

原 word equation 还给出一个更直接的接口：若 `b3` 为奇数，则完整
`beta=Q*10^m3+b3` 为奇数。假如 `E2>0`，上面的 sphere 条件使 `H`
为奇数，而 `q alpha` 为偶数，违反 `q alpha=H beta`。因此
```math
\boxed{b_3\text{ 奇}\Longrightarrow b_1,b_2,b_3\text{ 全奇}.}
```
这里仍不推断全奇分母下的 `H` 奇偶；它只排除奇尾分母与偶前缀分母
同时出现的无界状态。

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
这是一条原 sphere/word equation 的必然投影。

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
(D9) 相同；`(1,1,4) mod9` 则属于模九允许剩余类。

在 702 个至少含一个三进单位的模九系数类中，(D9-general) 排除 144 类；其余 558 类在原 sphere/plane 模九投影上存在允许点，留待分支级条件进一步筛除。

<a id="c06"></a>
### C06　模九无界排除及十进制幂分母推论

**状态：已严格完成。** 共同三进单位与一般 pair-sum 3/6 阻碍；允许类仍不是解。

依赖：[C05](#c05)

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
两条件在上述同剩余类假设下等价。因此违反 (D9) 的分母子域在任意分子与位数下为空；其余模九允许类或不同三进赋值情形转入对应分支处理。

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
球面与这条**固定权重**线性式均可在不改变权重的条件下同时除以 `3^t`。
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

同一模九过滤共检验 54 个三进单位且同模三符号的有序分母剩余类，其中 36 类在原球面与线性方程投影上均无允许点，其余 18 类保留至分支级论证。

<a id="c07"></a>
### C07　单位前缀与一位尾分母排除

**状态：已严格完成。** b1=b2=1，1≤b3≤9，全部正分子。

依赖：[C05](#c05)、[C04](#c04)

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
[dd.md](dd.md)。它不覆盖一般前缀分母，
也不把 DD、A2 或 A1 任何完整分支提升为已关闭。

<a id="c08"></a>
### C08　一位尾分母的 prefix 整除

**状态：已严格完成。** b3≤9；一般位数上 b3|10Q，unique-five-tail 的单位范围逐项保留。

依赖：[C04](#c04)

#### 一位第三分母的无界 prefix 整除

**状态：已严格完成（无界必要条件）。** 令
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
[DD canonical reader](dd.md#dd-06)。
它关闭违反该整除的全部无界前缀状态；通过整除者继续受原分子 word、球面、位数与既约性约束。

<a id="c09"></a>
### C09　后两分母一位有限子域（已关闭）

结合 [C04](#c04)、[C05](#c05)、[C08](#c08) 与 [C11](#c11) 的一致高度界，后两分母均为一位（$1\le b_2,b_3\le 9$，包含三位一体的全部一位分母）共产生 994 组初筛三元组，经 $b_3\mid 10Q$、二进、模九与模五过滤后剩 19 组，穷尽检验 3,804,494 个二次判别式行后确认零原解。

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
即得该子域全部原解。固定任意给定的 $(m_2,m_3)$ 后，该子域可在有限步内完全判定。
