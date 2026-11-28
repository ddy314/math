# DD 典型区间与共同尺度

[证明目录](../PROOF.md)

<a id="dd-b01"></a>
### DD-B01　corrected Schmidt、quantitative defect 与 one-channel 基线

**状态：已严格完成。** 经典 Subspace Theorem 下的非有效序列结论；canonical neighborhood 的参数和预算在此统一。

依赖：[DD-01](dd-model.md#dd-01)

<a id="dd-b01-detail-src-0135-23-1"></a>
#### corrected high-funnel 5-adic data

记

```math
B_5=v_5(b_3),\qquad
E_5=\max_i v_5(b_i),
```
```math
q_5=v_5(Q),\quad g_5=v_5(G),\quad n_5=v_5(\mathcal N_{12}),
```
```math
k_5=v_5(\kappa).
```

canonical high funnel 有

```math
5\mid b_3,\qquad k_5>g_5,
```

以及 exact resonance / tail weight

```math
\boxed{3k_5=2m+2q_5+g_5+n_5,}
\tag{1.1}
```

```math
\boxed{k_5=m+q_5+g_5-B_5.}
\tag{1.2}
```

因此

```math
\boxed{3B_5=m+q_5+2g_5-n_5.}
\tag{1.3}
```

对任何试图保持 slope `>6` 的无界 high-funnel sequence，旧的独立 lemma
`B_5>=m => n<6S+O(1)` 已经排除 `B_5>=m`；所以只需研究 eventually

```math
\boxed{B_5<m.}
\tag{1.4}
```

令

```math
\delta_5:=E_5-B_5\ge0.
```

`dd-discriminant-root-dependency-audit-2026-08-22.md` 已严格恢复

```math
\boxed{v_5(a)=v_5(\Xi)=q_5+\delta_5,}
\tag{1.5}
```

以及

```math
\boxed{v_5(H_{\rm sph}-y_3)
=m+q_5+E_5-2B_5.}
\tag{1.6}
```

定义 S-unit exponent

```math
\boxed{T:=k_5-g_5.}
```

由 `(1.2)`：

```math
\boxed{T=m+q_5-B_5.}
\tag{1.7}
```

所以 `(1.6)` 精确改写为

```math
\boxed{v_5(H_{\rm sph}-y_3)=T+\delta_5.}
\tag{Gap5-corrected}
```

---

<a id="dd-b01-detail-src-0135-23-2"></a>
#### denominator-max deficit 在 `gap * overlap` 中精确消失

canonical `t_2=1` phase写

```math
G=\gamma V,
\qquad (V,10)=1.
```

因此

```math
v_5(\gamma)=g_5.
```

同时

```math
c_3:=q_{\rm lcm}/b_3
```
满足

```math
v_5(c_3)=E_5-B_5=\delta_5.
```

exact overlap normalization给

```math
\widehat g:=\frac{g_*}{V}=\frac\gamma{c_3}\in\mathbf Z_{>0}.
```

所以

```math
\boxed{v_5(\widehat g)=g_5-\delta_5.}
\tag{2.1}
```

与 `(Gap5-corrected)` 相加：

```math
\boxed{
v_5\bigl((H_{\rm sph}-y_3)\widehat g\bigr)
=T+g_5.}
\tag{Five-cancel}
```

这一步很关键：`b_3` 是否为 5-adic maximum 完全不再需要分类。
若 prefix max 高出 `delta_5`，sphere gap恰多 `delta_5`，normalized overlap恰少
`delta_5`；二者乘积的实际 small-factor 5-depth不变。

---

<a id="dd-b01-detail-src-0135-23-3"></a>
#### corrected universal `F_-` lower

exact S-unit factorization为

```math
\boxed{
F_-
=2^{H+1}Z\,(H_{\rm sph}-y_3)\widehat g,
}
\tag{3.1}
```

其中 `Z` 为 10-unit。

canonical funnel 中 `b_3` 是二进 unique maximum，所以

```math
v_2(c_3)=0,
\qquad
v_2(\widehat g)=v_2(\gamma)=:\mathfrak g.
```

sphere gap 的 2-depth非负，因此从 `(3.1)` 安全得到（忽略绝对 `O(1)`）

```math
\log_{10}F_-
\ge
H\log_{10}2
+\mathfrak g\log_{10}2
+(T+g_5)\log_{10}5
+\log_{10}Z
-O(1).
\tag{3.2}
```

令

```math
a:=\log_{10}2,\qquad b:=\log_{10}5=1-a,
```

并记 normalized rough overlap

```math
R:=\frac{\log_{10}\gamma_0}{S},
\qquad
\gamma=2^{\mathfrak g}5^{g_5}\gamma_0.
```

S-unit pinning

```math
\kappa+2G=2\gamma2^HZ
```

与 `log10(kappa+2G)=2S+O(1)` 给

```math
a\frac HS+
rac{\log_{10}Z}{S}
=2-aG_2-bG_5-R+o(1),
\tag{3.3}
```

其中

```math
G_2=\mathfrak g/S,\qquad G_5=g_5/S.
```

把 `(3.3)` 代入 `(3.2)`，`G_2,G_5` 精确抵消：

```math
\boxed{
\frac{\log_{10}F_-}{S}
\ge
2+b\frac TS-R-o(1).
}
\tag{Fminus-corrected-lower}

```
这是替代旧 `Final-5` 分支 smooth lower 的统一 high-funnel inequality。

---

<a id="dd-b01-detail-src-0135-23-4"></a>
#### 与 Archimedean upper 联立

`high-funnel-defect-optimization.md` 的 d-dominant small-factor upper不依赖
5-adic dichotomy：

```math
\boxed{
\log_{10}F_-<4S+2m-n+O(1).}
\tag{4.1}
```

沿任意实现 limsup 的 subsequence，记

```math
\mathcal N:=\limsup\frac nS,
\quad
M:=m/S,
\quad Q_5:=q_5/S,
\quad G_5:=g_5/S,
\quad N_5:=n_5/S.
```

由 `(1.1)`：

```math
\boxed{
\frac TS
=\frac{2M+2Q_5-2G_5+N_5}{3}.}
\tag{4.2}
```

`(Fminus-corrected-lower)` 与 `(4.1)` 因而给

```math
\boxed{
\begin{aligned}
\mathcal N
\le{}&2
+\frac{2(2+a)}3M
-\frac{2b}{3}Q_5
+\frac{2b}{3}G_5\\
&-\frac b3N_5+R.
\end{aligned}}
\tag{Corrected-stability}

```
---

<a id="dd-b01-detail-src-0135-23-5"></a>
#### stronger Schmidt budget 可独立恢复

令

```math
Q_2=\mathfrak q/S,\qquad N_2=\mathfrak n/S.
```

canonical `t_2=1` phase有

```math
\kappa=2\gamma5^TU,
\qquad
\kappa+2G=2\gamma2^HZ,
```

以及 fixed-target Schmidt

```math
\log_{10}U+\log_{10}Z\ge S-o(S).
```

2-resonance给

```math
H/S=2M+2Q_2+N_2-2G_2+o(1).
```

直接消去 `U,Z,H,G_2`，得到无需 `Final-5-lock` 的安全 budget：

```math
\boxed{
A M
+2aQ_2+aN_2
+\frac b3(2Q_5+4G_5+N_5)
+2R
\le3,
}
\tag{Schmidt-safe}
```

其中

```math
\boxed{A:=\frac{2(1+2a)}3.}
```

后续只需丢掉非负 `Q_2,N_2`，得到

```math
\boxed{
A M
+\frac b3(2Q_5+4G_5+N_5)
+2R
\le3.
}
\tag{5.1}

```
---

<a id="dd-b01-detail-src-0135-23-6"></a>
#### 闭式 dual：恢复 `6.308883...`

`Corrected-stability` 的 `M` coefficient为

```math
\frac{2(2+a)}3.
```

取

```math
\boxed{
\lambda:=\frac{2+a}{1+2a}.}
\tag{6.1}
```

则

```math
\lambda A=\frac{2(2+a)}3.
```

将 `(5.1)` 乘 `lambda`：

- `M` coefficient与 `Corrected-stability` 正好相等；
- `Q_5,N_5` 在目标中本来就是非正 coefficient；
- 对 `G_5`，
```math
  \lambda\frac{4b}{3}>\frac{2b}{3};
```
- 对 `R`，
```math
  2\lambda>1.
```

所有 variables均非负，因此

```math
\boxed{
\mathcal N
\le2+3\lambda.}
\tag{6.2}

```
即

```math
\boxed{
\mathcal N
\le
2+3\frac{2+a}{1+2a}
=\frac{8+7a}{1+2a}.}
\tag{Corrected-6308}

```
数值为

```math
\boxed{
\frac{8+7\log_{10}2}{1+2\log_{10}2}
=6.308883577618031\ldots.}
```

所以原 canonical high-funnel 的 Schmidt frontier常数在纠错后仍被恢复，
但证明不再经过任何 fake 5-adic valuation mismatch。

---

<a id="dd-b01-detail-src-0135-23-7"></a>
#### equality rigidity

上述 dual 中：

- `G_5` coefficient有严格正 slack；
- `R` coefficient有严格正 slack；
- `Q_5,N_5` 在 `Corrected-stability` 中为负，而 Schmidt combination中为非负。

因此若存在 sequence逼近 `(Corrected-6308)`，必须有

```math
\boxed{Q_5,G_5,N_5,R\to0.}
\tag{7.1}
```

而 `(5.1)` 必须饱和，所以

```math
A M\to3.
```

即

```math
\boxed{
M\to\frac3A
=\frac{9}{2(1+2a)}
=2.808883577618031\ldots.}
\tag{7.2}
```

这正是旧 `6.308883...` equality frontier 的 tail ratio。

由 `Corrected-stability` equality再恢复

```math
\boxed{
d/S\to7/2.}
```

其余 `U,Z,T,H` 比例可继续由 canonical S-unit pinning恢复为 `core.md` 已记录的旧 terminal ratios。

因此 corrected proof picture 是：

```math
\boxed{
\text{`6.308883...` frontier 仍是唯一 equality geometry，}
\text{但目前没有正确的 5-adic argument 将它排除。}}
```

---


<a id="dd-b01-detail-src-0134-10-1"></a>
#### 记号

令

```math
a:=\log_{10}2,
\qquad
b:=1-a=\log_{10}5,
```

```math
A:=\frac{2(1+2a)}3,
\qquad
\lambda:=\frac{2+a}{1+2a}.
```

则

```math
\lambda A=\frac{2(2+a)}3.
```

corrected frontier constant 为

```math
\boxed{
c_*:=2+3\lambda
=\frac{8+7a}{1+2a}
=6.308883577618031\ldots.}
\tag{1.1}
```

沿任意 high-funnel subsequence，使用 normalized variables

```math
\mathcal N:=\frac nS,
\quad M:=\frac mS,
\quad Q_2,N_2,Q_5,G_5,N_5,R\ge0.
```

<a id="dd-b01-detail-src-0134-10-2"></a>
#### 两个 corrected 输入

`dd-corrected-high-funnel-schmidt-2026-08-22.md` 给出 stability：

```math
\boxed{
\mathcal N
\le
2+\frac{2(2+a)}3M
-\frac{2b}{3}Q_5
+\frac{2b}{3}G_5
-\frac b3N_5
+R+o(1).
}
\tag{2.1}
```

以及 safe Schmidt budget：

```math
\boxed{
AM+2aQ_2+aN_2
+\frac b3(2Q_5+4G_5+N_5)
+2R
\le3+o(1).
}
\tag{2.2}
```

定义 normalized Schmidt slack

```math
\boxed{
\sigma_S
:=
3-\left[
AM+2aQ_2+aN_2
+\frac b3(2Q_5+4G_5+N_5)
+2R
\right].
}
\tag{2.3}
```

在渐近意义下 `sigma_S>=-o(1)`；若把 `(2.2)` 的 `o(1)` 吸收进 slack，则可取非负版本。

<a id="dd-b01-detail-src-0134-10-3"></a>
#### 直接消去 `M`

由 `(2.3)`：

```math
3\lambda-\lambda AM
=
\lambda\sigma_S
+2a\lambda Q_2+a\lambda N_2
+\frac{2b\lambda}{3}Q_5
+\frac{4b\lambda}{3}G_5
+\frac{b\lambda}{3}N_5
+2\lambda R.
\tag{3.1}
```

而

```math
\lambda A=\frac{2(2+a)}3.
```

从 `(2.1)`：

```math
\begin{aligned}
c_*-\mathcal N
\ge{}&
3\lambda-\lambda AM
+\frac{2b}{3}Q_5
-\frac{2b}{3}G_5
+\frac b3N_5-R-o(1).
\end{aligned}
```

代入 `(3.1)` 得到：

```math
\boxed{
\begin{aligned}
c_*-\mathcal N
\ge{}&
\lambda\sigma_S
+2a\lambda Q_2
+a\lambda N_2\\
&+\frac{2b(\lambda+1)}3Q_5
+\frac{2b(2\lambda-1)}3G_5\\
&+\frac{b(\lambda+1)}3N_5
+(2\lambda-1)R
-o(1).
\end{aligned}}
\tag{Quantitative-defect}
```

所有显示 coefficient 都严格为正。

<a id="dd-b01-detail-src-0134-10-4"></a>
#### 数值 coefficient

```math
\lambda=1.436294525872677\ldots,
```

因此 `(Quantitative-defect)` 中：

```math
\boxed{
\begin{array}{c|c}
\text{defect}&\text{coefficient}\\ \hline
Q_2&0.864735469791304\ldots\\
N_2&0.432367734895652\ldots\\
Q_5&1.135264530208696\ldots\\
G_5&0.872589051745354\ldots\\
N_5&0.567632265104348\ldots\\
R&1.872589051745354\ldots\\
\sigma_S&1.436294525872677\ldots
\end{array}}
\tag{4.1}
```

<a id="dd-b01-detail-src-0134-10-5"></a>
#### `epsilon`-neighborhood rigidity

若某一 subsequence 满足

```math
\mathcal N\ge c_*-\varepsilon+o(1),
```

则由 `(Quantitative-defect)`，逐项有

```math
Q_2\le\frac{\varepsilon}{0.864735469791\ldots}+o(1),
```

```math
N_2\le\frac{\varepsilon}{0.432367734896\ldots}+o(1),
```

```math
Q_5\le\frac{\varepsilon}{1.135264530209\ldots}+o(1),
```

```math
G_5\le\frac{\varepsilon}{0.872589051745\ldots}+o(1),
```

```math
N_5\le\frac{\varepsilon}{0.567632265104\ldots}+o(1),
```

```math
R\le\frac{\varepsilon}{1.872589051745\ldots}+o(1),
```

并且 Schmidt budget slack 本身也只有

```math
\sigma_S\le\frac{\varepsilon}{1.436294525873\ldots}+o(1).
```

因此 corrected terminal geometry 不只是 equality-ray rigidity；它有显式线性 stability：

```math
\boxed{
\mathcal N\to c_*
\Longrightarrow
Q_2,N_2,Q_5,G_5,N_5,R,\sigma_S\to0
}
```

且收敛速度由 `c_*-mathcal N` 线性控制。


<a id="dd-b01-detail-src-0152-11-1"></a>
#### 记号

令

```math
a:=\log_{10}2,
\qquad b:=1-a,
\qquad
\lambda:=\frac{2+a}{1+2a},
```

```math
c_*:=2+3\lambda
=6.308883577618031\ldots.
```

沿 corrected canonical high-funnel sequence 写

```math
\mathcal N:=\frac nS,
\qquad
M:=\frac mS,
\qquad
\delta:=c_*-\mathcal N\ge0.
```

前两 prefix surplus 为

```math
s_i=n_i-m_i,
\qquad
s:=s_1+s_2,
\qquad
D_s:=|s_1-s_2|.
```

因此恒有

```math
\boxed{s+D_s=2\max(s_1,s_2).}
\tag{1.1}
```

在 d-dominant sector，surplus simplex 给

```math
\boxed{s_1+s_2=s\le2.}
\tag{1.2}
```

<a id="dd-b01-detail-src-0152-11-2"></a>
#### small-factor upper 与 corrected lower 联立

旧 d-dominant Archimedean upper 本身不依赖已撤销的 unified/gap discriminant-root identification：

```math
F_-<2\cdot10^{\,2S+s+D_s+2m-n+O(1)}.
```

归一化：

```math
\frac{\log_{10}F_-}{S}
\le
2+\frac{s+D_s}{S}+2M-\mathcal N+o(1).
\tag{2.1}
```

corrected exact-small-factor lower 为

```math
\frac{\log_{10}F_-}{S}
\ge
2+b\frac TS-R-o(1).
\tag{2.2}
```

所以

```math
\boxed{
\frac{s+D_s}{S}
\ge
\mathcal N-2M+b\frac TS-R-o(1).
}
\tag{2.3}
```

corrected 5-resonance 给

```math
\frac TS
=
\frac{2M+2Q_5-2G_5+N_5}{3}.
\tag{2.4}
```

令

```math
M_*:=2.808883577618031\ldots,
\qquad
\mu:=M_*-M.
```

由 `dd-corrected-terminal-neighborhood-geometry-2026-08-22.md`：

```math
0\le\mu\le\delta+o(1).
\tag{2.5}
```

又因为 terminal constants 满足

```math
c_*-2M_*+\frac{2b}{3}M_*=2,
\tag{2.6}
```

将 `(2.4)--(2.6)` 代入 `(2.3)`：

```math
\begin{aligned}
\frac{s+D_s}{S}
\ge{}&2-\delta
+\left(2-\frac{2b}{3}\right)\mu
+\frac{2b}{3}Q_5
-\frac{2b}{3}G_5
+\frac b3N_5
-R-o(1).
\end{aligned}
\tag{2.7}
```

其中 `mu,Q_5,N_5` 三项均非负，可安全丢掉：

```math
\frac{s+D_s}{S}
\ge
2-\delta-\frac{2b}{3}G_5-R-o(1).
\tag{2.8}
```

<a id="dd-b01-detail-src-0152-11-3"></a>
#### `G_5` 与 `R` 共用同一份 slope-defect budget

quantitative defect inequality 中

```math
\delta
\ge
c_GG_5+c_RR-o(1),
```

其中

```math
c_G=\frac{2b(2\lambda-1)}3,
\qquad
c_R=2\lambda-1.
```

注意两个坏方向的 cost/defect ratio 完全相同：

```math
\frac{(2b/3)}{c_G}
=
\frac1{c_R}
=
\frac1{2\lambda-1}.
```

所以不能分别给 `G_5,R` 各花一整份 `delta`；联合最优化直接给

```math
\boxed{
\frac{2b}{3}G_5+R
\le
\frac{\delta}{2\lambda-1}+o(1).
}
\tag{3.1}
```

代回 `(2.8)`：

```math
\boxed{
2-\frac{s+D_s}{S}
\le
\left(1+\frac1{2\lambda-1}\right)\delta+o(1).
}
\tag{Digit-defect}
```

数值上

```math
2\lambda-1
=1.872589051745354\ldots,
```

```math
\boxed{
1+\frac1{2\lambda-1}
=1.534019997109321\ldots.
}
\tag{3.2}
```

这改进了逐 defect 分别粗估得到的更差常数。

<a id="dd-b01-detail-src-0152-11-4"></a>
#### surplus polarization

定义

```math
\boxed{
\kappa_{\rm dig}
:=\frac12\left(1+\frac1{2\lambda-1}\right)
=0.767009998554660\ldots.
}
\tag{4.1}
```

由 `(1.1)` 与 `(Digit-defect)`：

```math
\boxed{
\frac{\max(s_1,s_2)}S
\ge
1-\kappa_{\rm dig}\delta-o(1).
}
\tag{4.2}
```

交换前两块后可设

```math
s_1=\max(s_1,s_2).
```

则

```math
\boxed{
s_1\ge(1-\kappa_{\rm dig}\delta)S-o(S).}
\tag{4.3}
```

由 `s_1+s_2<=2`：

```math
\boxed{
s_2\le-(1-\kappa_{\rm dig}\delta)S+O(1)+o(S).}
\tag{4.4}
```

<a id="dd-b01-detail-src-0152-11-5"></a>
#### block-length polarization

使用

```math
m_1+m_2=S,
\qquad
n_i=m_i+s_i\ge1.
```

由 `n_2>=1` 与 `(4.4)`：

```math
m_2\ge1-s_2
\ge(1-\kappa_{\rm dig}\delta)S-o(S).
```

故

```math
\boxed{
m_1\le\kappa_{\rm dig}\delta S+o(S),}
\tag{5.1}
```

```math
\boxed{
m_2\ge(1-\kappa_{\rm dig}\delta)S-o(S).}
\tag{5.2}
```

同时 `n_1=m_1+s_1>=s_1` 给

```math
\boxed{
n_1\ge(1-\kappa_{\rm dig}\delta)S-o(S).}
\tag{5.3}
```

而

```math
n_1+n_2=S+s_1+s_2\le S+2
```

所以

```math
\boxed{
n_2\le\kappa_{\rm dig}\delta S+o(S).}
\tag{5.4}
```

因此交换前两块后，统一得到

```math
\boxed{
\begin{aligned}
&m_1,n_2\le0.767009998555\,\delta S+o(S),\\
&m_2,n_1\ge(1-0.767009998555\,\delta)S-o(S).
\end{aligned}}
\tag{Quantitative-prefix-polarization}
```

当 `delta->0` 时恢复旧 equality terminal shape

```math
(m_1,m_2;n_1,n_2)
=(o(S),S-o(S);S-o(S),o(S))
```

（允许交换 prefix labels）。

<a id="dd-b01-detail-src-0152-11-6"></a>
#### 数值含义

例如若

```math
\frac nS\ge c_*-0.01,
```

则渐近上两个短 prefix blocks 的长度比例至多约为

```math
0.00767010,
```

而两个长块至少占

```math
0.99232990
```

的 `S` 尺度。

所以 digit polarization 对 slope defect 是线性稳定的，并且常数小于 `0.77`。


<a id="dd-b01-detail-src-0155-11-1"></a>
#### general moving-core decomposition

一般 DD reduced-tail moving odd core有 exact decomposition

```math
\boxed{V=v_1v_2,}
\tag{1.1}
```

其中：

- `v_1` 对应 pair-max `(b_1,b_3)`；
- `v_2` 对应 pair-max `(b_2,b_3)`；
- canonical denominator normal form给 `v_1|b_1`, `v_2|b_2`。

在 canonical S-unit phase中

```math
G=\gamma V,
\qquad G=b_1b_2,
\qquad (V,10)=1.
\tag{1.2}
```

交换前两 prefix labels后，quantitative digit polarization取长 denominator为 `b_2`。

<a id="dd-b01-detail-src-0155-11-2"></a>
#### 小 channel 的定量 upper

上一文件证明过程中有

```math
\frac{m_1}{S}
\le
\frac\delta2+\frac b3G_5+\frac R2+o(1),
\tag{2.1}
```

其中

```math
a=\log_{10}2,
\qquad b=1-a,
\qquad
\lambda=\frac{2+a}{1+2a}.
```

由 `v_1|b_1` 与 `b_1<10^{m_1}`：

```math
\frac{\log_{10}v_1}{S}
\le
\frac\delta2+\frac b3G_5+\frac R2+o(1).
```

quantitative defect中

```math
c_{G_5}=\frac{2b(2\lambda-1)}3,
\qquad
c_R=2\lambda-1.
```

两个 cost ratio相同：

```math
\frac{b/3}{c_{G_5}}
=
\frac{1/2}{c_R}
=
\frac1{2(2\lambda-1)}.
```

故

```math
\boxed{
\frac{\log_{10}v_1}{S}
\le
\left(\frac12+\frac1{2(2\lambda-1)}\right)\delta+o(1).
}
```

利用 `1/(2lambda-1)=(1+2a)/3`：

```math
\boxed{
\frac{\log_{10}v_1}{S}
\le
\frac{2+a}{3}\,\delta+o(1)
=0.767009998554660\ldots\,\delta+o(1).
}
\tag{Small-channel}
```

这与短 digit-block constant恰好相同。

<a id="dd-b01-detail-src-0155-11-3"></a>
#### `gamma` height 的显式 upper

写

```math
\gamma=2^{\mathfrak g}5^{g_5}\gamma_0,
\qquad
\Gamma:=\frac{\log_{10}\gamma}{S}=aG_2+bG_5+R.
```

`dd-corrected-terminal-two-adic-uz-neighborhood-2026-08-22.md` 中更精确的中间式为

```math
aG_2
\le
\frac\delta2+aQ_2+\frac b3G_5+\frac R2+o(1).
```

所以

```math
\Gamma
\le
\frac\delta2
+aQ_2
+\frac{4b}{3}G_5
+\frac{3R}{2}
+o(1).
\tag{3.1}
```

后三项共用 quantitative-defect budget。其 cost ratios为

```math
\frac{a}{c_{Q_2}}=\frac1{2\lambda},
```

```math
\frac{4b/3}{c_{G_5}}=\frac2{2\lambda-1},
```

```math
\frac{3/2}{c_R}=\frac{3}{2(2\lambda-1)}.
```

最大值为中间项，因此

```math
\boxed{
\Gamma
\le
\left(\frac12+\frac2{2\lambda-1}\right)\delta+o(1).
}
\tag{Gamma-window}
```

即

```math
\boxed{
\frac{\log_{10}\gamma}{S}
\le
1.568039994218642\ldots\,\delta+o(1).
}
\tag{3.2}
```

<a id="dd-b01-detail-src-0155-11-4"></a>
#### `V` 仍保持 near-`S` height

因为 `b_i` 分别是 `m_i` 位正整数：

```math
10^{m_i-1}\le b_i<10^{m_i}.
```

所以

```math
10^{S-2}\le G=b_1b_2<10^S,
```

即

```math
\frac{\log_{10}G}{S}=1+o(1).
```

由 `G=gamma V` 与 `(Gamma-window)`：

```math
\boxed{
1-\left(\frac12+\frac2{2\lambda-1}\right)\delta-o(1)
\le
\frac{\log_{10}V}{S}
\le1+o(1).
}
\tag{V-window}
```

数值 lower coefficient为 `1.568039994218642...`。

<a id="dd-b01-detail-src-0155-11-5"></a>
#### 大 one-channel core

由 `V=v_1v_2`：

```math
\frac{\log v_2}{S}
=
\frac{\log V}{S}-\frac{\log v_1}{S}.
```

使用 `(Small-channel)` 与 `(V-window)`：

```math
\boxed{
\frac{\log_{10}v_2}{S}
\ge
1-C_{\rm one}\delta-o(1),
}
\tag{5.1}
```

其中

```math
\begin{aligned}
C_{\rm one}
&=
\left(\frac12+\frac2{2\lambda-1}\right)
+\left(\frac12+\frac1{2(2\lambda-1)}\right)\\
&=1+\frac{5}{2(2\lambda-1)}.
\end{aligned}
```

利用 `1/(2lambda-1)=(1+2a)/3`：

```math
\boxed{
C_{\rm one}
=1+\frac{5(1+2a)}6
=2.335049992773302\ldots.
}
\tag{5.2}
```

所以

```math
\boxed{
\frac{\log_{10}v_2}{S}
\ge
1-2.335049992773302\,\delta-o(1).
}
\tag{Quantitative-one-channel}
```

当 `delta->0` 时恢复 equality frontier 的 `log v_2=S+o(S)`。

<a id="dd-b01-detail-src-0155-11-6"></a>
#### Gaussian orientation continuation

对 `v_2` 的 odd moving primes，general denominator prime graph与integer sphere仍给：

```math
p\equiv1\pmod4,
```

并在 `(b_2,b_3)` pair-max channel产生 square-depth Gaussian contact。删去只含 bounded/exceptional coefficient overlap的部分后，可选择 oriented Gaussian integer `Pi_delta` 使

```math
\boxed{
N(\Pi_\delta)=v_2,
\qquad
\Pi_\delta^2\mid y_2+i y_3.
}
\tag{6.1}
```

因此 corrected terminal neighborhood中仍存在一个 norm height至少

```math
(1-2.335049992774\delta)S-o(S)
```

的单一 moving Gaussian channel；另一 channel只有 `0.767010 delta S+o(S)` 高度。

<a id="dd-b01-detail-src-0155-11-7"></a>
#### 对 `b_2` 的 consequence

由 `v_2|b_2` 与 `b_2<10^{m_2}`：

```math
\log(b_2/v_2)
\le
m_2-\log v_2+O(1)
\le
C_{\rm one}\delta S+o(S),
```

故按 logarithmic height：

```math
\boxed{
b_2=v_2\cdot10^{O(\delta S)+o(S)}.}
\tag{7.1}
```

这就是 equality statement `b_2=C_L*10^{o(S)}` 的 quantitative neighborhood版本。


来源：`SRC-0135:23–476`；`SRC-0134:10–226`；`SRC-0152:11–362`；`SRC-0155:11–313`。原文保全，当前论证以本节为准。

<a id="dd-b02"></a>
### DD-B02　actual small factor、source split 与共同尺度

**状态：已严格完成。** gcd-normal 身份和 corrected hard sheet 的明确假设；chosen orientation 不删除。

依赖：[DD-B01](#dd-b01)

核对：`dd-gap-reconstruction`

<a id="dd-b02-detail-src-0190-525-1"></a>
#### gcd-normal form

写

```math
\boxed{
\kappa=\gamma u,\qquad
G=\gamma v,\qquad
(u,v)=1.
}
\tag{1.1}

```
再令

```math
\boxed{
d_0=(u,Q),}
\qquad
\boxed{u=d_0r,\qquad Q=d_0q,}
\tag{1.2}

```
则

```math
\boxed{(r,q)=1,\qquad r\mid10^m.}
\tag{1.3}

`core.md` 的 tail recovery为

```
```math
\boxed{b_3=vt,\qquad ut=10^mQ.}
\tag{1.4}

```
---

<a id="dd-b02-detail-src-0190-525-2"></a>
#### tail normalization 精确等于 reduced pair

把 `(1.2)` 代入 `(1.4)`：

```math
d_0rt=10^md_0q.
```

约去 `d_0`：

```math
\boxed{rt=10^mq.}
\tag{2.1}

```
由 `(r,q)=1` 与 `r|10^m`：

```math
\boxed{
t=\frac{10^m}{r}q.}
\tag{2.2}

```
又 `(u,v)=1` 且 `r|u`，所以

```math
(r,v)=1.
```

因此

```math
\begin{aligned}
\omega
&=(10^m,b_3)\\
&=\left(10^m,
 v\frac{10^m}{r}q\right)\\
&=\frac{10^m}{r}(r,vq)\\
&=\frac{10^m}{r}.
\end{aligned}
```

故 DD tail normalization

```math
L=10^m/\omega,\qquad\tau=b_3/\omega
```

精确化为

```math
\boxed{L=r,\qquad\tau=vq.}
\tag{Tail-general}

```
此外 `(u,v)=1` 还给 `(d_0,v)=1`。于是

```math
\eta=(Q,\tau)
=(d_0q,vq)
=q(d_0,v)
=\boxed q.
\tag{2.3}

```
所以 overlap parameterization 中的 `eta` 正是 gcd-normal reduced source factor `q`。

---

<a id="dd-b02-detail-src-0190-525-3"></a>
#### reduced source factor整除 decimal determinant

DD determinant为

```math
\boxed{E=b_3A_{12}10^d-a_3Q.}
\tag{3.1}

```
由 `(Tail-general)`：

```math
b_3=\omega vq,\qquad Q=d_0q.
```

两项都含 `q`，故

```math
\boxed{q\mid E.}
\tag{3.2}

```
定义

```math
\boxed{E_0:=E/q\in\mathbf Z_{>0}.}
\tag{3.3}

```
---

<a id="dd-b02-detail-src-0190-525-4"></a>
#### universal identity 的 exact cancellation

通用恒等式为

```math
\boxed{
F_-Q(\kappa+G)=E\kappa(\kappa+2G).
}
\tag{4.1}

```
代入

```math
Q=d_0q,
\quad
\kappa=\gamma u,
\quad
G=\gamma v,
\quad
u=d_0r,
\quad
E=qE_0:
```

```math
F_-d_0q\,\gamma(u+v)
=qE_0\,\gamma d_0r\,\gamma(u+2v).
```

约去 `d_0 q gamma`：

```math
\boxed{
F_-(u+v)=E_0\gamma r(u+2v).
}
\tag{4.2}

```
因为 `(u,v)=1`：

```math
(u+v,r)=1
```

（`r|u`），并且

```math
(u+v,u+2v)=(u+v,v)=1.
```

所以

```math
\boxed{(u+v,r(u+2v))=1.}
\tag{4.3}

```
由 `(4.2)`：

```math
\boxed{u+v\mid E_0\gamma.}
\tag{4.4}

```
定义

```math
\boxed{
R:=\frac{E_0\gamma}{u+v}\in\mathbf Z_{>0}.
}
\tag{4.5}

```
则

```math
\boxed{F_-=r(u+2v)R.}
\tag{4.6}

```
---

<a id="dd-b02-detail-src-0190-525-5"></a>
#### 与 §35 exact factorization 对齐

`core.md` §35 已有

```math
\boxed{
F_-=a\,g_*
\frac{L(LQ+2\tau)}{\tau}.
}
\tag{5.1}

```
使用

```math
L=r,\qquad Q=d_0q,\qquad\tau=vq,
```

有

```math
LQ+2\tau
=rd_0q+2vq
=q(u+2v).
```

故

```math
\begin{aligned}
F_-
&=a g_*
\frac{r\,q(u+2v)}{vq}\\
&=\boxed{
a\frac{g_*}{v}\,r(u+2v).
}
\end{aligned}
\tag{5.2}

```
比较 `(4.6)` 与 `(5.2)`：

```math
\boxed{
R=a\frac{g_*}{v}.}
\tag{R-general}

§37 overlap 参数化本来就给

```
```math
g_*=vc\lambda r_*,
```

所以

```math
R=ac\lambda r_*
```

确为正整数。

最终 universal normalization：

```math
\boxed{
F_-=r(u+2v)
\;a\frac{g_*}{v}.
}
\tag{Exact-Fminus-general}

```
---


<a id="dd-b02-detail-src-0133-31-1"></a>
#### local notation

固定
```math
p^x\Vert X_Q,
\qquad p\nmid10.
```
写
```math
E=v_p(b_1)=v_p(b_2),
\qquad
j=v_p(b_3),
\qquad
M:=\max(E,j),
```
```math
c=v_p(C_Q),
\qquad
t=v_p(C)=v_p(A_{12}),
```
```math
n_0=v_p(N_0),
\qquad
r=(j-E)_+,
\qquad
\alpha=v_p(a).
```

`tail-rough-cq-excess` 已严格证明
```math
\boxed{
x=\max(c-j-\min(E,j),0).}
\tag{1.1}
```
本文只讨论 `x>0`。

---

<a id="dd-b02-detail-src-0133-31-2"></a>
#### 无需 transfer theorem 的五层定义

定义 remainder sequence：
```math
x_0:=x,
```
```math
\boxed{e_B:=\min(x_0,t),\qquad x_1:=x_0-e_B,}
\tag{2.1}
```
```math
\boxed{e_a:=\min(x_1,\alpha),\qquad x_2:=x_1-e_a,}
\tag{2.2}
```
```math
\boxed{e_N:=\min(x_2,n_0),\qquad x_3:=x_2-e_N,}
\tag{2.3}
```
```math
\boxed{e_3:=\min(x_3,r),\qquad h:=x_3-e_3.}
\tag{2.4}

```
于是完全由定义得到
```math
\boxed{x=e_B+e_a+e_N+e_3+h.}
\tag{Corrected-local-split}

```
没有使用 `General-transfer-local`，也没有假设 `h=0`。

逐 prime 聚合定义
```math
X_B:=\prod p^{e_B},
\quad
X_a:=\prod p^{e_a},
\quad
X_N:=\prod p^{e_N},
\quad
X_3:=\prod p^{e_3},
\quad
X_H:=\prod p^h.
```
因此全局严格有
```math
\boxed{
X_Q=X_BX_aX_NX_3X_H.
}
\tag{Corrected-global-split}

```
---

<a id="dd-b02-detail-src-0133-31-3"></a>
#### 前四层都有真实 reader

<a id="dd-b02-detail-src-0133-31-4"></a>
#### bottom

因为 `e_B<=t` 且 `p^x|C_Q|Q`，
```math
p^{e_B}\mid(A_{12},Q).
```
所以
```math
\boxed{X_B\mid C_{12}:=(A_{12},Q).}
\tag{3.1}

```
已有 exact bottom charge 对任意该因子成立：
```math
\boxed{X_BG<F_-.}
\tag{Bottom-charge-corrected}

<a id="dd-b02-detail-src-0133-31-5"></a>
```
#### gap

由定义 `e_a<=alpha=v_p(a)`：
```math
\boxed{X_a\mid a.}
\tag{3.2}
```
而 existing gap factorization 给
```math
\boxed{X_aQ<F_-.}
\tag{Gap-charge-corrected}

<a id="dd-b02-detail-src-0133-31-6"></a>
```
#### prefix norm

直接由 `e_N<=n_0`：
```math
\boxed{X_N\mid\operatorname{core}_{10}(N_0).}
\tag{3.3}

<a id="dd-b02-detail-src-0133-31-7"></a>
```
#### third denominator

由 `e_3<=r=v_p(R_3^{\rm den})`：
```math
\boxed{X_3\mid\operatorname{core}_{10}(R_3^{\rm den}).}
\tag{3.4}

`R_3^{den}|Z_0a` 的 projective divisibility只使用 sphere/projective denominator formula，
```
不依赖已暂停的 general-transfer contradiction。因此仍有
```math
\boxed{X_3\mid\operatorname{core}_{10}(Z_0a).}
\tag{3.5}

```
唯一没有预先 reader 的就是 `X_H`。

---

<a id="dd-b02-detail-src-0133-31-8"></a>
#### hard residual 为正时自动进入 corrected hard sheet

若
```math
\boxed{h>0,}
\tag{4.1}
```
则 `(2.1)--(2.4)` 中四个 `min` 都必须取满容量：
```math
\boxed{
e_B=t,
\qquad e_a=\alpha,
\qquad e_N=n_0,
\qquad e_3=r.}
\tag{4.2}

```
特别地
```math
x>t,
\qquad x>n_0,
\qquad x>r.
\tag{4.3}
```
所以 `dd-general-transfer-correction` 中的 hard hypothesis成立。

旧 general-transfer proof 的 §1–4 不使用错误的 unified/gap root identification；其
`Gap-baseline-lock` 因而仍给
```math
\boxed{
\alpha=t+(E-j)_+.
}
\tag{Gap-lock-hard}

```
于是
```math
\boxed{
h=x-t-\alpha-n_0-r.}
\tag{4.4}

```
---

<a id="dd-b02-detail-src-0133-31-9"></a>
#### hard source 的 exact ledger

将 `(1.1)` 与 `(Gap-lock-hard)` 代入 `(4.4)`。

<a id="dd-b02-detail-src-0133-31-10"></a>
#### `E>=j`

此时
```math
x=c-2j,
\qquad
\alpha=t+E-j,
\qquad
r=0.
```
故
```math
\begin{aligned}
h
&=c-2j-t-(t+E-j)-n_0\\
&=c-2t-n_0-E-j.
\end{aligned}
```

<a id="dd-b02-detail-src-0133-31-11"></a>
#### `j>E`

此时
```math
x=c-j-E,
\qquad
\alpha=t,
\qquad
r=j-E.
```
故
```math
\begin{aligned}
h
&=c-j-E-t-t-n_0-(j-E)\\
&=c-2t-n_0-2j.
\end{aligned}
```

两式用 `M=max(E,j)` 统一为
```math
\boxed{
 c=h+2t+n_0+M+j.
}
\tag{Hard-source-ledger}

```
定义 local hard cofactor depth
```math
\boxed{
y:=c-h=2t+n_0+M+j.}
\tag{5.1}
```
于是
```math
\boxed{c=h+y}
\tag{5.2}
```
为 exact equality。

这条 equality 是 corrected post-tail 中替代“`h=0`”的核心结构。

---

<a id="dd-b02-detail-src-0133-31-12"></a>
#### hard source-square / deep 二分

对 `h>0` 的 prime 按
```math
\boxed{h\le y}
\tag{6.1}
```
与
```math
\boxed{h>y}
\tag{6.2}
```
分类。

<a id="dd-b02-detail-src-0133-31-13"></a>
#### source-square hard part

若 `h<=y`，则
```math
2h\le h+y=c,
```
所以
```math
\boxed{p^{2h}\mid C_Q.}
\tag{Hard-square-local}

```
令
```math
X_{H,S}:=\prod_{h\le y}p^h.
```
各 prime support 不交，故
```math
\boxed{X_{H,S}^2\mid C_Q.}
\tag{Hard-square-global}

```
于是
```math
\boxed{
\log_{10}X_{H,S}<\frac S2.
}
\tag{Hard-square-half-S}

<a id="dd-b02-detail-src-0133-31-14"></a>
```
#### deep hard source

若 `h>y`，定义
```math
X_{H,D}:=\prod_{h>y}p^h,
\qquad
Y_{H,D}:=\prod_{h>y}p^y.
```
由 `(5.2)`：
```math
\boxed{X_{H,D}Y_{H,D}\mid C_Q.}
\tag{Deep-hard-source-product}

```
并且逐 prime
```math
\boxed{y<h.}
\tag{6.3}

```
把 cofactor进一步按 exact layers写成
```math
T_H:=\prod p^t,
\quad
N_H:=\prod p^{n_0},
\quad
M_H:=\prod p^M,
\quad
J_H:=\prod p^j
```
（均只在 deep-hard support上），则
```math
\boxed{
Y_{H,D}=T_H^2N_HM_HJ_H.
}
\tag{Deep-hard-cofactor}

```
所以
```math
\boxed{
\log X_{H,D}
+2\log T_H
+\log N_H
+\log M_H
+\log J_H
<S.
}
\tag{Deep-hard-height-tradeoff}

```
若 `X_{H,D}` 接近整份 `S` 高度，则 coefficient、prefix norm 与全部 denominator maximum
baseline都自动只有 sublinear aggregate height。

这比原 `X_Q` frontier 更精确：唯一 full-height escape 必须是一个
**asymptotically baseline-free pure source cancellation core**。

---

<a id="dd-b02-detail-src-0133-31-15"></a>
#### corrected second-Schmidt bootstrap

`tail-rough-cq-excess` 的原始、仍有效 second-Schmidt inequality为
```math
\log R_x+\log(g_*/v)
\ge S-\log X_Q-o(S),
```
左侧是真实 `F_-` factors，因此写 `f=log F_-`：
```math
f\ge S-\log X_Q-o(S).
\tag{7.1}

```
由 `Corrected-global-split`：
```math
\log X_Q
=\log X_B+\log X_a
+\log X_N+\log X_3+\log X_H.
```

而两条 exact small-factor charge给
```math
\log X_B\le f-S+O(1),
\qquad
\log X_a\le f-S+O(1).
```
代回 `(7.1)`：
```math
\boxed{
3f+\log(X_NX_3X_H)
\ge3S-o(S).
}
\tag{Corrected-triple-bootstrap}

```
这是此前 triple bootstrap 的 corrected version：
它不再把 residual 错误识别成 `Z_0-only`；真正 residual 是
```math
\boxed{X_NX_3X_H.}
```
其中前两项有 concrete norm/projective readers，最后一项再按
```math
X_H=X_{H,S}X_{H,D}
```
分成 half-`S` source-square 与 deep pure-source core。

---

<a id="dd-b02-detail-src-0133-31-16"></a>
#### deep source 对 bootstrap 的 exact tradeoff

若暂时把其它 residual reader单独记账，只看 deep-hard contribution `X_{H,D}`，
`Deep-hard-source-product` 给
```math
\log X_{H,D}\le S-\log Y_{H,D}+O(1).
```
所以它在 `Corrected-triple-bootstrap` 中造成的最坏 loss可改写为 source-cofactor tradeoff。

特别地，危险极限
```math
\log X_{H,D}=S-o(S)
```
自动强迫
```math
\boxed{
\log Y_{H,D}=o(S),
}
```
即
```math
\log T_H,
\quad\log N_H,
\quad\log M_H,
\quad\log J_H
=o(S).
```

研究目标见 [路线记录](../RESEARCH.md)。

```math
\boxed{
\begin{gathered}
X_{H,D}\mid C_Q,\qquad
\log X_{H,D}=S-o(S),\\
\text{coefficient / prefix norm / denominator baselines}=10^{o(S)},\\
\text{local unit-Hensel 已由 sphere-parent 精确支付，无独立 local height。}
\end{gathered}}
\tag{Pure-source-terminal}

```
这说明 corrected frontier 的下一机制必须真正是 global source/digit-shell mechanism。

---


<a id="dd-b02-detail-src-0126-27-1"></a>
#### fixed factor split 的 determinant box只读取 decimal widths

沿前一 theorem notation：

```math
V=v_1v_2,
\qquad
\tau_1=b_1/v_1,
\qquad
\tau_2=b_2/v_2,
```

且同一 fixed phase/factor fiber 中

```math
U\mid
\Delta_\tau
:=\tau_2\tau_1'-\tau_2'\tau_1.
\tag{1.1}
```

因为 `b_1,b_1'` 都是 `m_1` 位正整数：

```math
0<\tau_1,\tau_1'<\frac{10^{m_1}}{v_1}.
```

同理

```math
0<\tau_2,\tau_2'<\frac{10^{m_2}}{v_2}.
```

于是两个 cross products都有 exact decimal-box upper

```math
\tau_2\tau_1'
<\frac{10^{m_1+m_2}}{v_1v_2}
=\frac{10^S}{V},
```

```math
\tau_2'\tau_1
<\frac{10^S}{V}.
```

所以若 determinant非零：

```math
\boxed{
0<|\Delta_\tau|
<\frac{2\,10^S}{V}.}
\tag{Det-box-sharp}
```

这比前一 theorem 的

```math
10^{(\kappa_{\rm dig}+C_{\rm one})\delta S+o(S)}
```

严格更自然：它不把两个 candidates 的 individual cofactor maxima独立相乘，而直接使用固定 decimal widths 与固定 factor split。

---

<a id="dd-b02-detail-src-0126-27-2"></a>
#### `UV` 的 uncoarsened lower

仍令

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
\mu:=M_*-M.
```

已有 uncoarsened `U` identity

```math
\boxed{
\frac{\log_{10}U}{S}-U_*
=
\frac{2b}{3}\mu
-aG_2
-\frac{2b}{3}Q_5
-\frac b3G_5
-\frac b3N_5
-R+o(1).}
\tag{2.1}
```

由

```math
G=\gamma V,
\qquad
\frac{\log_{10}G}{S}=1+o(1),
```

有

```math
\boxed{
\frac{\log_{10}V}{S}
=1-aG_2-bG_5-R+o(1).}
\tag{2.2}
```

相加：

```math
\begin{aligned}
\frac{\log_{10}(UV)}S-(1+U_*)
={}&\frac{2b}{3}\mu
-2aG_2
-\frac{2b}{3}Q_5\\
&-\frac{4b}{3}G_5
-\frac b3N_5-2R+o(1).
\end{aligned}
\tag{2.3}
```

---

<a id="dd-b02-detail-src-0126-27-3"></a>
#### 用同一个 short denominator读取 `G_2`

前一 sharp product-lock continuation已经恢复了 digit theorem 中未粗化的 short-denominator upper：

```math
\boxed{
\begin{aligned}
\frac{m_1}{S}
\le{}&\frac\delta2
-\left(1-\frac b3\right)\mu
-\frac b3Q_5
+\frac b3G_5\\
&-\frac b6N_5
+\frac R2+o(1).
\end{aligned}}
\tag{m1-sharp}
```

同时 two-adic theorem给

```math
\boxed{
aG_2
\le\frac{m_1}{S}+aQ_2+o(1).}
\tag{G2-via-m1}
```

在 `(2.3)` 中使用

```math
-2aG_2
\ge
-2\frac{m_1}{S}-2aQ_2-o(1),
```

再代入 `(m1-sharp)`。`Q_5,N_5` 精确 cancellation，得到

```math
\boxed{
\frac{\log_{10}(UV)}S-(1+U_*)
\ge
-\delta+2\mu-2aQ_2-2bG_5-3R-o(1).}
\tag{UV-prebudget}
```

---

<a id="dd-b02-detail-src-0126-27-4"></a>
#### `(Mu-budget)` 后所有 correction 都变成正项

沿用 exact normalized identity

```math
\boxed{
A\mu
=\sigma_S
+2aQ_2+aN_2
+\frac b3(2Q_5+4G_5+N_5)
+2R+o(1).}
\tag{Mu-budget}
```

代入 `(UV-prebudget)`。利用

```math
\frac2A=2\lambda-1,
```

整理得到

```math
\boxed{
\begin{aligned}
\frac{\log_{10}(UV)}S
\ge{}&1+U_*-\delta
+(2\lambda-1)\sigma_S\\
&+4a(\lambda-1)Q_2
+a(2\lambda-1)N_2\\
&+\frac{2b(2\lambda-1)}3Q_5
+\frac{2b(4\lambda-5)}3G_5\\
&+\frac{b(2\lambda-1)}3N_5
+(4\lambda-5)R-o(1).
\end{aligned}}
\tag{UV-sharp-full}
```

corrected constant满足

```math
\lambda=1.436294525872677\ldots>\frac54,
```

所以

```math
4\lambda-5>0.
```

所有显示 correction 均非负，于是得到 universal sharp lower

```math
\boxed{
\frac{\log_{10}(UV)}S
\ge1+U_*-\delta-o(1).}
\tag{UV-sharp}
```

---

<a id="dd-b02-detail-src-0126-27-5"></a>
#### cofactor projective ratio在整个 one-channel neighborhood 唯一

由 `(Det-box-sharp)`，若两个 cofactor ratios不同，则

```math
0<|\Delta_\tau|<2\,10^S/V.
```

若

```math
UV>2\,10^S,
```

则右侧严格小于 `U`，与 `U|Delta_tau` 矛盾。

`(UV-sharp)` 给

```math
\frac1S\log_{10}\frac{UV}{10^S}
\ge U_*-\delta-o(1).
```

因此对任意 fixed

```math
\boxed{\delta<U_*}
\tag{5.1}
```

sufficiently large `S` 上都有 `UV>2*10^S`，从而

```math
\boxed{
\tau_2/\tau_1
\text{ 在 fixed phase/factor fiber 中至多一个}.}
\tag{Projective-cofactor-lock-sharp}
```

数值上

```math
U_*=0.691116422381969\ldots.
```

但 quantitative one-channel theorem 的现行作用域已经固定

```math
\delta\le\frac12.
```

所以在当前证明树中可以直接写成：

```math
\boxed{
\text{整个 corrected quantitative one-channel neighborhood }
(\delta\le1/2)
\text{ 都满足 cofactor projective uniqueness}.}
\tag{One-channel-ray-global}
```

---

<a id="dd-b02-detail-src-0126-27-6"></a>
#### common-scale ray 与 entropy sharpen 全部扩展到 `delta<=1/2`

前一 common-scale theorem §§5--8 在 projective ratio唯一之后只使用 exact algebra：

1. 取 primitive ratio `s/r`；
2. 写 `tau_1=kr,tau_2=ks`；
3. 从 `Uq=kD` 抽出 `k=U_0 ell`；
4. 得到
```math
   (b_1,b_2,b_3,q,\gamma)
   =(\ell\bar b_1,\ell\bar b_2,\ell\bar b_3,
   \ell\bar q,\ell^2\bar\gamma);
```
5. common scale `ell` 对 padded-width Exact-Lift equality 是 homogeneous direction；
6. fixed `(sigma_S,R)` layer 中 scale multiplicity至多 `10^{(R/2)S+o(S)}`。

这些步骤不再需要原 `delta_ray=0.15696...` 的额外假设。因此它们全部扩展到 one-channel 的完整现行范围：

```math
\boxed{
N_{\rm den/SU}
\le
10^{(\sigma_S+R/2)S+o(S)}
\qquad(\delta\le1/2).}
\tag{Ray-refined-den-entropy-sharp}
```

注意 uniform worst-case coarse bound依然可能由 `sigma_S` 支配，故本文仍不单独给出 strict slope gap；但 rough `gamma` 作为独立 projective shape 的解释现在已经在整个 one-channel neighborhood 中被撤销。

---

<a id="dd-b02-detail-src-0126-27-7"></a>
#### 与 sharp `qZ` lock 的覆盖关系

sharp product-lock theorem作用于

```math
\delta<0.191116422381969\ldots,
```

而 common-scale ray现在作用于整个

```math
\delta\le1/2.
```

所以 product-lock neighborhood 自动拥有 scale-ray structure。特别地，在

```math
\delta<0.191116422381969\ldots
```

内同时有：

- `qZ` ordinary least-residue lock；
- fixed-`v_2` denominator reconstruction；
- common-scale-ray quotient；
- fixed-gap/suffix numerator conditional reconstruction。旧 fixed-denominator
  joint numerator collapse在 2026-09-30 因循环条件失效，见
  [`非循环修复`](dd-asymptotics.md#dd-08)。

这使 terminal 小邻域的非齐次 denominator shape residual只剩 Farey/S-unit primitive phase与 `V` 的 divisor split。

---


<a id="dd-b02-detail-src-0123-31-1"></a>
#### generic carry 强迫 `g_0 | Sigma`

上一 pair-max neighborhood theorem 已从 general overlap normalization恢复 exact carry

```math
\boxed{
 g_0Ua_3
 =g_0B10^dVA_{12}-\Sigma R_0,}
\tag{Carry}
```

其中

```math
(R_0,g_0)=1,
\qquad
\Sigma=2^HZ+5^TU.
```

移项：

```math
\Sigma R_0
=g_0\left(B10^dVA_{12}-Ua_3\right).
```

右边被 `g_0` 整除，而 `(R_0,g_0)=1`，故 Euclid lemma 直接给

```math
\boxed{g_0\mid\Sigma.}
\tag{g0-Sigma}
```

定义整数

```math
\boxed{\Sigma_0:=\Sigma/g_0.}
\tag{1.1}
```

则 `(Carry)` 可以除以 `g_0`：

```math
\boxed{
Ua_3
=B10^dVA_{12}-\Sigma_0R_0.}
\tag{Carry-primitive}
```

这条 divisibility 不需要 equality frontier 的 slow-height 结论。

---

<a id="dd-b02-detail-src-0123-31-2"></a>
#### 模 `U` 得到 full fixed `A_12` period

对 `(Carry-primitive)` 模 `U`：

```math
\boxed{
B10^dV A_{12}
\equiv
\Sigma_0R_0
\pmod U.}
\tag{U-CRT-raw}
```

canonical phase已有

```math
(U,10)=1,
\qquad
(U,V)=1.
```

而

```math
B=\frac{10^m}{2\cdot5^T}
```

只含 `2,5` 素因子。因此

```math
\boxed{(U,B10^dV)=1.}
\tag{2.1}
```

所以 `(U-CRT-raw)` 对 rational integer `A_12` 给完整 effective period `U`：

```math
\boxed{
A_{12}\equiv\rho_U\pmod U.}
\tag{U-CRT}
```

在固定 denominator/S-unit data 与 gap fiber `(R_0,g_0)` 后，右边 residue 完全固定；不需要固定 `a_3`。

---

<a id="dd-b02-detail-src-0123-31-3"></a>
#### `U` 与 pair-max `v_2` 严格互素

quantitative one-channel decomposition为

```math
V=v_1v_2,
```

故

```math
v_2\mid V.
```

canonical S-unit phase有

```math
(U,V)=1.
```

于是 exact 地

```math
\boxed{(U,v_2)=1.}
\tag{U-v2-transverse}
```

上一 pair-max fixed CRT theorem给 fixed `(R_0,g_0,a_2)` fiber 中

```math
\boxed{A_{12}\equiv\rho_V\pmod{v_2}.}
\tag{3.1}
```

所以 `(U-CRT)` 与 `(3.1)` 的联合 period是 exact product

```math
\boxed{M_{UV}:=Uv_2.}
\tag{3.2}
```

---

<a id="dd-b02-detail-src-0123-31-4"></a>
#### 不分别花两次 defect budget

若只把既有

```math
\log U/S\ge U_*-(1+a)\delta-o(1)
```

与

```math
\log v_2/S\ge1-C_{\rm one}\delta-o(1)
```

相加，会重复允许同一 defect 在两条 bound 中各自达到最坏值。这里重新做联合 ledger。

记

```math
a:=\log_{10}2,
\qquad
b:=1-a,
\qquad
\lambda:=\frac{2+a}{1+2a},
```

```math
A:=\frac{2(1+2a)}3,
\qquad
\mu:=M_*-M.
```

individual `U` identity为

```math
\frac{\log U}{S}-U_*
=
\frac{2b}{3}\mu
-aG_2
-\frac{2b}{3}Q_5
-\frac b3G_5
-\frac b3N_5
-R+o(1).
\tag{4.1}
```

one-channel proof在粗化前给

```math
\frac{\log v_1}{S}
\le
\frac\delta2+\frac b3G_5+\frac R2+o(1),
\tag{4.2}
```

而

```math
\frac{\log V}{S}
=1-aG_2-bG_5-R+o(1).
\tag{4.3}
```

所以

```math
\begin{aligned}
\frac{\log v_2}{S}
\ge{}&1-
rac\delta2
-aG_2-
rac{4b}{3}G_5-
rac{3R}{2}-o(1).
\end{aligned}
\tag{4.4}
```

把 `(4.1)` 与 `(4.4)` 相加：

```math
\begin{aligned}
\frac{\log(Uv_2)}S-(1+U_*)
\ge{}&-
rac\delta2+
rac{2b}{3}\mu
-2aG_2-
rac{2b}{3}Q_5\\
&-\frac{5b}{3}G_5-\frac b3N_5-
rac{5R}{2}-o(1).
\end{aligned}
\tag{4.5}
```

`G_2` 的未粗化 upper 为

```math
aG_2
\le
\frac\delta2+aQ_2+\frac b3G_5+\frac R2+o(1).
\tag{4.6}
```

故

```math
\begin{aligned}
\frac{\log(Uv_2)}S-(1+U_*)
\ge{}&-
rac{3\delta}{2}+
rac{2b}{3}\mu\\
&-2aQ_2-
rac{2b}{3}Q_5
-\frac{7b}{3}G_5-\frac b3N_5-
rac{7R}{2}-o(1).
\end{aligned}
\tag{4.7}
```

---

<a id="dd-b02-detail-src-0123-31-5"></a>
#### 用 exact `mu` budget 回收正项

corrected Schmidt slack identity给

```math
\boxed{
A\mu
=\sigma_S+2aQ_2+aN_2
+\frac b3(2Q_5+4G_5+N_5)+2R+o(1).}
\tag{mu-budget}
```

令

```math
\boxed{
c_\mu:=\frac{2b}{3A}=\frac{b}{1+2a}.}
\tag{5.1}
```

把 `(mu-budget)` 代入 `(4.7)`。忽略有利的 `sigma_S,N_2` 正贡献后，剩余 loss coefficients 为

```math
\begin{array}{c|c}
\text{variable}&\text{loss coefficient}\\ \hline
Q_2&2a(1-c_\mu)\\
Q_5&\frac{2b}{3}(1-c_\mu)\\
G_5&\frac b3(7-4c_\mu)\\
N_5&\frac b3(1-c_\mu)\\
R&\frac72-2c_\mu.
\end{array}
\tag{5.2}
```

quantitative-defect costs分别为

```math
2a\lambda,
\qquad
\frac{2b(\lambda+1)}3,
\qquad
\frac{2b(2\lambda-1)}3,
\qquad
\frac{b(\lambda+1)}3,
\qquad
2\lambda-1.
\tag{5.3}
```

逐项 loss/cost ratios化简为

```math
\begin{array}{c|c}
Q_2&0.392472061943\ldots\\
Q_5&0.231378213160\ldots\\
G_5&\frac12+3a\\
N_5&0.231378213160\ldots\\
R&\frac12+3a.
\end{array}
\tag{5.4}
```

最大 ratio由 `G_5` 与 `R` 同时达到：

```math
\boxed{
\rho_{UV}=\frac12+3a
=1.403089986991944\ldots.}
\tag{5.5}
```

所有 variables 共用同一份 slope-defect budget，所以 `(4.7)` 最终给

```math
\boxed{
\frac{\log_{10}(Uv_2)}S
\ge
1+U_*-C_{UV}\delta-o(1),}
\tag{UV-height}
```

其中

```math
\boxed{
C_{UV}
=\frac32+\rho_{UV}
=2+3a
=2.903089986991944\ldots
=\log_{10}800.}
\tag{5.6}
```

这严格优于把 individual `U` 与 `v_2` lower bounds直接相加所得的 coefficient `3.636079988...`。

---

<a id="dd-b02-detail-src-0123-31-6"></a>
#### 显式 `U × v_2` uniqueness neighborhood

`d_3`-dominant surplus simplex给

```math
n_1+n_2=S+s_1+s_2\le S+2.
```

因此

```math
0<A_{12}<10^{S+2}.
\tag{6.1}
```

由 `(UV-height)`，若

```math
1+U_*-C_{UV}\delta>1,
```

即

```math
\boxed{
\delta<\delta_{UV}:=\frac{U_*}{2+3a},}
\tag{6.2}
```

则 sufficiently large `S` 时

```math
Uv_2>10^{S+2}.
```

数值上

```math
\boxed{
\delta_{UV}
=0.238062349248111\ldots.}
\tag{6.3}
```

固定 denominator/S-unit data 与 `(R_0,g_0,a_2)` 后，`A_12` 同时落在一个 residue modulo `U` 与一个 residue modulo `v_2`；由于二者互素，若有两个不同合法 candidates，其差被 `Uv_2` 整除，却绝对值小于 `Uv_2`，矛盾。

因此

```math
\boxed{
\delta<0.238062349248111\ldots
\Longrightarrow
\#\{A_{12}\text{ in fixed }(R_0,g_0,a_2)\text{ fiber}\}\le1.}
\tag{UV-fixed-fiber-unique}
```

carry `(Carry-primitive)` 再唯一恢复 `a_3`；固定 `(n_2,a_2)` 后也唯一恢复 `a_1`。

---


<a id="dd-b02-detail-src-0132-62-1"></a>
#### 已有的 oriented gap congruence

沿用 canonical notation
```math
F:=5^T,
\qquad
q_{\rm lcm}=\operatorname{lcm}(b_1,b_2,b_3),
```
```math
c_2:=q_{\rm lcm}/b_2,
\qquad
c_3:=q_{\rm lcm}/b_3.
```

quantitative large pair-max channel写
```math
V=v_1v_2,
```
并对每个
```math
p^h\Vert v_2
```
有 denominator pattern
```math
v_p(b_1)=r,
\qquad
v_p(b_2)=v_p(b_3)=r+h.
```
因此
```math
\boxed{p\nmid c_2c_3.}
\tag{1.1}

`dd-corrected-neighborhood-pairmax-fixed-crt-2026-08-22.md` 还证明在这些 target primes 上
```
```math
\boxed{p\nmid g_0R_0 10.}
\tag{1.2}

pair-max Gaussian orientation可选择 Hensel root
```
```math
\iota_p^2\equiv-1\pmod{p^h}.
```
前一 short-suffix theorem 已严格得到
```math
\boxed{
 g_0a_2c_2
 \equiv
 2F\iota_pc_3R_0
 \pmod{p^h}.}
\tag{Gap-p-local}

```
注意 `(1.1)--(1.2)` 说明右侧 coefficient
```math
2F\iota_pc_3
```
是 `p`-unit。

---

<a id="dd-b02-detail-src-0132-62-2"></a>
#### 聚合成一个 modulo `v_2` 的 rational line

固定一个完整 Gaussian orientation vector
```math
\Omega=(\iota_p)_{p^h\Vert v_2}.
```
不同 prime powers互素，所以 Chinese remainder theorem给唯一 residue
```math
\boxed{
\iota_\Omega\pmod{v_2}
}
```
满足
```math
\iota_\Omega\equiv\iota_p\pmod{p^h}
```
对所有 `p^h||v_2` 成立。

定义
```math
\boxed{
K_\Omega:=2F\iota_\Omega c_3,
\qquad
A_2:=a_2c_2.
}
\tag{2.1}

```
由 `(1.1)`：
```math
\boxed{(K_\Omega,v_2)=1.}
\tag{2.2}

```
逐 prime-power 聚合 `(Gap-p-local)`：
```math
\boxed{
K_\Omega R_0
\equiv
A_2g_0
\pmod{v_2}.}
\tag{Gap-v2-line}

```
所以固定 denominator/S-unit data、orientation `Omega` 与 short suffix `a_2` 后，所有合法 primitive gap fractions
```math
R_0/g_0,
\qquad(R_0,g_0)=1,
```
都落在同一个 projective residue class modulo `v_2`。

---

<a id="dd-b02-detail-src-0132-62-3"></a>
#### 两个 gap fractions 强迫一个 `v_2`-deep Farey determinant

假设同一 fixed denominator/S-unit/orientation/`a_2` fiber 中存在两个合法 gap pairs
```math
(R_0,g_0),
\qquad
(R_0',g_0').
```

由 `(Gap-v2-line)`：
```math
K_\Omega R_0\equiv A_2g_0\pmod{v_2},
```
```math
K_\Omega R_0'\equiv A_2g_0'\pmod{v_2}.
```
第一式乘 `g_0'`，第二式乘 `g_0`，相减：
```math
K_\Omega(R_0g_0'-R_0'g_0)
\equiv0\pmod{v_2}.
```
由 `(2.2)` 可约去 `K_Omega`：
```math
\boxed{
 v_2\mid
 \Delta_{\rm gap}
 :=R_0g_0'-R_0'g_0.}
\tag{Gap-Farey-divisor}

```
若两个 reduced fractions不同，则
```math
\boxed{\Delta_{\rm gap}\ne0.}
\tag{3.1}
```
因为 `(R_0,g_0)=(R_0',g_0')=1` 且所有量为正整数；相同 rational number的最低项表示唯一。

这一步把 pair-max Gaussian orientation转成了一个 ordinary integer Farey determinant divisor。

---

<a id="dd-b02-detail-src-0132-62-4"></a>
#### determinant 的高度只有一份 `delta S`

`dd-corrected-neighborhood-gap-fiber-entropy-2026-08-22.md` 定义
```math
P_{\rm gap}
:=\frac1S\log_{10}\operatorname{core}_{10}(H_{\rm sph}-y_3),
```
以及 rough overlap height
```math
R:=\frac1S\log_{10}\gamma_0.
```
并证明每个 gap fiber满足
```math
\boxed{
\log_{10}R_0
\le P_{\rm gap}S+o(S),
}
\tag{4.1}
```
```math
\boxed{
\log_{10}g_0
\le RS+o(S),
}
\tag{4.2}
```
以及共同 defect budget
```math
\boxed{
P_{\rm gap}+R\le\delta+o(1).
}
\tag{4.3}

```
这里 fixed denominator/S-unit data下 `R` 固定。即使两个 numerator candidates对应不同的 `P_gap`，由 `(4.3)` 仍统一有
```math
P_{\rm gap},P_{\rm gap}'
\le\delta-R+o(1).
```

因此两个 cross products分别满足
```math
\begin{aligned}
\log_{10}(R_0g_0')
&\le(P_{\rm gap}+R)S+o(S)\\
&\le\delta S+o(S),
\end{aligned}
```
以及同样的
```math
\log_{10}(R_0'g_0)
\le\delta S+o(S).
```

所以
```math
\boxed{
0<|\Delta_{\rm gap}|
\le10^{\delta S+o(S)}
}
\tag{Gap-Farey-height}
```
对任何两个不同 gap fractions成立。

这里至关重要的是：cross determinant只花 **一份** `P_gap+R` budget；不能把两个 candidates的 `R_0g_0` product bounds机械平方成 `2delta S`。

---

<a id="dd-b02-detail-src-0132-62-5"></a>
#### `v_2` 比 Farey determinant 更大时 gap fiber唯一

quantitative one-channel theorem给
```math
\boxed{
\frac{\log_{10}v_2}{S}
\ge
1-C_{\rm one}\delta-o(1),
}
\tag{5.1}
```
其中
```math
\boxed{
C_{\rm one}
=1+\frac{5(1+2a)}6
=2.335049992773302\ldots,
\qquad a:=\log_{10}2.
}
\tag{5.2}

```
若
```math
1-C_{\rm one}\delta>\delta,
```
则 `(5.1)` 与 `Gap-Farey-height` 给 sufficiently large `S`：
```math
v_2>|\Delta_{\rm gap}|.
```
但 `Gap-Farey-divisor` 又要求非零 `Delta_gap` 被 `v_2` 整除，矛盾。

所以此时同一个 fixed denominator/S-unit/orientation/`a_2` fiber 中 gap fraction至多一个。

解阈值：
```math
\boxed{
\delta
<\delta_{\rm gap}
:=\frac1{1+C_{\rm one}}.
}
\tag{5.3}
```
使用 `(5.2)`：
```math
1+C_{\rm one}
=2+\frac{5(1+2a)}6
=\frac{17+10a}{6},
```
故
```math
\boxed{
\delta_{\rm gap}
=\frac6{17+10\log_{10}2}
=0.299845580176277\ldots.}
\tag{Gap-threshold}

```
于是：
```math
\boxed{
\delta<\delta_{\rm gap}
\Longrightarrow
\#\{(R_0,g_0)\mid
\text{fixed denominator/S-unit data, }\Omega,a_2\}
\le1.
}
\tag{Gap-fiber-unique}

```
---


来源：`SRC-0190:525–799`；`SRC-0133:31–454`；`SRC-0126:27–395`；`SRC-0123:31–453`；`SRC-0132:62–340`。原文保全，当前论证以本节为准。
