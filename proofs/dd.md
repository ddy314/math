# DD 分支：Gap 系统、Canonical 边界与稀疏熵

DD 分支满足 $s_3 > 0,\ s_2+s_3 > 0$。记 $S = S_{12} = m_1+m_2$，$d = d_3 = s_3 = n_3-m_3 > 0$，$k_{12} = s_2+s_3 > 0$，$Q = b_1 10^{m_2}+b_2$，$A_{12} = a_1 10^{n_2}+a_2$，$G = b_1 b_2$，$\mathcal N_{12} = a_1^2b_2^2 + a_2^2b_1^2$。

## 1. Surplus Simplex、原 Gap 系统与行列式

- **Surplus simplex**：由 $10^{s_1+s_2+d_3-1} < \alpha/\beta = \mathcal R < \sqrt 3\,10^{\max(s_1,s_2,d_3)+1}$ 得 $s_1+s_2+d_3 - \max(s_1,s_2,d_3) \le 2$。在非 $d_3$-主导区恒有 $n_3 \le 7S+4$；在其上必有 $d_3 = \max(s_1,s_2,d_3)$ 且 $s_1+s_2 \le 2$。
- **原 gap 参数化**：令 $T=10^{m_3},\ \omega=\gcd(T,b_3),\ L=T/\omega,\ \tau=b_3/\omega$（$\gcd(L,\tau)=1$），$e = H - y_3 = La$（$a\in\mathbf Z_{>0}$），$\mathcal G = q_{\rm lcm}A_{12}10^d - Q H = \tau a$。则 $La \mid y_1^2+y_2^2$、斜率锁 $\frac{1}{10} \le \frac{\tau}{L} < 1$、$LJ = W^2$（$W=L\Xi,\ \Xi=|\mathcal M - C_0 a|$），且无平方 gap 界给出 $d_3 \le 3S+|s_1-s_2|+2 \le 5S$、$m_3 \le 6S+2$（$S\ge 5$）、$\kappa^3(\kappa+2G) < 10^{8S+4}$。
- **Near-square 与 gcd-normal 参数化**：设 $F_- + F_+ = 2G A_{12}10^{n_3}$。令 $\kappa = \gamma u,\ G = \gamma v$（$\gcd(u,v)=1$），$d_0 = \gcd(u,Q),\ u = d_0 r,\ Q = d_0 q$（$\gcd(r,q)=1,\ r\mid 10^{m_3}$），得精确字典 $L=r,\ \tau=vq,\ \eta=\gcd(Q,\tau)=q,\ b_3=\omega vq,\ c_i = q_{\rm lcm}/b_i$。
- **拼接行列式与五进对消**：设 $E = b_3 A_{12} 10^d - a_3 Q \in \mathbf Z_{>0}$（$q \mid E$），恒有：
  $$G(\mathcal R - r_3) = \frac{E\kappa^2}{10^{m_3} Q^2 (\kappa+G)}, \qquad F_- Q(\kappa+G) = E\kappa(\kappa+2G), \qquad F_- = r(u+2v)a\frac{g_*}{v}.$$
  $p\in\{2,5\}$ 处的共振转移为 $3k_p+f_p = 2m_3+4q_p+2h_p+n_p-2e_p$（$e_p=v_p(E)$）。在 canonical 高漏斗中，$v_5(H_{\rm sph}-y_3)=T+\delta_5$ 与 $v_5(\widehat g)=g_5-\delta_5$（$\widehat g = g_*/V = \gamma/c_3$）发生**精确五进对消**：$v_5((H_{\rm sph}-y_3)\widehat g) = T + g_5$，彻底消除 $\delta_5$ 分支讨论。

## 2. 无条件上锥排除与有限子层

