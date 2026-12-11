# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：b38acdd2dc12b4e971ecffb1749baa9ccdf74b59。

## 近期已证明

- [**R2119-a-third-mandatory-inert-cm-field-and-an-order-test-from-the-fourth-third-and-sixth-roots-on-the-aligned-pell-rows**](results/R2119-a-third-mandatory-inert-cm-field-and-an-order-test-from-the-fourth-third-and-sixth-roots-on-the-aligned-pell-rows.md) 已证明。三四对齐的 n₀=0,−1 两行再强制 −11 惰性。若 −7 分裂，则 p≡5 模 12 且 ε 的模 p 阶整除 2·3^b，b 为指数差的三进赋值。这类分裂素数 p≤X 共 O(√X/log X)。

- [**R2119-the-sign-reversed-cm-test-on-four-of-the-five-aligned-pell-rows**](results/R2119-the-sign-reversed-cm-test-on-four-of-the-five-aligned-pell-rows.md) 已证明。三四对齐的五行中，前四行若 p 在反号 CM 域分裂，必 p≡1,7 模 24 且 ε 的模 p 阶为二幂。对 n₀=0,−1 两行结合三挠标量检验排除反号分裂，迫使 −3 与 −19 同时惰性。

- [**R2119-removing-the-spacing-loss-for-powers-of-one-denominator-by-comparing-several-local-depths**](results/R2119-removing-the-spacing-loss-for-powers-of-one-denominator-by-comparing-several-local-depths.md) 已证明。不同指数 d_i 的对数赋值在多行中有不同斜率，k 条直线至多 k−1 次并列最低。用同一批辅助颜色，在 d_i≥2、2≤k≤(log₂ p)/8 时消去此前的间距损失。即使 log B 很小，足够大的 [D,2D] 内也至多 k−1 个指数。log B>Ckp 时容许小扰动再省 p^{3/2}。

- [**R2119-the-exact-norm-image-across-every-even-number-of-steps-in-the-good-projective-tower**](results/R2119-the-exact-norm-image-across-every-even-number-of-steps-in-the-good-projective-tower.md) 已证明。好约化至扭曲时，从任意 i≥2 再升 2l 层的局部范数像恰为 p^l H_i，其中 H_i 在自由部分指数 p，缺失商是非分歧二次特征，与 l 无关。临界深度的剩余映射为 −α−α^p，局部对偶使迭代中的指数不再增大。2l−1 层不够。

- [**R2119-a-full-lower-field-degree-of-integral-classes-at-every-selmer-height-a-bounded-distance-above-it**](results/R2119-a-full-lower-field-degree-of-integral-classes-at-every-selmer-height-a-bounded-distance-above-it.md) 已证明。对每个接收素数及下层 m，有同一组至少 [K_m:Q]−3 个整系数类，限制到 j≥m+2l+1 后生成自由的高度 l Selmer 子模。第二主层非循环只需 j≥m+l+1。非整原点在充分高 m 由真极点惯性轨道消除三维损失。

- [**R2119-a-uniform-relative-height-for-divisibility-of-all-local-norms**](results/R2119-a-uniform-relative-height-for-divisibility-of-all-local-norms.md) 已证明。原射影塔任一局部起点 i 上，对每个接收素数 t，统一再升 2l+1 层就使整个局部范数像可被 p^l 整除。第二主层非循环时只需 l+1 层。包含挠点坐标，无需接收 Frobenius 无限阶。

- [**R2119-two-common-auxiliary-colors-and-at-most-one-exceptional-pole-for-all-the-ray-depths**](results/R2119-two-common-auxiliary-colors-and-at-most-one-exceptional-pole-for-all-the-ray-depths.md) 已证明。保持仅涉及真极点的理想，全部 l≤(1/4−ε)log₂p 的关系共用两个辅助颜色。用模 48 的阶奇偶性及混合 Weil 界保证两阶不同。所有关系至多同一真极点例外，且只有 m_q=1 才可能失去精确首项公式。

- [**R2119-exact-contact-at-every-true-pole-for-individual-colors-and-the-recovery-of-a-common-parameter**](results/R2119-exact-contact-at-every-true-pole-for-individual-colors-and-the-recovery-of-a-common-parameter.md) 已证明。用任意 J−t 的整数幂消去单色尖阶。每个颜色首个实占行的系数除以 24 后是圆分单位，故在每个真极点取得无例外精确深度，全部单位部分恢复同一个局部参数。给出相应射线主理想与不预知局部标记时恢复定向极点理想的公式。

## 当前缺口和工作文件

须处理上述各 CM 域同时惰性的实际素数。

利用这些转角在惰性情形下的定向乘积约束 Pell 指数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
