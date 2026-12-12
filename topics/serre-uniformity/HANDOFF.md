# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：be5b3eafa8036547a154f446825af3b8938c6442。

## 近期已证明

- [**R2119-counting-the-exceptional-quartics-at-each-ramified-prime-by-two-real-coordinates**](results/R2119-counting-the-exceptional-quartics-at-each-ramified-prime-by-two-real-coordinates.md) 已证明。对任何实际 Cartan 域分歧的 q>3，每种原图中几何特殊纤维可分解的二元极化类至多 O_ε(p^ε(1+√(p/q))) 个。对 q≥p^δ 只有幂节省比例的例外。用真实剩余 Frobenius 把高斯实部和虚部分别降为整数映射，迫使对偶二元型表示一条显式短整数序列。

- [**R2119-hyperelliptic-reduction-of-the-original-quartics-at-ramified-cartan-primes**](results/R2119-hyperelliptic-reduction-of-the-original-quartics-at-ramified-cartan-primes.md) 已证明。对原 p 图及全部 2p 图有理三维极化，实际符号域分歧素数 q>3 在 q≡1 mod 4 或 q>2p 时一律给潜在好超椭圆约化，非二粘合只需 q>p。所有 28 对接触同时落到互异魏尔斯特拉斯点对，因而排除全部超拐。2p 图有理接触二次域判别式含上述全部素数。

- [**R2119-opposite-inertia-on-the-two-rational-bitangent-contacts-with-and-without-two-gluing**](results/R2119-opposite-inertia-on-the-two-rational-bitangent-contacts-with-and-without-two-gluing.md) 已证明。在实际 Cartan 域分歧 q>3 且图三维簇特殊纤维不可分解时，非二粘合 p 图的唯一有理双切接触二次代数在 q 不分歧，2p 图的必分歧。并精确标出全部四条惯性不变双切中哪一条的两个接触点分别固定。用对称 theta 线丛在八个固定二挠点上的作用算出。

- [**R2119-the-exact-normal-closure-of-pole-inertia-in-the-entire-torsion-field**](results/R2119-the-exact-normal-closure-of-pole-inertia-in-the-entire-torsion-field.md) 已证明。真极点 q 的 pro-p 惯性 p^a 次幂在全部分点域的正规闭包恰为纯 p 位 SL₂ 主核 U_p(s+a) 与一个纯 q 位因子的直积，s 是极点阶的 p 赋值。给出同时约束所有 q 上位分歧指数的最大正规子域。特别不能用任意其他挠层抵消浅极点在第二层的贡献。

- [**R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product**](results/R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md) 已证明。存在绝对 c>0，对任意非 CM 有理曲线和同一类数大于一的实际 Cartan 域，全部增强层乘积 P≪D^{3/8−c}。整 j 或极点全双深时 P₀≪D^{3/16−c/2}。按任意小幂尺度的理想是否充足分开，用正卷积缩短素数区间，稀少支改用两个尺度逐类相减与标量二次型。

- [**R2119-scalar-rigidity-for-dense-graphs-of-ideal-products**](results/R2119-scalar-rigidity-for-dense-graphs-of-ideal-products.md) 已证明。任意 0<α≤β<θ、1/2<kβ<2θ 和复合惰性模 P=D^{θ+o(1)}，证明两个满指数理想族的乘法角值取迹后，不可能在稠密边上同时有大小 D^{(α+β)/2+o(1)} 的整数代表。行列格计数强迫秩二，整数二次型再由多重乘积迫使其小判别式与 −D 同平方类。

- [**R2119-matching-prime-rich-classes-to-two-short-factors-in-the-scarce-ideal-case**](results/R2119-matching-prime-rich-classes-to-two-short-factors-in-the-scarce-ideal-case.md) 已证明。若 0 与 0.24 之间任一固定正指数的小理想都不足满指数，则同时得到稠密的两个短理想乘积和同类平移后的分裂素数。范数指数 α+γ=0.505，0.239≤α≤0.252，每个相关类有 D^{0.001−o(1)} 个分裂素数，允许预删幂节省个素数。两种尺度逐类比较后，共同素因子质量精确相消。

- [**R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution**](results/R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md) 已证明。对每个固定 b>1，存在 δ>0，对所有充分大的负基本判别式 −D，在 D^{(b+δ)/4} 至 D^{(b+1−δ)/4} 之间某个二倍区间有 T D^{-o(1)} 个分裂素数。正测度对数卷积在临界长度的两个端点不能同时跳跃。单独处理归一化理想质量无界的序列。

## 当前缺口和工作文件

结论仍可能容许很小的 q，且分歧支集的对数只给有理接触域的判别式下界。尚需在整族上控制接触点的域与高度或排除原像。

分析所有分歧素数同时作用在同一极化集上的限制，并与二次扭曲对应的双切接触字符比较。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