1. **双共振尖角与单五进带排除（DD-01）**：
   - 若 $10S+11 \le n_3 \le 11S+3$，则 $d_3 \le 5S \implies m_3 \ge 5S+11$，结合 $m_3 \le 6S+3$ 得 $d_3 \ge 4S+8 > v_p(Q)$（$p=2,5$）。首先必有 $5\mid b_3$（否则 $v_5(\kappa)\ge m_3 \implies \kappa \ge 5^{5S+11} > 10^{2S+1} > \kappa$ 矛盾）。无论 $2\mid b_3$（$10^{2m_3} \mid \kappa^3(\kappa+2G)$）还是 $2\nmid b_3$（$200^{m_3} \mid \kappa^3(\kappa+2G)$），均有 $\kappa^3(\kappa+2G) \ge 10^{2m_3} \ge 10^{10S+22} > 10^{8S+4}$ 矛盾。同理排除 $m_3=6S+3$（$S\ge 5$）及单五进共振带 $n_3 \ge 9S+2$，从而**全局成立 $n_3 \le 9S+1$**（五进入口阈值在 $7.86136S+1.43068$ 处）。
   - 2-max 与奇分母锥上界：全奇分母有 $n_3 < (4+\log_2 10)S + 2\log_2 10$；前缀 2-max 有 $n_3 < (5+\log_2 10)S - \log_2 10$（$b_1$ 短且 2-max 时为 $(3+\log_2 10)S + 4 - \log_2 10$）。
2. **全奇分母模四规范排除（DD-02）**：利用原 full-word 高斯范数 $\Delta_{\rm dec}$：当 $b_1,b_2,b_3$ 全奇时，$n_3 > m_3 \ge 2 \implies v_2(\Delta_{\rm dec})=m_3+1$，排除 $(m_3=2,\ Qb_3\equiv 3\pmod 4)$ 与 $(m_3\ge 3,\ Qb_3\equiv 1\pmod 4)$；$m_3=1, n_3>1$（$w=v_2(5Q+b_3), c=(5Q+b_3)/2^w$）排除 $(w\le 2n_3-4,\ Qc\equiv 1\pmod 4)$、$(w=2n_3-3,\ Qc\equiv 3\pmod 4)$ 及 $w=2n_3-1$。
3. **已关闭的有限后缀子层**：
   - 一位偶尾 $b_3 \in \{2,4,6,8\}$ 且 third-two-dominant（$v_2(b_3) > \max(v_2(b_1),v_2(b_2))$，$b_1$ 与分子长无界）：归约至 4 组三元组，7,020 行清零。
   - $m_2=2,\ b_3\in\{4,8\},\ n_3\ge 2,\ n_2+n_3>3$（$b_1$ 无界）：$b_3=8$ 归约为 5 个分母态、103,548,188 行全清零；$b_3=4$ 经合法 $2\times$ 分母尺度转移至 $b_3=8$ 关闭。
   - Unique-five 尾 $b_3=5,\ 5\nmid b_1 b_2,\ 1\le m_2\le 2,\ n_3>1$（$b_1$ 无界）：完全关闭。

<a id="dd-06"></a>
## 3. Canonical 高漏斗、Schmidt 边界与数量缺陷

在 canonical `t_2=1` 相（$5\mid b_3,\ k_5>g_5,\ b_3$ 唯一 2-max, $B_5<m_3,\ \gcd(V,10)=\gcd(U,10)=\gcd(Z,10)=1$）中，$v=V=v_1v_2$、$u=2F U$（$F=5^T$）、$Q=Uq_{\rm src}$、$B=\frac{10^{m_3}}{2F}$、$b_3 = BVq_{\rm src}$，核心 $S$-单位方程为：

$$2^H Z - 5^T U = V \qquad (\gcd(U,Z)=1,\quad \Sigma := 2^H Z + 5^T U).$$

记 $\alpha=\log_{10}2,\ \beta=1-\alpha$，定义结构常数：

$$A=\frac{2(1+2\alpha)}{3},\quad \lambda=\frac{2+\alpha}{1+2\alpha}=1.4362945\ldots,\quad M_*=\frac{3}{A}=2.8088835\ldots,\quad c_*=2+3\lambda=6.3088835\ldots,$$

