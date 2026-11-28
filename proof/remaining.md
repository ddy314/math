# 剩余目标

[证明目录](../PROOF.md)

<a id="remaining"></a>

<a id="open-a2"></a>
### OPEN-A2　A2 整分支空性

**状态：待证。** 全部原始正既约三块数据。

依赖：[A2-F01](a2-certificates.md#a2-f01)、[A2-F02](a2-certificates.md#a2-f02)、[A2-F03](a2-certificates.md#a2-f03)、[A2-F04](a2-certificates.md#a2-f04)、[A2-F05](a2-certificates.md#a2-f05)、[A2-F06](a2-certificates.md#a2-f06)、[A2-F07](a2-certificates.md#a2-f07)、[A2-G10](a2-reduction.md#a2-g10)、[A2-G11](a2-reduction.md#a2-g11)、[A2-G12](a2-special-denominators.md#a2-g12)、[A2-G13](a2-special-denominators.md#a2-g13)、[A2-G14](a2-special-denominators.md#a2-g14)、[A2-G15](a2-special-denominators.md#a2-g15)、[A2-G16](a2-special-denominators.md#a2-g16)、[A2-F09](a2-certificates.md#a2-f09)、[A2-F08](a2-certificates.md#a2-f08)、[A2-G08](a2-reduction.md#a2-g08)、[A2-G09](a2-reduction.md#a2-g09)、[A2-G06](a2-reduction.md#a2-g06)、[A2-G03](a2-reduction.md#a2-g03)、[A2-G04](a2-reduction.md#a2-g04)、[A2-G05](a2-reduction.md#a2-g05)、[A2-09](a2-prime-lifts.md#a2-09)、[A2-G17](a2-reduction.md#a2-g17)、[A2-F10](a2-certificates.md#a2-f10)、[A2-G18](a2-special-denominators.md#a2-g18)、[A2-F11](a2-certificates.md#a2-f11)、[A2-G19](a2-special-denominators.md#a2-g19)、[A2-G21](a2-reduction.md#a2-g21)、[A2-G20](a2-special-denominators.md#a2-g20)、[A2-G22](a2-special-denominators.md#a2-g22)、[A2-G23](a2-special-denominators.md#a2-g23)、[A2-G24](a2-special-denominators.md#a2-g24)、[A2-G25](a2-special-denominators.md#a2-g25)、[A2-F12](a2-certificates.md#a2-f12)、[A2-F13](a2-certificates.md#a2-f13)

全部第一块已经由 G01 限为 13 种。F05/F06 已排除第二分母两至四位
的整个子层；F01/F02 已排除尾分母一、两位的整个子层，所以余核须
`m2≥5,m3≥3`。F04/F07 还排除三位尾且 `5|b2b3` 的原候选。

奇尾只余第一分子 4、8 的三至六位尾系列。F12 已排除五进深度大于尾长的奇尾，
以及两者相等且第二分母不含五的奇尾。G17 将所有奇尾压到
`m2<10^294400` 的有效范围，尚未穷尽其内的原整数候选。三位奇尾已由 F08
排除后两分母互素的整个子域，非互素余核仍保留。偶尾的二进分类、
五进尾主导、source 桥梁及 gap 分裂见 G04–G08；F03 已排除三至六位
偶尾的两个有界二进类，ordinary 联合系统仍待排除。G10 给固定原
前两块的有效尾界；G17 给固定尾长的有效前缀界。两者都随固定参数
增长，仍需排除同时增长的 `m2,m3`。[C03](common.md#c03) 给全部原 A2 的 `m3≤6m2`；后两分母五进单位
时 [G10](a2-reduction.md#a2-g10) 给 `m3≤3m2`。G11 的完整非十进制支持和原标签锁仍是必要条件。
G21 已关闭第二分母只含 2、5 且尾分母非十进制部分为 `1 mod4` 的整个子域。
G12 已关闭 `b2∣b1·10^m2` 的整个无界子域。G13 关闭一位有效数字
的第二分母；G14 将两位有效数字归约为唯一必要族
`b1=1,a1=2,b2=24·10^(2E−1),b3=8·10^(3E−1)`。F09、F10 与 [A2-F13](a2-certificates.md#a2-f13) 已排除
`E≤200000`。G16 给严格实数弧上的有理可行性与原双变量整数恢复。
G20 证明分母范数同时刻画全部有限素点的可解性。最早的有理允许例 `E=13`
不仅被 F10 在格点层排除，也被 [G25](a2-special-denominators.md#a2-g25)
的秩一 genus 测试在模 1069 排除。待证范围为 `E≥200001`。F11 已关闭全部三位、
四位有效数字第二分母。更一般的余核须有至少五位有效数字。G18 将每个固定
首部归约成有效有限盒及显式的双减族。G19 证明每个固定首部的全部原解有限，
包括 `r=24` 的整条余族；[G24](a2-special-denominators.md#a2-g24)
给出无 Siegel 的五步三次子空间过滤、一致单指数 `O(1)` 重数界，并有效
关闭大公因数 `q≥z^(1−ε)` 及一切显式 `F6/F7` 异常子空间。但
[G23](a2-special-denominators.md#a2-g23) 与 G25 已证实单辅助接触阶、
高维 Runge、双四元数除环提升及四次互反律均不足以绕过阿基米德窗口给出
全射线的有效指数上界；仍需使子空间/表面整点有限性完全有效。

deep-even 中 `m2≥11` 的系统仍无界。fixed 3、shared 7、其它 terminal
类型、prefix-gcd 与 sphere-height 的联合整数实现没有统一排除。

<a id="open-dd"></a>
### OPEN-DD　DD 整分支空性

**状态：待证。** 全部原始正既约三块数据。

依赖：[DD-10](dd-asymptotics.md#dd-10)

canonical 余核为 Z=1 mod4 的 ordinary small-gap joint family；noncanonical 余核包括 ordinary circular-lock / source-gap CRT 成功支。渐近排除没有有效绝对上界。

<a id="open-a1"></a>
### OPEN-A1　A1 整分支空性

**状态：待证。** 全部原始正既约三块数据。

依赖：[A1-F12](a1-balanced.md#a1-f12)、[A1-05](a1-highest-layer.md#a1-05)

仍有一般 units、非 balanced 分母、放大的 contact/radius 区域；纯等前缀 g=0 偶数 e≥6，g=1 偶数 e≥4 且 delta≥3 仍开放。

<a id="main"></a>
### MAIN　主不存在性命题

**状态：待证。** 全部原始正既约三块数据。

依赖：[C01](common.md#c01)、[OPEN-A2](#open-a2)、[OPEN-DD](#open-dd)、[OPEN-A1](#open-a1)

主不存在性命题尚未完成证明。三个完整异常分支仍未全部关闭。
[C11](common.md#c11) 把全局的无界搜索集中到 `(m2,m3)` 两个分母位数。任何覆盖全部原候选的有效绝对位数界，都可与其有限恢复联用。现有相对界无法给出这个绝对范围。
