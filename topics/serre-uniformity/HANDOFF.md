# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：76156b99c753b7dad730be32f6e79fdec2a7d46e。

## 近期已证明

- [**R2119-an-ordinary-prime-for-the-actual-artin-rank-zero-implication-at-overlapping-level**](results/R2119-an-ordinary-prime-for-the-actual-artin-rank-zero-implication-at-overlapping-level.md) 已证明。原三挠的奇二面体商 ρ 与非 CM 权二平凡中心 g 即使在同一素数分歧，只要 L(g⊗ρ,1) 非零，A_g 在该分裂域上的 ρ 部分秩就为零。证明同时满足普通性、可区别性及 Euler 系统大像条件。

- [**R2119-the-actual-ternary-artin-resolvent-and-the-overlapping-rankin-sign**](results/R2119-the-actual-ternary-artin-resolvent-and-the-overlapping-rankin-sign.md) 已证明。原异常 p≡2 mod3、v_p(J) 非三倍、J 在三处为立方时，真实三挠划分商是 Q(√−3,∛J) 的标准表示 ρ。对 p 正则主系、三处四阶尖系的权二新形式，张量根数恒正，导子 (3pC)^4，C 只取三与 p 以外非三倍赋值的支撑。

- [**R2119-the-original-nonsplit-nine-level-and-two-primitive-pole-equations**](results/R2119-the-original-nonsplit-nine-level-and-two-primitive-pole-equations.md) 已证明。原曲线有九阶非裂标记时，J 的分母是 |z|^{9P}，z 的素因子均为 ±1 mod9，实际原点给出 3^e x²+3^{1−e}z^{2P}=4y³ 的互素奇解。并确定三处外号和 J−1728 的赋值。

- [**R2119-a-rank-one-isogeny-denominator-quotient-at-the-joint-three-and-eight-marking**](results/R2119-a-rank-one-isogeny-denominator-quotient-at-the-joint-three-and-eight-marking.md) 已证明。若 J 是有理立方而原曲线有八阶非裂标记，则表示实际原点的固定曲线 Y²=X³+8 有秩恰一。它到 Y²=X³−216 的三同源使横坐标平方根分母之比恰为 |Z|^P，原 J 的分母是该比的 24 次幂，且 h(J)=48ĥ(Q)+O(1)。给出完整二下降及素数逐个的赋值。

- [**R2119-a-dyadic-normalizer-at-eight-and-the-original-pole-equation**](results/R2119-a-dyadic-normalizer-at-eight-and-the-original-pole-equation.md) 已证明。在八阶非裂标记上保留任意有理分母，分母必为 z^{8P}，z 的素因子均为 ±1 mod8。每个大异常 Cartan 域的奇分歧只在 1,3 mod8，二处惰性。若有一个大异常素数为 1 mod3，则同一参数给出两个原始 (2,6,P) 方程之一。

- [**R2119-the-integral-adelic-index-and-the-forced-ternary-row**](results/R2119-the-integral-adelic-index-and-the-forced-ternary-row.md) 已证明。整 j 的充分大异常曲线满足 [GL₂(Ẑ):G]=cPφ(P)，2≤c≤84。若 j 为立方，则 c 只能为 12、36、48，特别包括有异常素数 s>37 且 s≡1 mod3 的情形。这里 P 是全部大于 37 的非满素数按实际深度组成的乘积。

- [**R2119-the-exact-adelic-index-up-to-a-finite-list-of-small-factors**](results/R2119-the-exact-adelic-index-up-to-a-finite-list-of-small-factors.md) 已证明。若非 CM 原曲线有一枚充分大非满素数，P 是所有大于 37 的非满素数按实际非裂深度组成的乘积，则完整 adelic 指数等于 c Pφ(P)，其中 2≤c≤504。给出必要的有限小因子表及全部大素局部像。每个大异常素数的局部像恰为达到的正规化子层的全逆像。

- [**R2119-exact-cancellation-at-each-pole-in-the-full-precision-angular-condition**](results/R2119-exact-cancellation-at-each-pole-in-the-full-precision-angular-condition.md) 已证明。好超奇异二扭分支的全精度 Hilbert 测度条件不需要 j 整。每个真极点上方所有素位的 tame 符号和逐个为零，含任意接近有理轴的成对方向。非水平项对本原行的斜率乘积在整数上抵消，水平项用实际局部反射配对。

## 当前缺口和工作文件

尚需对变化的实际三次号控制非零中心值，不能仅按固定扭推断，也须保持指定的各处有限型。

在 Z[ζ₃] 上按范数展开权一系数，核对 p 处的非退化锥曲线和以及所有其余模数的总损失。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本次断线期间的五项结论已逐项远程快进提交，现已恢复部分克隆并同步。
