# 三块十进制拼接 Exact Lift

给定三个正既约有理数 $r_i = a_i / b_i$（$\gcd(a_i,b_i)=1$，$n_i=\operatorname{digits}(a_i)$，$m_i=\operatorname{digits}(b_i)$），将分子与分母分别按十进制拼接为 $\alpha, \beta$，考察方程：

$$\frac{\alpha}{\beta} = \frac{a_1 10^{n_2+n_3} + a_2 10^{n_3} + a_3}{b_1 10^{m_2+m_3} + b_2 10^{m_3} + b_3} = \sqrt{\left(\frac{a_1}{b_1}\right)^2 + \left(\frac{a_2}{b_2}\right)^2 + \left(\frac{a_3}{b_3}\right)^2} =: \mathcal R.$$

全局猜想为上述方程无正整数解。当前全部候选已被严格压缩到 **A2**、**DD**、**A1** 三个异常分支及各自明确的开放核心；核心进展围绕代表性无限射线 $r=24$ 展开，将其推进至有效 Vojta 主猜想障碍与 $E \le 200000$ 无解证书。

---

## 核心结果

- **公共与全域归约**：常态位数区（$s_3\le 0,\ s_2+s_3\le 0$）、纯十进制幂与同底射线 $(b\,10^{e_1},b\,10^{e_2},b\,10^{e_3})$、模九禁用类、后两分母均一位（含全一位分母），以及任意固定 $(m_2,m_3)$ 高度界均已完成证明。
- **A2 分支与 $r=24$ 核心射线**：第一块仅限 13 种、奇尾有限化至 $m_3 \le 6$（$m_2 < 10^{294400}$）、一至四位有效数字第二分母唯一幸存双减族 $r=24$、任意固定首部 $r$ 仅有限解。在 $r=24$ 上，$3 \le E \le 200000$ 已全扫描清零；大公因数 $q \ge z^{1-\varepsilon}$、任意次亏格 $\le 1$ 曲线、显式三次关系与乘法窗 $[E_1,\frac{38}{37}E_1-4]$ 均已有效闭合；8 点爆破 $\mathcal S_1$ 上的精确 $+\frac13$ Vojta 缺损将全射线置于有效 Vojta 猜想可判定范围内，同时严格证实六类标准有效化方法受阻。
- **DD 与 A1 分支**：DD 给出 $n_3 \le 9S_{12}+1$ 上锥、一位偶尾与多位特定尾层关闭，并在 canonical $t_2=1, \delta \le 1/2$ 窗口内建立非循环稀疏熵界 $10^{(\delta_0/\lambda)S+o(S)}$ 与 $Z \equiv 3 \pmod 4$ 渐近排除；A1 完成全局四层分解 $d \in \{-1,0,1,2\}$、JS 稳定区 $N \le \min(4g,2k)$ 关闭，以及多项均衡分母与纯等前缀排除。

---

## 仓库目录

| 路径 | 职责与内容 |
|---|---|
| [docs/frontier.md](docs/frontier.md) | 开放前沿三档难度分层、已证实方法障碍与阶段性论文架构 |
| [proofs/common.md](proofs/common.md) | Carrier 三分支划分、整数球面恢复、补因子整除、十进制高斯范数与一致高度界 |
| [proofs/a2-reduction.md](proofs/a2-reduction.md) | A2 第一块 13 种分类、奇尾有限化（$m_2 < 10^{100000+32400m_3}$）、偶尾二/五进归约与光滑关闭 |
| [proofs/a2-special-denominators.md](proofs/a2-special-denominators.md) | $b_2=r\cdot 10^t$ 首部归约、双变量整数恢复与固定首部三次曲面 Subspace 有限性 |
| [proofs/a2-ray24.md](proofs/a2-ray24.md) | $r=24$ 射线专论：$E\le 200000$ 证书、有效子域、Cayley 四节点爆破与有效 Vojta 归约、六重障碍 |
| [proofs/a2-deep-even.md](proofs/a2-deep-even.md) | A2 深度偶尾局部几何、端点塌缩、减向四阶 $\mathcal H_4$ 与 fixed-3 / shared-7 提升 |
| [proofs/dd.md](proofs/dd.md) | DD gap/surplus 系统、上锥排除、canonical Schmidt 边界、非循环稀疏熵与 $Z\equiv 3\pmod 4$ 排除 |
| [proofs/a1.md](proofs/a1.md) | A1 rational-contact 方程、四层分解、JS 稳定区完整证明、均衡分母与纯等前缀排除 |
| [checks/ray24/](checks/ray24/cayley_vojta.py) | $r=24$ 核心定理与证书校验脚本及 GMP/C++ 二维格点扫描器 |
| [checks/a2/](checks/a2/rational_recovery.py) | A2 特殊第二分母、Bugeaud 指数周期与减向四阶 $\mathcal H_4$ 校验脚本 |
| [checks/dd/canonical_asymptotics.py](checks/dd/canonical_asymptotics.py) | DD canonical 共享预算、双 sheet 投影与 $Z\equiv 3\pmod 4$ 恒等式校验 |
| [checks/a1/joint_surplus.py](checks/a1/joint_surplus.py) | A1 JS 稳定区代数恒等式、参数网格回归与接触边界校验 |

---

## 运行校验

环境要求为 Python 3.11+（`sympy`、`gmpy2`）及带 GMP C++ 开发头文件的 `g++`（用于编译 [lattice_scan.cpp](checks/ray24/lattice_scan.cpp)）。在仓库根目录执行：

```bash
python3 checks/ray24/cayley_vojta.py
python3 checks/ray24/contact_subspace.py
python3 checks/ray24/quaternion_lifts.py
python3 checks/ray24/lattice_scan.py        # 默认验证 13 <= E <= 2000（含 E=1285 边界）；加 --full 扫描至 E <= 200000
python3 checks/a2/rational_recovery.py
python3 checks/a2/decimal_divisor.py
python3 checks/a2/decimal_rays.py
python3 checks/a2/quartic_transport.py
python3 checks/dd/canonical_asymptotics.py
python3 checks/a1/joint_surplus.py
```
