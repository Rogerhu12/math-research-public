# Serre 一致性问题的加强目标

有理数域上的绝对素数上界已在[主定理](results/R2119-serre-uniformity-over-the-rationals-by-a-common-radical-estimate.md)中证明。参见[证明入口](SOLUTION.md)及[显式界](results/R2119-an-explicit-absolute-bound-in-serre-uniformity-over-the-rationals.md)。以下两项尚未解决。

## 1. 最优界 $37$

对每个素数 $p>37$，能否排除所有无复乘的有理椭圆曲线的像落在非分裂 Cartan 的正规化子中？

令 $s=2^{512000}$、$k=2^{s^{50}}$、$T_0=2^{k^3}$。[统一高度估计及有限判定程序](results/R2119-a-uniform-height-cutoff-and-finite-decision-procedure-for-thirty-seven.md)将可能反例限制在

$$
37<p\le10^5T_0,\qquad h(j)<T_0+8.
$$

每个非复乘有理 $j$ 只需检验一条模型，满射性在二次扭曲下不变。给出的算法可终止，但范围极大，未执行穷举。要证明 $37$ 可取，还需统一排除这个范围内的反例，或给出能实际完成的检验。

## 2. 每个固定数域上的一致性

给定数域 $K$，能否找到 $C(K)$，使每条无复乘的 $E/K$ 在每个素数 $p>C(K)$ 上都有满像？对足够大的 $p$，$K$ 与 $\mathbb Q(\zeta_p)$ 线性无交，行列式满射。还需证明像包含 $\mathrm{SL}_2(\mathbb F_p)$。有理数域证明中的有理点分类及正整数三元组不等式均不能直接一步推广到此情形。

[此前各研究路线的未决问题](open-before-absolute-bound-20261213.md)按原文保存，其中有关主目标尚待证明的叙述是历史状态。
