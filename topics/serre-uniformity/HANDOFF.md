# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：0095fb83e04fe1cdf41d049ac486ea832a7b3a49。

## 近期已证明

- [**R2119-strict-quadratic-growth-of-the-binary-discriminant-times-the-ternary-radical**](results/R2119-strict-quadratic-growth-of-the-binary-discriminant-times-the-ternary-radical.md) 已证明。对任意非立方 j，一切实际异常素数完整层数之积 P 均满足 d₂T≍VOT≫P^(2+b)，b 绝对正。整 j 时即 VT，无商域数目、深度占比或类数限制。用两个三循环素数补齐二挠符号。

- [**R2119-a-positive-proportion-at-one-moving-field-at-the-octahedral-transition**](results/R2119-a-positive-proportion-at-one-moving-field-at-the-octahedral-transition.md) 已证明。非立方任意分母，VT≥P^(2+b) 或必有类数大于一的实际商域承载 P^a。整 j 或奇极点根基≤P^a 时可指定为二挠号域与高斯域的合成中唯一可能的非高斯虚二次域。

- [**R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field**](results/R2119-strict-fourth-power-for-every-nontrivial-sign-over-the-eisenstein-field.md) 已证明。任意商域符号乘积 λ 在爱森斯坦域非平凡，则 D_λ T≫W_λ^(4+b)，W_λ 是该域上 λ 为负时其余负号完整层的最小乘积，b 绝对正。可按任意符号子空间取几何平均。

- [**R2119-two-level-four-moment-forms-test-all-ordinary-cm-traces**](results/R2119-two-level-four-moment-forms-test-all-ordinary-cm-traces.md) 已证明。普通 CM 迹的奇偶 Frobenius 矩各自形成 Γ₀(4) 尖点形式，和为一级。f/H 在两椭圆点为零时，全分裂判别式的普通迹消失等价于 D<2p(p+1) 的本原迹消失。

- [**R2119-recover-all-ordinary-cm-traces-by-level-two-markings**](results/R2119-recover-all-ordinary-cm-traces-by-level-two-markings.md) 已证明。在完整二挠标记上以同源模二迹区分奇偶，任意 n（包括偶数）的算子迹给出分开的 Frobenius 矩。权仅需 4,6,…,p+1，按判别式三角反演即等价于全部普通 CM 迹消失。

- [**R2119-real-product-character-of-two-moving-noneisenstein-rotation-fields**](results/R2119-real-product-character-of-two-moving-noneisenstein-rotation-fields.md) 已证明。非立方且任意两个不同的非爱森斯坦实际域，VT 比两组全部层数乘积的 5/2 次幂多固定正幂。整 j 或两组极点全双深时超过 14/5。实乘积角色只付自身导子。

- [**R2119-all-split-cm-traces-vanish-under-the-inert-first-lift-hypothesis**](results/R2119-all-split-cm-traces-vanish-under-the-inert-first-lift-hypothesis.md) 已证明。对充分大 p，U_f 的惰性 CM 迹全零迫使 R=f/H 的全部普通 CM 迹全零，不限判别式。四对权的组合消去任意阶相切，以二进同源在首个非零位置导出矛盾，遂得所有权全部 Hecke 算子的迹正交。

- [**R2119-tame-hecke-insertions-in-the-ordinary-cm-moment-trace**](results/R2119-tame-hecke-insertions-in-the-ordinary-cm-moment-trace.md) 已证明。对任意 n 素于 p、Q=p^a 及偶 k≥4，Tr(U_Q(f·)T_n|S_k)=−(1/2)∑_{p∤s}s^(k−2)t_{4nQ−s²}(f/H)。普通迹全零则权乘后 U_p 对包括 T_p 的整个 Hecke 代数迹正交。

## 当前缺口和工作文件

该根基仍随 j 无界；非整还计入所有奇极点。立方时实际三次分割角色退化。

有奇极点时利用实际商域在该处全部不分歧来省去第二个素数，并考察立方的独立替代输入。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
