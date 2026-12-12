# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：95964eb3c307371f1df0fe17c72532b3eb695ea8。

## 近期已证明

- [**R2119-an-angular-second-moment-and-the-nine-fourths-conductor-window-for-every-actual-denominator**](results/R2119-an-angular-second-moment-and-the-nine-fourths-conductor-window-for-every-actual-denominator.md) 已证明。对 R1923 两条可用二次符号行，把原有理非整点的去 p 导子下界由二次除对数提高到 p^{9/4−ε}，含偶导与 p 分歧。完成 Petersson 和后，随角特征变化的矩阵二范数至多 √2，消失角色数至多 p^ε(1+D/p²)。与每个实际分母尖点至少常数倍 p^{1/4} 个失败角色矛盾。

- [**R2119-a-uniform-fourth-root-of-surviving-cusp-types-by-two-representations-of-a-phase**](results/R2119-a-uniform-fourth-root-of-surviving-cusp-types-by-two-representations-of-a-phase.md) 已证明。对两种奇偶性都把逐尖逐素的首项非零角色数下界提高到 p 的四次根。用两个不同分解表示同一相位并相减，直接得到纯加性相位和纯倒数相位的差。偶支再作一次消元，奇支把两个奇偶的 Gauss 和关系送入二次倍乘公式。所有论证在固定剩余域进行。

- [**R2119-a-power-lower-bound-for-the-surviving-principal-types-at-every-cusp-in-every-tame-characteristic**](results/R2119-a-power-lower-bound-for-the-surviving-principal-types-at-every-cusp-in-every-tame-characteristic.md) 已证明。对每个指定尖点和两种正规化子奇偶性，在任意特征不除 2p(p−1) 的剩余域中，主系首项非零的乘法角色数至少 ((p−1)/4)^{1/10}。加性 Fourier 后配对相位 y 与 1/y，用 1、7、10 三个次数得到纯倒数加性角色的偶和。故原非整点在 R1923 每条适用行都迫使至少常数倍 p^{1/10} 个角色的整个实际新空间中心消失。

- [**R2119-the-cubic-ring-conductor-and-quadratic-separation-of-successive-prime-supports**](results/R2119-the-cubic-ring-conductor-and-quadratic-separation-of-successive-prime-supports.md) 已证明。原二挠符号域等于奇判别式 K 时，合格素数 q 的 Frobenius 在三次环类角色的奇导子 m 对应的阶中，故 4q≥|D_K|m²。除 p 外整个 m 必整除约化自同态环的导子，p 处若不足则由 Frobenius 标量补足。任一正深度 a 的同一轨道再碰另一分裂素数 r，必有 4r≥|D_K|m²q^{2a}，并给出 r 的严格同余和二挠分裂条件。

- [**R2119-three-binary-rotations-and-a-marked-frobenius-field-criterion-for-infinite-rank**](results/R2119-three-binary-rotations-and-a-marked-frobenius-field-criterion-for-infinite-rank.md) 已证明。二挠像 S3 且二挠符号域等于奇判别式原 K 时，原点有理 CM 函数反向比的无限秩，等价于无穷多个普通约化的 Frobenius 域为 K 且三个典范二挠旋转至少一个反向分开。任意导子深度通过连通子群商和局部整格计数严格归到这三项。有限多个合格素数的估值像余核由一个固定有限生成群的商控制。

- [**R2119-the-remaining-binary-orbits-and-the-unique-possible-cm-field**](results/R2119-the-remaining-binary-orbits-and-the-unique-possible-cm-field.md) 已证明。完整二挠像为 S3、符号域 k 在 p 不分歧时，实偶 k 的全部 CM 及尖点有理闭轨道均反向不变。虚奇 k 只有 CM 域恰为 k 才能例外。该例外域中，导子被一个固定整数整除且 p 处标记与 CM 无迹方向的迹配对非零时，六个二挠标记恰两个反向不变、四个分开。给出其余阶的局部群检验。

- [**R2119-when-binary-markings-split-the-actual-cartan-field-integrally**](results/R2119-when-binary-markings-split-the-actual-cartan-field-integrally.md) 已证明。在完整二挠标记层，原有理二挠非零、二挠符号实奇或虚偶、或符号域在级别处分歧时，原 K 中的反向比都有整单位估值阵，消除了先前的二倍因子。全部其余情形在任一与 K 不同的固定奇判别式虚二次域上同样成立，也可改用次数至多三的实二挠点域。

- [**R2119-saturated-norm-one-values-on-the-original-pair-alone-in-every-allowed-quadratic-field**](results/R2119-saturated-norm-one-values-on-the-original-pair-alone-in-every-allowed-quadratic-field.md) 已证明。完全去掉一次比较除子。对每个可行二次域 R，在原有向曲线上取系数域为 RK 的第三个二次域的函数，除子只含单边 CM 轨道，原点和反向点的比值直接落在 R 并有范数一，分裂位估值矩阵为整单位阵。包括模二在内全部幂次同时独立。只需两个固定虚二次系数域之一即可无条件得到实二次取值。

## 当前缺口和工作文件

这是原有理点的严格超二次导子窗口。尚未在全部二次符号行给出矛盾，也没有处理所有大导子或排除相应整点。

比较整点的相同实际主系首项，尝试把角均方用于其高度上界，并继续改善正特征中的首项支撑。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
