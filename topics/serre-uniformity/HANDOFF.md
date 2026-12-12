# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：c981583e5dcb5aea93b91c861a4fab203948f33b。

## 近期已证明

- [**R2119-only-constants-have-the-degree-system-on-all-supersingular-lifts-modulo-p-squared**](results/R2119-only-constants-have-the-degree-system-on-all-supersingular-lifts-modulo-p-squared.md) 已证明。在所有几何超奇异曲线的模 p² 提升上，计入每个循环同源的实际仿射平移后，共同特征值 ℓ+1 的函数只有常数，允许删去任意有限多个素数。最高次数由权过滤约束到 p+1 的倍数，再由 Hasse 导数和精确质量消去。

- [**R2119-all-large-division-towers-are-independent-of-the-complete-complement-over-the-abelian-closure**](results/R2119-all-large-division-towers-are-independent-of-the-complete-complement-over-the-abelian-closure.md) 已证明。存在绝对 B。任一非 CM 有理曲线只要有一枚超过 B 的非满素数，其所有大于 37 的完整分点塔在阿贝尔闭包上同时独立，并且独立于全部小素数完整分点塔的合成。无整性或共同域假设。关键是两个固定域支撑上的复合层高度矛盾。

- [**R2119-many-central-values-and-a-large-first-coefficient-at-the-actual-ternary-rotation-cusp**](results/R2119-many-central-values-and-a-large-first-coefficient-at-the-actual-ternary-rotation-cusp.md) 已证明。在 3 处取经 S₄/V₄ 的标准表示，任意多正则主系乘积为奇时至少有 ≫√M/log²M 个不同中心非零系统。实际三次商的两个方向恰有一个在尖点首频存活，能同时选择指定奇偶的局部型使重叠平方至少 M^{−1−o(1)}。

- [**R2119-the-two-possible-common-characters-with-the-full-small-division-towers**](results/R2119-the-two-possible-common-characters-with-the-full-small-division-towers.md) 已证明。大异常素数诸塔与全部小素数塔在阿贝尔闭包上的公共商，非平凡时必给同一个高斯或判别式 −8 二次域上的二次配对，或判别式 −3 域上涉及实际三挠射影 S₃ 商的三次关系。后一种大支撑已迫使 j 整。

- [**R2119-a-short-integral-correspondence-for-many-matched-regular-types-at-a-composite-level**](results/R2119-a-short-integral-correspondence-for-many-matched-regular-types-at-a-composite-level.md) 已证明。在任意无平方复合标记 n 的全部行列式分支上，对单个有限型内 t 个实际秩零系统，证明原实尖高度至多 n^{2+o(1)}/t 加上首系数代价。允许任意实际标记子群及其二次角色、二处旧 Steinberg，辅助尖系的中心投影直接消去每个尖点。

- [**R2119-many-nonzero-twists-with-a-binary-sign-and-simultaneous-principal-types**](results/R2119-many-nonzero-twists-with-a-binary-sign-and-simultaneous-principal-types.md) 已证明。任意多大奇素数的乘积 M，在 2 指定符号型、在每个奇素数指定正则主系。实际二次扭除去 M 后的导子 D₀≤M^{1/2−η} 且总根数为正时，至少有 M^{1−o(1)}/D₀ 个中心非零的不同复系统。另给只靠短条带与素数平方的较弱幂次下界。

- [**R2119-the-exact-supersingular-mass-of-the-isogeny-translations**](results/R2119-the-exact-supersingular-mass-of-the-isogeny-translations.md) 已证明。超奇异点上一阶同源平移项的范数加权总和恰为 −(ℓ−1)q_p(ℓ)/24，其中 q_p 是 Fermat 商。用 p 同源曲线两支的交点和判别式模单位算出所有 ℓ≠p 的公式。总有一个 ℓ<p 使它非零。

- [**R2119-integrality-from-cross-ramification-and-the-remaining-quadratic-conductor**](results/R2119-integrality-from-cross-ramification-and-the-remaining-quadratic-conductor.md) 已证明。若另一原非裂素数 r≥5 在原大素数 p 的 Cartan 域中分歧，且去 r 后的判别式小于 (pr)^{1/2−η}，则 j 必整。更一般地控制多素数的实际外号乘积。无需各二次域相同，也无需实二次关系。

## 当前缺口和工作文件

需将未平滑的真实横向符号置于这个模 p² 函数空间，特别要证明与共轭模型配对后的缩放律和各类常数项。

展开平滑函数的首项与除法恒等式，检验全部横向符号是否自动消失。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
