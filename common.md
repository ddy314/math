# 公共归约与全局必要条件

记 $r_i = a_i/b_i > 0$（$\gcd(a_i,b_i)=1$，$a_i,b_i \in \mathbf Z_{>0}$ 无前导零），位数 $n_i = \operatorname{digits}(a_i)$、$m_i = \operatorname{digits}(b_i)$，位数差 $s_i = n_i - m_i$（从而 $10^{s_i-1} < r_i < 10^{s_i+1}$）。记

$$\alpha = a_1 10^{n_2+n_3} + a_2 10^{n_3} + a_3, \qquad \beta = b_1 10^{m_2+m_3} + b_2 10^{m_3} + b_3, \qquad \mathcal R := \sqrt{r_1^2+r_2^2+r_3^2}.$$

## 1. Carrier 划分与整数球面

**三分支穷尽划分**：取位置权 $w_i = B_i b_i$（$B_1=10^{m_2+m_3}, B_2=10^{m_3}, B_3=1$）与十进制放大因子 $\Lambda_1=10^{s_2+s_3}, \Lambda_2=10^{s_3}, \Lambda_3=1$，拼接等式 $\alpha/\beta = \mathcal R$ 即：

$$\mathcal R = \frac{w_1\Lambda_1 r_1 + w_2\Lambda_2 r_2 + w_3 r_3}{w_1 + w_2 + w_3}.$$

右端是 $\Lambda_1 r_1,\ \Lambda_2 r_2,\ r_3$ 的严格正权平均。因 $\mathcal R > r_i$ 对所有 $i$ 成立，至少有 $\Lambda_1 > 1$ 或 $\Lambda_2 > 1$，立即排除常态区 $s_3 \le 0,\ s_2+s_3 \le 0$，并将全部候选划分为三支：

1. **A2**：$s_3 > 0,\ s_2+s_3 \le 0$（第 2 块单独承担 carrier）；
2. **DD**：$s_3 > 0,\ s_2+s_3 > 0$（第 1、2 块共同承担）；
3. **A1**：$s_3 \le 0,\ s_2+s_3 > 0$（第 1 块单独承担）。

**整数球面与唯一恢复**：令 $q = \operatorname{lcm}(b_1,b_2,b_3)$，$y_i = q a_i / b_i \in \mathbf Z_{>0}$，$H = q\mathcal R$。因 $\alpha/\beta = \mathcal R \in \mathbf Q$ 而 $q\mathcal R = H \in \mathbf Z_{>0}$，原方程等价于联合系统：

$$y_1^2 + y_2^2 + y_3^2 = H^2, \qquad q\alpha = H\beta, \qquad d_i := \gcd(q, y_i) = \frac{q}{b_i}.$$

（注：$\gcd(y_1,y_2,y_3,H)$ 未必为 $1$；恢复由 $a_i = y_i/d_i,\ b_i = q/d_i$ 唯一给出，任何代数变换都须同时保持原位数与逐块既约性。）

## 2. 统一 Gap、尾重与相对尾长锥

令 $Q = b_1 10^{m_2} + b_2$，$G = b_1 b_2$，$\mathcal N_{12} = (a_1 b_2)^2 + (a_2 b_1)^2 = G^2(r_1^2+r_2^2)$。定义统一有效尾长 $\ell = m_3$（A2、DD）或 $m_3 - g$（A1，$g=-s_3\ge 0$），$k_{12} = s_2+s_3$，$d_3 = s_3$，使 $\alpha = C 10^\ell + a_3$，$\beta = D 10^\ell + b_3$，其中：

- **A2**：$(C,D) = (a_1 10^{m_2}+10a_2,\ Q)$（$s_2=-1,s_3=1$）；
- **DD**：$(C,D) = (10^{m_2+k_{12}}a_1 + 10^{d_3}a_2,\ Q)$；
- **A1**：$(C,D) = (10^{g+k_{12}+m_2}a_1 + a_2,\ 10^g Q)$。

令尾权 $\kappa := \frac{10^{m_3} Q G}{b_3} \in \mathbf Z_{>0}$（由下文补因子引理 $b_3 \mid \operatorname{lcm}(b_1,b_2,Q10^{m_3}) \mid 10^{m_3}QG$ 恒为正整数，且 $QG < \kappa \le 10QG$）。设 $G(\mathcal R - r_3) = \mu/\nu$ 且 $\gcd(\mu,\nu)=1$：由 $\mathcal R = C/D - (\mu/\nu)/\kappa$ 与 $(\mathcal R - r_3)(\mathcal R + r_3) = \mathcal N_{12}/G^2$ 消元即得统一 gap/tail 二次式：

