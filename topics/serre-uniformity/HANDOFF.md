# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：0ea74914b63e8b541ee6dbc260c608c7100c49f0。

## 近期已证明

- [**R2119-the-actual-ternary-integrality-and-height-test-through-square-root-support**](results/R2119-the-actual-ternary-integrality-and-height-test-through-square-root-support.md) 已证明。充分大异常 p 若 J 非有理立方而三处为局部立方，且三与 p 外所有非三倍赋值的素支撑积 C≤p^{1/2−δ}，则 J 整、h(J)≪_ε p^{2+ε}。允许 p 处好约化，不限实际 Cartan 域。全部大异常素数均为 2 mod3。

- [**R2119-square-root-range-for-the-actual-ternary-rankin-moment**](results/R2119-square-root-range-for-the-actual-ternary-rankin-moment.md) 已证明。任意非立方 J 在三处为局部立方时，真实三次分歧支撑 C≤p^{1/2−δ} 即保证每个阶大于六的主系有指定尖系的四次张量中心非零。允许 p 分裂或不分歧。保留径向双 Bessel 界、平移后的公共范数约束和真实零频消失。

- [**R2119-short-correspondences-for-a-bounded-artin-component-and-the-original-ternary-height**](results/R2119-short-correspondences-for-a-bounded-artin-component-and-the-original-ternary-height.md) 已证明。短整 Hecke 对应的高度界可用于任意有界阶的实际 Artin 商。在原三挠非平凡划分商上，若此前的 C≤p^{1/6−δ}、J 在三处局部立方且 p 处赋值非三倍，则 h(J)≪_ε p^{2+ε}。不限制 Cartan 域。

- [**R2119-integrality-from-the-actual-ternary-artin-quotient**](results/R2119-integrality-from-the-actual-ternary-artin-quotient.md) 已证明。若大异常 p≡2 mod3，v_p(J) 非三倍、J 在三处为立方，且三与 p 外非三倍赋值支撑之积 C≤p^{1/6−δ}，则 J 整。没有对原 Cartan 二次域的任何大小限制。

- [**R2119-the-actual-ternary-rankin-first-moment-at-each-principal-type**](results/R2119-the-actual-ternary-rankin-first-moment-at-each-principal-type.md) 已证明。对实际三次商的 C≤p^{1/6−δ}，任意指定 p 正则主系、三处四阶尖系都有层 9p² 的平凡中心权二新形式，使该真实四次张量的中心值非零。逐 p 型估计以二元范数 Poisson 求和和锥曲线 Weil 界完成。

- [**R2119-an-ordinary-prime-for-the-actual-artin-rank-zero-implication-at-overlapping-level**](results/R2119-an-ordinary-prime-for-the-actual-artin-rank-zero-implication-at-overlapping-level.md) 已证明。原三挠的奇二面体商 ρ 与非 CM 权二平凡中心 g 即使在同一素数分歧，只要 L(g⊗ρ,1) 非零，A_g 在该分裂域上的 ρ 部分秩就为零。证明同时满足普通性、可区别性及 Euler 系统大像条件。

- [**R2119-the-actual-ternary-artin-resolvent-and-the-overlapping-rankin-sign**](results/R2119-the-actual-ternary-artin-resolvent-and-the-overlapping-rankin-sign.md) 已证明。原异常 p≡2 mod3、v_p(J) 非三倍、J 在三处为立方时，真实三挠划分商是 Q(√−3,∛J) 的标准表示 ρ。对 p 正则主系、三处四阶尖系的权二新形式，张量根数恒正，导子 (3pC)^4，C 只取三与 p 以外非三倍赋值的支撑。

- [**R2119-the-original-nonsplit-nine-level-and-two-primitive-pole-equations**](results/R2119-the-original-nonsplit-nine-level-and-two-primitive-pole-equations.md) 已证明。原曲线有九阶非裂标记时，J 的分母是 |z|^{9P}，z 的素因子均为 ±1 mod9，实际原点给出 3^e x²+3^{1−e}z^{2P}=4y³ 的互素奇解。并确定三处外号和 J−1728 的赋值。

## 当前缺口和工作文件

这个范围之外仍可有巨大实际三次分歧，三处非局部立方时本组张量根数也要另外处理。

核实二阶标记改变四次张量符号的精确条件及可用范围，再放大单型中心非零数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本次断线期间的五项结论已逐项远程快进提交，现已恢复部分克隆并同步。
