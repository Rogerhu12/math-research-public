# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：a3a920e96db8e07523e34bedb2ffe1cb7efef4e4。

## 近期已证明

- [**R2119-the-exact-three-rank-of-the-binary-cubic-and-a-test-for-lifting-its-source-character-to-order-nine**](results/R2119-the-exact-three-rank-of-the-binary-cubic-and-a-test-for-lifting-its-source-character-to-order-nine.md) 已证明。整 B2 奇参数分支上，用分歧素数的三次剩余矩阵算出纯三次域类群的精确三秩及分裂域类数关系。导子一时，源特征能否提升为九阶普通特征等价于同一矩阵的像条件。

- [**R2119-the-cubic-source-character-and-the-sixth-roots-of-the-binary-units-on-the-odd-line**](results/R2119-the-cubic-source-character-and-the-sixth-roots-of-the-binary-units-on-the-odd-line.md) 已证明。在 3∥p+1 的整 B2 奇参数直线上，实根纯三次域类数被六整除。二分分裂域有两个独立的六次方向，在二及 p 完全分裂，逐类算出三进导子，含导子一情形。

- [**R2119-an-oriented-cyclotomic-factor-of-positive-height-forced-into-a-cm-order-at-the-eight-marking**](results/R2119-an-oriented-cyclotomic-factor-of-positive-height-forced-into-a-cm-order-at-the-eight-marking.md) 已证明。在八级整点且 K=D 时，补齐 67、163 两个剩余同余条件。由每行实际 Pell 指数构造只含分裂素数的定向 CM 整数，其范数对数为 (d−1)H/(32d)+O(1)，除 O((H+log p)/p) 外的全部质量落在导子 p 的 CM 阶的主素理想。

- [**R2119-two-simultaneous-fundamental-units-determined-by-an-integral-nonsplit-marking-at-eight**](results/R2119-two-simultaneous-fundamental-units-determined-by-an-integral-nonsplit-marking-at-eight.md) 已证明。八级标记的两条 Pell 列同时给出实二次域 d 与 2d 的基本单位。用细参数线性对数界压住指数，再对有限个奇素次覆盖算亏格。大点的二分符号域唯一确定 J，且 d≫H²/log²(2+H)。

- [**R2119-a-common-order-bound-for-groups-of-oriented-pole-classes-in-real-cyclotomic-ray-fields**](results/R2119-a-common-order-bound-for-groups-of-oriented-pole-classes-in-real-cyclotomic-ray-fields.md) 已证明。对任意充分大 p 和非整单点，在实圆分域中每个极点选一素位。任意子集的分母共轭理想比在其余位置给出的射线类群中，模去必要的 p 素位类后整个生成子群的阶整除同一个显式 Dedekind ζ 值给出的整数。二次符号相同的比无需模去 p 素位。

- [**R2119-exact-twelfth-power-orbit-products-for-every-odd-coefficient-and-the-stronger-finite-count**](results/R2119-exact-twelfth-power-orbit-products-for-every-odd-coefficient-and-the-stronger-finite-count.md) 已证明。全体充分大 p 的模符号范数纤维在指数 12 已有无额外相位的等变乘积。以稳定群的唯一不动根统一全部对角标架，包含 −1 非平方情形。固定分母计数的充分条件降低为 log N≥Cp^{7/2}(log⁺|J|+log²p)。

- [**R2119-a-finite-pole-count-for-every-large-coefficient-prime-over-the-common-real-cyclotomic-field**](results/R2119-a-finite-pole-count-for-every-large-coefficient-prime-over-the-common-real-cyclotomic-field.md) 已证明。任意充分大异常素数 p，无同余或实际旋转域限制。固定分母 N，若 log N≥Cp^{9/2}(log⁺|J|+log²p)，实际不同 J 至多 (p−2)((p−1)/2)^{ω(N)−1}。用同一实圆分域、至多八项的尖阶关系和同一个非零首系数的共轭范数控制全部极点。

- [**R2119-all-elementary-divisors-of-the-high-level-selmer-invariants-and-the-full-galois-coinvariants**](results/R2119-all-elementary-divisors-of-the-high-level-selmer-invariants-and-the-full-galois-coinvariants.md) 已证明。高层 Selmer 不变群的全部初等因子分别来自一个 p^l 阶因子、两个 p 阶因子与各真分母素数处止于 p^l 的局部挠点群。Iwasawa 对偶模对全部原射影群的余不变商秩一，扭结阶等于 p 乘各真极点处 1+q−a_q(t) 的 p 部分。并给实现全松弛所需层高下界。

## 当前缺口和工作文件

三秩和提升准则仍允许出现变化的类群。

继续比较此矩阵与实际曲线在各个相反素数的定向约束。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
