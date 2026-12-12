# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：7516d8a4cde8b112edb4be94642f18e871fd2d71。

## 近期已证明

- [**R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk**](results/R2119-the-zero-digit-determinant-is-constant-on-every-rational-supersingular-disk.md) 已证明。对每个互补偶权 a+b=p+1，G_bD_a−G_aD_b 模 p 只依赖原超奇异特殊纤维。在指定横切变形上，整个多项式严格等于常数加一个倍数的 t−t^p。单用形式导数会误判一阶提升的可见性。

- [**R2119-the-all-depth-point-fields-and-their-exact-unramified-torsion-quotients**](results/R2119-the-all-depth-point-fields-and-their-exact-unramified-torsion-quotients.md) 已证明。在好或二次扭好约化行，K(P_n) 在 p 处对每个 n 只有一个素点。即便任意极点，完整分点扩张的最大未分歧商也可算出，类群在 n>h 时满射到阶 p^{n−h} 的圆分群和阶 p^{min(h,n−h,T−h)} 的平移群之积。整点的横向平移 Hilbert 检验延伸至任意 n。

- [**R2119-the-exact-rank-function-across-both-sides-of-the-tame-tower**](results/R2119-the-exact-rank-function-across-both-sides-of-the-tame-tower.md) 已证明。设 ℓ≥5、ℓ^a∣p+1、r 为原 K 的 ℓ 秩。各层反射固定子域与另一侧的 ℓ 秩由同一列 r 个整数在 (ℓ^j−1)/2 和 (ℓ^j+1)/2 截断求和，且两侧间有以原类群为核的正合列。每一新层的类数赋值增量又有两个量中较小者给出的下界。

- [**R2119-squares-in-the-actual-dihedral-class-numbers-and-angular-unit-indices**](results/R2119-squares-in-the-actual-dihedral-class-numbers-and-angular-unit-indices.md) 已证明。所有精确阶类数商均为整数，唯一可能分母是未分歧三次层的 3。D>4 且奇 d>3 整除 p+1 时，精确阶类数商和单位指数商都是完全平方，给出反射子域中的平方根及三次层的精确修正。

- [**R2119-the-paired-class-groups-of-the-actual-tame-anticyclotomic-tower**](results/R2119-the-paired-class-groups-of-the-actual-tame-anticyclotomic-tower.md) 已证明。对每个 ℓ≥5、ℓ^a∣p+1，实际反圆分塔全部 ℓ 类群由同一反演不变方阵给出。设原域 K 的 ℓ 秩为 r，反射固定子域的类数每层至少新增 ℓ^r 因子，首层 ℓ 秩至少 r。

- [**R2119-both-zero-digit-coordinates-and-the-divided-hurwitz-slope**](results/R2119-both-zero-digit-coordinates-and-the-divided-hurwitz-slope.md) 已证明。对每个偶 a=4,…,p−1，实际横坐标差比在 {a,pa} 的完整局部像是由 (−G_a/a, ((a−1)G_a+G_{pa})/(pa)−G_{p²−1+a}/(p²−1+a)) 约化给出的直线或零。保留三个系数的除 p 校正，亦适用于每个好超奇异提升。

- [**R2119-the-divided-kronecker-boundary-and-all-positive-digit-angles**](results/R2119-the-divided-kronecker-boundary-and-all-positive-digit-angles.md) 已证明。建立 Cartier–Kronecker 在 q=p 的除 p 边界恒等式及其转置。由此两位数字均非零的所有非平凡非圆分偶权上，局部本原性与对偶同时成立，配对仍自动消去。

- [**R2119-the-fixed-angular-index-and-descent-of-the-original-ideal-classes**](results/R2119-the-fixed-angular-index-and-descent-of-the-original-ideal-classes.md) 已证明。每个坐标子域上，实际单位指数商的旋转不动部分在 ℓ≥5 时恒零，原 K 的 ℓ 类群恰等于上层不动类群。D>4 时连 2、3 也确定，单位指数商的不动部分至多有一个由 j 和 p 决定的三阶例外。

## 当前缺口和工作文件

还不知各剩余常数同时为零是否限制超奇异模量。若自动为零，必须使用单点域的更高层数据。

把这些常数与实际 Hilbert 符号严格对应，在各剩余纤维比较它们的联合零集。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
