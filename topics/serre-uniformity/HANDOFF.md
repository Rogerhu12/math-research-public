# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：d097d161dd88b3bb0899a804bb4a6019a91822ab。

## 近期已证明

- [**R2119-a-five-quarters-branch-bound-by-counting-critical-value-collisions**](results/R2119-a-five-quarters-branch-bound-by-counting-critical-value-collisions.md) 已证明。在全部原椭圆挠点级，非幂提升的不同分支值下界提高到 p^{5/4} 量级，分支多项式高度加次数 ≫p^{3/2}。同时改变对数分支和椭圆标记，靠临界值对数的混合导数控制重合。在原标记曲线上到任一此类中间曲线的次数 ≪p^{3/4}。

- [**R2119-many-high-interior-points-in-every-marked-theta-fibre**](results/R2119-many-high-interior-points-in-every-marked-theta-fibre.md) 已证明。每个标记纤维都含 ≫p^{5/4} 个不同内部点满足 log|j|≫p^{3/4}。相容两两商根的所有目标包括零和无穷都取得这些单原像。代数目标的整条纤维上 j 高度和 ≫p²。用二挠和旋转标记区分平移，保留多重对数分支。

- [**R2119-a-linear-branch-bound-for-lifts-on-the-full-elliptic-torsion-tower**](results/R2119-a-linear-branch-bound-for-lifts-on-the-full-elliptic-torsion-tower.md) 已证明。三标记零和商的相容根在任意深的原椭圆挠点级，除已知幂外任何可提升覆盖均有 ≫p 个分支值距 f 次单位根 exp(−Θ(p^{1/4}))。分支多项式高度加次数 ≫p^{5/4}。选择分数剪切使每个目标只能阻碍有界多个坐标。

- [**R2119-fixed-prime-openness-over-all-rational-abelian-surface-torsion**](results/R2119-fixed-prime-openness-over-all-rational-abelian-surface-torsion.md) 已证明。对任意固定有限组 ℓ≥5，即使三个射影剩余表示重合，加入所有有理阿贝尔曲面的一切扭点域后联合像仍开。若原联合深度为 k≥1，则加入后深度至多 4(k+1)。用三阶双循环群的四个特征直线构造在所有曲面上平凡的四重交换子。

- [**R2119-linear-rank-over-original-torsion-without-any-rotation-coincidences**](results/R2119-linear-rank-over-original-torsion-without-any-rotation-coincidences.md) 已证明。原始两列 s=0,…,m 的 W(r_i^{3^s}),W(z_i^{3^s}) 在原 E 全挠点域中模立方秩为 k_r,k_z。若 δ≠ε 则 3k_r+k_z≥m−26。恒有 3k_z+k_r≥m−26−b_ε。前者或 p≡1 mod3 时保留线性秩，不要求任何旋转重合。

- [**R2119-removing-all-large-torsion-slots-from-the-unramified-pair-column**](results/R2119-removing-all-large-torsion-slots-from-the-unramified-pair-column.md) 已证明。三外不分歧且按 ηξ 变换的立方类，在原 E 全扭点域中至多损失 14 加符号 ξ、≡2 mod3 且自身二挠惯性含三阶的实际大例外素数个数。对 ξ=εδ 非平凡该附加项恒为零。对 ξ=ε 且 p≡1 mod3 也为零。

- [**R2119-bounding-the-raw-cubic-radicals-supplied-by-all-original-torsion**](results/R2119-bounding-the-raw-cubic-radicals-supplied-by-all-original-torsion.md) 已证明。固定一个标记，任意多 W(z_i^d) 的立方类在原 E 全扭点域中损失的维数至多 17 加同一符号且 ≡2 mod3 的实际大例外素数个数。对 W(r_i^d) 用 εδ 非平凡的版本。旋转交换子只来自 3，其余按实际剩余像分解。

- [**R2119-exact-original-binary-module-and-an-etale-torsor-on-the-hyperelliptic-model**](results/R2119-exact-original-binary-module-and-an-etale-torsor-on-the-hyperelliptic-model.md) 已证明。有理亏格三模型的八个 Weierstrass 点恰按 Cartan 两点集乘原 E[2] 变换。二挠域等于 K Q(E[2])，二挠模辛分解成平凡双曲平面及交换的两份原二挠模。配套的亏格五曲线又是亏格二曲线上的原 E[2] 主齐性覆盖。

## 当前缺口和工作文件

这些估计仍不能把一个给定的低次点从整体纤维中分离出来。需补充作用于实际原像的约束。

回到原二挠与 Cartan 符号相同时的三次根式问题，检验所有原挠点域中的额外提升究竟可能来自哪些惯性。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
