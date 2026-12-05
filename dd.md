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