$$U_* = 2-\frac{2\beta}{3}M_* = 0.6911164\ldots,\quad Z_* = 2-2\alpha M_* = 0.3088835\ldots,\quad K_* = \frac{9}{2}-M_* = 1.6911164\ldots,\quad \kappa_{\rm dig}=\frac{2+\alpha}{3}=0.7670099\ldots.$$

令 $\mathcal N=n_3/S,\ M=m_3/S,\ \delta=c_*-\mathcal N,\ \mu=M_*-M$，以及归一化深度 $Q_2,N_2,Q_5,G_5,N_5$、$R=\frac{\log_{10}\gamma_0}{S}$ 与 Schmidt 松弛 $\sigma_S \ge -o(1)$。由高度不等式与 Schmidt 预算

$$A\mu = \sigma_S + 2\alpha Q_2 + \alpha N_2 + \frac{\beta}{3}(2Q_5 + 4G_5 + N_5) + 2R + o(1)$$

消去 $M$（利用 $\lambda A = \frac{2(2+\alpha)}{3}$），即得 **Schmidt 斜率前沿 $\mathcal N \le c_*$** 及**数量缺陷不等式**：

$$\delta = c_* - \mathcal N \ge \lambda\sigma_S + 2\alpha\lambda Q_2 + \alpha\lambda N_2 + \frac{2\beta(\lambda+1)}{3}Q_5 + \frac{2\beta(2\lambda-1)}{3}G_5 + \frac{\beta(\lambda+1)}{3}N_5 + (2\lambda-1)R - o(1).$$

推论：
- **前缀极化**（重排使 $s_1\ge s_2$）：$m_1, n_2 \le \kappa_{\rm dig}\delta S + o(S)$。
- **单通道分解**（$V=v_1 v_2, v_i \mid b_i$）：$\frac{\log_{10} v_1}{S} \le \kappa_{\rm dig}\delta + o(1)$，且尖锐界下 $\frac{\log_{10} v_2}{S} \ge 1 - \delta - o(1)$。

## 4. 双真实 Gap Readers 与大 Gap 渐近排除

由 $v \mid H_{\rm sph}$ 得到两个互素 gap 同余（$d_0$ 与 $v$ 读者）：$a \equiv \omega c_3 A_{12}10^d \pmod{d_0}$ 与 $a \equiv -a_3 c_3 L^{-1} \pmod v$，合并为 $a \equiv \rho_a \pmod{d_0 v}$。
- *Small-gap*（$0 < a < d_0 v$）：$a = \rho_a$ 唯一确定。
- *Large-gap*（$a \ge d_0 v$）：$F_- > Q^2 v^3$ 导得 $\frac{1}{S}\log_{10}\frac{a}{d_0 v} \le -K_* + \frac{5}{2}\delta + o(1)$。**对 $\delta \le 1/2$，右端 $\le -0.441116\ldots + o(1) < 0$，故大 gap 渐近为空**（大 gap 须 $\delta \ge \frac{2}{5}K_* - o(1) \approx 0.67645$；当 $\delta < \frac{2}{5}U_* \approx 0.27645$ 时进一步有 $a < \min(d_0,v)$）。

（对奇数 $d_0$，剥离模 $D_{d_0} \mid C_Q$ 与 $X_N X_H \mid D_{d_0}$ 可精确恢复前缀公共深度 $E$。）

## 5. 非循环稀疏熵界与 $Z \equiv 3 \pmod 4$ 排除

