# 三块十进制拼接 Exact Lift

给定三个正既约有理数 `ai/bi`，把三个分子按十进制拼成 `alpha`，把三个分母按同样顺序拼成 `beta`。问题是：拼接比值能否等于三个有理数平方和的平方根？

```math
\frac{a_1\,10^{n_2+n_3}+a_2\,10^{n_3}+a_3}
     {b_1\,10^{m_2+m_3}+b_2\,10^{m_3}+b_3}
=\sqrt{\left(\frac{a_1}{b_1}\right)^2+
       \left(\frac{a_2}{b_2}\right)^2+
       \left(\frac{a_3}{b_3}\right)^2}.
```

`ni,mi` 是各块的十进制位数；块无前导零，逐块既约。

**主不存在性命题尚未完成证明。** 正权平均已把候选穷尽分成 A2、DD、A1 三个异常分支，三者仍有无界核心。[C09](proof/common.md#c09) 已排除后两分母均为一位的完整子域。[C11](proof/common.md#c11) 给任意指定后两分母位数的统一有效高度界。

A2 的第一块已限为 13 种。[G17](proof/a2-reduction.md#a2-g17) 给每个固定尾长的有效前缀界。奇尾至多六位，因此整个奇尾进入显式有限范围 `m2<10^294400`，尚未穷尽其中的例外。

目前已完整排除下列 A2 子域：

| 原条件 | 覆盖 | 证明与证书 |
|---|---|---|
| `m3=1` 或 `m3=2` | 任意前缀与第二块位数 | [F01](proof/a2-certificates.md#a2-f01)、[F02](proof/a2-certificates.md#a2-f02) |
| `m2=2,3,4` | 任意尾长；有效界后穷尽 | [F05](proof/a2-certificates.md#a2-f05)、[F06](proof/a2-certificates.md#a2-f06) |
| `m3=3,5∣b2b3` | 奇尾、偶尾及任意前缀 | [F04](proof/a2-certificates.md#a2-f04)、[F07](proof/a2-certificates.md#a2-f07) |
| 奇尾 `v5(b3)>m3`，或 `v5(b3)=m3` 且 `5∤b2` | 任意前缀，包含所有纯五次幂尾 | [F12](proof/a2-certificates.md#a2-f12) |
| 奇尾 `m3=3,gcd(b2,b3)=1` | 任意前缀与第二块位数 | [F08](proof/a2-certificates.md#a2-f08) |
| `b2` 只含素因子 2、5，且 `b3` 的非十进制部分为 `1 mod 4` | 任意前缀与尾长，包含后两分母都只含 2、5 | [G21](proof/a2-reduction.md#a2-g21) |
| `b2∣b1·10^m2`，包含全部 `b2=10^t` | 六种分母形状；前缀及尾长均无上限，显式指数界后完整排除 | [G12](proof/a2-special-denominators.md#a2-g12) |
| `b2=r·10^t,1≤r≤99,10∤r`，且 `(b1,a1,r)≠(1,2,24)` | 一至两位有效数字后接任意多个零；任意尾长 | [G13](proof/a2-special-denominators.md#a2-g13)、[G14](proof/a2-special-denominators.md#a2-g14) |
| `b2=r·10^t,1≤r≤99,10∤r`，且 `m2≤26` 或 `m3≤38` | 包含 `r=24` 的剩余形状；另一块长度不另设搜索界 | [F09](proof/a2-certificates.md#a2-f09) |
| `b2=r·10^t,100≤r≤9999,10∤r` | 三至四位有效数字，任意尾零个数与尾长 | [F11](proof/a2-certificates.md#a2-f11) |
| 偶尾 `m3=3,4,5,6`；第二分母二进主导，或尾主导且 `v2(b2)≥v2(b1)+m2` | 明示两个有界类，覆盖任意前缀 | [F03](proof/a2-certificates.md#a2-f03) |

两位有效数字的第二分母由 G14 归约到 `b1=1,a1=2,b2=24·10^(2E−1),b3=8·10^(3E−1)`。[F09](proof/a2-certificates.md#a2-f09)、[F10](proof/a2-certificates.md#a2-f10) 与 [F13](proof/a2-certificates.md#a2-f13) 已完整排除 `3≤E≤200000`，将余核收紧为 `E≥200001`。[G15](proof/a2-special-denominators.md#a2-g15) 要求 `816·100^E−31` 的每个 `3 mod4` 素因子出现偶数次，并排除四组无限指数余类。[G16](proof/a2-special-denominators.md#a2-g16) 证明该族在严格实数窗口内的有理松弛恰由这一 norm 条件控制，并把原整数解等价为两个整数未知量 `(N,k)` 的系统。`E=13` 的有理松弛有点，而 F10 与 [G25](proof/a2-special-denominators.md#a2-g25)（模 1069 秩一 genus）均独立排除同一指数的原整数解。

[G19](proof/a2-special-denominators.md#a2-g19) 与 [G24](proof/a2-special-denominators.md#a2-g24) 证明每个固定有效首部的全部 A2 原解有限，其中包括 `r=24` 的所有保留指数；[G23](proof/a2-special-denominators.md#a2-g23)、G24 与 G25 还有效关闭了大公因数子域、所有显式 `F6/F7` 异常子空间与固定有理/循环单位提升，同时通过双支接触多边形、`E=3` 全局无界正既约整数反例（仅违反实上窗）与四次互反律刻画了全射线的有效障碍边界。尚无该族的有效绝对指数界。

[C03](proof/common.md#c03) 给 A2 统一相对界 `m3≤6m2`。[G10](proof/a2-reduction.md#a2-g10) 给每个固定原前两块的可计算尾长界，后两分母不含 5 时还有 `m3≤3m2`。前缀界和尾长界都随各自固定参数增长。

## 三个入口

1. [PROOF.md](PROOF.md) 指向公共论证、三个分支的分卷正文及剩余目标。
2. [RESEARCH.md](RESEARCH.md)：按数学目标组织的路线、剩余系统和撤回原因。研究过程不夹在当前定理之间。
3. [CHECKS.md](CHECKS.md)：统一核对目录。列出证书覆盖、运行入口与计算的作用。

旧日期笔记、重复专题和巨型 ledger 已退出现行目录。全部迁移前原文及脚本保存在 [来源库](history/README.md)，可按路线、原文件或内容检索；历史里的“关闭”不自动成为当前定理。

## 运行

Python 3.13 和依赖由 `uv` 管理。

```bash
uv sync --locked
uv run python main.py
uv run python main.py check
uv run python main.py list claims --branch a1
uv run python main.py verify norm-mod9 a1-kernels
uv run python main.py verify a2-first-block
uv run python main.py verify a2-binary-chambers
uv run python main.py verify a2-one-digit-tail a2-one-digit-tail-cpp
uv run python main.py verify a2-two-digit-tail a2-two-digit-tail-cpp
uv run python main.py verify a2-fixed-prefix a2-fixed-prefix-three a2-fixed-prefix-four
uv run python main.py verify a2-short-prefix-even a2-short-prefix-even-six
uv run python main.py verify a2-three-digit-five a2-three-digit-five-cpp
uv run python main.py verify a2-rational-recovery
uv run python main.py verify --group quick
```

完整证书按需运行，部分枚举需要 C++17/20 编译器和 Boost 头文件。所有中间可执行文件和日志都写入临时目录。

```bash
uv run python main.py verify a1-e4
uv run python main.py verify dd-eight-tail dd-eight-tail-factored
uv run python main.py list sources --route a2-fixed3
uv run python main.py source search 'LK17G'
```

## 仓库结构

```text
.
├── README.md             # 问题和使用入口
├── PROOF.md              # 证明目录
├── proof/                # 公共论证、分支、子域证书和剩余目标
├── RESEARCH.md           # 分离的研究路线与审计
├── CHECKS.md             # 证书覆盖与运行目录
├── AGENTS.md             # 后续研究规则
├── CONTRIBUTING.md       # 编辑和验证规范
├── main.py               # 统一命令入口
├── repository.py         # 状态、来源检索与结构验证
├── registry/
│   ├── claims.json       # 命题、状态、依赖和来源范围
│   └── checks.json       # 核对入口与运行模式
├── checks/
│   ├── common/           # 公共必要条件和完整子域
│   ├── a2/               # A2 符号与局部算术
│   ├── dd/               # DD gap、预算和尾证书
│   └── a1/               # A1 contact、深度和有限末端
├── history/
│   ├── README.md         # 保全规则
│   ├── sources.json      # 原文件和 ledger 记录校验目录
│   └── 2026-10-01-sources.zip
├── tests/                # 命题依赖、来源和命令入口的验证
├── pyproject.toml
└── uv.lock
```

修改正文前读 [贡献规范](CONTRIBUTING.md)。新推导应接入现有命题或路线；不要重新建立按日期追加的平行证明树。
