# 三块十进制拼接 Exact Lift

给定三个正既约有理数 $r_i = a_i / b_i$（$\gcd(a_i,b_i)=1$，$a_i,b_i \in \mathbf Z_{>0}$ 无前导零，$n_i=\operatorname{digits}(a_i)$，$m_i=\operatorname{digits}(b_i)$），将分子与分母分别按十进制拼接为 $\alpha, \beta$。求证不存在三元组满足：

$$\frac{\alpha}{\beta} = \frac{a_1 10^{n_2+n_3} + a_2 10^{n_3} + a_3}{b_1 10^{m_2+m_3} + b_2 10^{m_3} + b_3} = \sqrt{\left(\frac{a_1}{b_1}\right)^2 + \left(\frac{a_2}{b_2}\right)^2 + \left(\frac{a_3}{b_3}\right)^2} =: \mathcal R.$$

**当前状态：主命题待证。** 正权平均将全部候选穷尽划分为 **A2**、**DD**、**A1** 三个异常分支，三者均仍有无界开放核心。

## 目录

| 文件 | 内容 |
|---|---|
| [common.md](common.md) | 问题化归、三大分支划分、球面/拼接词核心方程、非十进制补因子、二进/模9/高斯范数障碍、一致高度界 |
| [a2-general.md](a2-general.md) | A2 第一块 13 种限制、奇尾有限化与有效界 $m_2 < 10^{294400}$、偶尾二/五进分类、$m_3 \le 10m_2$、特殊第二分母归约 |
| [a2-ray24.md](a2-ray24.md) | A2 核心射线 $r=24$（$E \ge 200001$）：双向整数系统、$E \le 200000$ 排除、子空间过滤、$B_{377}/B_6$ 提升与六大方法障碍 |
| [a2-deep-even.md](a2-deep-even.md) | A2 深度偶尾局部几何、端点 $(9,2)$、$q/f$ 塌缩、减向四阶 $\mathcal H_4$、$p_C$ 饱和与 fixed-3 / shared-7 提升 |
| [dd.md](dd.md) | DD gap/surplus 系统、上锥与有限排除、canonical Schmidt 边界 $c_*$、非循环稀疏熵界 $10^{(\delta_0/\lambda)S+o(S)}$ 与开放核 |
| [a1.md](a1.md) | A1 rational-contact 方程、四层 $d \in \{-1,0,1,2\}$、JS 稳定区 $N \le \min(4g,2k)$、均衡分母与纯等前缀 |
| [open.md](open.md) | 三分支全部剩余开放系统、已证实的无效路线（no-go 障碍）汇总 |

## 已排除子域速查

- **全局公共**：常态区间（$s_3 \le 0, s_2+s_3 \le 0$）；同底/纯十进制幂射线 $(b 10^{e_1},b 10^{e_2},b 10^{e_3})$；模九禁用类 $c_1c_2+c_1c_3+c_2c_3 \equiv 3,6 \pmod 9$；后两分母均为一位（$1 \le b_2,b_3 \le 9$，含全部三位一体一位分母）；单位前缀加一位尾（$b_1=b_2=1, b_3\le 9$）。
- **A2**：$m_3 \in \{1,2\}$；$m_2 \in \{2,3,4\}$；$m_3=3$ 且（$5\mid b_2b_3$ 或 奇尾 $\gcd(b_2,b_3)=1$）；深五进奇尾（$v_5(b_3)>m_3$ 或 $v_5(b_3)=m_3, 5\nmid b_2$）；$m_3\in\{3..6\}$ 偶尾的第二分母二进主导及尾主导 $v_2(b_2)\ge v_2(b_1)+m_2$；$b_2 \mid b_1 10^{m_2}$；$b_2$ 光滑且 $b_3$ 非十进制部分 $\equiv 1\pmod 4$；$b_2=r\cdot 10^t$ 中 1/3/4 位 $r$ 全部及 2 位 $r\neq 24$；$r=24$ 射线至 $E \le 200000$。
- **DD**：$n_3 \ge 9S_{12}+2$（及双共振尖角 $10S_{12}+11 \le n_3 \le 11S_{12}+3$、顶层 $m_3=6S_{12}+3$）；全奇分母在指定模 4 / $v_2$ 类；一位偶尾 third-two-dominant；$m_2=2, b_3 \in \{4,8\}$（$n_3 \ge 2, n_2+n_3>3$）；unique-5 尾 $b_3=5, 5\nmid b_1b_2, m_2 \le 2$；canonical $t_2=1, \delta \le 1/2$ 下的大 gap 与 $Z \equiv 3\pmod 4$（非有效，大 $S$）。
- **A1**：$d=2$ 下（$k+s \ge 2g+2, k+r \ge g+1, N \le \min(4g,2k)$）稳定区、首接触壁 $u \le 0.529$；均衡分母下 $g \in \{0,1\}$ 不等前缀深度、$g=1, \delta=1$ 等深；纯等前缀 $b_1=b_2=10^e$ 下 $d=2$ 全域、$g=0, d=1, 2k \ge e+2$、$g=0$ 全部奇数 $e$ 及 $e \in \{0,2,4\}$、$g=1$ 全部奇数 $e$ 及 $e=2$。
