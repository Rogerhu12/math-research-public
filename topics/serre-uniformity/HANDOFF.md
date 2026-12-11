# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：cf0cdb951b1e9c12a0d7f00b7099b5f7f1fadc14。

## 近期已证明

- **R2119-an-exact-adjacent-theta-identity-coupling-all-three-projector-types**（已证明）：[完整证明](results/R2119-an-exact-adjacent-theta-identity-coupling-all-three-projector-types.md)。在相邻图 α、β 上严格证明 Tα=Tβ，且有向三项商 r 的 (r−1)^8/r^4=2^16 S₀,α² Fβ/Tα。用二阶 theta 级数直接计算，保留全部常数，将三类局部接触放在同一有理权零比中。

- **R2119-three-separate-projector-types-their-individual-masses-and-the-forced-binary-line**（已证明）：[完整证明](results/R2119-three-separate-projector-types-their-individual-masses-and-the-forced-binary-line.md)。把偶迹分成模二为零和非零幂零。三类分别承担 H/12、H/4、H/2 的渐近深度，并同时给 p^{1−ε} 个互不重合的素数与 CM 判别式。幂零类迫使整个局部分解群固定非零二挠点且最优序判别式偶。

- **R2119-unconditional-multiplicative-rank-on-the-original-rational-theta-values**（已证明）：[完整证明](results/R2119-unconditional-multiplicative-rank-on-the-original-rational-theta-values.md)。无高度限制，两种迹对应的原有理 theta 比值在每个正比例子族都可同时选出 p^{1/2−ε} 个跨组乘法独立值。即使忽略任意 O(p^{1−ε}) 个素数的赋值仍成立。用筛选后的稀疏支撑配对完整赋值矩阵，保留真实乘法关系。

- **R2119-nearly-linear-disjoint-matchings-without-any-height-or-denominator-restriction**（已证明）：[完整证明](results/R2119-nearly-linear-disjoint-matchings-without-any-height-or-denominator-restriction.md)。再用每个范数和每个素数能承担的总高度上界，将两种迹的匹配同时提升到 p^{1−ε}。可令所有 q 和 |Δ| 都大于 p^{1−ε}，跨两组的素数、斜率、原始范数和判别式均无重复，任意正比例子族皆可，无高度或分母假设。

- **R2119-two-disjoint-nearly-square-root-matchings-for-every-original-exceptional-point**（已证明）：[完整证明](results/R2119-two-disjoint-nearly-square-root-matchings-for-every-original-exceptional-point.md)。完全去掉高度及分母限制。任意 ε>0，两种迹分别同时强迫至少 p^{1/2−ε} 个接触，跨两组的素数、原图标签、原始范数和 CM 判别式各自无重复，且 |Δ|>p^{1−ε}。对每个正比例子族亦成立。

- **R2119-the-two-separate-arithmetic-height-identities-on-the-original-graph-surfaces**（已证明）：[完整证明](results/R2119-the-two-separate-arithmetic-height-identities-on-the-original-graph-surfaces.md)。将两种 theta 乘积的有限赋值精确到截断分解深度，原素数 p 的微分格补项也计入。除次线性多个斜率外，两类分解分别须承担 (1/3+o(1))H 和 (1/2+o(1))H 的高度，二处只计总量。

- **R2119-extracting-primitive-lifts-from-deep-polarized-splittings-over-truncated-valuation-rings**（已证明）：[完整证明](results/R2119-extracting-primitive-lifts-from-deep-polarized-splittings-over-truncated-valuation-rings.md)。所有余特征同时处理。固定素数足够深的分解都在同一纯虚方向。由截断投影提取原始方向的提升，并证明 m≤p^{1−δ} 的全部分解深度加权和是 o(pH)，计入小素数和 p。

- **R2119-simultaneous-archimedean-bounds-for-the-two-separating-products-at-every-height**（已证明）：[完整证明](results/R2119-simultaneous-archimedean-bounds-for-the-two-separating-products-at-every-height.md)。无高度限制，除 Oε(p^{2/3+ε}) 个斜率外，两种分离 theta 乘积在复处的绝对值对数大小同时为 O(p^{2/3}+(H+log p)p^{-2/3})=o(H)。用短周期及唯一极近的带标架 CM 周期分开控制。

## 当前缺口和工作文件

有理四次幂尚需确定实际平方根的 Galois 作用，才可对各个有向因子施加共同二次域条件。

确定两个有向三项乘积之商的下降与交换号，追踪原极和局部符号。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
