# A2 核心开放射线：$r=24$（$E \ge 200001$）

两位有效数字第二分母经 [a2-general.md](a2-general.md) 归约后，唯一剩余家族为 $r=24$ 射线：

$$b_1=1,\quad a_1=2,\quad b_2=24\cdot 10^{2E-1},\quad b_3=8\cdot 10^{3E-1},\quad (m_2,m_3)=(2E+1,3E),\quad E\ge 3.$$

目前 $3 \le E \le 200000$ 已全部排除，剩余前沿为 **$E \ge 200001$**。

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

## 2. 已攻克的有效子域与无 Siegel 三次子空间下降

1. **单指数 $O(1)$ 重数界**：固定 $E$ 时，在模 $M = z^4/25$ 的 8 条同余格上，两解之差 $(k_1,X_1)$ 若满足 $|k_1| < z/150,\ |X_1| < z^2/10$，则 $|X_1^2 - dk_1^2| < \frac{59}{1500}z^4 < M$，迫使 $X_1^2 = dk_1^2$；因 $d \equiv 8 \pmod{13}$ 非平方，故 $k_1=X_1=0$，每个 $E$ 至多常数个整解。
2. **大公因数有效关闭（Calegari–Dimitrov–Tang 定理 1.1）**：在 $K=\mathbf Q(\sqrt{-31})$ 中，令 $\delta = X-sk$（$s=\sqrt{-31}$），剥离 2、5 分裂素幂 $g=\pi_2^{m_2}\pi_5^{m_5}$（$m_2=\lfloor(4E-8)/3\rfloor, m_5=\lfloor(4E-2)/3\rfloor$）得 $\xi=\eta/g \in \mathcal O_K$、$\rho=\xi/\bar\xi$ 与 $\gamma = (\pi_2/\bar\pi_2)^{m_2}(\pi_5/\bar\pi_5)^{m_5}$。取 $T = (62 - \frac{2639}{4}z^2)k - 3720z^3$ 及 $q = \gcd(X,T)$，则 $|1-\rho\gamma| \asymp z^{-1} \le H(\gamma)^{-1/3}$（$h(\gamma)=2\log z+O(1)$）。CDT 定理给出：
   $$E \le C(1 + h(\rho)), \qquad h(\rho) = \log z - \log q + O(1),$$
   **有效排除一切 $q \ge z^{1-\varepsilon}$ 的大公因数子域**。
3. **19 维三次商空间的无 Siegel 五步过滤**：沿用 [a2-general.md](a2-general.md) 的三次曲面（归一坐标 $(u,w,t)=(X/k,z^2,z^3/k)$，$q_0=u^2+31-a_0 w-b_0 t$，关系 $wq_0+ct^2=0$），19 维商空间 $V$ 中的元素唯一写为 $A_0(w,t) + uB_0(w,t) + q_0(c_0+c_1 t+c_2 u)$（$\deg A_0\le 3,\ \deg B_0\le 2$）。沿 $u=s+O(z^2)$ 按形式 $z$ 阶滤过 $F_j \subset V$，阶 $0,2,3,4,5,6,7,8,9$ 分别消去维数 $2,2,2,4,2,3,2,1,1$。
   - 若有理子空间 $W$ 承载无穷多解，其零化子空间 $A_W \subset V$ 必满足 $A_W \subset F_4,\ A_W \cap F_5 = A_W \cap F_6,\ A_W \cap F_8 = 0$，且阶 $4,6,7$ 的分次维数满足 $n_4 \le 2,\ n_6 \le 1,\ n_7 \le 1$（故 $\dim A_W \le 4$）。
   - 比较无穷点权重（删 $wu^2$，总权 $128$）与 $p=2,5$ 权重（删 $vt^2$，总权 $129$），利用下文接触多边形（处理 $n_4=2, n_6+n_7=0$）严格证明各种情形下无穷点贪心删去权 $R_\infty > R_p$。从而 $p$-adic Subspace 定理在**至多 5 步真子空间下降内终止，完全无需 Siegel 定理**。
   - 任一**显式给出**的 $F_7$ 圆锥 $\alpha z^2 + \beta zk + \gamma k^2 = \delta c$ 或 $F_6$ 三次关系 $hX + P_3(z,k) + L_1(z,k)=0$，均可按判别式与无平方部分次数分别用 Bérczes–Evertse–Győry、CDT 或固定 $S$-单位方程有效解出 $E$。（一般度 $d$ 上权重差为 $-\binom{d}{3}$。）

