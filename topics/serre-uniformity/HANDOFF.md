# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：39aeabf21e1c2a6698ff064555b789fb5133fa85。

## 近期已证明

- [**R2119-a-common-order-bound-for-groups-of-oriented-pole-classes-in-real-cyclotomic-ray-fields**](results/R2119-a-common-order-bound-for-groups-of-oriented-pole-classes-in-real-cyclotomic-ray-fields.md) 已证明。对任意充分大 p 和非整单点，在实圆分域中每个极点选一素位。任意子集的分母共轭理想比在其余位置给出的射线类群中，模去必要的 p 素位类后整个生成子群的阶整除同一个显式 Dedekind ζ 值给出的整数。二次符号相同的比无需模去 p 素位。

- [**R2119-exact-twelfth-power-orbit-products-for-every-odd-coefficient-and-the-stronger-finite-count**](results/R2119-exact-twelfth-power-orbit-products-for-every-odd-coefficient-and-the-stronger-finite-count.md) 已证明。全体充分大 p 的模符号范数纤维在指数 12 已有无额外相位的等变乘积。以稳定群的唯一不动根统一全部对角标架，包含 −1 非平方情形。固定分母计数的充分条件降低为 log N≥Cp^{7/2}(log⁺|J|+log²p)。

- [**R2119-a-finite-pole-count-for-every-large-coefficient-prime-over-the-common-real-cyclotomic-field**](results/R2119-a-finite-pole-count-for-every-large-coefficient-prime-over-the-common-real-cyclotomic-field.md) 已证明。任意充分大异常素数 p，无同余或实际旋转域限制。固定分母 N，若 log N≥Cp^{9/2}(log⁺|J|+log²p)，实际不同 J 至多 (p−2)((p−1)/2)^{ω(N)−1}。用同一实圆分域、至多八项的尖阶关系和同一个非零首系数的共轭范数控制全部极点。

- [**R2119-all-elementary-divisors-of-the-high-level-selmer-invariants-and-the-full-galois-coinvariants**](results/R2119-all-elementary-divisors-of-the-high-level-selmer-invariants-and-the-full-galois-coinvariants.md) 已证明。高层 Selmer 不变群的全部初等因子分别来自一个 p^l 阶因子、两个 p 阶因子与各真分母素数处止于 p^l 的局部挠点群。Iwasawa 对偶模对全部原射影群的余不变商秩一，扭结阶等于 p 乘各真极点处 1+q−a_q(t) 的 p 部分。并给实现全松弛所需层高下界。

- [**R2119-the-full-fixed-auxiliary-towers-for-an-integral-four-marking-outside-the-cube-case**](results/R2119-the-full-fixed-auxiliary-towers-for-an-integral-four-marking-outside-the-cube-case.md) 已证明。整 J 非立方并有模四标记时，在每个固定有限辅助素数组上，充分大实际 p 只容许两种完整线性塔联合像，分别仅受模四或模八非分裂正规化子约束。对所有扭曲同时成立。并且充分大 p 时整立方和模八标记不能共存。

- [**R2119-equivariant-cubic-products-at-exponent-twelve-and-a-ray-class-test-for-a-single-original-point**](results/R2119-equivariant-cubic-products-at-exponent-twelve-and-a-ray-class-test-for-a-single-original-point.md) 已证明。在指数 12 用相容提升得到实际三次域中的无额外相位乘积。对每个非整点构造包含全部极点的一份理想，得到三个射线类群中同一理想类阶皆整除 c_p≍p⁴ 的约束，且局部同余在一个对数大小 O(p log p) 的固定整数外阶数恰等于极点阶除以 p。有限位计数的充分门槛下降一因子 p。

- [**R2119-the-full-galois-invariants-of-the-selmer-groups-at-high-projective-levels**](results/R2119-the-full-galois-invariants-of-the-selmer-groups-at-high-projective-levels.md) 已证明。任一有无限阶射影 Frobenius 的接收素数 t，在显式阈值以上，原射影高层 Selmer 的全部 Galois 不变类恰为有理域上允许在 p、t 和真分母素数任意分歧的上同调。剩余维数是 3 加真分母素数个数，再加其中一模 p 且 β 在 Frobenius 上消失的个数。

- [**R2119-the-original-projective-tower-and-the-whole-maximal-pro-p-extension-of-the-cyclotomic-field**](results/R2119-the-original-projective-tower-and-the-whole-maximal-pro-p-extension-of-the-cyclotomic-field.md) 已证明。在有理域和 p 进域上，原射影塔与 p 次圆分域最大 pro-p 扩张的交恰为圆分二次域。全部接收塔合成与原塔也只有该交。单一接收塔在 p 处已经有全部允许像，原塔上的局部和整体 p 主挠点恰为剩余有理直线。

## 当前缺口和工作文件

需逐点排除这些射线类群中的小阶关系，特别是分母支持单一时。

分解尖阶矩阵各素数部分并检验其与实际分母的分裂约束是否相容。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
