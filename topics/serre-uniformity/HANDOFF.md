# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：2fbaeea9223ff28a30c23fe5bc281c2f344d7608。

## 近期已证明

- [**R2119-a-growing-integral-eisenstein-quotient-on-the-level-thirteen-free-standard-part**](results/R2119-a-growing-integral-eisenstein-quotient-on-the-level-thirteen-free-standard-part.md) 已证明。固定 r=13 时充分大实际 p 的射影群必满。原直线差的自由 Hecke 子模非零，纯为十三维标准表示，其整 Hecke 像有 T_q↦q+1 的 Z/n 商，n|(p−1)/2 且 n≫√log p。特殊剩余 j 上 n≫log p。X₀(13) 亏格零排除该级自身的来源。

- [**R2119-no-torsion-loss-at-any-prime-of-the-cuspidal-norm-character**](results/R2119-no-torsion-loss-at-any-prime-of-the-cuspidal-norm-character.md) 已证明。每个局部尖点范数特征在 PSL₂(r) 增广理想乘全部 M 上扭点时严格为零。对任一主分量以阶互素的群元作好 Frobenius，Eichler–Shimura 使二阶差分为零，周期性消去一阶。所有原直线差的自由部分保留全部增长阶，包括整除群阶的素数。

- [**R2119-any-one-fixed-full-auxiliary-level-detects-growing-original-norm-order**](results/R2119-any-one-fixed-full-auxiliary-level-detects-growing-original-norm-order.md) 已证明。任取固定素数 r>37 且 r≡1 mod12。充分大实际 p 时，原 r 直线域全群 PGL₂(r)，在这个单级的全部直线分裂域上标准除子的尖点范数像阶 ≫_r√log p。把任一 Frobenius 轨道乘积沿同级有限平坦映射提升，再在同级取复尖点方向。

- [**R2119-the-two-auxiliary-levels-detect-every-actual-exceptional-point**](results/R2119-the-two-auxiliary-levels-detect-every-actual-exceptional-point.md) 已证明。对每个 p>37 的非 CM 实际异常点，在原 2 或 7 直线域某个 p 上不分歧且次数至多二的地方，标准除子的尖点范数像阶 ≫√log p。剩余 j=0 或 1728 时加强为 ≫log p，分别由范数七的两条自同源核或范数二的唯一核实现。

- [**R2119-a-growing-cuspidal-norm-character-on-an-original-small-line-divisor**](results/R2119-a-growing-cuspidal-norm-character-on-an-original-small-line-divisor.md) 已证明。在 p 处好超奇异的实际原点，固定辅助级 2 或 7 的一条原直线标准除子，在由实分圆尖点域得到的局部范数商中阶 ≫√log p。以两个固定级的模单位及复绝对值排除所有小阶。配对定义于全局除子类，满足好 Hecke Eisenstein 关系。

- [**R2119-a-five-quarters-branch-bound-by-counting-critical-value-collisions**](results/R2119-a-five-quarters-branch-bound-by-counting-critical-value-collisions.md) 已证明。在全部原椭圆挠点级，非幂提升的不同分支值下界提高到 p^{5/4} 量级，分支多项式高度加次数 ≫p^{3/2}。同时改变对数分支和椭圆标记，靠临界值对数的混合导数控制重合。在原标记曲线上到任一此类中间曲线的次数 ≪p^{3/4}。

- [**R2119-many-high-interior-points-in-every-marked-theta-fibre**](results/R2119-many-high-interior-points-in-every-marked-theta-fibre.md) 已证明。每个标记纤维都含 ≫p^{5/4} 个不同内部点满足 log|j|≫p^{3/4}。相容两两商根的所有目标包括零和无穷都取得这些单原像。代数目标的整条纤维上 j 高度和 ≫p²。用二挠和旋转标记区分平移，保留多重对数分支。

- [**R2119-a-linear-branch-bound-for-lifts-on-the-full-elliptic-torsion-tower**](results/R2119-a-linear-branch-bound-for-lifts-on-the-full-elliptic-torsion-tower.md) 已证明。三标记零和商的相容根在任意深的原椭圆挠点级，除已知幂外任何可提升覆盖均有 ≫p 个分支值距 f 次单位根 exp(−Θ(p^{1/4}))。分支多项式高度加次数 ≫p^{5/4}。选择分数剪切使每个目标只能阻碍有界多个坐标。

## 当前缺口和工作文件

须找出哪些 p 处局部类型能在原线差自由 Hecke 支撑上给出这样增长的整 Eisenstein 商。来自 X_ns⁺(p) 的两个退化像仍可能贡献。

在同一自由标准子模上同时控制 Frobenius 及 p 惯性迹，按各素数幂量化所需的不同局部类型。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地执行环境中断，暂以远程方式逐条提交，恢复后接回部分克隆。
