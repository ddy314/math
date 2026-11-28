# 三块十进制拼接的证明目录

原问题是求正整数 \(a_i,b_i\)，满足 \(\gcd(a_i,b_i)=1\)，且按原位数
拼接得到的 \(\alpha,\beta\) 满足

```math
\frac{\alpha}{\beta}=\sqrt{\sum_{i=1}^3 (a_i/b_i)^2}.
```

**主命题待证。** [C01](proof/common.md#c01) 穷尽三种异常位数形态。
[C02](proof/common.md#c02) 把原方程化为整数球面与线性等式。两式必须
同时成立，恢复的六块还必须满足各自的十进制位数与既约性。

## 主线

| 范围 | 从这里读起 | 已覆盖的范围 |
|---|---|---|
| 公共论证 | [原问题及公共引理](proof/common.md#common) | [C09](proof/common.md#c09) 关闭后两分母均为一位的子域。[C11](proof/common.md#c11) 给任意固定后两分母位数的完整有效参数界。 |
| A2 | [第一块与尾长归约](proof/a2-reduction.md#a2) | 第一块只剩 13 种。[G17](proof/a2-reduction.md#a2-g17) 给固定尾长的有效前缀界，涵盖整个奇尾部分的有限化。 |
| DD | [原 gap 方程](proof/dd-model.md#dd) | 将原候选化为保留共同尺度的整数系统。现有渐近定理仍保留例外和其它参数范围。 |
| A1 | [原接触方程与四层分解](proof/a1-contact.md#a1) | 四层覆盖全部分支。最高层部分区域、均衡分母的若干子域已有排除。 |
| 全部 | [三个分支的证明缺口](proof/remaining.md#remaining) | 各分支仍有待处理的原整数系统。 |

## 专题证明和证书

- A2 的[特殊第二分母](proof/a2-special-denominators.md#a2-g12)、[完整子域证书](proof/a2-certificates.md#a2-f01)、[局部二进论证](proof/a2-local.md#a2-01)与[素数提升](proof/a2-prime-lifts.md#a2-05)。
- DD 的[典型区间](proof/dd-canonical.md#dd-b01)、[子域排除](proof/dd-results.md#dd-02)与[渐近结果](proof/dd-asymptotics.md#dd-06)。
- A1 的[最高层](proof/a1-highest-layer.md#a1-03)与[均衡分母证书](proof/a1-balanced.md#a1-k01)。

命题 ID 在全库唯一。各命题明示作用域与依赖。**已严格完成**用于已证明
的陈述，包括必要条件。**有限证书**用于有完备参数归约及精确计算的子域。
**待证**与**失效/降级**分别表示开放目标和已撤回推断。各分支内的局部符号
按本章定义使用。

[研究路线和审计](RESEARCH.md)记录开放系统及撤回原因。[核对目录](CHECKS.md)
列出证书覆盖。[命题登记表](registry/claims.json)保存依赖与来源范围。