$$D(\kappa+2G)\mu^2 - 2G\kappa C \mu\nu + \kappa D \mathcal N_{12}\nu^2 = 0, \qquad \nu \mid D(\kappa+2G),\quad \mu \mid \kappa D \mathcal N_{12}.$$

其判别式平方条件（记 $K_{C,D} = G^2 C^2 - D^2 \mathcal N_{12}$）为：

$$\kappa(\kappa K_{C,D} - 2G D^2 \mathcal N_{12}) = W^2 \qquad (W \in \mathbf Z).$$

设 $G_0 := \gcd(\mathcal N_{12}\nu^2 - \mu^2, 2G\mu\nu) \mid 2G\mathcal N_{12}$。记 $T = 10^\ell$，由原整除性推出 $10^\ell \mid \kappa^2(\kappa+2G)$，由此立即给出全部分支的粗相对尾长锥 $\ell \le 6(m_1+m_2)+3$（在 A2 中由 $b_1 \le 2$ 收紧为 $m_3 \le 6m_2$）。

## 3. 完整素幂补因子与一位尾整除

**定理（补因子引理）**：令 $C_1 = b_2 10^{m_3}+b_3,\ C_2 = b_1 10^{m_2+m_3}+b_3,\ C_3 = Q 10^{m_3}$。对任意置换 $\{i,j,k\}=\{1,2,3\}$ 恒有：

$$b_i \mid \operatorname{lcm}(b_j, b_k, C_i).$$

*证明*：设素数 $p$ 满足 $e_i := v_p(b_i) > \max(v_p(b_j), v_p(b_k))$。在整数球面 $y_1^2+y_2^2+y_3^2 = H^2$ 中，$v_p(q) = e_i$，故 $v_p(y_i) = 0$ 而 $p \mid y_j, y_k$，迫使 $p \nmid H$。由 $q\alpha = H\beta$ 知 $v_p(\beta) = v_p(q) + v_p(\alpha) \ge e_i$。因 $\beta - C_i = b_i 10^{\text{非负整数}}$ 已被 $p^{e_i}$ 整除，必有 $v_p(C_i) \ge e_i$。$\square$

*核心推论*：
1. 对一切 $p \nmid 10$，$v_p(b_3) \le \max(v_p(b_1), v_p(b_2), v_p(Q))$；且 $b_1 \mid \operatorname{lcm}(b_2,b_3, b_2 10^{m_3}+b_3)$ 有效控制 $b_1$。
2. **一位尾整除（$1 \le b_3 \le 9$）**：必有 **$b_3 \mid 10Q$**（$b_1,b_2,n_i$ 任意）。事实上，若某素数 $p$ 满足 $v_p(b_3) > v_p(10Q)$，由 $v_5(b_3) \le 1 \le v_5(10Q)$ 知 $p \in \{2,3,7\}$；无论 $p=2$（唯一最大值）还是 $p \in \{3,7\}$（惰性素数，至多两个最大坐标平方和模 $p$ 不为零），均有 $v_p(H) = v_p(q) - \max_i v_p(b_i)$，从而 $v_p(\mathcal R) = -\max_i v_p(b_i) \le -v_p(b_3) < -v_p(10Q) \le -v_p(\beta)$，与 $\mathcal R = \alpha/\beta$ 矛盾。

## 4. 二进深度限制与高斯系数平面范数

**二进最大深度条件**：记 $E_2 = \max_i v_2(b_i)$。
- 若 $E_2 > 0$，因 $\sum_{i=1}^3 y_i^2 = H^2$ 中至多两项或三项为奇，而三项全奇平方和 $\equiv 3 \pmod 8$ 非平方、两项全奇平方和 $\equiv 2 \pmod 4$ 非平方，故**最大值 $E_2$ 必唯一达到**，$H$ 为奇，且 $v_2(\beta) = E_2$；若 $b_3$ 为奇，则 $\beta$ 为奇迫使 $E_2 = 0$，即 **$b_1,b_2,b_3$ 全奇**。
- 若 $E_2 \ge 2$，其余两块中达到 $v_2(b_j) = E_2 - 1$ 的块数必为偶数（$0$ 或 $2$），否则 $H^2 \equiv 1 + 4 \equiv 5 \pmod 8$ 矛盾。

**十进制系数平面高斯范数恒等式**：令 $(t_1,t_2,t_3) = (b_1 10^{n_2+n_3}, b_2 10^{n_3}, b_3)$，$D = \beta$，$\Delta_{\rm dec} = t_1^2+t_2^2+t_3^2 - D^2$，$s = H + y_3 > 0$，定义：

$$G_{\rm dec} := (D + t_3)(y_1 + i y_2) - (t_1 + i t_2) s \in \mathbf Z[i].$$

