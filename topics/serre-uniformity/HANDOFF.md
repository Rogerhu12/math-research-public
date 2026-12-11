# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：3a1795c19f95330747bb15984a27f5dcbcda25da。

## 近期已证明

- [**R2119-removing-the-spacing-loss-for-powers-of-one-denominator-by-comparing-several-local-depths**](results/R2119-removing-the-spacing-loss-for-powers-of-one-denominator-by-comparing-several-local-depths.md) 已证明。不同指数 d_i 的对数赋值在多行中有不同斜率，k 条直线至多 k−1 次并列最低。用同一批辅助颜色，在 d_i≥2、2≤k≤(log₂ p)/8 时消去此前的间距损失。即使 log B 很小，足够大的 [D,2D] 内也至多 k−1 个指数。log B>Ckp 时容许小扰动再省 p^{3/2}。

- [**R2119-the-exact-norm-image-across-every-even-number-of-steps-in-the-good-projective-tower**](results/R2119-the-exact-norm-image-across-every-even-number-of-steps-in-the-good-projective-tower.md) 已证明。好约化至扭曲时，从任意 i≥2 再升 2l 层的局部范数像恰为 p^l H_i，其中 H_i 在自由部分指数 p，缺失商是非分歧二次特征，与 l 无关。临界深度的剩余映射为 −α−α^p，局部对偶使迭代中的指数不再增大。2l−1 层不够。

- [**R2119-a-full-lower-field-degree-of-integral-classes-at-every-selmer-height-a-bounded-distance-above-it**](results/R2119-a-full-lower-field-degree-of-integral-classes-at-every-selmer-height-a-bounded-distance-above-it.md) 已证明。对每个接收素数及下层 m，有同一组至少 [K_m:Q]−3 个整系数类，限制到 j≥m+2l+1 后生成自由的高度 l Selmer 子模。第二主层非循环只需 j≥m+l+1。非整原点在充分高 m 由真极点惯性轨道消除三维损失。

- [**R2119-a-uniform-relative-height-for-divisibility-of-all-local-norms**](results/R2119-a-uniform-relative-height-for-divisibility-of-all-local-norms.md) 已证明。原射影塔任一局部起点 i 上，对每个接收素数 t，统一再升 2l+1 层就使整个局部范数像可被 p^l 整除。第二主层非循环时只需 l+1 层。包含挠点坐标，无需接收 Frobenius 无限阶。

- [**R2119-two-common-auxiliary-colors-and-at-most-one-exceptional-pole-for-all-the-ray-depths**](results/R2119-two-common-auxiliary-colors-and-at-most-one-exceptional-pole-for-all-the-ray-depths.md) 已证明。保持仅涉及真极点的理想，全部 l≤(1/4−ε)log₂p 的关系共用两个辅助颜色。用模 48 的阶奇偶性及混合 Weil 界保证两阶不同。所有关系至多同一真极点例外，且只有 m_q=1 才可能失去精确首项公式。

- [**R2119-exact-contact-at-every-true-pole-for-individual-colors-and-the-recovery-of-a-common-parameter**](results/R2119-exact-contact-at-every-true-pole-for-individual-colors-and-the-recovery-of-a-common-parameter.md) 已证明。用任意 J−t 的整数幂消去单色尖阶。每个颜色首个实占行的系数除以 24 后是圆分单位，故在每个真极点取得无例外精确深度，全部单位部分恢复同一个局部参数。给出相应射线主理想与不预知局部标记时恢复定向极点理想的公式。

- [**R2119-a-logarithmic-range-of-simultaneous-ray-congruences-for-one-nonintegral-invariant**](results/R2119-a-logarithmic-range-of-simultaneous-ray-congruences-for-one-nonintegral-invariant.md) 已证明。单个非整原点在每个 l≤(1/4−ε)log₂p 上给出 ≫p/4^{l−1} 个相互独立的极点理想关系。归一化后在全部极点深度至少 lm_q，单个权重的例外质量仅 O(p)。p≡1 模四时全部同余共用完整定向分母理想的 l 次幂，消去全部首项标记。

- [**R2119-simultaneous-gaps-between-arbitrary-powers-of-one-oriented-denominator**](results/R2119-simultaneous-gaps-between-arbitrary-powers-of-one-oriented-denominator.md) 已证明。对任意大 p 和同一定向底数 B，任意多个实际分母 B^{pd_i} 的每条指数关系都受高度与最小两项间距限制。p≡1 模四时无需按末标记分组。三点时第一项的代价由常数量级降为 D^{−1/2}，D≤d_i≤2D，推广到任意 k 给出至多 k−1 个短区间的覆盖。

## 当前缺口和工作文件

仍须从多个分母的稀疏性推进到单个原点的统一排除。

借助不同深度的对数赋值区分共用部分而非全部极点的候选。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