**非循环稀疏熵界（DD-08）**：针对任意固定 $0 \le \delta_0 < 1/2$，修复旧固定分母循环坍塌，按真实可固定次序计数：
1. **分母与 $S$-单位熵**：Farey 间距给出 $\le 10^{\sigma_S S + o(S)}$ 对 $(U,Z)$；在 $\delta \le 1/2$ 下共尺度射线（$\frac{\log_{10}(UV)}{S} \ge 1+U_*-\delta-o(1) > 1$）抽出共同尺度 $\ell$，将 $\gamma_0$ 计数代价从 $R$ 降为 $R/2$，得 $N_{\rm den/SU} \le 10^{(\sigma_S + R/2)S + o(S)}$。
2. **非循环分子计数**：先枚举真正未固定的 $a_2 \in [10^{n_2-1}, 10^{n_2})$（至多 $10^{n_2}$ 个）与双通道高斯方向（$\le 2^{\omega(V)} = 10^{o(S)}$）。在方向定向读者 $K_\Omega R_0 \equiv a_2 c_2 g_0 \pmod{v_2}$（$K_\Omega = 2F\iota_\Omega c_3$）下，由 $\frac{\log_{10} v_2}{S} \ge 1-\delta-o(1)$ 与定向 Farey 行列式 $|\Delta_{\rm gap}| = |R_0g_0' - R_0'g_0| \le 10^{\delta S + o(S)}$，对 $\delta < 1/2$ 唯一确定既约 $(R_0,g_0)$；随后固定双 sheet 周期 $P_{\rm 2sh} = Uv_1^2 v_2 \mid \Delta A_{12}$（$\frac{\log_{10} P_{\rm 2sh}}{S} \ge 1+U_*-\delta-o(1) > 1$）唯一确定 $A_{12}$ 与 $(a_1,a_3)$。故安全分子界为 $N_{\rm num} \le 10^{n_2+o(S)}$。
3. **无重复支付的联合最优化**：由未粗化短尾高度界 $\frac{n_2}{S} \le \frac{\delta}{2} - (1-\frac{\beta}{3})\mu - \frac{\beta}{3}Q_5 + \frac{\beta}{3}G_5 - \frac{\beta}{6}N_5 + \frac{R}{2} + o(1)$ 及精确恒等式 $\frac{1-\beta/3}{A} = \frac{\lambda}{2}$，总指数 $E := \sigma_S + \frac{R}{2} + \frac{n_2}{S}$ 满足：
   $$E \le \frac{\delta}{2} + \left(1-\frac{\lambda}{2}\right)\sigma_S - \alpha\lambda Q_2 - \frac{\alpha\lambda}{2}N_2 - \frac{\beta(1+\lambda)}{3}Q_5 + \frac{\beta(1-2\lambda)}{3}G_5 - \frac{\beta(1+\lambda)}{6}N_5 + (1-\lambda)R + o(1).$$
   因 $1 < \lambda < 2$，除 $\sigma_S$ 外所有项系数皆负；代入 $\lambda\sigma_S \le \delta + o(1)$ 得 $E \le \frac{\delta}{\lambda} + o(1)$，从而全局成立：
   $$N_{\rm term}(S;\delta_0) \le 10^{(\delta_0/\lambda)S + o(S)} \qquad (0 \le \delta_0 < 1/2,\quad \lambda^{-1} = 0.696236030971719\ldots).$$

**Canonical $Z \equiv 3 \pmod 4$ 渐近排除（DD-10）**：在 $\delta \le 1/2$ 下，长 2-深锁（$v_2(b_2)=v_2(Q)=\mathfrak q$）给出 $H = 2m_3 + e_N - 2r_1 - 4$，从而 $\Delta_{\rm dec} = t_1^2+t_2^2 - 4B^2 q_{\rm src}^2 F U(FU+V)$ 末项 2-进深度为 $\ell = 2m_3+2\mathfrak q+H$。利用同一共享预算及 $\alpha > 1/4$（$2^4>10$），两项深度余量满足 $\frac{L_i}{S} \ge 2U_* - 1 - o(1) \approx 0.38223 > 0$ 且 $H \ge 2$，迫使 $v_2(\Delta_{\rm dec}) = \ell$ 且 $\Delta_{\rm dec}/2^\ell \equiv -UZ \pmod 4$。因 $\Delta_{\rm dec}$ 为高斯范数且 $V \equiv 1 \pmod 4$、$U \equiv -V \equiv 3 \pmod 4$，必有 $Z \equiv 1 \pmod 4$，渐近排除 $Z \equiv 3 \pmod 4$。

## 6. 剩余开放核心

