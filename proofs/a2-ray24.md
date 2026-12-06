# A2 核心开放射线：$r=24$

两位有效数字第二分母经 [a2-special-denominators.md](a2-special-denominators.md) 归约后唯一保留的双减射线为

$$b_1=1,\quad a_1=2,\quad b_2=24\cdot 10^{2E-1},\quad b_3=8\cdot 10^{3E-1},\quad (m_2,m_3)=(2E+1,3E),\quad E\ge 3.$$

目前 **$3 \le E \le 200000$ 已通过二维格点扫描与自认证素因子筛全部关闭**（$E \ge 200001$ 待证）。在解析与有效化方面，本文无条件关闭大公因数 $q \ge z^{1-\varepsilon}$、曲面上任意次数亏格 $\le 1$ 曲线、任意显式三次关系、$|c|\le 4$ 三次式以及乘法窗 $[E_1, \frac{38}{37}E_1-4]$；在几何结构上，将射线精确化归为 Cayley 四节点三次曲面的 8 点爆破 $\mathcal S_1$ 上的 $+\frac13$ Vojta 缺损，从而在**有效 Vojta 主猜想与有效 Mordell 猜想下可完全判定**；同时严格封堵单辅助多项式、任意次数二维 $\mathbb Q$-子空间、单纯同余/互反律与经典三项 $abc$ 等六类标准方法。

校验工具集中在 [cayley_vojta.py](../checks/ray24/cayley_vojta.py)、[contact_subspace.py](../checks/ray24/contact_subspace.py)、[quaternion_lifts.py](../checks/ray24/quaternion_lifts.py) 与 [lattice_scan.py](../checks/ray24/lattice_scan.py)。

---

## 1. 双向整数恢复与 $E \le 200000$ 格点证书

## 1. 双向整数恢复与平方和范数准则

记 $z=10^E$，$M=\frac{12}{5}z^2,\ b=\frac{4}{5}z^3,\ q=3b$，第二、三分子记为 $N,a$。双减 gap 给出 $v_2(H-3a)=2E-1,\ v_5(H-3a)=2E$，即 $H-3a = \frac{z^2}{2}k$（$k \in \mathbf Z_{>0}, \gcd(k,10)=1$）。代回原 word 与球面得到与原 Exact Lift **精确等价**的双向整数系统：

$$P(N,k,z) := 31N^2 - 60zNk + \left(1+\frac{31}{4}z^2\right)k^2 - 120z^3k + \frac{17856}{25}z^4 = 0,$$

$$L := 120z^3 + 60Nz - \left(1+\frac{31}{2}z^2\right)k = 93a,\qquad \gcd(N,30)=\gcd(k,310)=1,$$

$$\frac{24}{25}z^2 < N < z^2,\qquad 5z < k < \frac{174}{31}z,\qquad z^3 \le a < \frac{21}{20}z^3.$$

（窗界来源：由 $F(s)=\frac{625(2+s)^2}{961}-4-\frac{25s^2}{144}$ 单调递增且 $F(24/25)<25/16$、$\frac{16}{25}F(1)<441/400$ 给出 $N,a$ 界，再由球面与 word 式压出 $k$ 界。）进一步，由球面右侧 $N^2 + (24z^2/5)^2$ 为原始平方和，知 **$k$ 的所有素因子必为 $1 \pmod 4$**。

令 $X = 31N - 30zk$，$a_0=\frac{2639}{4},\ b_0=3720,\ c_0=\left(\frac{744}{5}\right)^2$，$d=a_0z^2-31,\ J=b_0z^3,\ c=c_0z^4$，二次式化为：

$$X^2 = dk^2 + Jk - c \qquad (5z < k < 6z,\ -139z^2 < X < -119z^2).$$

**平方和范数恒等式与 $\mathbf Z_p$ 可行性等价**：记 $S_E = 816\cdot 100^E - 31$、$\Delta=2639z^2-124$、$Y=\Delta k+7440z^3$、$V=\frac{2976}{5}z^2$，直接配方得：

$$Y^2 + (50zX)^2 = S_E\bigl(V^2 + (4X)^2\bigr), \qquad \Delta_{\rm dec} = \left(\frac{4}{5}z^4\right)^2 S_E.$$

1. **有理弧与局部等价**：在 $E \ge 3$ 的严格开实窗内（以 $N/z^2 = 49/50$ 为中心）存在有理解 $\iff S_E$ 为两有理数平方和 $\iff$ 对所有 $p \equiv 3\pmod 4$ 有 $v_p(S_E) \equiv 0 \pmod 2 \iff$ 系统在全部有限素点 $\mathbf Z_p$ 同时有满足互素条件的局部解。
2. **四个无限指数排除类**：取素数 $p \equiv 3\pmod 4$，当 $E \equiv r_p \pmod{d_p}$ 且 $E \not\equiv r_{p^2} \pmod{d_{p^2}}$ 时 $v_p(S_E)=1$ 矛盾。这排除 $p=19\ (9,6;171,96)$、$p=71\ (35,9;2485,1549)$、$p=79\ (13,9;1027,815)$、$p=139\ (23,5;3197,189)$ 四个无限剩余类（括号内为 $(d_p,r_p;d_{p^2},r_{p^2})$）。
3. **$E=13$ 与 $E \le 200000$ 的关闭**：$S_{13} = 83674539967313^2 + 273127390353400^2$ 通过分母范数筛且在开弧内有有理解（如 $t=-4/9$）。但 $3 \le E \le 12$（奇素因子试除与 $E=3$ 窗口枚举）及 $13 \le E \le 200000$（通过 Newton 截断平方根 $s^2 \equiv -31 \pmod{10^{3E+e_0}}$ 在 8 条模 $z^4/25$ 仿射格上做二维 Gauss 归约，配合 $p \le 300000$ 自认证范数筛）已完全排除原整数解。


<a id="a2-f13"></a>
### A2-F13　\(r=24\) 射线至 \(E=200000\) 的固定平方根截断格点证书

