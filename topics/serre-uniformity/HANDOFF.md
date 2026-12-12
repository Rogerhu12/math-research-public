# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：9bd1f5727bf34e440a419056fc73c2bc13f478d4。

## 近期已证明

- [**R2119-any-one-fixed-full-auxiliary-level-detects-growing-original-norm-order**](results/R2119-any-one-fixed-full-auxiliary-level-detects-growing-original-norm-order.md) 已证明。任取固定素数 r>37 且 r≡1 mod12。充分大实际 p 时，原 r 直线域全群 PGL₂(r)，在这个单级的全部直线分裂域上标准除子的尖点范数像阶 ≫_r√log p。把任一 Frobenius 轨道乘积沿同级有限平坦映射提升，再在同级取复尖点方向。

- [**R2119-the-two-auxiliary-levels-detect-every-actual-exceptional-point**](results/R2119-the-two-auxiliary-levels-detect-every-actual-exceptional-point.md) 已证明。对每个 p>37 的非 CM 实际异常点，在原 2 或 7 直线域某个 p 上不分歧且次数至多二的地方，标准除子的尖点范数像阶 ≫√log p。剩余 j=0 或 1728 时加强为 ≫log p，分别由范数七的两条自同源核或范数二的唯一核实现。

- [**R2119-a-growing-cuspidal-norm-character-on-an-original-small-line-divisor**](results/R2119-a-growing-cuspidal-norm-character-on-an-original-small-line-divisor.md) 已证明。在 p 处好超奇异的实际原点，固定辅助级 2 或 7 的一条原直线标准除子，在由实分圆尖点域得到的局部范数商中阶 ≫√log p。以两个固定级的模单位及复绝对值排除所有小阶。配对定义于全局除子类，满足好 Hecke Eisenstein 关系。

- [**R2119-a-five-quarters-branch-bound-by-counting-critical-value-collisions**](results/R2119-a-five-quarters-branch-bound-by-counting-critical-value-collisions.md) 已证明。在全部原椭圆挠点级，非幂提升的不同分支值下界提高到 p^{5/4} 量级，分支多项式高度加次数 ≫p^{3/2}。同时改变对数分支和椭圆标记，靠临界值对数的混合导数控制重合。在原标记曲线上到任一此类中间曲线的次数 ≪p^{3/4}。

- [**R2119-many-high-interior-points-in-every-marked-theta-fibre**](results/R2119-many-high-interior-points-in-every-marked-theta-fibre.md) 已证明。每个标记纤维都含 ≫p^{5/4} 个不同内部点满足 log|j|≫p^{3/4}。相容两两商根的所有目标包括零和无穷都取得这些单原像。代数目标的整条纤维上 j 高度和 ≫p²。用二挠和旋转标记区分平移，保留多重对数分支。

- [**R2119-a-linear-branch-bound-for-lifts-on-the-full-elliptic-torsion-tower**](results/R2119-a-linear-branch-bound-for-lifts-on-the-full-elliptic-torsion-tower.md) 已证明。三标记零和商的相容根在任意深的原椭圆挠点级，除已知幂外任何可提升覆盖均有 ≫p 个分支值距 f 次单位根 exp(−Θ(p^{1/4}))。分支多项式高度加次数 ≫p^{5/4}。选择分数剪切使每个目标只能阻碍有界多个坐标。

- [**R2119-fixed-prime-openness-over-all-rational-abelian-surface-torsion**](results/R2119-fixed-prime-openness-over-all-rational-abelian-surface-torsion.md) 已证明。对任意固定有限组 ℓ≥5，即使三个射影剩余表示重合，加入所有有理阿贝尔曲面的一切扭点域后联合像仍开。若原联合深度为 k≥1，则加入后深度至多 4(k+1)。用三阶双循环群的四个特征直线构造在所有曲面上平凡的四重交换子。

- [**R2119-linear-rank-over-original-torsion-without-any-rotation-coincidences**](results/R2119-linear-rank-over-original-torsion-without-any-rotation-coincidences.md) 已证明。原始两列 s=0,…,m 的 W(r_i^{3^s}),W(z_i^{3^s}) 在原 E 全挠点域中模立方秩为 k_r,k_z。若 δ≠ε 则 3k_r+k_z≥m−26。恒有 3k_z+k_r≥m−26−b_ε。前者或 p≡1 mod3 时保留线性秩，不要求任何旋转重合。

## 当前缺口和工作文件

在完整置换表示上已有无界的范数像阶。还须把它从可能的全局扭点及旧分量中分离。

对所有扭点用 Chebotarev 和 Eichler–Shimura 比较中心幺幂共轭和与 Eisenstein 关系。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
