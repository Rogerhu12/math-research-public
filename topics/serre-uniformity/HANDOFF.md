# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：e6235a83e31df9f6c907e2beec47c02c6fac1e04。

## 近期已证明

- [**R2119-a-two-step-bound-for-every-higher-elementary-divisor-of-the-actual-ball**](results/R2119-a-two-step-bound-for-every-higher-elementary-divisor-of-the-actual-ball.md) 已证明。同时饱和到距离 M 时，乘一次 p 把饱和商送入距离 M−2 的饱和商。指数至多 p^⌈M/2⌉，每个 p^j 层均有显式重数上界。证明利用第二球面被排除的额外乘法关系，也适用于首个同余核为循环群的情形。

- [**R2119-the-multiplicative-projection-after-dividing-a-rooted-derivative-relation-by-p**](results/R2119-the-multiplicative-projection-after-dividing-a-rooted-derivative-relation-by-p.md) 已证明。将边反向所得的一阶关系在模曲线同态格中真正除以 p。用相容的 Teichmüller 提升，商点的乘法投影恰为两步向外单位的带权和。证明处理了改变分点提升时的进位项与算术下降。

- [**R2119-the-exact-reduction-rank-of-the-whole-ball-in-the-exceptional-isogeny-tree**](results/R2119-the-exact-reduction-rank-of-the-whole-ball-in-the-exceptional-isogeny-tree.md) 已证明。同时取所有距离 0 到 M 的实际点。M≥2 时每份末边空间在特征零上重数为 (p+1)p^M−2，模 p 后恰为 (p+1)(φ(p^M)+p^(M−2))。删去原点不改该模 p 像。原始标记差格恰是前两层联合饱和格对首个野循环群的范数像模 p。

- [**R2119-correcting-the-sum-of-the-neighbors-on-the-full-kummer-module**](results/R2119-correcting-the-sum-of-the-neighbors-on-the-full-kummer-module.md) 已证明。在满射影三级覆盖上修正所有相邻点的和，下降到非分裂正规化子曲线，用紧曲线的非分裂剩余表示消去修正余项。相邻 m 与 m+1 层饱和商恰为初等 p 群，每份末边空间重数 (p+1)p^(m−1)(p−2)+1_{m≥2}。

- [**R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections**](results/R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections.md) 已证明。在全部实际异常对上，固定距离一的乘法投影独立。距离 m≥2 时唯一关系为全体顶点求和等于零，且原点投影独立于该层。第一同余核一维时，多余关系被精确深度 p²−1 排除，并得到有非零 p 赋值的下降类。

- [**R2119-every-marking-difference-moves-to-the-next-sphere-modulo-p**](results/R2119-every-marking-difference-moves-to-the-next-sphere-modulo-p.md) 已证明。把同源树的每条边反向，再用完全相同的下降公式，得到系数为行列式的 p−3 次幂的矩阵。每个顶点全部标记差均模 p 进入下一层的末次差分空间，故相邻层饱和商的维数下界额外乘 p−2。原始顶点的标记差也在内。

- [**R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation**](results/R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md) 已证明。全部实际异常对在每个固定距离 m 上达到 (p+1)φ(p^m) 份末边空间的最大秩，并在任意更高联合域仍 p 饱和。相邻距离合起来必不饱和，饱和商被 p 杀死，维数至少为 (p+1)p^(m−1) 乘末边总秩。给出了逐顶点的关系。

- [**R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption**](results/R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption.md) 已证明。去掉 p 处二次扭后良好的条件。在所有实际异常对及 r^(l−1)≥p^10 的末边层上，p+1 个根的循环下降类在任意更高射影 p 分点域上仍同时局部独立。通过超奇异形式群的坐标差微分检验全部矩，并限制扩域时可丢失的惯性权。

## 当前缺口和工作文件

尚需检验高次初等因子上界是否达到，以及共同除法点如何约束原始有理点。

考虑满分点曲线间的同态格及其 p 进完备化，检查所有高次除法能否在两步之后由原始标记重新生成。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
