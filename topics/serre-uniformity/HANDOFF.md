# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：bb138d8b156807d4c0898f906c00ab7e7002b6c9。

## 近期已证明

- [**R2119-merel-lifting-and-exact-kummer-valuations-on-the-original-thirteen-lines**](results/R2119-merel-lifting-and-exact-kummer-valuations-on-the-original-thirteen-lines.md) 已证明。若 Merel 数不是模 p 的 ℓ 次幂，ℓ≥5 整除 e，则有理尖点扭点升到 13 新对偶商。在原直线差上普通 Kummer 类于 13 的赋值等于判别式单位赋值乘 h⁻¹，在 p 的赋值由其角分量和 Merel 对数显式给出，别处赋值全零模 e 的 ℓ 主部。得到实际直线域的理想类关系。

- [**R2119-averaging-two-relations-for-a-simultaneous-square-root-bound**](results/R2119-averaging-two-relations-for-a-simultaneous-square-root-bound.md) 已证明。两个随机短关系给出全体迹零曲线的加权和 ∑_{N≤T^d/2}log p/N² ≪r⁷log r T²，d=⌊cr/log r⌋。密度一的 p 上，C log p loglog p 到两倍的每个 r 对全部原点都有精确级自由商 n_r≥p^{1/2−o(1)}。无辅助满像条件。

- [**R2119-the-cyclic-tate-class-behind-the-thirteen-new-cuspidal-norm**](results/R2119-the-cyclic-tate-class-behind-the-thirteen-new-cuspidal-norm.md) 已证明。尖点范数来自全局循环 Tate 类 b。在 13 新商上投影的 ℓ≥5 主部是分圆特征乘有理尖点扭点，对偶商上对应普通 Kummer 配对。实际原直线差也有全局对偶提升，13 处精确阶为 ordΓ(13)/gcd(12,ordΓ(13))。

- [**R2119-nearly-cubic-free-rank-simultaneously-at-moving-auxiliary-primes**](results/R2119-nearly-cubic-free-rank-simultaneously-at-moving-auxiliary-primes.md) 已证明。每个可变辅助素数 r 的实际精确 rp² 级有理自由秩 ≥r^{3−o(1)}，满像时 ≫r³/log r。在区间全部辅助标记的共同曲线上，原直线域合成域上可同时实现总秩 ≥R^{4−o(1)}。用旋转和惯性特征的联合共轭处理分圆域交叠。

- [**R2119-exponential-detection-after-deleting-all-low-rotation-orders**](results/R2119-exponential-detection-after-deleting-all-low-rotation-orders.md) 已证明。若可变辅助级 r 自身异常，删去所有阶 <r^{1−ε} 的旋转分量后，实际精确级自由支撑仍有指数增长的 Eisenstein 模数。与 Frobenius 轨道常向量取交，用余维控制整格余体积及立方体中心截面，不改变 δ<1/7 的范围。

- [**R2119-exponential-exact-level-eisenstein-quotients-for-every-moving-auxiliary-prime**](results/R2119-exponential-exact-level-eisenstein-quotients-for-every-moving-auxiliary-prime.md) 已证明。任意固定 0<δ<1/7，在每个充分大原例外 p 及每个 (log p)^δ 到两倍之间的素数 r 上，实际自由负号精确 rp² 级有商 Z/n_r，n_r|(p−1)/2 且 log n_r≫_δ r。无高度及辅助满像假设。用同一 Frobenius 配不同平方分圆剩余将全部扭点损失控制在绝对常数内。

- [**R2119-effective-orbit-product-bounds-at-moving-auxiliary-primes**](results/R2119-effective-orbit-product-bounds-at-moving-auxiliary-primes.md) 已证明。任意充分大 r 及 p>r²，在每条有限域迹零椭圆曲线上，r 直线 Frobenius 轨道乘积生成群的阶 N 满足 log p≪r⁷log r·N^{1/d}，d=⌊cr/log r⌋。故 r 在 (log p)^δ 到两倍之间，0<δ<1/7 时 log N≫_δ r。全标记范数重数同时控制元组域次数及高度。

- [**R2119-a-uniform-small-order-count-for-every-supersingular-fibre-at-thirteen**](results/R2119-a-uniform-small-order-count-for-every-supersingular-fibre-at-thirteen.md) 已证明。在 (X,2X] 中存在任一超奇异曲线使十四条直线轨道乘积的联合阶 ≤B 的素数只有 O(B³/log X) 个。每个阶 m 对应一个对数大小 O(m²) 的非零整数。故密度一的 p 上实际 13 新负号自由模数 ≥p^{1/3−o(1)}。

## 当前缺口和工作文件

须同时处理 Merel 对数为非单位的主部，并把理想类约束转成对原点的排除。

用除法函数的轨道乘积和循环下降，直接处理非单位主部及真极点。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
