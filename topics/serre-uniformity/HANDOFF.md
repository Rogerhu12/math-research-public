# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：92c8a0f4e49d7648e15a133c24c02ee1c00d2b7e。

## 近期已证明

- [**R2119-logarithmic-norm-order-on-the-thirteen-new-negative-free-part**](results/R2119-logarithmic-norm-order-on-the-thirteen-new-negative-free-part.md) 已证明。所有原点的 13 新负号自由 Hecke 商模数统一加强为 n≫log p。对几何特殊纤维的 Frobenius 轨道乘积取关系格，将最短关系提升到总高度 O(λ₁) 的点，在另一条失败的短关系上用乘积公式。特殊剩余 j 用局部范数回到同一格。

- [**R2119-growing-norm-order-on-the-actual-thirteen-new-negative-free-part**](results/R2119-growing-norm-order-on-the-actual-thirteen-new-negative-free-part.md) 已证明。局部尖点范数在两个旧退化像的全部 M 有理点上恒零。下降后再作负号差及扭点消除，原直线差在 13 新负号自由 Hecke 子模上仍有 T_q↦q+1 的 Z/n 商，n|(p−1)/2 且 n≫√log p。整旧像不损失任何因子。

- [**R2119-trivial-integral-degeneracy-kernel-for-the-nonsplit-normalizer**](results/R2119-trivial-integral-degeneracy-kernel-for-the-nonsplit-normalizer.md) 已证明。任意不同的素数 r 与 p>3，从 X_ns⁺(p) 的两张退化拉回之和给出 Jacobian 平方到 Y_r 的闭浸入，连 2、3 初等部分也无核。沿 r 处格树拼接有限特征，用 Serre 同余子群定理，再用抛物和椭圆稳定子消去整个同余商。

- [**R2119-a-growing-integral-eisenstein-quotient-on-the-level-thirteen-free-standard-part**](results/R2119-a-growing-integral-eisenstein-quotient-on-the-level-thirteen-free-standard-part.md) 已证明。固定 r=13 时充分大实际 p 的射影群必满。原直线差的自由 Hecke 子模非零，纯为十三维标准表示，其整 Hecke 像有 T_q↦q+1 的 Z/n 商，n|(p−1)/2 且 n≫√log p。特殊剩余 j 上 n≫log p。X₀(13) 亏格零排除该级自身的来源。

- [**R2119-no-torsion-loss-at-any-prime-of-the-cuspidal-norm-character**](results/R2119-no-torsion-loss-at-any-prime-of-the-cuspidal-norm-character.md) 已证明。每个局部尖点范数特征在 PSL₂(r) 增广理想乘全部 M 上扭点时严格为零。对任一主分量以阶互素的群元作好 Frobenius，Eichler–Shimura 使二阶差分为零，周期性消去一阶。所有原直线差的自由部分保留全部增长阶，包括整除群阶的素数。

- [**R2119-any-one-fixed-full-auxiliary-level-detects-growing-original-norm-order**](results/R2119-any-one-fixed-full-auxiliary-level-detects-growing-original-norm-order.md) 已证明。任取固定素数 r>37 且 r≡1 mod12。充分大实际 p 时，原 r 直线域全群 PGL₂(r)，在这个单级的全部直线分裂域上标准除子的尖点范数像阶 ≫_r√log p。把任一 Frobenius 轨道乘积沿同级有限平坦映射提升，再在同级取复尖点方向。

- [**R2119-the-two-auxiliary-levels-detect-every-actual-exceptional-point**](results/R2119-the-two-auxiliary-levels-detect-every-actual-exceptional-point.md) 已证明。对每个 p>37 的非 CM 实际异常点，在原 2 或 7 直线域某个 p 上不分歧且次数至多二的地方，标准除子的尖点范数像阶 ≫√log p。剩余 j=0 或 1728 时加强为 ≫log p，分别由范数七的两条自同源核或范数二的唯一核实现。

- [**R2119-a-growing-cuspidal-norm-character-on-an-original-small-line-divisor**](results/R2119-a-growing-cuspidal-norm-character-on-an-original-small-line-divisor.md) 已证明。在 p 处好超奇异的实际原点，固定辅助级 2 或 7 的一条原直线标准除子，在由实分圆尖点域得到的局部范数商中阶 ≫√log p。以两个固定级的模单位及复绝对值排除所有小阶。配对定义于全局除子类，满足好 Hecke Eisenstein 关系。

## 当前缺口和工作文件

新下界仍比可用的 (p−1)/2 小。关键在于能否证明复提升上至少两条独立的乘法方向以同时压制最后两项逐次极小值。

估计所有轨道乘积在各无穷及有限处的对数向量，检验全体共线是否可能。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