## 3. 双四元数除环提升与高斯 Descent

1. **高斯下降与秩一 genus**：因 $\gcd(X,C)=1$ 且 $C+iX$ 范数为 $k(dk+2hC)$（$h=25z/2, C=744z^2/5$，两者互素），可分解 $C-hk+iX = \sigma_G g^2$，其中 $g=a+ib\ (\operatorname{Norm}(g)=k)$，$\sigma_G=m+in\ (\operatorname{Norm}(\sigma_G)=S_E,\ m\text{ 偶 } n\text{ 奇})$，化为二元二次型：
   $$Q_{\sigma_G}(a,b) = (h+m)a^2 - 2nab + (h-m)b^2 = C.$$
   对任意奇素数 $p \mid d$，$Q_{\sigma_G} \pmod p$ 退化为秩 1，迫使 $(C a_p / p) = +1$（$a_p \in \{h\pm m\}$ 非零者）。在 $E=13$ 处，全部 16 个定向 $\sigma_G$ 在 $p=1069 \mid d$ 处均得 $(C a_p / 1069)=-1$，独立认证 $E=13$ 无整解。
2. **双四元数除环同步提升**：在四次域 $L=\mathbf Q(\sqrt{-31},\sqrt{51})$（$Cl(L)=\mathbf Z/60\times\mathbf Z/2$）中，利用恒等式 $a_0 \delta\bar\delta = z^2 L_+ L_-$（$L_\pm = a_0 k + d_\pm z$）并剥离 $\gamma = \pi_2^{\lfloor(2E-3)/3\rfloor}\pi_5^{\lfloor 2E/3\rfloor}$，存在有限类表中的 $(f,t)$ 及 $u \in \mathcal O_L$（$|u|=O(\sqrt z)$）满足 $u u^\sigma = f L_+$、$u u^\tau = t \delta/\gamma$。这同时将候选送入两个固定除环：
   - **判别式 377 除环 $B_{377}=(-31,2639)/\mathbf Q$**（在 $13,29$ 分歧）：元素 $v \in B_{377}$ 满足 $\operatorname{Nrd}(v) = (C_r/n)z$。$p=2,5$ 深度同余定义 4D 整数格 $\Lambda_E \subset \mathcal O_L$（共体积 $\asymp z^2$），因除环无零因子保证 $|Q_f(u)| \ge z/D_0$，由 Minkowski 第二定理得四个逐次极小 $\lambda_1,\dots,\lambda_4 \asymp \sqrt z$（正定 Gram 矩阵 $M=eQ^TQ$ 已验证 $3 \le E \le 100$ 无解）。
   - **判别式 6 除环 $B_6=(-1,51)/\mathbf Q$**：经八次域 $L(i)$ 投影给出恒定约化范数 $31/m$。
   - **有效边界**：任意固定有理提升公式 $u=P(\Theta,\bar\Theta)$ 或 $B_6$ 任意固定循环单位轨道 $q_0\varepsilon^j$ 均已有效关闭。

## 4. 为何 $E \ge 200001$ 仍卡住：六大已证明的方法障碍

1. **单辅助双支接触多边形与高维 Runge 障碍（A2-G23）**：在正规仿射曲面 $R=\overline{\mathbf Q}[z,k,X]/(X^2-F)$ 上按权重 $(1,1,2)$ 滤过，令 $e = 2sX + 62k - a_0 z^2 k - b_0 z^3$，精确范数 $e\bar e = z^4((a_0 k + b_0 z)^2 - 124 c_0)$ 给出 $e$ 沿 $X_+$ 支（$v_+(e)=4, v_-(e)=0$）的除子。对一切非零 $f \in R_{\le W}$，反复除以 $e$ 导出精确接触多边形：
   $$3v_+(f) + v_-(f) \le 4W,\qquad v_+(f) + 3v_-(f) \le 4W,\qquad v_+(f) + v_-(f) \le 2W$$
   （仅 $f=cz^W$ 在总和取等）。故 2、5 局部深度（至多 $2WE+O(1)$）与全实窗范数大小（$O(z^{2W})$）精确抵消，**单辅助多项式、Padé 与曲面高维 Runge 均零节省**。