利用 $H^2 - y_3^2 = y_1^2+y_2^2$ 与 $D H = t_1 y_1 + t_2 y_2 + t_3 y_3$（即 $q\alpha = H\beta$），直接展开即得精确恒等式：

$$N(G_{\rm dec}) = (D+t_3)^2(y_1^2+y_2^2) - 2(D+t_3)s(t_1y_1+t_2y_2) + (t_1^2+t_2^2)s^2 = \Delta_{\rm dec} s^2.$$

因此 $\Delta_{\rm dec} \ge 0$ 且当 $\Delta_{\rm dec} > 0$ 时其每个素因子 $p \equiv 3 \pmod 4$ 必出现**偶数次幂**。

**模九排除与等比射线不可能定理**：
- 令 $j = \min_i v_3(b_i),\ c_i = b_i / 3^j$。因 $10^k \equiv 1 \pmod 9$，有 $t_i / 3^j \equiv c_i \pmod 9$，展开 $\Delta_{\rm dec}/3^{2j} \equiv -2(c_1c_2 + c_1c_3 + c_2c_3) \pmod 9$。故只要
  $$c_1c_2 + c_1c_3 + c_2c_3 \equiv 3 \text{ 或 } 6 \pmod 9,$$
  就有 $v_3(\Delta_{\rm dec}) = 2j + 1$（奇数），立即无解（在 702 个含 3-单位模 9 类中排除 144 类）。
- 当 $v_3(b_i) = E$ 全相等且 $c_i \equiv c \pmod 3$（$c \in \{\pm 1\}$）时，上式等价于 $c_1^2+c_2^2+c_3^2 \equiv 0 \pmod 9$（$c_1+c_2+c_3 \equiv 6c \pmod 9$）。
- **推论**：对任意 $b \ge 1$ 及任意指数 $e_1,e_2,e_3 \ge 0$，分母三元组 $(b\cdot 10^{e_1}, b\cdot 10^{e_2}, b\cdot 10^{e_3})$（含 $b_1=b_2=b_3$ 及纯十进制幂分母）无原解——若 $3 \nmid b$ 则 $c_i \equiv c \pmod 9$ 给出 $3c^2 \equiv 3,6 \pmod 9$，若 $3 \mid b$ 可先约去 $3^{v_3(b)}$ 同理矛盾。

## 5. 固定 $(m_2, m_3)$ 的一致有效高度界

**定理**：对全部分支（A2 / DD / A1），记 $M = \max(m_1,m_2,m_3)$，则所有原解均满足 $n_i \le 6M+4$；进一步，只给定后两分母位数 $(m_2,m_3)$，全部六块均受显式上界约束：

$$m_1 \le 2(m_2+m_3), \qquad n_i \le 12(m_2+m_3) + 4 \qquad (i=1,2,3).$$

*证明*：取 $i$ 使 $s_i = n_i - m_i$ 最大，其余两标为 $j,k$。由整体位数比较 $10^{s_1+s_2+s_3-1} < \alpha/\beta = \mathcal R < \sqrt{3}\,10^{s_i+1} < 10^{s_i+2}$，得 $s_j + s_k \le 2$，从而 $n_j,n_k \le m_j+m_k+1$ 且 $r_j < 10^{m_k+2},\ r_k < 10^{m_j+2}$。另一方面，在球面上正整数间隙 $H - y_i \ge 1$ 给出 $q^2(r_j^2+r_k^2) = (H-y_i)(H+y_i) > 2y_i = 2q a_i / b_i$，即

$$a_i < \frac{qb_i}{2}(r_j^2+r_k^2) < 10^{6M+4}.$$

结合补因子界 $b_1 \mid \operatorname{lcm}(b_2,b_3, b_2 10^{m_3}+b_3) < 10^{2(m_2+m_3)}$ 即得 $m_1 \le 2(m_2+m_3)$ 与 $n_i \le 12(m_2+m_3)+4$。$\square$

**已关闭的公共有限子域**：
- **单位前缀 + 一位尾**（$b_1=b_2=1,\ 1 \le b_3 \le 9$）：逐类由模 9、$v_2$ 及模 5 排除。
- **后两分母均一位**（$1 \le b_2,b_3 \le 9$，$b_1,a_i,n_i$ 任意）：补因子初筛 $994$ 组三元组（$b_1 \le 6408$），经 $b_3 \mid 10Q$、二进、模 9 与模 5 过滤剩 19 组；结合三角不等式与球面间隙界住全部 $n_i, a_i$ 后，穷尽检验共 3,804,494 个二次判别式行（含 $n_3=1$ 的 45,015 行与 $n_3 \ge 2$ 的 3,759,479 行；另有三个一位分母的 26,836,101 行独立复核），零解。
