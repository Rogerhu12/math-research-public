# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：9855b2fa3e20c4c44cc01018c4d3d8fee0d2ce3f。

## 近期已证明

- [**R2119-the-exact-local-kummer-class-of-every-original-isogeny-path**](results/R2119-the-exact-local-kummer-class-of-every-original-isogeny-path.md) 已证明。原有理标记出发的任意不同度数、任意长素于 p 同源路径，目标的任一零次组合 Z 的局部 T₀ 恰为 p 的 −B∑nⱼlog Φ(Eⱼ)/Φ(E₀) 次幂。模 m 次幂给出原 Jacobian 有理尖点生成元的普通 Kummer 配对。每个 q≠p 的有理迹差都给 p^{36(q−1)log q}。

- [**R2119-one-supersingular-function-for-all-original-discriminant-ratios**](results/R2119-one-supersingular-function-for-all-original-discriminant-ratios.md) 已证明。在超奇异点用 Hasse 不变量导数除 Kodaira–Spencer 配对得到 D，令 Φ=Δ^{p+1}/D^{12}。每条 r 同源都有 u_A^{p+1}=r^{12}Φ(E/A)/Φ(E)。其对数与 Lecouturier 第一高阶 Eisenstein 元相差常数及因子，质量为 Merel 对数的 −8 倍。

- [**R2119-the-full-merel-obstruction-on-the-original-good-hecke-algebra**](results/R2119-the-full-merel-obstruction-on-the-original-good-hecke-algebra.md) 已证明。原 J_ns⁺(p) 的好 Hecke Eisenstein 指数在 s≥5 整除 e 的部分恰等于 gcd(e,Merel 对数) 的 s 部。每个有理一次类的每条有理迹差在自由支撑上精确达到此上界。以两个降级扭的同时迹、钻石群环及留数定理证明上界。

- [**R2119-merel-depth-on-one-rational-hecke-orbit-of-the-original-jacobian**](results/R2119-merel-depth-on-one-rational-hecke-orbit-of-the-original-jacobian.md) 已证明。对原 X_ns⁺(p) 任一有理一次类 P 及每个 q≠p，T_qP−(q+1)P 在 J(Q) 的自由 Hecke 轨道都有模 m 的 Eisenstein 商，m 是 e 和 Merel 对数的最大公因数的素于六部分。于每个 s^u∥m 强迫至少 u 种 s 幂惯性阶。无辅助级及扩域损失。

- [**R2119-the-exact-rational-cuspidal-subgroup-of-the-original-normalizer-away-from-six**](results/R2119-the-exact-rational-cuspidal-subgroup-of-the-original-normalizer-away-from-six.md) 已证明。原 J_ns⁺(p) 几何尖点子群的有理不动部分去掉 2、3 后恰为循环群，阶为 gcd(e,Merel 对数) 的素于六部分 m。显式生成元在全部原同源目标差的普通 Kummer 配对等于 T₀ 模 m 次幂。以局部超奇异模型证满阶，不需假定有全局例外点。

- [**R2119-an-absolute-exponent-for-all-squarefree-auxiliary-cuspidal-units**](results/R2119-an-absolute-exponent-for-all-squarefree-auxiliary-cuspidal-units.md) 已证明。任意至少两个素因子的平方自由辅助级 N，在实际射影直线合成域上一切尖点单位的 24 次幂均为单素级判别式比的拉回乘积乘常数。因此在所有退化推前的公共核上范数配对指数整除 gcd(24,e)，包括不连通分支，无满像限制。

- [**R2119-unconditional-line-kummer-classes-with-exact-local-powers-and-ray-relations**](results/R2119-unconditional-line-kummer-classes-with-exact-local-powers-and-ray-relations.md) 已证明。任意 5≤r<p，原直线增广格有等变循环下降类 T₀，在每个 p 位模 e 次幂恰等于 p 的显式幂，在真极点为 Merel 对数乘判别式赋值的负数，别处赋值为零模 e。无满像、Merel 或整性限制，含 2 和 3 主部，给出射线类等式，满像时 p 赋值商至少含 r−1 个满阶循环因子。

- [**R2119-all-pairs-of-rotation-and-inertia-characters-at-prescribed-levels**](results/R2119-all-pairs-of-rotation-and-inertia-characters-at-prescribed-levels.md) 已证明。在上述 r 及每个 s≥5 整除 p−1，m 和 b 分别为 p−1 与 r+1 的 s 主部，实际精确级 Eisenstein 局部化同时出现每个非平凡 m 次根的惯性迹与每个非平凡 b 次根的旋转特征的全部配对。各 s 的秩下界 (m−1)(b−1)/2 相加。包括 r 自身为异常的情形。

## 当前缺口和工作文件

在每个单迹自由轨道上可检测 Merel 深度，全部迹差之和还要确定有理扭点上的实际损失。

计算有理扭点指数与尖点生成元的自配对，判断超奇异函数在多个迹差上是否经自由商下降。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
