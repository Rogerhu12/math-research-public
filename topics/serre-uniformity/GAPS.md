# Serre 一致性的全局缺口清单

## 主目标

有理数域上，存在绝对常数 $C$ 使所有无复乘 $E/\mathbb Q$ 在每个 $p>C$ 上表示满射。[现有证明](SOLUTION.md)已覆盖这个命题的全部量词。

1. [统一估计](results/R2119-serre-uniformity-over-the-rationals-by-a-common-radical-estimate.md)第 1 节把每个 $p>37$ 的异常像归到非分裂正规化子并证明分母是 $p$ 次幂。第 2、3 节同时控制 $j$ 和 $j-1728$ 在非整幂处的赋值总量，允许曲线和二次域变化。
2. 同文第 4 节把两项估计与[整数根基证明](results/R2119-integer-radical-inequalities-with-the-full-formal-proof-sources.md)结合，排除单个异常素数趋于无穷的任何序列。[显式估计](results/R2119-an-explicit-absolute-bound-in-serre-uniformity-over-the-rationals.md)又给出具体上界。原来关于可变判别式、旋转域或导子逐档排除的分支不再是主定理的前提。

## 尚未证明的加强命题

- 对所有 $37<p\le10^5T_0$ 及 $h(j)<T_0+8$ 的无复乘有理曲线，像都满射。[高度界](results/R2119-a-uniform-height-cutoff-and-finite-decision-procedure-for-thirty-seven.md)将此命题化为有限个 $j$ 和素数的检查，尚未确定真值。
- 对每个数域 $K$，所有无复乘 $E/K$ 的异常素数有只依赖 $K$ 的上界。现有证明未覆盖所有数域。

精确范围和 $T_0$ 的定义见 [open.md](open.md)。[此前缺口记录](GAPS-before-absolute-bound-20261213.md)仅供追溯。
