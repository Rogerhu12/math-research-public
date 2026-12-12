# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4ef18f1ad947923f1db4d4d196d67ff92f2bcb5f。

## 近期已证明

- [**R2119-wild-toric-nonvanishing-by-fourier-separation-of-the-inducing-line**](results/R2119-wild-toric-nonvanishing-by-fourier-separation-of-the-inducing-line.md) 已证明。对 p 处匹配的原始野超尖点型，在所有变化二次域上给出全角族的中心非消失判据。若二处符号型或 Steinberg 匹配且全部中心值为零，则 1≪s(Dc)^ε h_K√D(1/m+c/(rm²))，其中 s 是方向核大小，m|r|m²/p。无类数、导子次数或分歧重合限制。

- [**R2119-direction-and-norm-counting-for-all-pairs-of-moving-quadratic-ideal-classes**](results/R2119-direction-and-norm-counting-for-all-pairs-of-moving-quadratic-ideal-classes.md) 已证明。任意变化的二处不分裂虚二次域和任意奇导子 c，对每一对普通理想类任意指定一个 p 进方向，证明模 m 的嵌入重合且模 r 的方向相同的非平凡有序对至多 (Dc)^ε h_K²√D(c/m+c²/(rm²))，m=p^n，m|r|m²。适用于非平方自由导子和分歧素数。

- [**R2119-both-actual-binary-orientations-at-a-matched-wild-steinberg-system**](results/R2119-both-actual-binary-orientations-at-a-matched-wild-steinberg-system.md) 已证明。若二挠 S₃ 域的二次子域是实际 Cartan 域，则有真极点时，每个匹配水平 2p^{4n} 的新形式在任一指定相对三次方向都有非零有理化分量。二处惰性且乘积特征未分歧、平方阶大于二时，全部相应中心值为零。无需三整除角阶。

- [**R2119-simultaneous-central-zeros-at-every-matched-wild-supercuspidal-system**](results/R2119-simultaneous-central-zeros-at-every-matched-wild-supercuspidal-system.md) 已证明。若有真极点，匹配角特征平方阶大于二时，所有水平 p^{4n} 及符号型 4p^{4n} 的匹配新形式在实际角特征处的 Rankin 中心值同时为零。允许 p 处完全抵消和二处共同分歧。另证二处 Steinberg 的联合零秩判据。

- [**R2119-every-matched-wild-type-detects-a-true-pole-on-the-original-rational-quotient**](results/R2119-every-matched-wild-type-detects-a-true-pole-on-the-original-rational-quotient.md) 已证明。在任意实际 Cartan 深度 n，原点一旦有真极点，每个 p 处匹配的野超尖点新形式在指定联合嵌入的实际角特征中都有非零 Mordell–Weil 分量。适用 p^{4n} 及 4p^{4n} 二挠符号型，不限判别式、极点素数和分母深度。靠有限型互异、最优商饱和与分点域无挠处理 q=2p^n+1 的边界。

- [**R2119-no-true-pole-torsion-in-a-wild-supercuspidal-quotient-over-the-original-marking-field**](results/R2119-no-true-pole-torsion-in-a-wild-supercuspidal-quotient-over-the-original-marking-field.md) 已证明。对任意实际 Cartan 深度 n、任意真极点 q，原 2p^{2n} 分点域不含 q 次单位根域。由 p 处野超尖点惯性在模 q 下保持绝对不可约，所有匹配深度新形式的有理商在该分点域上均无 q 阶挠。包括 q=2p^n+1 且极点深度恰为 p^n 的边界。

- [**R2119-the-matched-character-at-twice-the-cartan-depth-and-every-primitive-cusp-digit**](results/R2119-the-matched-character-at-twice-the-cartan-depth-and-every-primitive-cusp-digit.md) 已证明。任意实际 Cartan 深度 n，在模 p^{2n} 的 Cartan 线性部分上有匹配特征。其导出超尖点型在每一条有序尖点的幺幂作用下各原始加法频率重数一，匹配直线恰占模 p^n 的一个可逆剩余类。归一化投影的首项系数为 1/p^n，其余非零系数之比为单位根。真极点处野角阶也精确确定。

- [**R2119-density-one-rare-true-poles-uniformly-over-every-prescribed-subpower-range-of-fields**](results/R2119-density-one-rare-true-poles-uniformly-over-every-prescribed-subpower-range-of-fields.md) 已证明。在 p≡3 模四的相对密度一素数层，对任意预定 p^{o(1)} 判别式范围和二处分歧、二挠符号相消的所有实际 Cartan 域，必须有奇深真极点落在相对任何可解 Frobenius 条件密度 ≤exp(−p^{1/√loglog p}) 的同一集合。无小阶同余例外。固定少量层损失可改用固定正幂的判别式和指数。

## 当前缺口和工作文件

须在原曲线上确立整个方向特征族的局部匹配，同时区分哪些极点激活 p 幂导子。

由原分点表示构造最大的无外分歧方向商，按真极点最浅深度推出实际判据。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
