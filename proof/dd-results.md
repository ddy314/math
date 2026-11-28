# DD 子域排除与渐近结果

[证明目录](../PROOF.md)

<a id="dd-02"></a>
### DD-02　全奇分母的实际 norm residue 排除

**状态：已严格完成。** n3>m3；m3=2、m3≥3 与 m3=1 分别列出 exact residues。

依赖：[DD-01](dd-model.md#dd-01)、[C05](common.md#c05)

<a id="dd-02-detail-src-0122-2716-1"></a>
#### 原始 full-word norm 关闭全奇分母的模四剩余类

**状态：已严格完成（无界剩余类排除）。** 以下不是有限搜索，也不要求
canonical `t_2=1` neighborhood。只假设三个原分母 `b_1,b_2,b_3` 全奇，
原第三块位数 `n=n_3>m=m_3>=2`；`m_2,n_2>=1` 保持原十进制权重。
它关闭本节全奇锥的一部分，不关闭整个 DD，也不处理 `b_3` 为偶数的
canonical terminal。

依赖 [global-framework.md §10.2](common.md#c06)
的 exact denominator norm，写

```math
Q=b_1 10^{m_2}+b_2,\qquad
t_1=b_1 10^{n_2+n},\qquad t_2=b_2 10^n,
```

则 `Q` 为奇数，且

```math
\Delta_{\rm dec}
=t_1^2+t_2^2-10^mQ(10^mQ+2b_3).
\tag{Odd-decimal-norm-expansion}
```

由于 `m>=2` 与 `b_3,Q` 为奇数，

```math
v_2\bigl(10^mQ(10^mQ+2b_3)\bigr)=m+1,
\qquad v_2(t_2^2)=2n\ge2m+2>m+1.
```

`t_1^2` 的二进赋值还更大。因此没有最低层 cancellation，严格得到

```math
\boxed{v_2(\Delta_{\rm dec})=m+1.}
\tag{Odd-decimal-norm-two-depth}
```

特别地 `Delta_dec!=0`。除以该二进 content，得到

```math
\frac{\Delta_{\rm dec}}{2^{m+1}}
\equiv-5^mQ\bigl(b_3+2^{m-1}5^mQ\bigr)\pmod4.
\tag{Odd-decimal-norm-unit}
```

这里两个 positive-square 项除以 `2^(m+1)` 都被四整除，因为
`2n-(m+1)>=m+1>=3`。于是

```math
\boxed{
\frac{\Delta_{\rm dec}}{2^{m+1}}
\equiv
\begin{cases}
-Qb_3-2& m=2,\\
-Qb_3& m\ge3
\end{cases}\pmod4.}
\tag{Odd-decimal-norm-unit-mod4}
```

一个非零有理 Gaussian norm 的二进 odd unit 必为 `1 mod4`：清分母后
先约去两个整数的共同二进 content；若二者奇偶不同，二平方和为
`1 mod4`，若二者均奇则其和为 `2 mod8`，除以二后也是 `1 mod4`。
清除有理分母只增加偶数二进赋值和 `1 mod4` 的 odd square。
因此 `(Odd-decimal-norm-unit-mod4)` 给出

```math
\boxed{
\begin{array}{ll}
m=2,&Qb_3\equiv3\pmod4\ \Longrightarrow\ \varnothing,\\
m\ge3,&Qb_3\equiv1\pmod4\ \Longrightarrow\ \varnothing.
\end{array}}
\tag{Odd-decimal-norm-mod4-exclusion}
```

该排除对所有分子、所有前缀尺度和任意 `n>m` 成立，没有绝对长度上界。
剩余 `m=2,Qb_3=1 mod4` 或 `m>=3,Qb_3=3 mod4` 只满足此局部必要条件，
不是存在性结论。`m=1` 的最低层可能与 `t_2^2` 接触，需使用下面的
独立 depth 分层，不能套用 `(Odd-decimal-norm-two-depth)`。
这条条件来自原 full-word/sphere 的 norm 投影，不增加另一份 sphere
或 Schmidt 高度预算。

**一位第三分母的 exact 分层。** 仍设三个分母全奇，现令 `m=1,n>1`。
写

```math
w=v_2(5Q+b_3)\ge1,\qquad c=\frac{5Q+b_3}{2^w}\quad\text{odd}.
```

则原 norm展开为

```math
\Delta_{\rm dec}=t_1^2+t_2^2-20Q(5Q+b_3),
\qquad v_2(t_2^2)=2n,\quad
v_2\bigl(20Q(5Q+b_3)\bigr)=w+2.
```

当两个最低 depths不相等时，exact norm二进 odd unit为

```math
\boxed{
\begin{array}{c|c|c}
\text{depth state}&v_2(\Delta_{\rm dec})
&\Delta_{\rm dec}/2^{v_2(\Delta_{\rm dec})}\pmod4\\ \hline
w\le2n-4&w+2&-Qc\\
w=2n-3&2n-1&2-Qc\\
w=2n-1&2n&3\\
w\ge2n&2n&1
\end{array}}
\tag{Odd-one-digit-decimal-norm-depth-states}
```

因为 `t_1^2/t_2^2` 额外具有 `2n_2>=2` 的二进 depth；在第二行
`t_2^2/2^(2n-1)=2b_2^2=2 mod4`，在第三行 negative term除以
`2^(2n)` 为 `2*5Qc=2 mod4`，其余行由最低 depth直接读取。
Gaussian norm unit必须为 `1 mod4`，因此又得到三个**无界子域排除**：

```math
\boxed{
\begin{array}{ll}
w\le2n-4,&Qc\equiv1\pmod4\ \Longrightarrow\ \varnothing,\\
w=2n-3,&Qc\equiv3\pmod4\ \Longrightarrow\ \varnothing,\\
w=2n-1,&\Longrightarrow\ \varnothing.
\end{array}}
\tag{Odd-one-digit-decimal-norm-exclusions}
```

深度相等的 `w=2n-2` 会在 `t_2^2` 与 negative term之间发生 cancellation，
此表没有覆盖；`w>=2n` 与前两行的允许 residue也没有被该二进 unit
条件排除。这不是所有一位尾分母的全局空性。

机械核对使用

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

脚本核对 symbolic norm identity 与明确 bounded odd-denominator / digit
samples 的 exact two-depth、odd-unit residue与一位尾分母的非 tie depth
states；无界排除由上述赋值推导承担。


来源：`SRC-0122:2716–2858`。原文保全，当前论证以本节为准。

<a id="dd-03"></a>
### DD-03　一位偶尾的 third-two-dominant 闭合

**状态：有限证书。** 第三分母独占二进最高层，b3∈{2,4,6,8}，n3≥2；长前缀余 (17,6,8) 后有限。

依赖：[DD-01](dd-model.md#dd-01)、[C05](common.md#c05)、[C09](common.md#c09)

核对：`dd-third-two`

<a id="dd-03-detail-src-0122-3103-1"></a>
#### 一位偶第三分母的 third-two-dominant DD state 完整关闭

**状态：已严格完成（无界 denominator 归约 + 已有证书 + 额外有限证书）。**
设原 reduced blocks满足

```math
\boxed{b_3\in\{2,4,6,8\},\quad n_3>m_3=1,\quad
e_3:=v_2(b_3)>\max(e_1,e_2),\quad e_i=v_2(b_i).}
\tag{Single-digit-tail-third-two-dominant-domain}
```

前两分母和全部分子位数最初无界；本节关闭整个该 state。依赖仅为原
integer sphere / word 与 §27.7.3 的一位三分母证书，不使用上层高度或
canonical 假设。`n_3=1` 不在本节的结论内；prefix-two-dominant 的
一般一位偶尾状态也不在结论内。

**公开 denominator depth 条件。** 一般 sphere 中设正二进最高分母
depth `E` 唯一。当 `E>=2` 时，另外两分母中恰在 depth `E-1` 的
数量必须为偶数。最高坐标为 odd ghost，depth `E-1` 的分母仍为偶数，
故其既约分子必奇，ghost square为 `4 mod8`；其余坐标 square为
`0 mod8`。若恰有一项位于 `E-1`，sphere右边为 `1+4=5 mod8`，
不可能是 odd integer square。

```math
\boxed{E\ge2,\ E\text{ unique}\Longrightarrow
\#\{i:v_2(b_i)=E-1\}\in\{0,2\}.}
\tag{Sphere-second-two-depth-even-count}
```

这个必要条件对三分支统一成立。`E=1` 时非最高分母为奇数，其分子
parity自由，不能只数分母套用此式；它不是新 independent height预算。

**第一步：用 word 只保留 `b_3=8,b_2=2/6,b_1` 奇。** 本节第三分母
独占二进最大，既约性使 `a_3` 和原 numerator word奇。Sphere和原 word
分别给 `v_2(R)=-e_3` 与 `v_2(R)=-v_2(D)`，因此

```math
D=10Q+b_3,\quad Q=b_1 10^{m_2}+b_2,\qquad v_2(D)=e_3.
```

若 `b_3=2,6`，两个前缀分母均奇，`Q` 奇，故 `v_2(D)>=2`，与
`e_3=1` 矛盾。若 `b_3=4,8`，`v_2(D)=e_3` 要求
`v_2(10Q)>e_3`，因为小于或等于分别给过低或过高的 word depth。
于是 `v_2(Q)>=e_3`。又 `e_1,e_2<e_3`，这只可能在两个 prefix
summands的二进 depths相等时发生：

```math
e_2=m_2+e_1.
```

对于 `b_3=4`，只能 `e_2=1,m_2=1,e_1=0`，即 `b_2=2,6`；depth
pattern为 `(0,1,2)`，违反上式的 even-count 条件。对于 `b_3=8`，
`e_2=2` 同样给唯一的 `E-1=2` 坐标而被排除，只剩

```math
\boxed{b_3=8,\quad b_2\in\{2,6\},\quad m_2=1,
\quad b_1\text{ 奇},\quad8\mid Q.}
\tag{Single-digit-even-tail-third-two-survivor}
```

**第二步：将仍无界的 `b_1` 压成四个值。** 若 `b_2=2`，`b_1`
与 `b_2b_3=16` 互素。每个 `p^e||b_1` 均在第一分数上独占最高
denominator depth，sphere给 `v_p(R)=-e`，故 word要求 `v_p(D)>=e`。
逐素数合并得 `b_1|D=100b_1+28`，所以 `b_1|28`。因 `b_1` 奇，只剩
`b_1=1,7`。

若 `b_2=6`，先排除 `3|b_1`：第三分母为三进 unit，前两最高三进
depth只能由一个或两个坐标取得；`3` inert使两个 leading unit squares
不能抵消。因此 sphere要求 `v_3(R)<0`，而
`D=100b_1+68` 在 `3|b_1` 时为三进 unit，word要求 `v_3(R)>=0`，
矛盾。于是 `(b_1,48)=1`，再次逐素数 unique maximum得到
`b_1|D=100b_1+68`，故 `b_1|68`。奇数可能值只有 `1,17`。

三个 denominator triples `(1,2,8),(7,2,8),(1,6,8)` 均由 §27.7.3
的完整一位三分母证书关闭。只剩

```math
\boxed{(b_1,b_2,b_3)=(17,6,8),\quad Q=176,\quad
D=1768=8\cdot221,\quad q_{\rm lcm}=408.}
\tag{Third-two-tail-only-long-prefix-triple}
```

**第三步：排除该 triple 的 `n_3>=3`。** Ghosts为
`(24a_1,68a_2,51a_3)`；因 `a_2,a_3` 奇，有
`H^2-(51a_3)^2=0 mod16`。原 word给 `221H=51mathscr A`，当
`n_3>=3` 时 `mathscr A=a_3 mod8`，故 `H=5(51a_3) mod8`。两个 odd
integers满足此关系时，其平方之差为 `8 mod16`，矛盾。因此只剩
`n_3=2`。

**第四步：完整高度归约与 extra certificate。** 记 `X=10^{n_2}>=10`，
`10<=a_3<=99`。实际 rational triangle 与 word lower给

```math
\frac{100Xa_1}{1768}<R<\frac{a_1}{17}+\frac X6+\frac{99}8,
```

```math
a_1<\frac{X/6+99/8}{100X/1768-1/17}
\le\frac{74477}{2688}<28.
```

这里分母对 `X>=10` 为正，ratio随 `X` 递减，故 `a_1<=27` 对所有
`n_2` 统一成立。整数 sphere 的 `H-y_2>=1` 再给

```math
a_2<\frac{6\cdot408}{2}
\left((a_1/17)^2+(a_3/8)^2\right)
\le1224\left((27/17)^2+(99/8)^2\right)
=\frac{25912305}{136}<10^6.
```

因此 `1<=n_2<=6`。在这个全局归约后，固定
`a_1∈[1,27],(a_1,17)=1`、两位 odd `a_3` 与 `n_2∈[1,6]`，从
§27.7.3 的 exact quadratic reader恢复所有 `a_2`。共 `7020` 行，两个
独立 reader均给零个 positive reduced / correct-length 解。该 extra
certificate与前三个一位 triple 的已有证书合并，完整关闭本节无界
state。

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

第二条只核对本节 extension，前三个一位 triple 使用第一条的 §27.7.3
证书。本结果没有排除 prefix-two-dominant state、奇数一位尾分母的
general-prefix state，也没有关闭 DD 全局分支。


来源：`SRC-0122:3103–3231`。原文保全，当前论证以本节为准。

<a id="dd-04"></a>
### DD-04　第二分母两位、尾分母 8 或 4 的完整 DD 子层

**状态：有限证书。** m2=2,b3=8/4,n3≥2,n2+n3>3；两 reader 全参数归约和严格尺度转移。

依赖：[DD-01](dd-model.md#dd-01)、[C04](common.md#c04)、[C05](common.md#c05)

核对：`dd-eight-tail`、`dd-eight-tail-factored`、`dd-four-tail`

<a id="dd-04-detail-src-0122-3438-1"></a>
#### 第二分母两位、第三分母为八的完整 DD 子层

**状态：已严格完成（全部 denominator / numerator 高度归约后给精确有限证书）。**
本节完整关闭

```math
\boxed{b_1\ge1,\quad10\le b_2\le99,\quad b_3=8,\quad
 n_3\ge2,\quad n_2+n_3>3.}
\tag{Two-digit-second-eight-tail-DD-domain}
```

全部分子与第一分母最初无界。最后两个位数条件分别是 `d_3>0` 和
`k_12=n_2+n_3-3>0`；特别是 `n_2=1,n_3=2` 不在本子层内。本结论
不覆盖一般两位第二分母的一位尾族，也不覆盖该 suffix 的全部跨分支域。

**完整 denominator 归约。** 本节 `Q=100b_1+b_2`、
`D=1000b_1+10b_2+8`。前节的公开 first-denominator bound 仍给
`b_1|lcm(b_2,8,10b_2+8)`。全部九十个 `b_2` 的 positive divisors
共 `3369` 个 triples，最大 `b_1=395208`。前节 filters 1--5 都来自
原 word / sphere，均不要求 `m_2=1`；把 `Q,D` 换成上述实际值后，
完整必要条件 projection 恰好留下

```text
(288,28,8) (448,44,8) (160,60,8) (3040,60,8) (3,64,8).
```

这里没有用 unique-five-tail filter，也没有只取 first-two-dominant
或 third-two-dominant 的某一个状态。全部五组仍须恢复原完整分子。

**全部 numerator 高度归约。** 写 `X=10^(n_2),Y=10^(n_3)`、
`q=lcm(b_i)`、`y_i=qa_i/b_i`。继续仅使用

```math
q\mathscr A=DH,\qquad H^2=y_1^2+y_2^2+y_3^2,\qquad
\mathscr A=a_1XY+a_2Y+a_3.
\tag{Two-digit-second-eight-original-parents}
```

取 `N=min{j>=3:10^j b_2>D}`、`Y_0=10^N`。高尾 `n_3>=N` 时，
严格 triangle 的 `a_2(Y-D/b_2)` 项为正，因此同前节有

```math
a_1\left(X-\frac D{b_1Y}\right)<\frac D8.
```

因 `D/b_1<=1998`、`Y>=1000`，括号严格正。于是
`X<D/8+D/(b_1Y_0)` 给全部 `n_2` 上界 `J_h`，
`A_h=ceil((D/8)/(10-D/(b_1Y_0)))-1` 给全部 `a_1` 上界。
由 `H-y_3>=1`、`H+y_3>2y_3` 得

```math
a_3<\frac{8q}{2}\left[(A_h/b_1)^2+
 ((10^{J_h}-1)/b_2)^2\right]=B_h.
```

`ceil(B_h)-1` 的 digit length 给全部 `n_3` 上界 `K_h`。

每个短尾 `2<=n_3<N` 取 `n_{2,\min}=max(1,4-n_3)` 和
`X_0=10^(n_{2,\min})`。DD 条件恰好给 `XY>=10000`，故
`XY/D-1/b_1>0`。原 word lower 与 triangle 给

```math
a_1<B_1(X,Y):=
\frac{X/b_2+(Y-1)/8}{XY/D-1/b_1}.
```

其导数 numerator 为 `-1/(b_1b_2)-Y(Y-1)/(8D)<0`，所以
`A_Y=ceil(B_1(X_0,Y))-1` 对全部允许 `n_2` 有效。
由 `H-y_2>=1` 得

```math
a_2<\frac{qb_2}{2}\left[(A_Y/b_1)^2+((Y-1)/8)^2\right]=B_Y.
```

`ceil(B_Y)-1` 的 digit length 给全部 `n_2` 上界 `J_Y`。
这两个盒覆盖全部原始 heights；实际枚举再使用每个 `X,Y` 的严格
`a_1` bound，不引入任意 cutoff。高盒记 `(J_h,K_h,A_h)`，短盒
记 `n_3:(n_{2,\min},J_Y,A_Y)`：

| denominator triple | `N` | 高盒 | 短盒 | 无长度预筛 rows | norm 长度筛后 rows |
|---|---:|---|---|---:|---:|
| `(288,28,8)` | 5 | `(4,10,3607)` | `2:(2,7,510); 3:(1,9,4011); 4:(1,11,3640)` | 6894971 | 6861185 |
| `(448,44,8)` | 5 | `(4,10,5611)` | `2:(2,8,729); 3:(1,10,6234); 4:(1,12,5662)` | 13797640 | 13757455 |
| `(160,60,8)` | 4 | `(4,8,2027)` | `2:(2,7,250); 3:(1,9,2232)` | 492398 | 444548 |
| `(3040,60,8)` | 5 | `(5,12,38045)` | `2:(2,8,4744); 3:(1,10,42245); 4:(1,12,38392)` | 82361789 | 10196669 |
| `(3,64,8)` | 3 | `(2,6,51)` | `2:(2,6,5)` | 1390 | 1105 |

**可选 exact norm 长度筛选。** 对每个完整盒内的实际 `(n_2,n_3)`，
[原 denominator-word norm](common.md#c06) 必要条件读

```math
\Delta_{\rm dec}=b_1^2X^2Y^2+b_2^2Y^2+64-D^2.
```

程序只排除 `Delta<0`，或正 `Delta` 的二进 odd unit 非 `1 mod4`，
或 `p=3,7,11,19,23,31,43` 中任一个 valuation 为奇数；这些都是非零
rational Gaussian norm 的必要条件。`Delta=0` 保留；不以有限 prime
列表的全部通过作为充分条件。全部 `220` 个长度组合中保留 `187` 个，
其余 `33` 个由上述必要条件关闭。没有把盒外的无界长度交给此筛选。

**原方程精确证书。** 高盒枚举 `a_1,a_2` 恢复 `a_3`，短盒枚举
`a_1,a_3` 恢复 `a_2`。两种 quadratic reader 都由
`(Two-digit-second-eight-original-parents)` 符号消元，穷尽正整数根并
检查实际 digit interval、三处 reducedness 与原方程；leading
coefficient 不为零的理由同前节（`D>8`，且 `D` 末位为八）。

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

标准与 factored 两种 reader **取消全部 norm 长度预筛**后，各核对
`103,548,188` 行（分别约 `68.6s/65.4s`），逐状态计数相同、零个原解。
两 reader 还各核对 norm 长度筛后的 `31,260,962` 行，仍为零个原解。
因此本节的空性不依赖可选长度筛选；它来自完整高度归约与全部有界盒
的原方程 exact reconstruction。这完成指定无界 DD 子层；不把该子域
结果提升为整个 DD 分支的空性。

**同专题推论（状态：已严格完成；不增加 numerator 枚举）。** 还可完整关闭

```math
\boxed{b_1\ge1,\quad10\le b_2\le99,\quad b_3=4,\quad
 n_3\ge2,\quad n_2+n_3>3.}
\tag{Two-digit-second-four-tail-DD-domain}
```

公开 first-denominator bound 与同样的 filters 1--5 完整遍历 `2818`
个 divisor triples（最大 `b_1=196812`），只余
`(144,14,4),(224,22,4),(80,30,4),(1520,30,4)`。四组的三个分母
全部偶数。将三个分母同时乘二，分别成为上述八尾证书的前四个 states。
第二分母仍两位、第三分母仍一位，故原 numerator word `mathscr A`
不变；第一分母位数的改变不进入后两 denominator blocks 的权重。
直接从原 parents 核对

```math
\beta'=2\beta,\quad q'=2q,\quad
y_i'=q'a_i/b_i'=y_i,\quad H'=H,
\qquad q'\mathscr A-\beta'H'=2(q\mathscr A-\beta H).
```

sphere 完全不变，word 等式两侧同乘二。因原三个分母已偶，乘二
不添任何 prime support，三处既约性也完全保持；numerator lengths、
`d_3` 与 `k_12` 都不变。因此四尾域的任何原解会给出已关闭八尾域的
原解，矛盾。这是完整 projection 后的严格尺度转移，不是未经审计的
Gaussian flip，也不需要重复一份分子 certificate。

证书命令与覆盖见 [统一核对目录](../CHECKS.md)。

该入口重新生成四尾全部 divisor projection，并逐组核对 digit lengths、
prime supports、`q'=2q,beta'=2beta,y_i'=y_i`，输出 `PASS`。推论仍
只覆盖 `k_12>0,d_3>0` 的 DD 子层。


来源：`SRC-0122:3438–3595`。原文保全，当前论证以本节为准。

<a id="dd-05"></a>
### DD-05　gcd-normal 的两个真实 gap readers

**状态：已严格完成。** 整个 DD gcd-normal tail；odd source 模数的 coefficient stripping 另注明范围。

依赖：[DD-01](dd-model.md#dd-01)、[DD-B02](dd-canonical.md#dd-b02)

核对：`dd-gap-crt`

<a id="dd-05-detail-src-0174-32-1"></a>
#### gcd-normal exact data

写

```math
\kappa=\gamma u,
\qquad
G=\gamma v,
\qquad
(u,v)=1,
```

并令

```math
d_0=(u,Q),
\qquad
u=d_0L,
\qquad
Q=d_0q,
\qquad
(L,q)=1.
\tag{1.1}
```

这里使用 `gcd-normal-exact-small-factor` 已证明的 exact identification：其旧记号 `r` 就是 DD tail normalization 的 `L`。同时

```math
\boxed{\tau=vq,}
\tag{1.2}
```

```math
\boxed{(d_0,v)=1,\qquad(L,v)=1.}
\tag{1.3}
```

令

```math
\omega:=(10^m,b_3)=10^m/L,
```

以及

```math
c_3:=q_{\rm lcm}/b_3.
```

由 tail recovery

```math
b_3=v\omega q,
```

故

```math
\boxed{q_{\rm lcm}=v\omega q c_3.}
\tag{1.4}
```

注意 `omega` 是 `{2,5}`-smooth，但一般**不是**纯 `10` 次幂。后续 decimal phase shifting只能抽取其中的完整 `10`-power `10^{v_{10}(omega)}`；剩余 one-sided `2`/`5` factor必须保留在 coefficient 中。

---

<a id="dd-05-detail-src-0174-32-2"></a>
#### source-gap exact identity直接给 `v | H_sph`

DD gap exact identity为

```math
\boxed{
\mathcal M=q_{\rm lcm}A_{12}10^d
=QH_{\rm sph}+\tau a.
}
\tag{2.1}
```

代入 `(1.1)--(1.4)`：

```math
v\omega q c_3A_{12}10^d
=d_0qH_{\rm sph}+vqa.
```

约去正整数 `q`：

```math
\boxed{
v\omega c_3A_{12}10^d
=d_0H_{\rm sph}+va.
}
\tag{2.2}
```

右边说明

```math
v\mid d_0H_{\rm sph}.
```

由 `(d_0,v)=1`：

```math
\boxed{v\mid H_{\rm sph}.}
\tag{v-H}
```

定义

```math
\boxed{H_{\rm sph}=vH_0,\qquad H_0\in\mathbf Z_{>0}.}
\tag{2.3}
```

把 `(2.3)` 代回 `(2.2)` 并约去 `v`：

```math
\boxed{
\omega c_3A_{12}10^d
=a+d_0H_0.
}
\tag{D0-parent}
```

因此得到第一个 source residue：

```math
\boxed{
 a\equiv \omega c_3A_{12}10^d\pmod{d_0}.
}
\tag{D0-residue}
```

---

<a id="dd-05-detail-src-0174-32-3"></a>
#### sphere gap给互素 `v`-residue

因为

```math
y_3=a_3\frac{q_{\rm lcm}}{b_3}=a_3c_3,
```

而 DD gap normalization为

```math
H_{\rm sph}-y_3=La,
```

结合 `H_sph=vH_0`：

```math
\boxed{
vH_0=a_3c_3+La.}
\tag{V-parent}
```

模 `v`：

```math
\boxed{La\equiv-a_3c_3\pmod v.}
\tag{V-residue}
```

由 `(L,v)=1`：

```math
\boxed{
a\equiv-a_3c_3L^{-1}\pmod v.}
\tag{V-residue-unit}
```

又 `(d_0,v)=1`，所以 `(D0-residue)` 与 `(V-residue-unit)` 由 CRT 唯一确定一个

```math
\boxed{\rho_a\in[0,d_0v)}
\tag{3.1}
```

满足

```math
\boxed{a\equiv\rho_a\pmod{d_0v}.}
\tag{Gap-CRT}
```

这是两个**不同 coprime moduli** 对同一个 gap quotient 的 exact global reconstruction；本文不把它们当两份 p-adic height payer，只使用其 CRT location。

---

<a id="dd-05-detail-src-0174-32-4"></a>
#### small-gap / large-gap 二分

<a id="dd-05-detail-src-0174-32-5"></a>
#### small-gap branch

若

```math
\boxed{0<a<d_0v,}
\tag{4.1}
```

则 `(Gap-CRT)` 立即升级成 ordinary exact lift：

```math
\boxed{a=\rho_a.}
\tag{Gap-CRT-lock}
```

特别地，若 computed residue `rho_a=0`，则与 `a>0` 矛盾，该 fiber为空。

<a id="dd-05-detail-src-0174-32-6"></a>
#### large-gap branch

若

```math
\boxed{a\ge d_0v,}
\tag{4.2}
```

exact small-factor normalization为

```math
\boxed{
F_-=L(u+2v)\,a\frac{g_*}{v},
\qquad \frac{g_*}{v}\in\mathbf Z_{>0}.
}
\tag{4.3}
```

由 `u=d_0L`、`a>=d_0v`：

```math
F_-
\ge L(u+2v)d_0v
=uv(u+2v)
>u^2v.
\tag{4.4}
```

而 gcd-normal tail window给

```math
\boxed{Q<u/v\le10Q,}
\tag{4.5}
```

所以 `u>Qv`。代入 `(4.4)`：

```math
\boxed{F_->Q^2v^3.}
\tag{Large-gap-Fminus}
```

这严格强于 universal multiplicative lower

```math
F_->Qv^2.
```

---

<a id="dd-05-detail-src-0174-32-7"></a>
#### large-gap height consequence

由 decimal lengths

```math
Q\ge10^{S-1},
\qquad
G\ge10^{S-2},
```

且

```math
v=G/\gamma,
```

记

```math
\Gamma:=\frac{\log_{10}\gamma}{S}.
```

则 `(Large-gap-Fminus)` 给

```math
\boxed{
\frac{\log_{10}F_-}{S}
\ge5-3\Gamma-o(1).
}
\tag{5.1}
```

与 d-dominant Archimedean upper

```math
\log_{10}F_-<4S+2m-n+O(1)
```

联立：

```math
\boxed{
\frac nS
\le-1+2\frac mS+3\Gamma+o(1).
}
\tag{Large-gap-slope}
```

旧 universal multiplicative lower只给

```math
\frac nS\le1+2\frac mS+2\Gamma+o(1).
```

二者目标差为

```math
(-1+2M+3\Gamma)-(1+2M+2\Gamma)=\Gamma-2.
```

而 `gamma|G`，故 `Gamma<=1+o(1)`。所以在 large-gap branch，本文的新 slope inequality具有至少约一整份 normalized `S` 的严格余量。

---

<a id="dd-05-detail-src-0174-32-8"></a>
#### odd `d_0` source 的 coefficient-stripped modulus

现在回到 second-Schmidt odd non-decimal support。固定

```math
p\nmid10,
\qquad p\mid d_0.
```

沿用 `tail-rough-d0-allocation` 的 notation：

```math
E=v_p(b_1)=v_p(b_2),
\quad
j=v_p(b_3),
\quad
c=v_p(C_Q),
```

其中

```math
C_Q=Q/(b_1,b_2).
```

并令

```math
t=v_p(A_{12}).
```

旧 exact ledger给

```math
\boxed{v_p(d_0)=E+c-j,}
\tag{6.1}
```

以及

```math
\boxed{v_p(c_3)=(E-j)_+.}
\tag{6.2}
```

因为 `p` 为 non-decimal prime，`omega` 是 p-unit。故 `(D0-parent)` 左侧 coefficient

```math
\omega c_3A_{12}
```

在 p 处深度为

```math
\boxed{s_p=(E-j)_++t.}
\tag{6.3}
```

定义 stripping 后的 residual exponent

```math
\boxed{
r_p^{(d_0)}
:=\bigl(v_p(d_0)-s_p\bigr)_+.
}
\tag{6.4}
```

代入 `(6.1),(6.3)`：

```math
\boxed{
r_p^{(d_0)}
=\bigl(c-t-(j-E)_+\bigr)_+.
}
\tag{D0-local-depth}
```

若 `r_p^(d0)>0`，则 `s_p<v_p(d_0)`；由 `(D0-parent)` 的 unit `10^d` 可知两边要能相差 `p^{v_p(d0)}`，必有

```math
\boxed{v_p(a)=s_p.}
\tag{6.5}
```

所以除去 `p^{s_p}` 后确实留下一个 coefficient/right-side 都为 p-unit 的模 `p^{r_p^(d0)}` source residue。

同时

```math
r_p^{(d_0)}\le c,
```

故全局 modulus

```math
\boxed{
D_{d_0}:=\prod_{p\mid\operatorname{core}_{10}(d_0)}p^{r_p^{(d_0)}}
}
\tag{6.6}
```

满足

```math
\boxed{D_{d_0}\mid C_Q.}
\tag{6.7}
```

这点非常重要：虽然 reader源自更大的 `d_0`，stripping 后留下的有效 source modulus仍落回 primitive prefix modulus `C_Q`，所以可以继续合法使用 prefix block folding。

---

<a id="dd-05-detail-src-0174-32-9"></a>
#### 相比旧 `C_Q` Euclidean modulus精确恢复 `E` 层

旧 Euclidean coefficient stripping在同一 prime给

```math
\boxed{
r_p^{(E)}=(c-\max(E,j)-t)_+.}
\tag{7.1}
```

而

```math
\max(E,j)=E+(j-E)_+.
```

所以在取 positive part之前：

```math
\boxed{
 c-t-(j-E)_+
=
\bigl(c-\max(E,j)-t\bigr)+E.
}
\tag{7.2}
```

因此

```math
\boxed{r_p^{(d_0)}\ge r_p^{(E)}.}
\tag{7.3}
```

新 `d_0` reader恰好把旧 `C_Q` coefficient中被 `q_lcm` denominator maximum吞掉的 prefix-common depth `E` 恢复进 source modulus。

---

<a id="dd-05-detail-src-0174-32-10"></a>
#### corrected split 中 `D_{d_0}` 覆盖全部 `X_N X_H`

使用 `dd-corrected-hard-source-split` notation。

<a id="dd-05-detail-src-0174-32-11"></a>
#### hard support `h>0`

hard ledger为

```math
\boxed{c=h+2t+n_0+M+j,\qquad M=\max(E,j).}
\tag{8.1}
```

若 `E>=j`：

```math
r_p^{(d_0)}=c-t
=h+t+n_0+E+j
\ge h+n_0.
```

若 `j>E`：

```math
\begin{aligned}
r_p^{(d_0)}
&=c-t-(j-E)\\
&=h+t+n_0+j+E\\
&\ge h+n_0.
\end{aligned}
```

所以所有 hard source + hard prefix-norm exponent都进入 `D_d0`。

<a id="dd-05-detail-src-0174-32-12"></a>
#### soft prefix-norm support `e_N>0,h=0`

corrected split定义本身给

```math
e_B=t,
\qquad e_a=\alpha,
```

以及

```math
x=t+\alpha+e_N+e_3.
\tag{8.2}
```

若 `j>E`，由 source-excess identity

```math
c=x+j+E
```

得到

```math
\begin{aligned}
r_p^{(d_0)}
&=c-t-(j-E)\\
&=\alpha+e_N+e_3+2E\\
&\ge e_N.
\end{aligned}
```

若 `E>=j`，则 `e_3=0` 且

```math
c=x+2j,
```

故

```math
\begin{aligned}
r_p^{(d_0)}
&=c-t\\
&=\alpha+e_N+2j\\
&\ge e_N.
\end{aligned}
```

因此全局严格有

```math
\boxed{X_NX_H\mid D_{d_0}.}
\tag{D0-covers-NH}
```

这是相对旧 Euclidean modulus的主要结构升级：不再留下 `X_{N,D}|(b_1,b_2)` 的 denominator-common escape。

---

<a id="dd-05-detail-src-0174-32-13"></a>
#### decimal circular normalization 的正确边界

因为 `D_d0|C_Q`，在 `D_d0` 上 primitive prefix relation

```math
u_1 10^{m_2}\equiv-u_2
```

仍可用于 exponent folding，且 `u_1,u_2` 为 target units。

但必须注意：`omega` 只保证 `{2,5}`-smooth，不保证是纯 `10` 次幂。定义

```math
c_{10}^{(d_0)}:=v_{10}(\omega c_3A_{12}),
\qquad
s_{10}^{(d_0)}:=v_{10}(a),
```

其中

```math
v_{10}(N):=\min(v_2(N),v_5(N)).
```

只有这两份完整 decimal powers可向 exponent搬移；其余 one-sided smooth part保留在 unit coefficient中。

因此和前一 circular theorem完全相同的离散 interval argument给一个 normalized exponent

```math
\boxed{r_{d_0,\rm circ}\ge0}
```

满足

```math
\boxed{
r_{d_0,\rm circ}
\le
\max\left(
0,
\left\lfloor
\frac{m_2-c_{10}^{(d_0)}-s_{10}^{(d_0)}}2
\right\rfloor
\right)
\le\frac{m_2}{2}.
}
\tag{D0-circular-range}
```

并存在 target-unit coefficients `A_d,B_d` 使

```math
\boxed{
D_{d_0}\mid A_d10^{r_{d_0,\rm circ}}-B_d,
\qquad
(A_dB_d,D_{d_0})=1.
}
\tag{D0-circular-reader}
```

所以若

```math
D_{d_0}>10^{r_{d_0,\rm circ}},
```

则得到 ordinary exact source-phase lock；若 ordinary criterion失败，则由 `(D0-covers-NH)`：

```math
\boxed{
X_NX_H
\le D_{d_0}
\le10^{r_{d_0,\rm circ}}.
}
\tag{D0-failure}
```

结合现有 corrected third-gap bootstrap

```math
3\log F_-+\log(X_NX_H)\ge3S-o(S)
```

得到

```math
\boxed{
\log F_-
\ge S-\frac13r_{d_0,\rm circ}-o(S).
}
\tag{D0-failure-Fminus}
```

由于 `r_d0,circ<=m2/2<=S/2`，粗化为 `5S/6-o(S)`。这**不取代**前一 `7S/8` circular-failure lower；后者通过保留并再收费 denominator gcd 得到更强的 worst-case constant。本文 d0-reader的主要价值是：

1. source modulus更大；
2. `X_NX_H` 无 denominator-common escape；
3. ordinary-lock branch更容易触发；
4. 和 coprime `v`-residue一起直接控制 gap quotient `a`。

不能把同一 prefix-common `E` 同时当成新 modulus surplus与额外 independent height payer重复收费。

---


来源：`SRC-0174:32–709`。原文保全，当前论证以本节为准。
