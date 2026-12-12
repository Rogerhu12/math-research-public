# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：b1420132c32a017acedb28bee7a98e51d7cdc255。

## 近期已证明

- [**R2119-the-exact-rational-cuspidal-subgroup-of-the-original-normalizer-away-from-six**](results/R2119-the-exact-rational-cuspidal-subgroup-of-the-original-normalizer-away-from-six.md) 已证明。原 J_ns⁺(p) 几何尖点子群的有理不动部分去掉 2、3 后恰为循环群，阶为 gcd(e,Merel 对数) 的素于六部分 m。显式生成元在全部原同源目标差的普通 Kummer 配对等于 T₀ 模 m 次幂。以局部超奇异模型证满阶，不需假定有全局例外点。

- [**R2119-an-absolute-exponent-for-all-squarefree-auxiliary-cuspidal-units**](results/R2119-an-absolute-exponent-for-all-squarefree-auxiliary-cuspidal-units.md) 已证明。任意至少两个素因子的平方自由辅助级 N，在实际射影直线合成域上一切尖点单位的 24 次幂均为单素级判别式比的拉回乘积乘常数。因此在所有退化推前的公共核上范数配对指数整除 gcd(24,e)，包括不连通分支，无满像限制。

- [**R2119-unconditional-line-kummer-classes-with-exact-local-powers-and-ray-relations**](results/R2119-unconditional-line-kummer-classes-with-exact-local-powers-and-ray-relations.md) 已证明。任意 5≤r<p，原直线增广格有等变循环下降类 T₀，在每个 p 位模 e 次幂恰等于 p 的显式幂，在真极点为 Merel 对数乘判别式赋值的负数，别处赋值为零模 e。无满像、Merel 或整性限制，含 2 和 3 主部，给出射线类等式，满像时 p 赋值商至少含 r−1 个满阶循环因子。

- [**R2119-all-pairs-of-rotation-and-inertia-characters-at-prescribed-levels**](results/R2119-all-pairs-of-rotation-and-inertia-characters-at-prescribed-levels.md) 已证明。在上述 r 及每个 s≥5 整除 p−1，m 和 b 分别为 p−1 与 r+1 的 s 主部，实际精确级 Eisenstein 局部化同时出现每个非平凡 m 次根的惯性迹与每个非平凡 b 次根的旋转特征的全部配对。各 s 的秩下界 (m−1)(b−1)/2 相加。包括 r 自身为异常的情形。

- [**R2119-prescribing-the-full-prime-to-six-depth-on-polynomially-many-levels**](results/R2119-prescribing-the-full-prime-to-six-depth-on-polynomially-many-levels.md) 已证明。每个 r≡−1 mod p−1 且模 p 为原根的辅助素数，实际精确级自由商都满足 p−1|55296 n_r。每个 s≥5 整除 p−1 的全部 s 幂惯性阶在实际支撑同时出现，无辅助满像条件。任给 A 可在 p 的固定幂以内同时取至少 p^A 级。

- [**R2119-merel-lifting-and-exact-kummer-valuations-on-the-original-thirteen-lines**](results/R2119-merel-lifting-and-exact-kummer-valuations-on-the-original-thirteen-lines.md) 已证明。若 Merel 数不是模 p 的 ℓ 次幂，ℓ≥5 整除 e，则有理尖点扭点升到 13 新对偶商。在原直线差上普通 Kummer 类于 13 的赋值等于判别式单位赋值乘 h⁻¹，在 p 的赋值由其角分量和 Merel 对数显式给出，别处赋值全零模 e 的 ℓ 主部。得到实际直线域的理想类关系。

- [**R2119-averaging-two-relations-for-a-simultaneous-square-root-bound**](results/R2119-averaging-two-relations-for-a-simultaneous-square-root-bound.md) 已证明。两个随机短关系给出全体迹零曲线的加权和 ∑_{N≤T^d/2}log p/N² ≪r⁷log r T²，d=⌊cr/log r⌋。密度一的 p 上，C log p loglog p 到两倍的每个 r 对全部原点都有精确级自由商 n_r≥p^{1/2−o(1)}。无辅助满像条件。

- [**R2119-the-cyclic-tate-class-behind-the-thirteen-new-cuspidal-norm**](results/R2119-the-cyclic-tate-class-behind-the-thirteen-new-cuspidal-norm.md) 已证明。尖点范数来自全局循环 Tate 类 b。在 13 新商上投影的 ℓ≥5 主部是分圆特征乘有理尖点扭点，对偶商上对应普通 Kummer 配对。实际原直线差也有全局对偶提升，13 处精确阶为 ordΓ(13)/gcd(12,ordΓ(13))。

## 当前缺口和工作文件

从有理尖点扭点走向原同源目标差在未加辅助级的 Jacobian 中的自由支撑。

计算基级实际目标差的 Hecke 商、各角的重数以及与辅助级精确支撑的比较。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
