# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：cb2c18ecebdbf2847cd35550429947ef805940bb。

## 近期已证明

- [**R2119-matching-prime-rich-classes-to-two-short-factors-in-the-scarce-ideal-case**](results/R2119-matching-prime-rich-classes-to-two-short-factors-in-the-scarce-ideal-case.md) 已证明。若 0 与 0.24 之间任一固定正指数的小理想都不足满指数，则同时得到稠密的两个短理想乘积和同类平移后的分裂素数。范数指数 α+γ=0.505，0.239≤α≤0.252，每个相关类有 D^{0.001−o(1)} 个分裂素数，允许预删幂节省个素数。两种尺度逐类比较后，共同素因子质量精确相消。

- [**R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution**](results/R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md) 已证明。对每个固定 b>1，存在 δ>0，对所有充分大的负基本判别式 −D，在 D^{(b+δ)/4} 至 D^{(b+1−δ)/4} 之间某个二倍区间有 T D^{-o(1)} 个分裂素数。正测度对数卷积在临界长度的两个端点不能同时跳跃。单独处理归一化理想质量无界的序列。

- [**R2119-tensoring-the-short-columns-on-dense-edges-at-every-positive-exponent**](results/R2119-tensoring-the-short-columns-on-dense-edges-at-every-positive-exponent.md) 已证明。消除类群乘法表短列的 1/4 门槛。对任意固定 β>0，若范数 ≤D^β 有 D^{β−o(1)} 个理想，则乘法表在任意 D^{-o(1)} 密度的边集上有任意固定阶非零子式。用同一标签在交换两个因子前后的读数，把稠密边上的有界秩分解反复传到有序乘积列。

- [**R2119-three-eighths-for-every-enhanced-product-by-excluding-the-entire-common-ideal-fibre**](results/R2119-three-eighths-for-every-enhanced-product-by-excluding-the-entire-common-ideal-fibre.md) 已证明。对同一非主实际域任意全部异常层证明 P≪_ε D^{3/8+ε}，整 j 时 P₀≪_ε D^{3/16+ε}。更一般地，模数超过 D^{3/8+ε} 时，多项式角特征在范数 D^{1+o(1)} 上的一个固定小分母读数不能占据 D^{1/2−o(1)} 个类。用类群整张乘法表代替逐秩排除。

- [**R2119-from-short-ideal-columns-to-the-full-class-multiplication-table**](results/R2119-from-short-ideal-columns-to-the-full-class-multiplication-table.md) 已证明。证明任意范数 ≤D^β、β>1/4、数量 D^{β−o(1)} 的小理想列与全部普通类行的乘法表，在 D^{-o(1)} 密度上已有任意固定阶非零子式。以类差二阶矩选取每个平移的一对列，线性消元恢复全类群两边的稠密秩分解，继而矛盾。

- [**R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible**](results/R2119-bounded-rank-blocks-on-the-whole-ordinary-class-group-are-impossible.md) 已证明。虚二次域中每类任选一个多项式范数理想，以主理想取生成元的乘法延拓为值。证明其类群乘法表在任何 D^{-o(1)} 密度的边集上都不能满足固定秩分解。用多重 Cauchy 方盒得到交换矩阵和同一有界扩域上的特征值，再由分式理想乘法能量排除，不需要固定阶类群挠的幂节省。

- [**R2119-the-different-in-the-intersection-of-the-translated-row-space-and-its-conjugate**](results/R2119-the-different-in-the-intersection-of-the-translated-row-space-and-its-conjugate.md) 已证明。对同一非主 Cartan 域的全部增强乘积，证明 P≪_εD^{49/116+ε}，整 j 时原层乘积 P₀≪_εD^{49/232+ε}。行空间与共轭相加时，不同理想在每个新维数上各给一份因子，含二处分歧。

- [**R2119-extending-the-translated-ideal-rows-on-one-lattice-and-the-projective-minor-height**](results/R2119-extending-the-translated-ideal-rows-on-one-lattice-and-the-projective-minor-height.md) 已证明。对近临界增强乘积的公共平移理想，构造同一有理列格及 K 行空间 V，使 D^{1/2−o(1)} 个不同类的行各自在稠密子集上延拓到 V。用子格指数和最大子式的同步稳定，把可变类的理想范数下界转入 V 的加权射影高度，额外节省 D^{1/4}。

## 当前缺口和工作文件

仍需排除在这些边上由实际迹平面产生的小整数双线性同余。短理想充足的另一支可用任意指数的列乘积和严格缩短的素数区间。

把两种短理想的模 P 角特征值化为有界秩标量表，排除其退化和秩二的情形。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
