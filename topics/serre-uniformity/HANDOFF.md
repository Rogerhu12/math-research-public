# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：14c187d3c36150701687619603f215f1bab12a9f。

## 近期已证明

- [**R2119-a-prime-power-order-restriction-on-all-thirteen-aligned-pell-rows-by-counting-singular-branches**](results/R2119-a-prime-power-order-restriction-on-all-thirteen-aligned-pell-rows-by-counting-singular-branches.md) 已证明。用有理函数双有理性和奇点分支计数，在十三行同时限制每个 Pell 指数素幂。除 O((H+log p)/p) 的对数质量，剩余阶足够大时有两种含精确二部的整除条件，去掉辅助模数乘因子。非 1 模 r 的素幂还有 jlog ℓ 权。

- [**R2119-a-common-pell-modulus-for-every-aligned-three-and-four-row-and-every-aligned-eight-row**](results/R2119-a-common-pell-modulus-for-every-aligned-three-and-four-row-and-every-aligned-eight-row.md) 已证明。三四对齐五行及八级对齐八行共同满足 U=163∏_{3≤q≤89}q 整除 n−n₀，乘积取奇素数。两组还分别有 4U 与 8U 整除。用至 30319 的实际惰性迹逐行筛选，复算通过。

- [**R2119-a-prime-power-cost-in-the-aligned-pell-index-even-when-both-cm-fields-are-inert**](results/R2119-a-prime-power-cost-in-the-aligned-pell-index-even-when-both-cm-fields-are-inert.md) 已证明。三四对齐 n₀=0,−1 两行，对 (3/ℓ)=−1 的每个奇素数 ℓ≥5，令 β=v_ℓ(m)，a=v₂(m)。全部 aβ+β²log ℓ 的和 ≪(H+log p)/p，零行再多一因子 a。即使相反两域同时惰性，三进标量条件仍排除多组接触全为标量。

- [**R2119-a-third-mandatory-inert-cm-field-and-an-order-test-from-the-fourth-third-and-sixth-roots-on-the-aligned-pell-rows**](results/R2119-a-third-mandatory-inert-cm-field-and-an-order-test-from-the-fourth-third-and-sixth-roots-on-the-aligned-pell-rows.md) 已证明。三四对齐的 n₀=0,−1 两行再强制 −11 惰性。若 −7 分裂，则 p≡5 模 12 且 ε 的模 p 阶整除 2·3^b，b 为指数差的三进赋值。这类分裂素数 p≤X 共 O(√X/log X)。

- [**R2119-the-sign-reversed-cm-test-on-four-of-the-five-aligned-pell-rows**](results/R2119-the-sign-reversed-cm-test-on-four-of-the-five-aligned-pell-rows.md) 已证明。三四对齐的五行中，前四行若 p 在反号 CM 域分裂，必 p≡1,7 模 24 且 ε 的模 p 阶为二幂。对 n₀=0,−1 两行结合三挠标量检验排除反号分裂，迫使 −3 与 −19 同时惰性。

- [**R2119-removing-the-spacing-loss-for-powers-of-one-denominator-by-comparing-several-local-depths**](results/R2119-removing-the-spacing-loss-for-powers-of-one-denominator-by-comparing-several-local-depths.md) 已证明。不同指数 d_i 的对数赋值在多行中有不同斜率，k 条直线至多 k−1 次并列最低。用同一批辅助颜色，在 d_i≥2、2≤k≤(log₂ p)/8 时消去此前的间距损失。即使 log B 很小，足够大的 [D,2D] 内也至多 k−1 个指数。log B>Ckp 时容许小扰动再省 p^{3/2}。

- [**R2119-the-exact-norm-image-across-every-even-number-of-steps-in-the-good-projective-tower**](results/R2119-the-exact-norm-image-across-every-even-number-of-steps-in-the-good-projective-tower.md) 已证明。好约化至扭曲时，从任意 i≥2 再升 2l 层的局部范数像恰为 p^l H_i，其中 H_i 在自由部分指数 p，缺失商是非分歧二次特征，与 l 无关。临界深度的剩余映射为 −α−α^p，局部对偶使迭代中的指数不再增大。2l−1 层不够。

- [**R2119-a-full-lower-field-degree-of-integral-classes-at-every-selmer-height-a-bounded-distance-above-it**](results/R2119-a-full-lower-field-degree-of-integral-classes-at-every-selmer-height-a-bounded-distance-above-it.md) 已证明。对每个接收素数及下层 m，有同一组至少 [K_m:Q]−3 个整系数类，限制到 j≥m+2l+1 后生成自由的高度 l Selmer 子模。第二主层非循环只需 j≥m+l+1。非整原点在充分高 m 由真极点惯性轨道消除三维损失。

## 当前缺口和工作文件

仍需控制剩余阶较小或所有大素因子满足两种许可同余的情形。

合并同一 Pell 列的各个有理 CM 转角。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