1. **$Z \equiv 1 \pmod 4$ 的 ordinary small-gap 联合族**（及 $c_*$ 严格斜率前沿）：消去 $H_0$ 仅返回原行列式方程，且 $G_{\rm dec}$ 在非分圆重叠素数处为局部单位，无法提供第二条 full-$V$ 定向读者。
2. **Pure-source 硬核心 $X_{H,D}$**：将非十进制源层分解为 $X_Q = X_B X_a X_N X_3 X_H$，硬剩余层（$h > y$）在二次 Schmidt 自举 $3\log F_- + \log(X_N X_3 X_H) \ge 3S - o(S)$ 中仍有 $\log X_{H,D} = S - o(S)$（辅助代价 $Y_{H,D} = T_H^2 N_H M_H J_H = 10^{o(S)}$），缺乏全局位数壳控制。
3. **$\delta > 1/2$ 与有效截断**：上述渐近结论均非有效，不覆盖 $\delta > 1/2$ 及低锥零散残片。

---

## 7. Canonical 渐近定理完整证明

校验脚本：[canonical_asymptotics.py](../checks/dd/canonical_asymptotics.py)。

<a id="dd-06-proof"></a>
### DD-06　共享预算下 canonical large gap 的渐近排除

**状态：已严格完成。** canonical t2=1，delta≤1/2 的无界序列最终 a<d0v；非有效，没有绝对 cutoff。

校验脚本：[canonical_asymptotics.py](../checks/dd/canonical_asymptotics.py)（同时核对 DD-08/DD-10 恒等式与局部模型）。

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

#### 恒等式范围说明

脚本以 symbolic substitution核对 `(10.5)--(10.7)`，以整数幂比较核对
`1/4<alpha<2/3`，并输出 threshold 和 uniform margin；这只是 exact algebra /
常数核对。无界排除来自本节的完整推导及输入定理，不来自有限枚举。

以上渐近结果基于非有效的 corrected Schmidt 输入，适用范围限于 $\delta\le 1/2$ 邻域。$Z \equiv 1 \pmod 4$ 的 ordinary small-gap 联合族、$c_*$ 临界斜率以及 $\delta > 1/2$ 区域构成 DD 开放前沿。

---

<a id="dd-07"></a>

<a id="dd-08"></a>
### DD-08　denominator entropy 与非循环 joint count

**状态：已严格完成。** fixed delta0<1/2；保留短 suffix 的线性 entropy，条件唯一性不串成 joint 唯一。

校验脚本：[canonical_asymptotics.py](../checks/dd/canonical_asymptotics.py)（核对共享预算恒等式、系数符号、临界阈值与双通道投影模型）。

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

在 canonical `t_2=1` 定量缺陷分解中，通过 Schmidt/Farey 间距给出一维 projective 逼近分离：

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

#### 非循环分子计数：先枚举未固定的 `a_2`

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
两通道周期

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



---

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

#### 全局候选计数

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

<a id="dd-09"></a>

<a id="dd-10"></a>
### DD-10　canonical Z=3 mod4 的无界序列排除

**状态：已严格完成。** 同一 corrected canonical delta≤1/2 neighborhood；不排 finite exceptions。

依赖：[DD-06](#dd-06)、[C05](common.md#c05)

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

由终端位数极化引理（交换前两前缀坐标使长分母为第二块），得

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

先保留 digit defect 中尚未粗化的界。定量缺陷不等式导出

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
`N_2=e_N/S`。在 `Long-2-depth` 成立时，`v_2(b_2)=mathfrak q`，所以 `mathfrak g=r_1+mathfrak q`。结合 exact 2-resonance 恒等式：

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
[C05](common.md#c05)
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

所以 `H>=2` 也 eventually 成立。因此不存在保持 `Z=3 mod4`、`delta<=1/2` 的 corrected canonical unbounded sequence。上述 `exact criterion` 亦可逐点核验有限候选，而 $Z\equiv 1 \pmod 4$ 的 ordinary small-gap 联合族与 $\delta > 1/2$ 区域留入第 6 节开放核心。

校验脚本：[canonical_asymptotics.py](../checks/dd/canonical_asymptotics.py) 检查上述高斯范数展开、双单位深度余量与局部模型。