2. **小 $q$ 鸽巢障碍（A2-G24）**：$\mathcal O_K$ 中半径 $O(z)$ 的圆盘内有 $\asymp z^2$ 个格点 $\xi$，把单位圆分为 $\asymp z$ 个长为 $z^{-1}$ 的弧段后，鸽巢原理保证每个 $E$ 至少有 $\asymp z$ 个满足 $|\gamma(\xi/\bar\xi)-1| \le z^{-1}$ 且 $q=O(1)$ 的伪点，阻断脱离 $X^2=F$ 的纯线性型/移动陪集方法。
3. **四次互反律阻塞失败（A2-G25）**：480 个主理想模板经二进 Hilbert 符号剩 240 个局部允许模板；当固定全局 $\sigma_G$ 时，$p=3,17,31$ 三处的强制二次特征乘积由 $\mathbf Q(i)$ 四次互反律自动满足：
   $$(\sigma'/1581)_4 = \varepsilon_3\varepsilon_{17}\varepsilon_{31} = (1581/\sigma')_4 = (31/(4z)/\sigma')_2 = (31/(4z)/S_E) = +1。$$
   因此局部-整体可行性退化为 $p\mid d$ 秩一 genus 条件（$E=18,21,23$ 仍有 $\sigma_G$ 通过全部 $p \mid d$ 测试）。
4. **$E=3$ 放宽系统正既约整数反例（A2-G25）**：在 $E=3$ 取 $\sigma_G = 7712 + 27505i$ 的第 2 条轨道 $(a_0,b_0)$，精确恢复出正且逐块既约的整数解（$k$ 为 1441 位，$N,a$ 为 1444、1447 位），满足固定拼接位移下的 $P(N,k,10^3)=0$、$93\mid L$ 与双四元数系统，仅超出位数窗上界。故**不用阿基米德窗的纯代数、局部或 Brauer–Manin 阻塞必败**。
5. **定量 Subspace 位置缺口与三项 $abc$ 障碍**：Evertse–Ferretti 区间定理只界定异常子空间数量，不界定首个低高度异常曲面的位置；且 $\Lambda_E$ 共体积 $\asymp z^2$ 恰好平衡实四维窗体积。同时，自然加法三项式（如 $X^2+C^2=k(dk+2hC)$、$Du^\tau = V+(\ell_-/b_0)k$）的根基均与高度 $H \asymp z^4$（或 $z^2$）同阶，**假设经典三项 $abc$ 猜想也无法压出指数上界**。
6. **G26 有限素数筛与近 $2E$ 精度同余反例**：对任意有限素数集 $\mathcal P$ 与非十进制模 $D$，令 $S_3 = 7712^2+27505^2$，取 $T$ 为 10 模 $\prod_{p\in\mathcal P\cup\{D\}} p^{1+v_p(S_3)}$ 的阶的公倍数。对一切 $E \ge E_0, E \equiv 3 \pmod T$，不仅 $\mathcal P\cup\{2,3,5,31\}$ 逐素点可解，且在中心 $(49z^2/50, t_z z)$ 附近用中国剩余定理与 $N\bmod 2^m 5^m$ 合并，必在**完整真实位数窗与既约条件下**构造出满足 $93 \mid L$ 且
   $$P(N,k,10^E) \equiv 0 \pmod{D\,10^{2E-b}}, \qquad \frac{|P|}{z^4} = O(D' 10^{-b} + D'/z) \to 0$$
   的整数对 $(N,k)$。故增加固定素数或仅达到 $(2-o(1))E$ 十进制精度皆无法排除 $r=24$。