**状态：有限证书。** [A2-G14](a2-special-denominators.md#a2-g14) 唯一未排除族
`r=24`（\(b_1=1,a_1=2,b_2=24\cdot10^{2E-1},b_3=8\cdot10^{3E-1}\)）在全部
\(13\le E\le200000\)（199,988 个指数）上为空。结合 $3\le E\le 12$ 的奇素因子与窗内枚举，已无条件排除全部
\(3\le E\le200000\)；当前剩余范围推进至 \(E\ge200001\)。

依赖：[A2-G14](a2-special-denominators.md#a2-g14)、
[A2-G15](a2-special-denominators.md#a2-g15)、
[A2-G16](a2-special-denominators.md#a2-g16)、
模 $z^4/25$ 二维格点扫描。
校验脚本：[lattice_scan.py](../checks/ray24/lattice_scan.py)（封装编译 [lattice_scan.cpp](../checks/ray24/lattice_scan.cpp)，默认模式以 UBSan + `-DVERIFY_SLOPE` 核对 $13\le E\le 2000$ 与 $E=1285$ 边界，`--full` 覆盖 $13\le E\le 200000$）。

#### 共用固定平方根与截断格点覆盖

在 \(p=2,5\) 处固定 \(\sqrt{-31}\) 的单一截断平方根 \(s\)，使
\(s^2\equiv-31\pmod{10^{3E+e_0}}\)（\(e_0\ge0,E\ge e_0+7\)），并令
\(D=2639(z^2/8)k+1860z^3\)。由

```math
\left(sk+\frac Ds\right)^2=dk^2+3720z^3k-\frac{D^2}{31},
```

[A2-G16](a2-special-denominators.md#a2-g16) 原方程右端在 2 处同余到
\(2^{4E-6}\)、在 5 处同余到 \(5^{4E-2}\)。因奇根的和与差在 2 处恰有
一层赋值，原整数 \(X\) 必满足某组局部符号对应的同余

```math
X\equiv\bigl(s+2639(z^2/8)s^{-1}\bigr)k+1860z^3 s^{-1}
\pmod M,\qquad M=10^{3E+e_0},
```

其在 2 处至少保留 \(4E-7\) 层、在 5 处保留全部 \(4E-2\) 层
（由 \(E\ge e_0+7\) 保证 \(3E+e_0\le4E-7\le4E-2\)）。两种整体符号翻转
对应两条斜率和两个实盒，故只需在最大指数 \(E_{\max}\) 处作一次
\(3E_{\max}+e_0\) 位牛顿提升与 CRT，即可按 \(E\) 递减沿
`RootSequence` 逐位截断并复用同一根与逆元，无须对每个 \(E\) 重新求逆。

进一步将模 \(M=10^{3E+e_0}\) 下的斜率与偏移分别按 \(z\) 作带余除法：
\(r=z a+r_a,c=z b+r_b\)（\(0\le r_a,r_b<z\)），置
\(X=\pm\bigl(z(y+b)+r_a k+r_b\bigr)\)。于是在模 \(M/z=10^{2E+e_0}\)
的二维格 \((1,a),(0,M/z)\) 上，\(5z<k<6z\) 与 \(-139z^2<X<-119z^2\)
以及 \(0\le r_a k+r_b<6z^2+z\) 给出扩大后绝不漏点的整数矩形盒：

```math
5z\le k\le 6z,\qquad
\begin{cases}
-145z-1-b\le y\le -119z-b & (\text{正号}),\\
113z-1-b\le y\le 139z-b & (\text{负号}).
\end{cases}
```

C++ 使用公开 GMP 接口（`euclid_batch` + 二维 Gauss 约化）缩短基向量，
利用行列式逆矩阵在盒四角取精确整数系数边界并穷尽全部互素点 \((k,y)\)，
再回代精确检查 \(X^2=dk^2+3720z^3k-(744z^2/5)^2\)、\(N,a\) 整数性、
既约性与全部原窗口。

#### 自认证分母范数筛与独立交叉审计

对于给定区间的指数 \(E\)，若存在素数 \(p\le 300000\)（\(p\equiv3\pmod4\)）
满足 \(p\mid S_E\) 且 \(p^2\nmid S_E\)（\(S_E=816\cdot100^E-31\)），则由
[A2-G15](a2-special-denominators.md#a2-g15) 直接排除该指数。C++ 在读入
此类素数见证时，重新以完全试除验证 \(p\) 的素性并利用 128 位模幂独立
核对 \(v_p(S_E)=1\)，不信任外部未验证输入；未命中范数阻塞的指数全部
进入上述精密二维格枚举。

附加深度 `extra` 的必要性由 `E=1285` 边界直接证实：若仅用模 \(z^3\)
（`extra=0`），`lattice_scan.py` 仍给出 38 个粗盒格点（其中即包含满足
\(N,L/93\) 与实窗、仅在 2/5 处亏一层深度的松弛点）；一旦取 `extra>=4`
即归零。此外：
- `lattice_scan.py` 在 UBSan 与 `-DVERIFY_SLOPE`（独立校验每步递推斜率与
  直接公式一致）下完整覆盖 \(13\le E\le 18\)（`extra=6`）及
  \(19\le E\le 2000\)（`extra=12`），并与 独立高精度格计算 在
  \(E=13,26,1000\) 一致；
- 独立 `B_377` 正定 Gram 矩阵 [quaternion_lifts.py](../checks/ray24/quaternion_lifts.py) 独立排除
  \(3\le E\le 100\)；
- `lattice_scan.py --full`（以及等价逻辑的分块并行扫描）覆盖全部
  \(13\le E\le 200000\)，零本原格点、零原整数解。

---

## 2. 有效子域、低亏格曲线与初等行列式退化

<a id="a2-g24"></a>
### A2-G24　\(r=24\) 的有效子域、一致单指数重数界与无 Siegel 三次子空间过滤

**状态：已严格完成。** 记 \(z=10^E\)（\(E\ge3\)）、
\(C_z=62-(2639/4)z^2\)、\(T=C_z k-3720z^3\) 与
\(q=\gcd(X,T)>0\)。对 [A2-G16](a2-special-denominators.md#a2-g16) 的全体 \(r=24\) 原整数候选：

1. **大公因数子域的有效排除**：结合 Calegari–Dimitrov–Tang 定理 1.1
   （[arXiv:2510.04156](https://arxiv.org/abs/2510.04156)），存在可有效
   计算的绝对常数 \(C>0\) 与 \(\varepsilon>0\)，使充分大 \(E\) 均满足
   \(E\le C(1+h(\rho))\) 且 \(q<z^{1-\varepsilon}\)；一切满足
   \(q\ge z^{1-\varepsilon}\) 的无界子域可有效排除。反之，仅按
   `O_K` 内大小为 \(O(z)\) 的整数鸽巢计数即有约 \(10^E\) 个元素满足
   \(|\gamma(\xi/\bar\xi)-1|\le 10^{-E}\)，故单靠固定线性型下界或移动陪集
   定理不能封闭小 \(q\) 区域。
2. **一致单指数重数界**：对每个给定 \(E\)，二维格点扫描（见 [A2-F13](#a2-f13)）
   的齐次格（含 8 个平方根）满足 \(\lambda_1\gg z^2\)；因此每个给定
   \(E\) 仅有 \(O(1)\) 个满足窗口的整数解。
3. **无 Siegel 定理的三次子空间过滤与显式关系的有效关闭**：在
   [A2-G19](a2-special-denominators.md#a2-g19) 的 19 维三次型商空间 \(V\) 中，两支的泛点接触阶
   滤过与双支多边形给所有可能零化子空间 \(R_\infty\ge R_p\)，故无须
   Siegel 定理即可在至多 5 步真子空间递降内证明有限性；进一步地，任意
   显式给定的 \(F_6\) 三次关系或 \(F_7\) 圆锥关系均存在有效的 \(E\)
   上界。一般子空间的未知方程仍在非有效定量区间外。

依赖：[A2-G15](a2-special-denominators.md#a2-g15)、[A2-G16](a2-special-denominators.md#a2-g16)、[A2-G19](a2-special-denominators.md#a2-g19)、
[A2-G20](a2-special-denominators.md#a2-g20)、[A2-G22](#a2-g22)、[A2-G23](#a2-g23)。
外部输入：[Calegari–Dimitrov–Tang Theorem 1.1](https://arxiv.org/abs/2510.04156)、
[Bérczes–Evertse–Győry Theorem 2.2](https://arxiv.org/pdf/1301.7168)、
[p 进子空间定理](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf)。
校验脚本：[contact_subspace.py](../checks/ray24/contact_subspace.py)（核对 19 维滤过维数、$F_6/F_7$ 恒等式、删去权余量、任意次 savings 及短向量界）。

#### 移动陪集界与小 \(q\) 鸽巢障碍

沿用 [A2-G22](#a2-g22) 的 \(\rho=\xi/\bar\xi\) 与
\(\gamma=(\pi_2/\bar\pi_2)^{m_2}(\pi_5/\bar\pi_5)^{m_5}\)。由于 2、5 在
\(K=\mathbf Q(\sqrt{-31})\) 中分裂，两个共轭互素的素幂给出
\(h(\gamma)=\frac32(m_2\log2+m_5\log5)=2\log z+O(1)\)。无穷处
\(|1-\rho\gamma|\asymp z^{-1}\)，因此在充分大 \(E\) 上有
\(|1-\rho\gamma|\le H(\gamma)^{-1/3}\)。由 Calegari–Dimitrov–Tang
Theorem 1.1 的移动陪集界，对四种 2、5 素理想取向共用有效绝对常数
\(C\)，得

```math
\boxed{E\le C\bigl(1+h(\rho)\bigr),\qquad h(\rho)=\log z-\log q+O(1).}
```

于是存在有效 \(\varepsilon>0\)，使充分大 \(E\) 的候选必满足
\(q<z^{1-\varepsilon}\)。这改进并关闭了所有大公因数情形。

然而对于小 \(q\)，在 \(\mathcal O_K=\mathbf Z[(1+\sqrt{-31})/2]\) 中，
半径 \(\le C_0 z\) 的圆盘内约有 \(c_1 z^2\) 个格点 \(\xi\)，对应
约 \(c_1 z^2\) 个单位圆上的比值 \(\xi/\bar\xi\)。按辐角将单位圆分成
\(\asymp z\) 个弧长为 \(z^{-1}\) 的区间，鸽巢原理保证与任一固定角度
\(\gamma^{-1}\) 相距至多 \(O(z^{-1})\) 的小高度格点 \(\xi\)（从而
\(q=O(1)\)）在每个 \(E\) 至少有 \(\asymp z\) 个；仅利用 \(|\xi|\asymp z\)
与 2、5 指数逼近而不用原多项式 \(X^2=F\) 的全局整数性，无法压低这批
伪解。

#### 一致单指数重数界

对任一固定 \(E\) 及模
\(M=z^4/25\) 下的八个平方根 \(r\) 之一，设两个整数格点 \((k,X)\) 和
\((k',X')\) 落在盒 \(5z<k<6z,-139z^2<X<-119z^2\) 且满足
\(X\equiv rk+c_r\pmod M\)。其差 \((k_1,X_1)=(k-k',X-X')\) 满足齐次
同余 \(X_1\equiv rk_1\pmod M\)。若 \(|k_1|<z/150\) 且
\(|X_1|<z^2/10\)，则

```math
|X_1^2-d k_1^2|<\left(\frac1{100}+\frac{660}{22500}\right)z^4
=\frac{59}{1500}z^4<\frac{z^4}{25}=M,
```

这里使用 \(0<d=2639z^2/4-31<660z^2\)。由于 \(M\mid(X_1^2-d k_1^2)\)，
唯一可能是 \(X_1^2=d k_1^2\)。但 \(d\equiv -31\equiv8\pmod{13}\) 永非
模 13 平方，故强迫 \(k_1=X_1=0\)。因实盒宽为 \(z\)、高为 \(20z^2\)，
由边长 \((z/150)\times(z^2/10)\) 的网格覆盖即知每条同余至多含
\(150\cdot 200\) 个点，八条格合计至多含固定常数个解。

#### 19 维三次商空间滤过、降维终止与显式 \(F_6,F_7\) 有效化

沿用 [A2-G19](a2-special-denominators.md#a2-g19) 的齐次坐标 \((X,k,z^2k,z^3)\)。第二坐标归一
后记 \((u,w,t)=(X/k,z^2,z^3/k)\)，\(q=u^2+31-Aw-Bt\)，三次关系为
\(wq+ct^2=0\)。19 维商空间 \(V\) 中每个元素可唯一写为

```math
A_0(w,t)+uB_0(w,t)+q(c_0+c_1 t+c_2 u),\qquad
\deg A_0\le3,\ \deg B_0\le2.
```

按正支 \(u=s+O(z^2)\) 的形式 \(z\) 阶，零化子空间 \(F_j\subset V\)
（接触阶 \(\ge j\)）的分次维数经逐阶检验（符号对称用于负支）精确为：
阶 \(0,2,3,4,5,6,7,8,9\) 分别消去维数 \(2,2,2,4,2,3,2,1,1\)。记任意
非零有理子空间 \(W\subset V^*\) 的零化空间 \(A_W\subset V\)。若
\(W\) 承载无穷多个原解，沿紧致子序列取 \(p=2,5\) 处的单位极限得：
\(A_W\subset F_4\)，\(A_W\cap F_5=A_W\cap F_6\)，\(A_W\cap F_8=0\)，
且按阶 \(4,6,7\) 的分次维数满足 \(n_4\le2,n_6\le1,n_7\le1\)
（特别 \(\dim A_W\le4\)）。

在无穷点取 [A2-G19](a2-special-denominators.md#a2-g19) 权重 \((2,1,3,3)\)，删除 \(wu^2\)，
总权 128；在 \(p=2,5\) 取 \((u',v,w,t)\) 权重 \((4,0,2,3)\)，删除
\(vt^2\)，总权 129。无穷点贪心删去权和 \(R_\infty\) 满足：对 \(n_4\le1\)
有 \(R_\infty\ge 6n_4+9(n_6+n_7)\ge R_p\)；对 \(n_4=2,n_6+n_7=0\)
（记 \(A_W\) 最高权 \(M\in\{6,7,8,9\}\)），\(R_\infty\ge M+6\)，而由
[A2-G23](#a2-g23) 对 \(g=k^3f\in R_{\le M}\) 的双支不等式
\(3v_\pm(g)+v_\mp(g)\le4M\) 及 \(v_\mp(g)\ge4\) 得局部删除最高权
\(\le\lfloor(4M-4)/3\rfloor\le M+1\)，从而 \(R_p\le M+5<R_\infty\)；
对其余 \(n_4=2\) 情形，\(R_\infty\ge 12+9(n_6+n_7)\ge 14+6n_6+7n_7\ge R_p\)。
故降到商 \(V/A_W\) 后仍有绝对值乘积 \(O(z^{-1})\)，\(p\) 进子空间定理
在至多 5 步真子空间缩减内终止，无须再援引 Siegel 定理。此外在任意次
数 \(d\) 的单项式基上，删去 \(wu^2\) 与 \(vt^2\) 的总权重差恰为
\(W_\infty(d)-W_p(d)=-\binom d3\)，随 \(d\) 保持严格负节省，但仍受限于
子空间定理本身的非有效性。

最后，一旦任何给定的非零 \(F_7\) 关系 \(\alpha z^2+\beta zk+\gamma k^2=\delta c\)
或 \(F_6\) 关系 \(hX+P_3(z,k)+L_1(z,k)=0\) 的系数已知，均可有效解出 \(E\)：
- 对 \(F_7\)：\(\gamma\delta=0\) 由 \(k\) 的 2、5 单位性或有理比直接
  处理；\(\gamma\delta\ne0\) 时配方 \((2\gamma k+\beta z)^2-(\beta^2-4\alpha\gamma)z^2=4\gamma\delta c\)，
  当判别式 \(D\ne0\) 时化为固定二元 \(S\)-单位方程 \(U-V=1\) 有效求解，
  \(D=0\) 时得仿射线 \(k=mz+b\)，代回 \(X^2=F(z)\) 分别按无平方部分
  次数 \(\ge3\)（Bérczes–Evertse–Győry）、\(2\)（Calegari–Dimitrov–Tang
  固定目标 \(S\)-单位）、\(1\)（二元 \(S\)-单位）有效界住 \(z\)。
- 对 \(F_6\)：记 \(x=k/z,Y=z^2\)，消去 \(X\) 得 \(V^2=\Delta(x)\)，
  分别按 \(\Delta\) 的无平方部分次数 \(\ge3\)（超椭圆有效高度界）、\(2\)
  （化为有界模的固定域 \(S\)-单位 \(U\) 及 \(Y(U)\) 的零极点方程）、
  \(1\)（\(W^2=a_1x+a_0\) 配合 \(v_5(Y)=2E\) 与多项式共轭消去）、\(0\)
  （退化为 \(Y(x)\) 有理函数，由 \(v_5(x)=-E\) 与原方程常项排除）全部
  有效定界。

全射线的唯一有效缺口是如何从已知系数构造或有效界出首个异常子空间，
Evertse–Ferretti 的扭曲高度定理只对最大斜率子空间给出有效限制而不能
覆盖全部低高度异常曲面。

<a id="a2-g25"></a>

### 任意给定的异常三次关系都能有效求解

**定理。** 令 $\mathbf v=(X,k,z^2k,z^3)$。给定任意一个有理系数齐次三次式 $G$，只要 $G(\mathbf v)$ 在原曲面上不恒为零，就有算法求出满足 $G(\mathbf v)=0$ 的全部 $r=24$ 原解，包括一个可计算的指数上界。这里允许整个 19 维商空间内的关系。

**一、消去 $X$。** 写 $D(z,k)=(a_0z^2-31)k^2+b_0z^3k-c_0z^4$。用 $X^2=D$ 将 $G(\mathbf v)$ 写为 $U+XV$，再将 $U,V$ 除以最大的公共 $z$ 幂 $z^j$，仍记商为 $U,V$。有 $\deg_k U\le3,\ \deg_k V\le2$。$R=U^2-DV^2$ 非零，因为 $D$ 作为 $k$ 的二次式在 $\mathbb Q(z)$ 上判别式非零，从而在 $\mathbb Q(z,k)$ 中非平方。变换 $(z,k,X)\mapsto(-z,-k,-X)$ 把 $\mathbf v$ 变为 $-\mathbf v$，故 $R(-z,-k)=R(z,k)$，且 $U(0,k)$ 和 $kV(0,k)$ 具有相同奇偶性。于是

$$R(0,k)=U(0,k)^2+31\bigl(kV(0,k)\bigr)^2\ne0.$$

若二者为奇多项式，右侧次数至多 6 且含因子 $k^2$。若二者为偶多项式，各自次数至多 2。故 $R(0,k)$ 的**非零根按重数合计至多四个**。

**二、先求解经过两个特殊点的分量。** 在平面射影坐标 $[z:k:t]$ 中记 $O=[0:0:1]$、$I=[0:1:0]$。$R=0$ 的任何给定不可约分量只要经过 $O,I$ 中的一个，就能有效列出其上满足 $z=10^E,\ \gcd(z,k)=1,\ 5<k/z<6$ 的点。证明如下。

坐标直线 $zkt=0$ 上没有候选点，先行删去。设 $B$ 为其余分量经过的上述一点。在光滑射影正规化上，由 Riemann–Roch 可构造一个非常数有理函数 $f$，其极点全部位于 $B$ 的逆像上。取两条交于 $B$ 的坐标直线。对 $O$ 取 $z,k$，对 $I$ 取 $z,t$。在每条直线的补仿射图上，$f$ 在正规化上正则，因而满足以该图上坐标多项式为系数的首一方程。这两个方程都可有效求得，亦可枚举并在函数域中验证。对光滑有理候选点 $[z:k:1]$，在无穷处选 $z$ 图，则 $k/z,1/z$ 有统一界。在任一有限素点，对 $O$ 选 $z,k$ 中为单位的一项，对 $I$ 选 $t=1$。选定图的坐标都是局部整数。两个首一方程的根界于是同时给出 $|f|$ 的实上界和 $f$ 的有理分母上界，后者只涉及系数分母。枚举这些有理函数值并求有限纤维即可。奇点单独代数求解；若一个有理不可约分量几何可约，其有理点位于不同共轭分量的有限交中，也可直接求出。

**三、剩余分量合起来至多四次。** 取不经过 $O,I$ 的全部不同有理不可约因子的乘积 $H$，若乘积为空即已结束。不经过 $O$ 给出 $H(0,0)\ne0$。每个因子都不经过 $I$，故其最高次齐次部分含纯 $k$ 的最高次项，从而 $\deg H=\deg_k H(0,k)$。因 $H(0,k)\mid R(0,k)$，第一步给出 $\deg H\le4$。同时变号保留 $O,I$ 并置换所取因子，由非零常数项比较得 $H(-z,-k)=H(z,k)$。因此

$$H=h_4(z,k)+h_2(z,k)+h_0,\qquad h_0\ne0,$$

其中 $h_i$ 为 $i$ 次齐次式，允许为零。置 $x=k/z,\ y=z^{-2}$，得到

$$h_0 y^2+h_2(1,x)y+h_4(1,x)=0,\qquad x\in\mathbb Z[1/10],\quad y\in\mathbb Z[1/10]^\times.$$

配方的判别式 $h_2(1,x)^2-4h_0h_4(1,x)$ 次数至多 4。去重、分解并略去 $y=0$ 后，各几何不可约分量的正规化亏格至多一。若 $x$ 为常数，其既约分母直接给出 $z$；若 $y$ 为常数，直接检验 $z^{-2}=y$。

**四、有效求解及两端点退化。** 亏格一时，配方所得平方方程的无平方部分有三或四个不同零点，用有效的超椭圆 $S$-整点界即可；剥掉平方因子后，所得有理平方根仍在清除固定系数分母后的 $S$-整数环中。亏格零时，在正规化上删去 $x,y,1/y$ 的全部极点。若至少删去三个几何点，可在其分裂域内把其中三个送到 $0,1,\infty$，解有效的二元 $S'$-单位方程。这里 $S'$ 可计算：所用坐标函数及其逆、以及一减该函数及其逆均在开曲线正规化上正则，首一整方程只引入固定分母。[超椭圆方程的有效高度界](https://arxiv.org/abs/1301.7168)；[Bilu 的有效整点定理及单位方程归约](https://msp.org/ant/2014/8-3/ant-v8-n3-p05-s.pdf)。

其余情形恰删去两个点，分别为非常数 $y$ 的唯一零点和唯一极点，因而都是有理点。取有理参数 $t$ 使这两点为 $0,\infty$，则 $y=c t^m$（$m>0$），$x\in\mathbb Q[t,t^{-1}]$。写 $E=mn+e$，$0\le e<m$，$T=10^n$。逐一求有理根 $\beta^m=10^{-2e}/c$，便有 $t=\beta T^{-2}$，$k=K(T)$ 是已知有理 Laurent 多项式。若 $K=0$ 则违反位数窗。设最低非零项为 $a_j T^j$。对所有有效可定界阈值以上的 $n$，有 $v_2(k)=v_2(a_j)+nj$，故 $j\ne0$ 时由 $v_2(k)=0$ 有效界住 $n$。

最后只余 $K\in\mathbb Q[T]$ 且 $K(0)\ne0$。代回原方程得 $X^2=F(T)=D(10^eT^m,K(T))$，且 $F(0)=-31K(0)^2<0$。若所有根的重数均为偶数，$F$ 在实轴上非正，与原窗 $X\ne0$ 矛盾。否则 $F$ 有一个非零奇重根。写 $n=3l+b$，$0\le b<3$，则 $F(10^b W^3)$ 有至少三个不同的奇重根。除去平方因子后再次应用有效超椭圆界，求出 $W=10^l$ 的上界。所有得到的指数均按第 1 节的整数方程、恢复式、互素和位数条件复核。$\square$

**对全射线的推论。** 在四个坐标的 20 个三次单项式中，用本原整数系数表示关系。若给出一个数 $M$，保证每个待查原解至少满足一条系数绝对值不超过 $M$、在曲面上不恒零的三次关系，即可枚举这些关系并有效求出全部原解。反过来，若已知所有原解满足 $E\le B$，则在任一点 $z=z_0$ 处可取 $G(v_1,v_2,v_3,v_4)=v_2^2(v_3-z_0^2v_2)$，得到 $M=10^{2B}$。这给出了两个有效上界问题之间的双向归约。当前仍缺适用于所有待查点的具体 $M$。

**一个算到底的系数范围。** 在上述 20 个单项式中，若每个整数系数绝对值至多 4，则任何非零 $G$ 都不能在 $E\ge9$ 的原解处消失。令 $r=X/k\in\mathbb Z_5$。原方程给出 $r^2\equiv-31\pmod{5^E}$。将 $G$ 除以 $k^3$，前三个输入比值为 $r,1,z^2$，第四个为 $z^3/k$。按后两个输入的次数展开，在 $z$ 的阶 $0,2,3,4,5$ 中，每一阶只有一组，分别对应 $1,z^2,z^3/k,z^4,z^5/k$。先前各组已消失时，除去本组的 $z$ 幂并模 $5^E$，因 $k$ 是单位，得 $p(r)\equiv0$，其中 $p$ 次数至多 3，系数绝对值至多 4。将 $p(T)$ 除以 $T^2+31$ 的余式记为 $aT+b$，$|a|,|b|\le128$。因
$$5^E\mid b^2+31a^2,\qquad 0\le b^2+31a^2\le524288<5^9,$$
必有 $a=b=0$。次数至多 3 且系数绝对值至多 4 的 $r^2+31$ 的倍式只能是零，故五组依次消失。余项乘以适当公因子后恰为
$$z^3P(k/z)+\lambda X+\mu k=0,$$
其中 $P$ 次数至多 3，全部系数及 $\lambda,\mu$ 的绝对值仍至多 4。对 $x>5$，任一非零这样的 $P$ 都满足 $|P(x)|\ge1$，因为最高项减其余项的绝对值至少为 $x^j-4(1+\cdots+x^{j-1})\ge1$。而 $|\lambda X+\mu k|\le556z^2+24z<z^3$，故 $P=0$。再由 $|X|>119z^2$、$k<6z$ 得 $\lambda=\mu=0$。这迫使 $G=0$，矛盾。结合第 1 节已排除的小指数，此系数范围内的非零关系均无原解。

### 任意次数亏格 $\le 1$ 曲线的有效求解

**定理（任意次数低亏格曲线有效闭域）。** 给定任意一条 $\mathbb{Q}$ 上不可约代数曲线 $C\subset\mathcal{S}$（次数任意，且 $C\not\subset\{v_1v_2v_3=0\}$），记其光滑射影正规化为 $\tilde{C}$。只要几何亏格 $g(\tilde{C})\le1$，就有算法无条件求出 $C$ 上的全部 $r=24$ 原解，包括一个可计算的指数上界。

*证明*。若 $C$ 在 $\overline{\mathbb{Q}}$ 上可约，其全部 $\mathbb{Q}$-有理点必落入共轭不可约分量的有限可计算交集中；奇点亦可直接代数求解。下面设 $C$ 几何不可约，在 $\tilde{C}$ 上置 $y=v_1/v_2=z^{-2}\in\mathbb{Z}[1/10]^\times$、$x=v_2/v_3=k/z\in\mathbb{Z}[1/10]$。若 $y$ 为常数，直接由 $z^{-2}=y$ 确定唯一 $E$ 并调用第 1 节有限格核查。设 $y$ 非常数，记 $D_y=\operatorname{supp}(\operatorname{div}(y))$（$|D_y|\ge2$）。由于 $y:\tilde{C}\setminus D_y\to\mathbb{G}_m$ 是有限态射，开曲线正则环 $\mathcal{O}(\tilde{C}\setminus D_y)$ 在 $\overline{\mathbb{Q}}[y,y^{-1}]$ 上整。

- **亏格一（$g(\tilde{C})=1$）**：在可计算有限扩域 $K_C/\mathbb{Q}$ 上取一点 $O\in D_y$，由 Riemann–Roch 构造光滑 Weierstrass 模型 $Y^2=X^3+AX+B$（$A,B\in\mathcal{O}_{K_C}$，$4A^3+27B^2\ne0$，无穷远点为 $O$）。因 $X,Y\in\mathcal{O}(\tilde{C}\setminus D_y)$，二者满足 $K_C[y,y^{-1}]$ 上的显式首一方程。对每个 $r=24$ 原解 $P$，$y(P)=10^{-2E}\in\mathcal{O}_{K_C,\{2,5\}}^\times$；清除两首一方程系数的固定分母后，得可计算有限素点集 $S'$（含 $\infty,2,5$），使 $X(P),Y(P)\in\mathcal{O}_{K_C,S'}$。由 [Bérczes–Evertse–Győry 定理 2.2](https://arxiv.org/abs/1301.7168) 有效界出 $h(X(P))$，再由 $y$ 与 $(X,Y)$ 的显式有理关系即得 $E$ 的有效上界。
- **亏格零（$g(\tilde{C})=0$）**：令 $D_{x,y}=D_y\cup\operatorname{supp}(\operatorname{div}_\infty(x))$。态射 $(x,y,y^{-1}):\tilde{C}\setminus D_{x,y}\to\mathbb{A}^3$ 为固有有限态射，故 $\mathcal{O}(\tilde{C}\setminus D_{x,y})$ 在 $\overline{\mathbb{Q}}[x,y,y^{-1}]$ 上整。若 $|D_{x,y}|\ge3$，在可计算分裂域 $K_C$ 上取其中三点映至 $0,1,\infty$ 得坐标 $t$，则 $t^{\pm1},(1-t)^{\pm1}\in\mathcal{O}(\tilde{C}\setminus D_{x,y})$，清除首一整方程分母即化为可计算有限集 $S'$ 上的二元 $S'$-单位方程 $t(P)+(1-t(P))=1$，由有效 $S'$-单位界求出 $E$。若 $|D_{x,y}|=2$，则 $D_{x,y}=D_y$ 恰含非常数 $y$ 的唯一零点与唯一极点（均自动 $\mathbb{Q}$-有理），取 $\mathbb{P}^1_{\mathbb{Q}}$ 参数 $t$ 使其为 $0,\infty$，便有 $y=c t^m$（$m\ge1,c\in\mathbb{Q}^\times$）与 $x\in\mathbb{Q}[t,t^{-1}]$；沿用上节（四）中 $E=mn+e$、$v_2(k)=0$ 迫使 $K\in\mathbb{Q}[T]$ 且 $K(0)\ne0$、$X^2=F(T)$（$F(0)=-31K(0)^2<0$）与 $n=3l+b$ 的奇重根超椭圆界论证，同样有效界出全部 $E$。$\square$

### 初等有效行列式乘法窗退化定理

**定理（无 Subspace 定理的乘法窗退化）。** 对任意次数 $d\ge3$，记 $N_d=\dim V_d=\frac{3d^2+3d+2}{2}$，$V_d$ 的无穷单项式基（记为 $\mathrm{inf\_keep}$，删去被 $v_2v_0^2$ 整除的单项式）与 $p$ 进正规化基（记为 $\mathrm{p\_keep}$，用坐标 $(u',v_1,v_2,v_3)$ 表示并删去被 $v_1v_3^2$ 整除的单项式，其中 $u'=v_0-sv_1+\frac{a_0}{2s}v_2+\frac{b_0}{2s}v_3=e/(2s)$）之间的基变换矩阵 $A_d\in\mathrm{GL}_{N_d}(K)$ 满足精确恒等式：

$$\det(A_d)=\pm c_0^{\binom{d}{3}}=\pm\left(\frac{744}{5}\right)^{2\binom{d}{3}}\in\mathbb{Q}^\times.$$

令 $w_\infty^\uparrow(1)\le\dots\le w_\infty^\uparrow(N_d)$ 为 $\mathrm{inf\_keep}$ 中各项权 $2a+b+3c+3e$ 的升序排列，$v_+^\downarrow(1)\ge\dots\ge v_+^\downarrow(N_d)$ 为 $\mathrm{p\_keep}$ 中各项赋值系数 $4a+2c+3e$ 的降序排列，记 $d_i=v_+^\downarrow(i)-w_\infty^\uparrow(i)$（总和 $\sum_{i=1}^{N_d} d_i=\binom{d}{3}$）及最小尾和 $S_{\mathrm{neg}}(d)=\min_{2\le k\le N_d}\sum_{i=k}^{N_d} d_i<0$。在四个 $\{2,5\}$-符号支 $(\epsilon_2,\epsilon_5)\in\{\pm1\}^2$ 的任一支上，任何满足 $E_1\le E_2\le\dots\le E_{N_d}$ 的 $N_d$ 个 $r=24$ 原解，若其 $\mathrm{inf\_keep}$ 坐标矩阵的整数行列式 $\det(M)\ne0$，必有

$$\sum_{i=1}^{N_d} d_i E_i \le C_d,$$

其中 $C_d$ 为仅依赖真窗界、$\binom{d}{3}$ 与赋值常数的显式整数。特别地，在 $d=3$（$N_3=19$）处：
- $\det(A_3)=-c_0=-553536/25$，$\sum_{\mathrm{p\_keep}} a=15$，对一切 $E\ge3$ 精确成立 $v_{\mathfrak{p}_2}(u')=4E-7$ 与 $v_{\mathfrak{p}_5}(u')=4E-2$，从而 $\{2,5\}$-进常数偏移为 $111\log_{10}2+28\log_{10}5\approx52.9855$；结合实窗 $|X|<139z^2,k<6z$ 得无穷常数偏移 $\log_{10}\bigl(19!\prod_{\mathrm{inf\_keep}}139^a 6^{b+c}\bigr)\approx67.5107$，故可取 **$C_3=121$**（精确值为 $120.4962\dots$）。
- 由 Abel 分部求和与 $S_{\mathrm{neg}}(3)=-37$ 得 $\sum_{i=1}^{19}d_i E_i\ge 38E_1-37E_{19}$。因此**对一切 $E_1\ge3$（特别地对 $E_1\ge200001$），每个符号支上指数落入乘法窗 $\bigl[E_1,\ \frac{38}{37}E_1-4\bigr]$ 内的所有 $r=24$ 原解必使每个 19 元组满足 $\det(M)=0$，从而完全初等、有效地落入至多 4 条（每个符号支一条）非零三次曲面曲线中**（无需任何 Subspace 定理）。

*证明要点*。在 $\operatorname{Sym}^d(\mathbb{Q}^4)/(F)$ 中，线性变换 $(v_0,v_1,v_2,v_3)\mapsto(u',v_1,v_2,v_3)$ 仅将 $v_0$ 替换为 $u'$ 加上更低 $u'$ 次数的项，故把 $\mathrm{inf\_keep}(v_0,v_1,v_2,v_3)$ 映为 $\mathrm{inf\_keep}(u',v_1,v_2,v_3)$ 的过渡矩阵为单位上三角阵（行列式为 1）。随后利用 $F=v_2(u')^2+\text{（}u'\text{ 低次项）}+c_0 v_1 v_3^2=0$ 将 $\mathrm{p\_keep}\setminus\mathrm{inf\_keep}$ 中的 $\binom{d}{3}$ 个单项式 $v_2(u')^2 m$ 替换回 $\mathrm{inf\_keep}\setminus\mathrm{p\_keep}$ 中的 $v_1 v_3^2 m$：按 $u'$ 次数降序排列时，该置换块严格三角且对角元全为 $-c_0$，即得 $\det(A_d)=\pm c_0^{\binom{d}{3}}$。对 $N_d$ 个解的整数行列式 $\det(M)=\det(L_j(P_i))/\det(A_d)\ne0$，无穷处用重排不等式取 $\sum w_\infty^\uparrow(i)E_i$ 上界，2、5 进嵌入 $K\hookrightarrow\mathbb{Q}_p$（按 $(\epsilon_2,\epsilon_5)$ 定向）用重排不等式取 $\sum v_+^\downarrow(i)E_i$ 下界，即得所证不等式；对高次 $d$，乘法窗比值 $\theta_d=1+\binom{d}{3}/(-S_{\mathrm{neg}}(d))$ 从 $\theta_3=38/37\approx1.0270$ 增至 $\theta_6\approx1.0901$、$\theta_{10}\approx1.1319$、$\theta_{40}\approx1.1957$。$\square$


本节新证的任意次低亏格曲线闭域、$|c|\le 4$ 三次关系界与初等行列式乘法窗退化恒等式由 [cayley_vojta.py](../checks/ray24/cayley_vojta.py) 独立核对。

---

## 3. Cayley 四节点三次曲面、$\mathbb{P}^2$ 爆破与有效 Vojta 归约

### Cayley 四节点三次曲面、$\mathbb{P}^2$ 爆破与条件有效关闭

**定理（Cayley 四节点结构与 8 点爆破 $\mathcal{S}_1$ 上的精确 Vojta $+\frac13$ 缺损）。** 记 $r_\pm=\frac{-7440\pm\frac{11904}{5}\sqrt{51}}{2639}$ 为 $q_0(x)=a_0x^2+b_0x-c_0=0$ 的两根，四次域 $L=\mathbb{Q}(\sqrt{-31},\sqrt{51})$。
1. **Cayley 四节点三次曲面与 Cremona $\mathbb{P}^2$ 模型**：投影三次曲面 $\mathcal{S}:v_2v_0^2+31v_2v_1^2-a_0v_1v_2^2-b_0v_1v_2v_3+c_0v_1v_3^2=0\subset\mathbb{P}^3$ 正规，且奇异轨迹恰由**四个孤立 $A_1$ 寻常二重点**构成：
   $$P_\pm=[\pm s:1:0:0],\qquad Q_\pm=[0:0:r_\pm:1].$$
   四面体平面坐标 $w_0=v_0-sv_1,w_1=v_0+sv_1,w_2=v_2-r_+v_3,w_3=v_2-r_-v_3$ 满足精确 Cayley 恒等式 $\frac{a_0}{2s}\bigl(\frac{1}{w_0}-\frac{1}{w_1}\bigr)-\frac{r_+}{r_+-r_-}\frac{1}{w_2}+\frac{r_-}{r_+-r_-}\frac{1}{w_3}=0$。由此 Cremona 双有理同构 $\Phi:\mathcal{S}\dashrightarrow\mathbb{P}^2=\{y_0+y_1+y_2+y_3=0\}$ 将每个 $r=24$ 解映至
   $$Q=\left[\frac{a_0}{2s}(X+sk):-\frac{a_0}{2s}(X-sk):-\frac{r_+a_0}{r_+-r_-}(k-r_-z):\frac{r_-a_0}{r_+-r_-}(k-r_+z)\right],$$
   满足精确恒等式 $\frac{y_0y_1}{y_2y_3}=\frac{816}{31}z^2$ 与 $r_-y_2+r_+y_3=\bigl(\frac{744}{5}\bigr)^2 z$。
2. **极小奇点消解 $(\tilde{\mathcal{S}},D)$ 处的临界 Vojta 平衡**：记 $\pi:\tilde{\mathcal{S}}\to\mathcal{S}$ 为四个 $A_1$ 奇点的极小消解（即 $\mathbb{P}^2$ 在完全四边形 6 个顶点 $V_{ij}=\{y_i=y_j=0\}$ 处的爆破，$K_{\tilde{\mathcal{S}}}=-\pi^*H,K_{\tilde{\mathcal{S}}}^2=3$），取严格正常交叉边界 $D=\tilde{L}_\infty+E_{P_+}+E_{P_-}$（其中 $\tilde{L}_\infty=E_{23}$ 为 $L_\infty=\{v_0=v_1=0\}$ 的严格变换，$E_{P_+}=\tilde{L}_1,E_{P_-}=\tilde{L}_0$）。因 $\gcd(X,k)=1$ 阻止候选在任意有限素点接触 $L_\infty$，且 $\gcd(z,q)=1$ 阻止在 $q\nmid10$ 接触 $P_\pm$，一切 $r=24$ 原解对 $S=\{\infty_K,\mathfrak{p}_2,\bar{\mathfrak{p}}_2,\mathfrak{p}_5,\bar{\mathfrak{p}}_5\}$ 严格 $S$-整（$N_S(D,P)=0$）。按数域 $K$ 的归一化高度（即绝对对数 Weil 高度的 $[K:\mathbb{Q}]=2$ 倍），有 $h_{H,K}(P)=6\log z+O(1)$、$h_{K_{\tilde{\mathcal{S}}},K}(P)=-6\log z+O(1)$、$m_{\infty_K}(\tilde{L}_\infty,P)=2\log z+O(1)$、$m_{2,5}(E_{P_+}+E_{P_-},P)=4\log z+O(1)$，故在 $(\tilde{\mathcal{S}},D)$ 上精确平衡：
   $$m_{S,K}(D,P)+h_{K_{\tilde{\mathcal{S}}},K}(P)=O(1).$$
3. **两点爆破 $\mathcal{S}_1$（$\mathbb{P}^2$ 的 8 点爆破）打破临界平衡**：在 $E_{P_\pm}$ 上沿局部坐标 $(v_2,z/k)$ 爆破两个光滑点 $R_\pm$（在 $\mathbb{P}^2$ 中即 $R_+=\{y_1=0\}\cap\{r_-y_2+r_+y_3=0\}$、$R_-=\{y_0=0\}\cap\{r_-y_2+r_+y_3=0\}$），得 $\pi_1:\mathcal{S}_1\to\tilde{\mathcal{S}}$（$K_{\mathcal{S}_1}^2=1$）与正常交叉边界 $D_1=\pi_1^*D=\tilde{L}_\infty+\tilde{E}_{P_+}+\tilde{E}_{P_-}+F_+^{(1)}+F_-^{(1)}$，满足 $K_{\mathcal{S}_1}=\pi_1^*K_{\tilde{\mathcal{S}}}+F_+^{(1)}+F_-^{(1)}$。原解依然满足 $N_S(D_1,P)=0$，而近端距离 $\operatorname{dist}_p(P,R_+)=\max(|z^2|_p,|z/k|_p)=p^{-E}$ 给出 $h_{F_+^{(1)}+F_-^{(1)},K}(P)=2\log z+O(1)$，从而产生**精确 $+\frac13$ 的 Vojta 违背**：
   $$m_{S,K}(D_1,P)+h_{K_{\mathcal{S}_1},K}(P)=h_{K_{\mathcal{S}_1}+D_1,K}(P)=2\log z+O(1)=\frac{1}{3}h_{H,K}(P)+O(1)$$
   （在 $\mathbb{P}^2$ 模型中以绝对对数高度亦可独立核对：$h_{\mathbb{P}^2}(Q)=2\log z$、$h_{E_{23}}(Q)=\log z$、$h_{E_{02}+E_{03}+E_{12}+E_{13}}(Q)=2\log z$、$h_{E_{01}}(Q)=0$、$h_{F_+^{(1)}+F_-^{(1)}}(Q)=\log z$，而 $K_{\tilde{\mathcal{S}}}+D\sim-H_{\mathbb{P}^2}-E_{01}+2E_{23}$ 高度为 $O(1)$，故 $h_{K_{\mathcal{S}_1}+D_1}(Q)=\log z+O(1)=\frac13 h_H(P)+O(1)$）。再往深处的无穷近点落于角点 $\tilde{E}_{P_\pm}\cap F_\pm^{(1)}$，爆破角点保持 $K+D_{\mathrm{red}}$ 不变，故 $+\frac13$ 是最优爆破缺损。
4. **对数 Kodaira 维数与已知猜想定位**：开仿射曲面 $U=\operatorname{Spec}\mathbb{Q}[z,z^{-1},k,X]/(X^2-F)$ 纤维化为 $\mathbb{G}_m$ 上的 Pell 圆锥曲线簇，从而 $\bar{\kappa}(U)=-\infty$（不带实窗时 $S$-整点可在 Zariski 意义下稠密）；进一步，若 $A(z,k)+XB(z,k)\in\mathcal{O}(U)^\times$，其范数 $A^2-FB^2=\lambda z^m$ 因 $a_0z^2-31$ 在 $\overline{\mathbb{Q}}(z)$ 中非平方而迫使 $B=0$，故单位群 $\mathcal{O}(U)^\times/\overline{\mathbb{Q}}^\times=\langle z\rangle\cong\mathbb{Z}$ 秩为 1，排除了向 $\mathbb{P}^1\setminus\{0,1,\infty\}$ 或双曲曲线的非常数态射。这把 $r=24$ 精确地定位为 Silverman（2005）关于有效 $\gcd(2^n-1,3^n-1)$ 爆破表述的 Cayley 曲面孪生问题。

**推论（有效 Vojta 主猜想下的条件全关闭）。** 假设 8 点爆破对 $(\mathcal{S}_1,D_1)$ 成立**有效 Vojta 主猜想**（对任意充沛除子 $A$——或等价地，由 Kodaira 引理对大除子 $\pi_1^*\pi^*H$——取 $\varepsilon=1/6$ 时，存在可计算例外曲线簇 $Z\subsetneq\mathcal{S}_1$ 与可计算常数 $C$，使一切不在 $Z$ 上的 $K$-点满足 $m_{S,K}(D_1,P)+h_{K_{\mathcal{S}_1},K}(P)\le\frac16 h_{H,K}(P)+C$），并假设亏格 $\ge2$ 曲线的**有效 Mordell 猜想**成立（其本身可由有效 Vojta 或有效 $abc$ 推出）。则：
- 一切不在 $Z$ 上的 $r=24$ 原解必满足 $\frac16 h_{H,K}(P)\le C+O(1)$，即 $E\le \frac{C}{\log 10}+O(1)$ 有效有界；
- 落入 $Z$ 中任一亏格 $\le1$ 不可约分量的原解，由上述**任意次数低亏格曲线有效定理**无条件算法求尽；
- 落入 $Z$ 中亏格 $\ge2$ 分量的原解由有效 Mordell 界住。
因此，**在现有主流数论猜想体系（有效 Vojta）下，$r=24$ 射线完全可判定**，既不依赖黎曼猜想或哥德巴赫猜想，也超越了经典三项 $abc$（后者根基与高度同阶，见第 4 节）。


Cayley 四节点奇异轨迹、四面体恒等式、Cremona 映射、切锥爆破点 $R_\pm$ 与 $\mathcal S_1$ 精确 $+\frac13$ 高度缺损由 [cayley_vojta.py](../checks/ray24/cayley_vojta.py) 全符号验证。

---

## 4. 高斯下降与双四元数除环提升 $B_{377}, B_6$

<a id="a2-g25"></a>
### A2-G25　\(r=24\) 的高斯下降、双四元数除环提升与局部-整体边界

**状态：已严格完成。** 仍记 \(z=10^E\)（\(E\ge3\)）、
\(d=2639z^2/4-31\)、\(h=25z/2\)、\(C=744z^2/5\)、\(S=d+h^2=816z^2-31\)。
对任意 \(r=24\) 原整数解 \((N,k,X)\)：

1. **高斯下降与秩一 genus 条件**：在 \(\mathbf Z[i]\) 中存在原根
   分解 \(V=C-hk+iX=\sigma_G g^2\)，其中 \(\operatorname{Norm}(g)=k\)，
   \(\sigma_G=m+in\in\mathbf Z[i]\) 满足 \(m\) 偶 \(n\) 奇且
   \(\operatorname{Norm}(\sigma_G)=S\)，进而 \(g=a+ib\) 满足二元二次型
   \(Q_{\sigma_G}(a,b)=(h+m)a^2-2nab+(h-m)b^2=C\)。对每个奇素数 \(p\mid d\)，
   \(Q_{\sigma_G}\pmod p\) 秩一并强迫二次特征 \((C a_p/p)=+1\)；由此在
   \(E=13\) 处全部 16 个定向 \(\sigma_G\) 均在 \(p=1069\) 失败，独立认证
   \(E=13\) 为空。
2. **双四元数除环同步提升**：在四次域 \(L=\mathbf Q(\sqrt{-31},\sqrt{51})\)
   （\(Cl(L)=\mathbf Z/60\times\mathbf Z/2\)）中，剥除 2、5 幂
   \(\gamma=\pi_2^{\lfloor(2E-3)/3\rfloor}\pi_5^{\lfloor2E/3\rfloor}\) 后的
   同步理想分解将每个原候选送入判别式 \(377=13\cdot 29\) 的固定除环
   \(B_{377}=(-31,2639)/\mathbf Q\)（约化范数为 \(z\) 的有限组固定倍数，
   且局部深度条件所定义的四维格 \(\Lambda_E\) 的四个逐次极小均同阶于
   \(\sqrt{z}\)），并同步联立进入判别式 \(6=2\cdot3\) 的除环
   \(B_6=(-1,51)/\mathbf Q\)（约化范数为固定有限常数 \(31/m\)）。任意
   固定有理提升公式 \(u=P(\Theta,\bar\Theta)\) 与 \(B_6\) 中任意给定
   循环单位轨道 \(q_0\varepsilon^j\) 均有效有界。
3. **四次互反律与 \(E=3\) 全局无界整数反例边界**：同步常数理想共产生
   480 个主理想模板，经二进 Hilbert 符号筛选后余 240 个局部允许模板。
   即便固定**同一个全局高斯余因子 \(\sigma_G\)** 与**同一模板**，在
   \(3,17,31\) 三处的联立二次特征仍由 \(\mathbf Q(i)\) 的四次互反律自动
   相容（因 \((1581/\sigma')_4=(31/(4z)/\sigma')_2=+1\)），全部有限素点与
   实窗的逐处可解性仍等价于 \(p\mid d\) 处的秩一 genus 条件。特别地，
   在 \(E=3\) 处由 \(\sigma_G=7712+27505i\) 的第 2 条轨道直接给出**全局
   正且逐块既约的无界整数解**（\(\log_{10}k=1440\)），它精确满足
   \(P(N,k,10^3)=0\)、\(93\mid L\)、原 word/sphere、全部互素条件与
   双四元数方程，仅违反阿基米德上窗 \(k<174z/31\)。因此任何不使用
   阿基米德窗口的纯代数、局部或互反律阻塞都不能关闭 \(r=24\)。

依赖：[A2-G15](a2-special-denominators.md#a2-g15)、[A2-G16](a2-special-denominators.md#a2-g16)、[A2-G20](a2-special-denominators.md#a2-g20)、
$3\le E\le 12$ 有限证书。
外部输入：[Zhi-Hong Sun 四次互反律](https://www.impan.pl/shop/en/publication/transaction/download/product/83324)、
[Calegari–Dimitrov–Tang Theorem 1.1](https://arxiv.org/abs/2510.04156)。
校验脚本：[quaternion_lifts.py](../checks/ray24/quaternion_lifts.py) 与模板表 [lift_constants.csv](../checks/ray24/lift_constants.csv)。

#### 高斯下降、秩一判据与 \(E=13\) 局部失败

由 \(\gcd(k,310)=1\)、\(3\nmid N\) 及原 \(P\) 式模 3 得 \(\gcd(k,3)=1\)，
再由 \(X\equiv N\pmod{2,3,5}\)、\(X\equiv zk\pmod{31}\) 得
\(\gcd(X,C)=1\)。于是高斯整数 \(U=C+iX\) 本原，其范数为
\(k(dk+2hC)\)。因 \(2hC=3720z^3\) 只含素因子 \(2,3,5,31\)，有
\(\gcd(k,dk+2hC)=1\)。故存在高斯因子 \(g=a+ib\mid U\) 使
\(\operatorname{Norm}(g)=k\) 且对每个 \(\ell^e\parallel k\)，\(U\) 仅在
\(\ell\) 上方一个高斯素因子处取赋值 \(e\)。令 \(V=U-hk\)，则
\(\operatorname{Norm}(V)=Sk^2\) 且 \(g^2\mid V\)。取 \(\sigma_G=V/g^2=m+in\)，
因 \(k\equiv1\pmod4\) 使 \(g^2\equiv1\pmod2\) 而 \(V\equiv i\pmod2\)，
有 \(m\) 偶、\(n\) 奇、\(\operatorname{Norm}(\sigma_G)=S\)，展开即得

```math
Q_{\sigma_G}(a,b)=(h+m)a^2-2nab+(h-m)b^2=C,\qquad k=a^2+b^2,\qquad X=\operatorname{Im}(\sigma_G g^2).
```

反之任给满足此三式的整数 \((a,b)\) 与 \(\sigma_G\) 均还原
\(X^2=dk^2+2hCk-C^2\)。

若 \(p\mid d\)（奇素数），则 \(p\nmid C\) 且 \(Q_{\sigma_G}\) 行列式
\(-(h^2-S)=d\equiv0\pmod p\) 而迹 \(2h\not\equiv0\pmod p\)，故模 \(p\)
秩为一，可配方为 \(a_p(a-\lambda b)^2\equiv C\pmod p\)（\(a_p\) 取
\(h+m\) 或 \(h-m\) 中非零者），强迫 \((C a_p/p)=+1\)。在 \(E=13\) 处，
\(S=816\cdot10^{26}-31=(44^2+29^2)(150^2+7^2)(28865132657^2+21677911902^2)\)
（三个因子由 Pocklington 链认证为素数），所生成的全部 16 个定向
\(\sigma_G\)（\(m\) 偶 \(n\) 奇）在 \(p=1069\mid d\) 处均有
\((C a_p/1069)=-1\)，从而再次独立证明 \(E=13\) 无原解。

#### 固定双二次域的同步范数提升与除环 \(B_{377},B_6\)

记 \(s=\sqrt{-31},r=\sqrt{51},K=\mathbf Q(s),F=\mathbf Q(r),L=KF\)，
并设 \(\sigma,\tau,\iota\) 分别独立翻转 \(s,r,i\)，记 \(*=\sigma\tau\)。
令 \(C_r=2976/5,d_\pm=B/2\pm C_r r,L_\pm=Ak+d_\pm z,\delta=X-sk\)。
精确恒等式

```math
A\,\delta\bar\delta=z^2 L_+ L_-
```

除去固定坏素数及 2、5 后使 \((\delta,\bar\delta)=1\) 与 \((L_+,L_-)=1\)。
剥离 \(\gamma=\pi_2^{m_2}\pi_5^{m_5}\)（\(m_2=\lfloor(2E-3)/3\rfloor,
m_5=\lfloor2E/3\rfloor\)，在 \(\delta\) 高赋值侧），得 \(\beta_0=\delta/\gamma\in\mathcal O_K\)，
在 \(L\) 中考虑理想 \(I=(\beta_0,20L_+)\)。经 PARI 认证
\(Cl(L)=\mathbf Z/60\times\mathbf Z/2\)，可用两个固定素理想代表逆类，
从而存在从固定有限类表中取值的 \(f\in F^*,t\in K^*\) 与 \(u\in\mathcal O_L\)
（复嵌入 \(|u|=O(\sqrt{z})\)）同时满足

```math
u u^\sigma = f L_+,\qquad u u^\tau = t\,\frac{\delta}{\gamma},\qquad
N_F(f)=\frac{\nu}{A}N_K(t),\quad \nu=\frac{z^2}{N_K(\gamma)}.
```

写 \(f^{-1}=m+nr\)、\(u=a+br\)（\(a,b\in K\)），由 \(N_{L/F}(u)/f\) 的
\(r\) 系数得 \(v=a+(m/n)b+(b/n)j\in B_{377}=(-31,\Delta)\cong(-31,2639)\)
满足 \(\operatorname{Nrd}(v)=(C_r/n)z\)。该四元数代数在 \(\mathbf R\) 分裂、
在 13 与 29 处分歧（判别式 377），是非分裂除环。在 \(p=2,5\) 处，
局部高赋值条件给出线性同余 \(M_p(u)(1,-\lambda)^T\equiv0\pmod{p^{E-O(1)}}\)，
定义四维整数格 \(\Lambda_E\subset\mathcal O_L\)，共体积 \(\asymp z^2\)。
因 \(B_{377}\) 为除环而无零约化范数非零元，对任意非零 \(u\in\Lambda_E\)
都有 \(|Q_f(u)|\ge z/D_0\)，结合 Minkowski 第二定理保证 \(\Lambda_E\)
的四个逐次极小 \(\lambda_1,\ldots,\lambda_4\asymp\sqrt{z}\)，约化基下
\(Q_f/z\) 的系数及分母一致有界。

进一步令 \(\gamma=\gamma_0\Theta^2\)，在八次域 \(H=L(i)\) 中取
\(T=sr/i\)（\(T^2=1581\)）、\(b_0=s/i\)、\(\ell_\pm=31\pm4Tz\) 与

```math
D=\frac{i\gamma}{t}u-\frac{H_+ z}{A f^\tau}u^*,\qquad
v_6=\frac{D}{e\Theta g}\in L'=\mathbf Q(i,T),
```

其中 \(H_\pm=25/2\pm4r\)、\(e\in L'^*\) 为有限常数。利用同步范数与
\(D u^\tau=V+(\ell_-/b_0)k\) 可验证 \(v_6\) 坐标分母有固定上界，且在
\(L'/\mathbf Q(i)\) 和 \(L'/\mathbf Q(T)\) 上的相对范数分别等于
\(\sigma_G\) 与 \(\ell_-\) 的固定倍数；后者直接将 \(v_6\) 送入判别式 6
的固定四元数除环 \(B_6=(-1,51)/\mathbf Q\)，使约化范数恒为固定有限组
常数 \(31/m\)（\(m=-31\beta\ne0\)）。此外，通过固定零点引理与
Calegari–Dimitrov–Tang 定理 1.1：
- 任意固定有理公式 \(u=P(\Theta,\bar\Theta)\)（沿 \(E\equiv e\pmod{3d}\)）
  均违反 \(Q[a,b]\) 在素元 \(P_\theta(a^2+31b^2)\) 处的平方和奇偶赋值，必
  在某关系上非恒等而获得有效 \(E\) 上界；
- \(B_6\) 中任意固定循环单位轨道 \(q_0\varepsilon^j\) 均将 \(10^E\) 化为
  \(A_0\lambda_0^{2j}+B_0+C_0\lambda_0^{-2j}\)，由 \(S\)-单位逼近有效界出
  \(E\)。

#### 四次互反律与 \(E=3\) 全局无界整数见证

由理想赋值表枚举全部 480 个主理想模板 \((f,t)\)，经 2 进 Hilbert 符号
筛选留下 240 个局部允许模板（\(E\bmod 3\) 及 2、5 高赋值支的 12 种组合
各 20 个）。若进一步固定同一个全局高斯余因子 \(\sigma_G=m+in\)，则在
\(p=3,17,31\) 三处分别强迫二次特征 \(\varepsilon_3=\chi_3(mn)\)、
\(\varepsilon_{17}=\chi_{17}(m+4n)\)、\(\varepsilon_{31}=((z(3+i)/\sigma_G)^{16})\)
满足 \(\varepsilon_3\varepsilon_{17}\varepsilon_{31}=+1\)。设 \(D_0=1581=3\cdot17\cdot31\)，
在 \(\mathbf Q(i)\) 中计算四次 Jacobi 符号得到

```math
(\sigma'/D_0)_4=\varepsilon_3\varepsilon_{17}\varepsilon_{31}=(D_0/\sigma')_4=(31/(4z)/\sigma')_2=(31/(4z)/S)=+1,
```

最后一步使用 \(16D_0z^2-31^2=31S\) 及 \(S\equiv1\pmod8,4\pmod5,10z^2\pmod{31}\)。
因此四次互反律自动保证三处符号兼容，且剩余 240 行在每个兼容三元组恰好各提供
20 个模板，连同所有素点处的 Hensel 提升与实数弧，证明固定 \(\sigma_G,(f,t)\)
的局部-整体阻塞仍然只剩 \(p\mid d\) 处的秩一 genus 条件。

最后，在 \(E=3\)（\(z=1000\)）取 \(\sigma_G=7712+27505i\)，利用 PARI
求解 \(Q_{\sigma_G}(a_0,b_0)=74400000\) 得到的第 2 条原始轨道
\((a_0,b_0)\)（721/722 位整数），直接恢复出正且逐块既约的全局整数解
\(k=a_0^2+b_0^2\)（1440 位）、\(X>0\)、\(N=(X+30zk)/31>0\)、
\(a=(120z^3+60Nz-(1+31z^2/2)k)/93>0\)：它严格满足
\(\gcd(N,M)=\gcd(a,b)=\gcd(k,310)=1\)、\(\gcd(X,T)=1\)、原 word/sphere
方程及全部双四元数恒等式，仅仅因为 \(k>174z/31\) 违反阿基米德窗口。
这严格证实：在不调用实数窗 \(5z<k<174z/31\) 的前提下，任意纯模算术、
Hasse 原理、互反律或 Brauer–Manin 障碍均不可能排除 \(r=24\) 射线。

此外，直接对 \(B_{377}\) 同余格取正定整数 Gram 矩阵分解
\(M=eQ^TQ\)（固定行列式 \((2H\cdot744/5)^2\)）并联合精确迹条件，提供独立于
模 \(z^4\) 格扫描的整数验证接口（已在 \(3\le E\le100\) 完整核对零矩阵解）。

---

## 5. 已证明的方法障碍

<a id="a2-g22"></a>
### A2-G22　\(r=24\) 的有效方法约束

**状态：已严格完成。** 下列约束的范围为 G16 的完整整数窗，\(z=10^E\)，
\(E\ge3\)。依赖 [A2-G15](a2-special-denominators.md#a2-g15)、[A2-G16](a2-special-denominators.md#a2-g16) 与 [A2-G20](a2-special-denominators.md#a2-g20)。
写

```math
X=31N-30zk,\qquad
a_0=\frac{2639}{4},\quad b_0=3720,\quad c_0=\left(\frac{744}{5}\right)^2,
\qquad F=(a_0z^2-31)k^2+b_0z^3k-c_0z^4.
```

原候选满足 \(X^2=F\)、\(X,k\) 是 2、5 单位，以及
\(5z<k<6z\)、\(-139z^2<X<-119z^2\)。后一个窗由
\(24z^2/25<N<z^2\) 与 G16 的 \(k<174z/31\) 推出。

#### 完全平方后的实二次域

写 \(d=a_0z^2-31,\ J=b_0z^3,\ c=c_0z^4,\ S=816z^2-31\)。
由 \(J^2+4dc=4cS\)，置 \(Y=2dk+J,\ Z=2X\)，得到
\(Y^2-dZ^2=4cS\)。因为 \(13\mid2639\)、\(d\equiv8\bmod13\)，
\(d\) 对每个 \(E\) 都是正的非平方整数。设其平方自由部分为 \(D\)。
对任意给定 \(D\)，写 \(E=2n+e\)，\(e\in\{0,1\}\)，
\(t=10^n\)，则 \(d=Dv^2\) 等价于

```math
2639\cdot 10^{2e}t^4-124=4Dv^2.
```

左边是四次无重根多项式，因其导数只有根 0，常数项非零。
Bérczes–Evertse–Győry 定理 2.2 在 \(\mathbf Q\) 的整数上给
\(h(t)=n\log10\) 的显式上界。故任意预先给定的有限实二次域列表
只能覆盖有效有界的指数集。该定理的输入包含 \(D\)。
[原论文定理 2.2](https://arxiv.org/pdf/1301.7168)

在给定 \(E\) 后，\(600z^2<d<660z^2\)、\(24z<\sqrt d<26z\)，故

```math
15432z^3<Y-2X\sqrt d<18868z^3.
```

该代数整数及其共轭均为正，因为二者乘积为 \(4cS>0\)。
同一主理想的两个此类生成元之比是范数为 1 的全正单位。若比值
\(\varepsilon>1\)，则整数迹 \(\varepsilon+\varepsilon^{-1}\ge3\)，
从而 \(\varepsilon\ge(3+\sqrt5)/2\)。窗上下界之比小于 2，故每个
范数为 \(4cS\) 的整数理想至多贡献一个生成元。对给定 \(E\) 可有限
枚举这些理想并检查原窗，理想范数和域同时随 \(E\) 变化。

#### 固定虚二次域中的对数线性型

取 \(s=\sqrt{-31}\)，\(K=\mathbf Q(s)\)，
\(\mathcal O_K=\mathbf Z[(1+s)/2]\)，定义

```math
\delta=X-sk,\qquad
\eta=\frac{2sX+62k-a_0z^2k-b_0z^3}{4}
    =-\frac{c_0z^4+\delta^2}{4k}.
```

等号由 \(X^2=F\) 给出。因为 \(16\mid z^2\) 且 \(X,k\) 都是奇数，
\(\eta\in\mathcal O_K\)。素数 2、5 在 \(K\) 分裂。
\(\delta\bar\delta=a_0z^2 k^2+b_0z^3k-c_0z^4\) 在 2、5 的赋值
分别恰为 \(2E-2,2E\)，两处均由第一项唯一取最小值得到。
\(\delta-\bar\delta=-2sk\) 的赋值分别为 1、0。每个 \(p\) 选择
\(\delta\) 具有较大赋值的素理想 \(\mathfrak p_p\)，则

```math
\begin{array}{c|cc|cc}
p&v_{\mathfrak p_p}(\delta)&v_{\bar{\mathfrak p}_p}(\delta)
 &v_{\mathfrak p_p}(\eta)&v_{\bar{\mathfrak p}_p}(\eta)\\ \hline
2&2E-3&1&4E-8&0\\
5&2E&0&4E-2&0
\end{array}
```

最后两列来自 \(\eta=-(c_0z^4+\delta^2)/(4k)\)，两加项在每一个
相关素理想的赋值均严格不等。\((1+s)/2\) 与 \(1+2s\) 的范数分别
为 \(2^3,5^3\)，迹分别为 1、2，均是对应素数的单位。它们各自的
主理想因此是某个分裂素理想的三次方。选取这两个元素或各自的共轭，
记为 \(\pi_p\)，使 \((\pi_p)=\mathfrak p_p^3\)。设

```math
m_2=\left\lfloor\frac{4E-8}{3}\right\rfloor,\qquad
m_5=\left\lfloor\frac{4E-2}{3}\right\rfloor,\qquad
g=\pi_2^{m_2}\pi_5^{m_5},\qquad
\xi=\eta/g,\qquad \rho=\xi/\bar\xi.
```

赋值表给出 \(\xi\in\mathcal O_K\)，且 \(|g|\asymp z^2\)。实数窗
给出 \(-\operatorname{Re}\eta\asymp z^3\) 和
\(|\operatorname{Im}\eta|=\sqrt{31}\,|X|/2\asymp z^2\)，故
\(|\xi|\asymp z\)。所有比较常数都可取显式值。写
\(\alpha_p=\pi_p/\bar\pi_p\)，则

```math
0<|\alpha_2^{m_2}\alpha_5^{m_5}\rho-1|
  =|\eta/\bar\eta-1|\asymp 10^{-E}.
```

对该乘积取接近零的复对数。它由 \(\log\alpha_2,\log\alpha_5,\log\rho\)
和 \(\log(-1)\) 的整数线性组合给出。分支修正系数为偶数，绝对值
为 \(O(E+1)\)。零系数和等于 1 的底数可直接略去。所得非零线性型
的绝对值为 \(O(10^{-E})\)。Baker–Wüstholz 的复对数线性型下界
于是给出一个有效绝对常数 \(C\)，使每个原候选满足

```math
\boxed{E\le C\bigl(1+h(\rho)\bigr)\log(E+2).}
```

其中 \(h\) 为绝对对数 Weil 高度。四种素理想选择可共用一个常数。
\(h(\xi)=\log|\xi|=E\log10+O(1)\)，因为 \(\xi\) 是虚二次域整数且
\(|\xi|>1\) 对足够大的 \(E\) 成立。因此 \(h(\rho)\le 2h(\xi)=O(E)\)。
若另有有效的 \(h(\rho)=o(E/\log E)\) 上界，即可推出有效绝对指数界。
例如已知常数的 \(h(\rho)\le A\log(E+2)+B\) 足够。
[Baker–Wüstholz 原论文](https://geodesic.mathdoc.fr/item/JRAM_1993__442_153550/)

残余高度还可精确写成

```math
2h(\rho)=\log|N_{K/\mathbf Q}\xi|
 -\log N\bigl((\xi)+(\bar\xi)\bigr),\qquad
16N_{K/\mathbf Q}\eta=z^4\bigl((a_0k+b_0z)^2-124c_0\bigr).
```

第一式来自 \(\rho\) 在无穷处的绝对值为 1，其分母理想为
\((\bar\xi)/((\xi)+(\bar\xi))\)。第二式由 \(X^2=F\) 展开得到。
令 \(C_z=62-a_0z^2\)、\(T=C_z k-J\)、\(q=\gcd(X,T)>0\)。
在 2、5 处，赋值表保证 \((\xi)+(\bar\xi)\) 无因子，且 \(X\) 是单位。
因为 \(31\nmid k\)，有 \(31\nmid X\)，并且 \(T\equiv-z^2 k\bmod31\)
也是单位。在其他素数处 \(g,\bar g\) 都是单位，局部理想由
\(\eta+\bar\eta=T/2\)、\(\eta-\bar\eta=sX\) 生成，也就是由 \(T,X\)
生成。所以

```math
(\xi)+(\bar\xi)=q\mathcal O_K,\qquad
h(\rho)=\log(|\xi|/q)=E\log10-\log q+O(1).
```

此外 \(C_z+d=31\)、\(2d+C_z=a_0z^2\)，代入 \(k=(T+J)/C_z\) 得

```math
C_z^2 X^2+c\bigl(C_z^2-19375z^2\bigr)=T\bigl(dT+a_0z^2J\bigr).
```

因 \(X\) 与 2、3、5、31 互素，其中 \(3\nmid X\) 来自 \(X\equiv N\bmod3\)，
有 \(\gcd(q,c)=1\)。故 \(q\mid C_z^2-19375z^2\)。例如要由这条路线
得到 \(h(\rho)=O(\log E)\)，须从原整数条件强制
\(q\gg 10^E/(E+2)^A\)，其中隐常数和 \(A\) 有效。

一旦某个 \(E\) 通过 G20 的平方和条件，每个有限素点都可独立选取
局部解，使 \(X,T\) 至少一个为当地单位。对 \(p=2,3,5,31\)，G20
所选解使 \(X\) 为单位，其中模 31 有 \(X\equiv zk\)。其余素点若
\(p\mid d\)，关于 \(k\) 的线性同余允许先取 \(X=1\) 再提升。
若 \(p\nmid dS\)，模 \(p\) 的范数方程有 \(p-1\) 或 \(p+1\) 个解，
至多两个满足 \(Z=0\)，可用 \(Z\ne0\bmod p\) 的解提升。
若 \(p\mid S\) 且 \(d\) 模 \(p\) 为平方，零范数是两条相异直线，
仍可用 \(Z\ne0\bmod p\) 的解提升。
若 \(p\mid S\) 且 \(d\) 模 \(p\) 非平方，G20 的任一局部解满足
\(Y\equiv Z\equiv0\bmod p\)，所以

```math
T\equiv-\frac{a_0z^2J}{2d}\pmod p.
```

这里 \(J,z,d\) 都是单位。可能整除 \(a_0\) 的素数为 \(7,13,29\)，
而 \(31/816\) 在这三处的剩余类分别为 \(6,7,15\)，均非平方，故
这三处均不整除 \(S\)。于是 \(T\) 是单位。这证明任何指定的有限
模数筛都不能强制 \(q\) 含该模数的某个素因子，所需下界必须用到
同一个全局整数点的限制。

#### 单个固定次数辅助多项式的接触阶

取固定 \(A,B\in\mathbf Q[z,k]\)，至少一个非零，且
\(W=\max(\deg A,2+\deg B)\ge1\)，次数为总次数，零多项式的次数取
\(-\infty\)。辅助量为 \(f=A+sXB\)。在 \(K(k)[[z]]\) 中，\(X^2=F\)
有常数项分别为 \(sk,-sk\) 的两支 \(X_+,X_-\)。记 \(f_\pm\) 为
相应代入，\(v_\pm=\operatorname{ord}_z f_\pm\)。有

```math
f_+f_-=A^2+31FB^2,\qquad
\deg(A^2+31FB^2)\le2W.
```

若 \(B\ne0\)，这个乘积具有正的 \(k\) 次数。确实，
\(-31F\) 作为 \(k\) 的二次多项式，其首项系数 \(961-31a_0z^2\)
在 \(\mathbf Q(z)\) 中具有两个简单零点，从而非平方。故 \(A^2\)
与 \((-31F)B^2\) 的最高 \(k\) 次项即使同次也不能抵消。
于是乘积非零，且其中每个含 \(k\) 的单项式的 \(z\) 次数
至多为 \(2W-1\)。若 \(B=0\)，则 \(v_+=v_-\le W\)。两种情况都给出

```math
\boxed{\max(v_+,v_-)\le2W-1.}
```

在 2、5 处，固定阶展开的系数分母只含固定常数与 \(k\) 的幂，
后者为单位。用任一支的形式接触阶作一致估计，可提供
\(v_p(f)\ge v_\pm E-O(1)\) 的整除量。对域范数，每处可使用两支的
阶数和 \(v_++v_-\le2W\)。在实窗上，其范数为 \(A^2+31X^2B^2\)，一致大小量级上界为 \(O(z^{2W})\)。
这个实次数在严格实窗的开弧上一般达到：将 \(k/z\) 固定为开弧中
避开最高齐次项零点的值，且 \(X/z^2\) 有非零极限，两平方项无法
抵消。因此对单个这种辅助量，单凭两支的形式接触阶与全窗实次数，
无法在范数比较中得到严格指数节省。对实际整数 \(k\) 的额外
素进消去、较窄的实窗以及联立多个量，需要另外分析。

<a id="a2-g23"></a>

<a id="a2-g23"></a>
### A2-G23　\(r=24\) 单辅助多项式的精确双支接触多边形与高维 Runge 障碍

**状态：已严格完成。** 令 \(A=2639/4,B=3720,c=(744/5)^2\)，
\(F(z,k)=(Az^2-31)k^2+Bz^3k-cz^4\)，\(s=\sqrt{-31}\)，并赋权
\((z,k,X)\) 为 \((1,1,2)\)。在正规代数环
\(R=\overline{\mathbf Q}[z,k,X]/(X^2-F)\) 中，记
\(e=2sX+62k-Az^2k-Bz^3\) 及共轭 \(\bar e=-2sX+62k-Az^2k-Bz^3\)，
令 \(X_\pm(z,k)\in\overline{\mathbf Q}(k)[[z]]\) 为首项 \(\pm sk\)
的两支形式级数，\(v_\pm(f)=\operatorname{ord}_z f(z,k,X_\pm)\)。
则对任意加权总次数不超过 \(W\ge0\) 的非零元素
\(f=a(z,k)+Xb(z,k)\in R_{\le W}\)，都有精确的双支接触多边形

```math
\boxed{3v_+(f)+v_-(f)\le 4W,\qquad v_+(f)+3v_-(f)\le 4W.}
\tag{A2-ray24-polygon}
```

特别地，\(v_\pm(f)\le\lfloor 4W/3\rfloor\)，每个 \(W=3n+r\)
（\(r\in\{0,1,2\}\)）均由 \(z^re^n\) 取等；若 \(v_+(f)>W\)，则
\(e^{v_+(f)-W}\mid f\)。进一步地，两支接触阶之和满足
\(v_+(f)+v_-(f)\le 2W\)，取等当且仅当 \(f=cz^W\)（\(c\ne0\)）。
因此单支辅助多项式、Padé 逼近及表面上的高维 Runge 方法均不能仅凭
形式接触阶与全实窗范数次数产生严格指数节省。

依赖：[A2-G16](a2-special-denominators.md#a2-g16)、[A2-G22](#a2-g22)。校验脚本：[contact_subspace.py](../checks/ray24/contact_subspace.py)（核对 $e\bar e$、双支接触多边形与 $W=1..8$ 精确商维数）。

#### 正规曲面的除子证明与精确滤过

\(F\) 对 \(k\) 是本原二次多项式，且作为 \(k\) 的二次式在
\(\overline{\mathbf Q}(z)\) 上判别式无重根因子，故平面分歧曲线
\(F=0\) 简约无重分量。作为 \(\mathbf A^2\) 的二重覆盖，
\(\operatorname{Spec}R\) 仅有至多零维孤立奇点，从而满足 Serre 条件
\(R_1\) 与 \(S_2\)，是正规仿射曲面。

在 \(R\) 中精确展开范数：

```math
e\bar e = z^4\bigl((Ak+Bz)^2-124c\bigr).
```

在 \(z=0\) 处，\(X_+(0,k)=sk\) 支上 \(e\) 恒零且 \(\bar e\ne0\)，
从展开即见 \(e\) 沿该支的除子重数为 4（在 \(X_-\) 支非零）。在
\(z\ne0\) 处，\(e\) 的零点除子恰为两条重数 1 的参数仿射线

```math
Ak+Bz=\pm\sqrt{124c},\qquad
X=sk+\frac{z^2(Ak+Bz)}{2s}.
```

每条线在曲面上均有 \(k\) 为 \(z\) 的一次非零多项式、\(X\) 至多
二次，且在 \(z=0\) 交于 \(X=sk\) 支上的有限非零点 \(k(0)\ne0\)。
因 \(X_+\) 在 \(z=0\) 处的展开系数分母只含常数与 \(k\) 的幂，沿
两条仿射线代换不降低 \(z\) 阶。若 \(v_+(f)>W\)，则 \(f\) 限制在
这两条直线上的 \(z\) 多项式次数至多 \(W\) 而零阶至少 \(W+1\)，
故恒零。当 \(W\ge3\) 时，\(v_+(f)\ge W+1\ge4\) 使 \(f\) 的主除子
包含 \(e\) 的全部零点除子，由 \(R\) 的正规性得 \(f/e\in R\)。
当 \(W\le2\) 时，\(W=0,1\) 不含 \(X\) 故 \(v_+\le W\)；\(W=2\)
且 \(v_+\ge3\) 时 \(f=a(z,k)+tX\)（\(t\) 常数），为消去 \(X_+\)
的常数与 \(z^2k\) 项须含高次 \(z^2k\) 项，与权重 2 矛盾，故
\(t=0\) 且 \(v_+\le2\)。

加权首项环 \(\overline{\mathbf Q}[z,k,X]/(X^2-z^2(Ak^2+Bzk-cz^2))\)
因右侧齐次二次式有两个相异线性因子而成为整环，故加权次数可加。
由于 \(\operatorname{wt}(e)=3,v_+(e)=4\) 且 \(v_-(e)=0\)，当
\(v_+(f)>W\) 时反复除以 \(e\)，每次使 \((W,v_+)\) 减去 \((3,4)\)，
即得 \(e^{v_+(f)-W}\mid f\) 与 \(v_+(f)\le\lfloor 4W/3\rfloor\)。
精确地，对任意 \(v>W\)，映射 \(g\mapsto e^{v-W}g\) 给出
\(V_{4W-3v}(R_{\le 4W-3v})\xrightarrow{\sim}V_v(R_{\le W})\)
的线性同构。

现在证明两支不等式：若 \(v_+,v_-\le W\) 则显然。若 \(v_+>W\)，
写 \(f=e^m g\)，其中 \(m=v_+-W\)，\(g\) 的权重
\(W'=W-3m=4W-3v_+\) 且 \(v_+(g)=W'\)、\(v_-(g)=v_-(f)\)。
令 \(g=a'(z,k)+Xb'(z,k)\)。因 \(v_+(g)=W'\)，在两支取和或考虑
范数 \(a'^2-Fb'^2\) 均在 \(z^{W'}\) 前无更高实权重项可消去：
事实上，\(g\bar g\) 的权重至多 \(2W'\) 而阶至少 \(v_+(g)+v_-(g)\)，
由此立得 \(v_-(g)\le W'\)，即 \(3v_++v_-\le 4W\)。取等仅当
\(v_+(g)=v_-(g)=W'\)，此时 \(g-\bar g=2Xb'\) 的阶至少 \(W'\)
而 \(b'\) 权重至多 \(W'-2\)，迫使 \(b'=0\) 且 \(g=cz^{W'}\)，故
\(f=cz^{W'}e^m\)；反之 \(z^a e^b\) 的接触阶恰为 \((4b+a,a)\)。
对称交换 \(e,\bar e\) 得 \(v_++3v_-\le 4W\)。

两式相加直接给出

```math
4(v_++v_-)\le 8W\implies v_++v_-\le 2W,
```

且取等强迫 \(3v_++v_-=v_++3v_-=4W\)，从而 \(v_+=v_-=W\)、\(m=0\)、
\(f=cz^W\)。这在固定分母与实窗下同时说明：\(f_+f_-\) 在
\(p=2,5\) 的总局部深度至多 \(2WE+O(1)\)，与全实窗上的范数大小
\(O(z^{2W})\) 完全抵消；对任意正次数有理函数或多项式，曲面上无穷
分支的 Runge 型消除都不可能压低全窗高度。

<a id="a2-g24"></a>

### 任意次数二维 $\mathbb Q$-子空间、Bruhat 分解与 G26 同余反例

   - *任意次数二维 $\mathbb{Q}$-子空间障碍（$k$-Wronskian–结式定理）*：进一步，对**任意** $A,B\in\mathbb{Q}[z,k]$（总次数分别至多 $W_A,W_B$，$B\ne0$），恒有非对称接触界 $v_+(A+sXB)\le W_A+W_B+2$。反证法：若 $v:=v_+(A+sX_+B)\ge W_A+W_B+3$，对 $k$ 求导保持 $O(z^v)$ 阶，得 $k$-Wronskian $\Delta_k=2F(AB_k-A_kB)+F_kAB\in\mathbb{Q}[z,k]$ 被 $z^v$ 整除；因 $\operatorname{disc}_k(F)=4c_0z^4(816z^2-31)$ 非平方且 $\deg_{\mathrm{tot}}\Delta_k\le W_A+W_B+3$，必有 $\Delta_k=cz^{W_A+W_B+3}$（$c\in\mathbb{Q}^\times$）。在 $F(z,k)=0$ 的两根处求积并消去分母 $(a_0z^2-31)^{d_A+d_B}$，得精确结式恒等式
     $$-4c_0z^4(816z^2-31)\operatorname{Res}_k(F,A)\operatorname{Res}_k(F,B)=c^2z^{2(W_A+W_B+3)}(a_0z^2-31)^{d_A+d_B},$$
     由于 $c\ne0$ 使两结式均非零，不可约二次式 $816z^2-31$ 整除左端却与 $z$ 及 $a_0z^2-31$ 互素（$816-a_0=625/4$），矛盾。由此对 $R$ 中**任意次数、任意二维 $\mathbb{Q}$-子空间** $U=\operatorname{span}_{\mathbb{Q}}(f_1,f_2)$（$w_\infty$-极小基 $f_i\in R_{\le W_i}$，$W_1\le W_2$），在经 $z$ 约化与实虚部拆分后解耦为 $(A_2,sXB_1)$ 与 $(A_1,-\frac{s}{31}XB_2)$ 两支，立得 **$v_+(U)\le W_1+W_2=w_\infty(U)$**。这无条件封堵了 $R$ 上任意次数的 Roth/Ridout/Bombieri–Thue–Siegel 型二维逼近（也与 $\sqrt{F}$ 的秩 1 $D$-模结构及有限覆盖范数下降相容）。
   - *$V_3$ 上的 Bruhat 同步分解*：在 19 维三次商空间 $V_3$ 中，同步滤过 $(w_\infty,v_+)$ 给出 19 个多重对（总和 $w_\infty=128, v_+=129$），其中正收益项（以 $(9,12)$ 即 $e^3$ 为首）合计 $+11$，低权负收益项（$k^3,k^2X$ 等）合计 $-10$，净盈余 $+1$ 完全依赖全局联立高维子空间才能出现，在 1 维和 2 维投影中均被上述障碍消去。
2. **小 $q$ 鸽巢障碍（A2-G24）**：$\mathcal O_K$ 中半径 $O(z)$ 的圆盘内有 $\asymp z^2$ 个格点 $\xi$，把单位圆分为 $\asymp z$ 个长为 $z^{-1}$ 的弧段后，鸽巢原理保证每个 $E$ 至少有 $\asymp z$ 个满足 $|\gamma(\xi/\bar\xi)-1| \le z^{-1}$ 且 $q=O(1)$ 的伪点，阻断脱离 $X^2=F$ 的纯线性型/移动陪集方法。
3. **四次互反律阻塞失败（A2-G25）**：480 个主理想模板经二进 Hilbert 符号剩 240 个局部允许模板；当固定全局 $\sigma_G$ 时，$p=3,17,31$ 三处的强制二次特征乘积由 $\mathbf Q(i)$ 四次互反律自动满足：
   $$(\sigma'/1581)_4 = \varepsilon_3\varepsilon_{17}\varepsilon_{31} = (1581/\sigma')_4 = (31/(4z)/\sigma')_2 = (31/(4z)/S_E) = +1。$$
   因此局部-整体可行性退化为 $p\mid d$ 秩一 genus 条件（$E=18,21,23$ 仍有 $\sigma_G$ 通过全部 $p \mid d$ 测试）。
4. **$E=3$ 放宽系统正既约整数反例（A2-G25）**：在 $E=3$ 取 $\sigma_G = 7712 + 27505i$ 的第 2 条轨道 $(a_0,b_0)$，精确恢复出正且逐块既约的整数解（$k$ 为 1441 位，$N,a$ 为 1444、1447 位），满足固定拼接位移下的 $P(N,k,10^3)=0$、$93\mid L$ 与双四元数系统，仅超出位数窗上界。故**不用阿基米德窗的纯代数、局部或 Brauer–Manin 阻塞必败**。
5. **定量 Subspace 位置缺口与三项 $abc$ 障碍**：Evertse–Ferretti 区间定理只界定异常子空间数量，不界定首个低高度异常曲面的位置；且 $\Lambda_E$ 共体积 $\asymp z^2$ 恰好平衡实四维窗体积。同时，自然加法三项式（如 $X^2+C^2=k(dk+2hC)$、$Du^\tau = V+(\ell_-/b_0)k$）的根基均与高度 $H \asymp z^4$（或 $z^2$）同阶，**假设经典三项 $abc$ 猜想也无法压出指数上界**。
6. **G26 有限素数筛与近 $2E$ 精度同余反例**：对任意有限素数集 $\mathcal P$ 与非十进制模 $D$，令 $S_3 = 7712^2+27505^2$，取 $T$ 为 10 模 $\prod_{p\in\mathcal P\cup\{D\}} p^{1+v_p(S_3)}$ 的阶的公倍数。对一切 $E \ge E_0, E \equiv 3 \pmod T$，不仅 $\mathcal P\cup\{2,3,5,31\}$ 逐素点可解，且在中心 $(49z^2/50, t_z z)$ 附近用中国剩余定理与 $N\bmod 2^m 5^m$ 合并，必在**完整真实位数窗与既约条件下**构造出满足 $93 \mid L$ 且
   $$P(N,k,10^E) \equiv 0 \pmod{D\,10^{2E-b}}, \qquad \frac{|P|}{z^4} = O(D' 10^{-b} + D'/z) \to 0$$
   的整数对 $(N,k)$。故增加固定素数或仅达到 $(2-o(1))E$ 十进制精度皆无法排除 $r=24$。

其中 $\operatorname{disc}_k(F)=4c_0z^4(816z^2-31)$、结式恒等式与 $V_3$ Bruhat 同步对权重（$+11-10=+1$）由 [cayley_vojta.py](../checks/ray24/cayley_vojta.py) 验证。
