# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：444b3d80d0f408832cb918e82479bac7cfff2788。

## 近期已证明

- [**R2119-all-pairs-of-rotation-and-inertia-characters-at-prescribed-levels**](results/R2119-all-pairs-of-rotation-and-inertia-characters-at-prescribed-levels.md) 已证明。在上述 r 及每个 s≥5 整除 p−1，m 和 b 分别为 p−1 与 r+1 的 s 主部，实际精确级 Eisenstein 局部化同时出现每个非平凡 m 次根的惯性迹与每个非平凡 b 次根的旋转特征的全部配对。各 s 的秩下界 (m−1)(b−1)/2 相加。包括 r 自身为异常的情形。

- [**R2119-prescribing-the-full-prime-to-six-depth-on-polynomially-many-levels**](results/R2119-prescribing-the-full-prime-to-six-depth-on-polynomially-many-levels.md) 已证明。每个 r≡−1 mod p−1 且模 p 为原根的辅助素数，实际精确级自由商都满足 p−1|55296 n_r。每个 s≥5 整除 p−1 的全部 s 幂惯性阶在实际支撑同时出现，无辅助满像条件。任给 A 可在 p 的固定幂以内同时取至少 p^A 级。

- [**R2119-merel-lifting-and-exact-kummer-valuations-on-the-original-thirteen-lines**](results/R2119-merel-lifting-and-exact-kummer-valuations-on-the-original-thirteen-lines.md) 已证明。若 Merel 数不是模 p 的 ℓ 次幂，ℓ≥5 整除 e，则有理尖点扭点升到 13 新对偶商。在原直线差上普通 Kummer 类于 13 的赋值等于判别式单位赋值乘 h⁻¹，在 p 的赋值由其角分量和 Merel 对数显式给出，别处赋值全零模 e 的 ℓ 主部。得到实际直线域的理想类关系。

- [**R2119-averaging-two-relations-for-a-simultaneous-square-root-bound**](results/R2119-averaging-two-relations-for-a-simultaneous-square-root-bound.md) 已证明。两个随机短关系给出全体迹零曲线的加权和 ∑_{N≤T^d/2}log p/N² ≪r⁷log r T²，d=⌊cr/log r⌋。密度一的 p 上，C log p loglog p 到两倍的每个 r 对全部原点都有精确级自由商 n_r≥p^{1/2−o(1)}。无辅助满像条件。

- [**R2119-the-cyclic-tate-class-behind-the-thirteen-new-cuspidal-norm**](results/R2119-the-cyclic-tate-class-behind-the-thirteen-new-cuspidal-norm.md) 已证明。尖点范数来自全局循环 Tate 类 b。在 13 新商上投影的 ℓ≥5 主部是分圆特征乘有理尖点扭点，对偶商上对应普通 Kummer 配对。实际原直线差也有全局对偶提升，13 处精确阶为 ordΓ(13)/gcd(12,ordΓ(13))。

- [**R2119-nearly-cubic-free-rank-simultaneously-at-moving-auxiliary-primes**](results/R2119-nearly-cubic-free-rank-simultaneously-at-moving-auxiliary-primes.md) 已证明。每个可变辅助素数 r 的实际精确 rp² 级有理自由秩 ≥r^{3−o(1)}，满像时 ≫r³/log r。在区间全部辅助标记的共同曲线上，原直线域合成域上可同时实现总秩 ≥R^{4−o(1)}。用旋转和惯性特征的联合共轭处理分圆域交叠。

- [**R2119-exponential-detection-after-deleting-all-low-rotation-orders**](results/R2119-exponential-detection-after-deleting-all-low-rotation-orders.md) 已证明。若可变辅助级 r 自身异常，删去所有阶 <r^{1−ε} 的旋转分量后，实际精确级自由支撑仍有指数增长的 Eisenstein 模数。与 Frobenius 轨道常向量取交，用余维控制整格余体积及立方体中心截面，不改变 δ<1/7 的范围。

- [**R2119-exponential-exact-level-eisenstein-quotients-for-every-moving-auxiliary-prime**](results/R2119-exponential-exact-level-eisenstein-quotients-for-every-moving-auxiliary-prime.md) 已证明。任意固定 0<δ<1/7，在每个充分大原例外 p 及每个 (log p)^δ 到两倍之间的素数 r 上，实际自由负号精确 rp² 级有商 Z/n_r，n_r|(p−1)/2 且 log n_r≫_δ r。无高度及辅助满像假设。用同一 Frobenius 配不同平方分圆剩余将全部扭点损失控制在绝对常数内。

## 当前缺口和工作文件

实际特征零支撑有整个配对集合，还需控制这些分量的整格和全局限制。

求两变量作用的整关系理想及原点在各特征域中的整除性。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
