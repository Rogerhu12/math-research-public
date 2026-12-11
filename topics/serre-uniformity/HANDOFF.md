# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：8fcb4ff00c59536cae34a54d3904fe1b2ba37ab7。

## 近期已证明

- [**R2119-a-full-lower-field-degree-of-integral-classes-at-every-selmer-height-a-bounded-distance-above-it**](results/R2119-a-full-lower-field-degree-of-integral-classes-at-every-selmer-height-a-bounded-distance-above-it.md) 已证明。对每个接收素数及下层 m，有同一组至少 [K_m:Q]−3 个整系数类，限制到 j≥m+2l+1 后生成自由的高度 l Selmer 子模。第二主层非循环只需 j≥m+l+1。非整原点在充分高 m 由真极点惯性轨道消除三维损失。

- [**R2119-a-uniform-relative-height-for-divisibility-of-all-local-norms**](results/R2119-a-uniform-relative-height-for-divisibility-of-all-local-norms.md) 已证明。原射影塔任一局部起点 i 上，对每个接收素数 t，统一再升 2l+1 层就使整个局部范数像可被 p^l 整除。第二主层非循环时只需 l+1 层。包含挠点坐标，无需接收 Frobenius 无限阶。

- [**R2119-two-common-auxiliary-colors-and-at-most-one-exceptional-pole-for-all-the-ray-depths**](results/R2119-two-common-auxiliary-colors-and-at-most-one-exceptional-pole-for-all-the-ray-depths.md) 已证明。保持仅涉及真极点的理想，全部 l≤(1/4−ε)log₂p 的关系共用两个辅助颜色。用模 48 的阶奇偶性及混合 Weil 界保证两阶不同。所有关系至多同一真极点例外，且只有 m_q=1 才可能失去精确首项公式。

- [**R2119-exact-contact-at-every-true-pole-for-individual-colors-and-the-recovery-of-a-common-parameter**](results/R2119-exact-contact-at-every-true-pole-for-individual-colors-and-the-recovery-of-a-common-parameter.md) 已证明。用任意 J−t 的整数幂消去单色尖阶。每个颜色首个实占行的系数除以 24 后是圆分单位，故在每个真极点取得无例外精确深度，全部单位部分恢复同一个局部参数。给出相应射线主理想与不预知局部标记时恢复定向极点理想的公式。

- [**R2119-a-logarithmic-range-of-simultaneous-ray-congruences-for-one-nonintegral-invariant**](results/R2119-a-logarithmic-range-of-simultaneous-ray-congruences-for-one-nonintegral-invariant.md) 已证明。单个非整原点在每个 l≤(1/4−ε)log₂p 上给出 ≫p/4^{l−1} 个相互独立的极点理想关系。归一化后在全部极点深度至少 lm_q，单个权重的例外质量仅 O(p)。p≡1 模四时全部同余共用完整定向分母理想的 l 次幂，消去全部首项标记。

- [**R2119-simultaneous-gaps-between-arbitrary-powers-of-one-oriented-denominator**](results/R2119-simultaneous-gaps-between-arbitrary-powers-of-one-oriented-denominator.md) 已证明。对任意大 p 和同一定向底数 B，任意多个实际分母 B^{pd_i} 的每条指数关系都受高度与最小两项间距限制。p≡1 模四时无需按末标记分组。三点时第一项的代价由常数量级降为 D^{−1/2}，D≤d_i≤2D，推广到任意 k 给出至多 k−1 个短区间的覆盖。

- [**R2119-four-translated-order-relations-and-simultaneous-elimination-of-both-finite-labels**](results/R2119-four-translated-order-relations-and-simultaneous-elimination-of-both-finite-labels.md) 已证明。任意大素数 p，定向分母唯一性的统一充分条件降到 log N≥C log^A p·(p^{5/2}(log⁺|J|+log²p)+p³)。只需四个平移的消尖关系。大单位高度时通过平方迭代和共轭等高消去两个末标记，小高度时仅对少数退化标记二次枚举。

- [**R2119-one-invariant-per-oriented-denominator-at-every-sufficiently-large-coefficient-prime**](results/R2119-one-invariant-per-oriented-denominator-at-every-sufficiently-large-coefficient-prime.md) 已证明。全体大异常素数 p，固定分母 N 和极点第一标记组时至多一个实际 J。记 B=log⁺|J|+log²p，充分条件在 p≡1 模四时为 log N≥C(p^{5/2}B+p³log p)，在 p≡3 模四时为 log N≥Cp^{9/2}B。用两种不同的伽罗瓦作用和微分系数的有理秩区分末标记。

## 当前缺口和工作文件

仍须把这些类约束到原点的特定有理提升上。

由精确局部范数比较相邻两层及所有偶数步的不可除商。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
