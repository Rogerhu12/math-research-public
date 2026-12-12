# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5b595883c2bff006aa47807d2459ca70db0b891d。

## 近期已证明

- [**R2119-the-rational-point-and-single-coordinate-fields-at-every-torsion-depth**](results/R2119-the-rational-point-and-single-coordinate-fields-at-every-torsion-depth.md) 已证明。在 Q(P_n)、Q(x(P_n)) 上，H_n 内 p 全分裂最大商均为阶 p^{max(0,n−h)} 的实圆分扩张，任意分母都处处未分歧。两域的最大绝对阿贝尔子域精确为 (K Q(μ_{p^{min(n,h)}}))⁺，且 K(P_n) 对 Q(P_n) 有限位未分歧。

- [**R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks**](results/R2119-the-complete-first-level-local-symbol-obstruction-on-rational-good-disks.md) 已证明。好或二次扭好超奇异行的首层坐标差比之间，所有有序 Hilbert 符号同时消失等价于全部互补零数字行列式消失。它们仅依赖有理特殊纤维。增设本题 Actions 工作流 serre-hurwitz-pair-272e.yml 检验联合零集。

- [**R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk**](results/R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk.md) 已证明。对每个互补偶权 a+b=p+1，G_bD_a−G_aD_b 模 p 只依赖原超奇异特殊纤维。在指定横切变形上，整个多项式严格等于常数加一个倍数的 t−t^p。单用形式导数会误判一阶提升的可见性。

- [**R2119-the-all-depth-point-fields-and-their-exact-unramified-torsion-quotients**](results/R2119-the-all-depth-point-fields-and-their-exact-unramified-torsion-quotients.md) 已证明。在好或二次扭好约化行，K(P_n) 在 p 处对每个 n 只有一个素点。即便任意极点，完整分点扩张的最大未分歧商也可算出，类群在 n>h 时满射到阶 p^{n−h} 的圆分群和阶 p^{min(h,n−h,T−h)} 的平移群之积。整点的横向平移 Hilbert 检验延伸至任意 n。

- [**R2119-the-exact-rank-function-across-both-sides-of-the-tame-tower**](results/R2119-the-exact-rank-function-across-both-sides-of-the-tame-tower.md) 已证明。设 ℓ≥5、ℓ^a∣p+1、r 为原 K 的 ℓ 秩。各层反射固定子域与另一侧的 ℓ 秩由同一列 r 个整数在 (ℓ^j−1)/2 和 (ℓ^j+1)/2 截断求和，且两侧间有以原类群为核的正合列。每一新层的类数赋值增量又有两个量中较小者给出的下界。

- [**R2119-squares-in-the-actual-dihedral-class-numbers-and-angular-unit-indices**](results/R2119-squares-in-the-actual-dihedral-class-numbers-and-angular-unit-indices.md) 已证明。所有精确阶类数商均为整数，唯一可能分母是未分歧三次层的 3。D>4 且奇 d>3 整除 p+1 时，精确阶类数商和单位指数商都是完全平方，给出反射子域中的平方根及三次层的精确修正。

- [**R2119-the-paired-class-groups-of-the-actual-tame-anticyclotomic-tower**](results/R2119-the-paired-class-groups-of-the-actual-tame-anticyclotomic-tower.md) 已证明。对每个 ℓ≥5、ℓ^a∣p+1，实际反圆分塔全部 ℓ 类群由同一反演不变方阵给出。设原域 K 的 ℓ 秩为 r，反射固定子域的类数每层至少新增 ℓ^r 因子，首层 ℓ 秩至少 r。

- [**R2119-both-zero-digit-coordinates-and-the-divided-hurwitz-slope**](results/R2119-both-zero-digit-coordinates-and-the-divided-hurwitz-slope.md) 已证明。对每个偶 a=4,…,p−1，实际横坐标差比在 {a,pa} 的完整局部像是由 (−G_a/a, ((a−1)G_a+G_{pa})/(pa)−G_{p²−1+a}/(p²−1+a)) 约化给出的直线或零。保留三个系数的除 p 校正，亦适用于每个好超奇异提升。

## 当前缺口和工作文件

圆分商增长本身仍与单点域次数相容。更大的商可在整个无限分点塔中检出。同步时磁盘写满，保留改动、腾出空间后已恢复推送。

计算完整分点塔内的最大未分歧商，比较其随点的层数变化的转移映射。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
