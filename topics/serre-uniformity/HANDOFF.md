# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：2466848e8b1f012dae90cd69db30bf6eb5628092。

## 近期已证明

- [**R2119-the-maximal-split-class-fields-of-one-point-in-the-infinite-torsion-tower**](results/R2119-the-maximal-split-class-fields-of-one-point-in-the-infinite-torsion-tower.md) 已证明。在完整无穷分点塔中精确求出 K(P_n)、Q(P_n) 及单横坐标域的最大处处未分歧且 p 全分裂阿贝尔商，含任意极点。整点时后两域每层均有阶 p^n 的循环商，前者另有阶 p^{min(n,h)} 的因子。

- [**R2119-the-period-polynomial-space-of-all-three-term-coordinate-symbol-identities**](results/R2119-the-period-polynomial-space-of-all-three-term-coordinate-symbol-identities.md) 已证明。坐标差的全部三项 Steinberg 关系，等价于浅层配对反对称多项式的三项和落在一条 Dickson 直线上。精确解空间维数为 ⌊(p+3)/4⌋−⌊(p+1)/6⌋−1，不能仅凭这些关系推出全消失。

- [**R2119-height-free-upper-bounds-for-the-three-small-primitive-angular-indices**](results/R2119-height-free-upper-bounds-for-the-three-small-primitive-angular-indices.md) 已证明。对 d=3,4,6 整除 p+1 的各层，实际精确阶角单位指数至多 O(p⁴ log²p)，常数不依赖高度、符号域及导子。反射负方向的基本单位高度至少为常数乘 H/(p log p)。

- [**R2119-the-rational-point-and-single-coordinate-fields-at-every-torsion-depth**](results/R2119-the-rational-point-and-single-coordinate-fields-at-every-torsion-depth.md) 已证明。在 Q(P_n)、Q(x(P_n)) 上，H_n 内 p 全分裂最大商均为阶 p^{max(0,n−h)} 的实圆分扩张，任意分母都处处未分歧。两域的最大绝对阿贝尔子域精确为 (K Q(μ_{p^{min(n,h)}}))⁺，且 K(P_n) 对 Q(P_n) 有限位未分歧。

- [**R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks**](results/R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks.md) 已证明。好或二次扭好超奇异行的首层坐标差比之间，所有有序 Hilbert 符号同时消失等价于全部互补零数字行列式消失。它们仅依赖有理特殊纤维。增设本题 Actions 工作流 serre-hurwitz-pair-272e.yml 检验联合零集。

- [**R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk**](results/R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk.md) 已证明。对每个互补偶权 a+b=p+1，G_bD_a−G_aD_b 模 p 只依赖原超奇异特殊纤维。在指定横切变形上，整个多项式严格等于常数加一个倍数的 t−t^p。单用形式导数会误判一阶提升的可见性。

- [**R2119-the-all-depth-point-fields-and-their-exact-unramified-torsion-quotients**](results/R2119-the-all-depth-point-fields-and-their-exact-unramified-torsion-quotients.md) 已证明。在好或二次扭好约化行，K(P_n) 在 p 处对每个 n 只有一个素点。即便任意极点，完整分点扩张的最大未分歧商也可算出，类群在 n>h 时满射到阶 p^{n−h} 的圆分群和阶 p^{min(h,n−h,T−h)} 的平移群之积。整点的横向平移 Hilbert 检验延伸至任意 n。

- [**R2119-the-exact-rank-function-across-both-sides-of-the-tame-tower**](results/R2119-the-exact-rank-function-across-both-sides-of-the-tame-tower.md) 已证明。设 ℓ≥5、ℓ^a∣p+1、r 为原 K 的 ℓ 秩。各层反射固定子域与另一侧的 ℓ 秩由同一列 r 个整数在 (ℓ^j−1)/2 和 (ℓ^j+1)/2 截断求和，且两侧间有以原类群为核的正合列。每一新层的类数赋值增量又有两个量中较小者给出的下界。

## 当前缺口和工作文件

整塔内的大类群商随点域次数增长。须把各层范数转移或实际单位关系与新的局部约束结合。

求同一塔中范数和延拓的精确作用，并核查不依赖高度的角指数上界。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
