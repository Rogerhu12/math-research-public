# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：37c034af584238cc8fc686842ba9b3d81c7dd08b。

## 近期已证明

- [**R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections**](results/R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections.md) 已证明。在全部实际异常对上，固定距离一的乘法投影独立。距离 m≥2 时唯一关系为全体顶点求和等于零，且原点投影独立于该层。第一同余核一维时，多余关系被精确深度 p²−1 排除，并得到有非零 p 赋值的下降类。

- [**R2119-every-marking-difference-moves-to-the-next-sphere-modulo-p**](results/R2119-every-marking-difference-moves-to-the-next-sphere-modulo-p.md) 已证明。把同源树的每条边反向，再用完全相同的下降公式，得到系数为行列式的 p−3 次幂的矩阵。每个顶点全部标记差均模 p 进入下一层的末次差分空间，故相邻层饱和商的维数下界额外乘 p−2。原始顶点的标记差也在内。

- [**R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation**](results/R2119-maximal-fixed-distance-rank-for-arbitrary-exceptional-pairs-and-failure-of-joint-saturation.md) 已证明。全部实际异常对在每个固定距离 m 上达到 (p+1)φ(p^m) 份末边空间的最大秩，并在任意更高联合域仍 p 饱和。相邻距离合起来必不饱和，饱和商被 p 杀死，维数至少为 (p+1)p^(m−1) 乘末边总秩。给出了逐顶点的关系。

- [**R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption**](results/R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption.md) 已证明。去掉 p 处二次扭后良好的条件。在所有实际异常对及 r^(l−1)≥p^10 的末边层上，p+1 个根的循环下降类在任意更高射影 p 分点域上仍同时局部独立。通过超奇异形式群的坐标差微分检验全部矩，并限制扩域时可丢失的惯性权。

- [**R2119-one-and-the-same-pointed-modular-unit-for-every-cyclic-derivative**](results/R2119-one-and-the-same-pointed-modular-unit-for-every-cyclic-derivative.md) 已证明。对每条初始 p 线和每个深度，所有延长顶点的末次平移差分求和给出完全相同的下降类。它是指定坐标差模单位的菱形投影乘一个与层数无关的标量，存在实际异常对时该标量非零。

- [**R2119-a-one-dimensional-rational-unit-test-on-the-pointed-auxiliary-curve**](results/R2119-a-one-dimensional-rational-unit-test-on-the-pointed-auxiliary-curve.md) 已证明。在 X₁(p) 与 X₀(r) 的归一化积上，菱形推前为 ω⁻² 的有理 p 挠为零。相应开曲线中只在分量群非零的 p 尖点有留数、且对 r 取迹为零的有理 μ_p 类恰一维。给出由坐标差乘积形成的显式生成元。

- [**R2119-the-nonzero-coarse-descent-branch-is-empty-on-the-pure-cubic-unit-line**](results/R2119-the-nonzero-coarse-descent-branch-is-empty-on-the-pure-cubic-unit-line.md) 已证明。整 B2 的 J=6912c³(1−c³) 线上，若 9 整除 p+1，则 k 必为零。显式计算源点减去三挠点后的二次 π 下降，并用接触处的局部立方条件同时消去有理三次特征的各分量。

- [**R2119-a-fixed-quadratic-cm-logarithm-reads-the-first-regular-coefficient-on-the-binary-annulus**](results/R2119-a-fixed-quadratic-cm-logarithm-reads-the-first-regular-coefficient-on-the-binary-annulus.md) 已证明。j=54000 的一对共轭 CM 标记在 Q(√3) 上给出反不变点。其对数除以 2√3 后模四恰为 m+2A，亦等于中心的一阶系数模四。固定二次点与每个非零二挠标准检测共享一个基本商，二次域上重数恰一。

## 当前缺口和工作文件

同一球面的乘法投影已确定。相邻层模 p 的交还差一条全和在全 Kummer 上是否属于下一层的检验。

在满射影分点覆盖上修正全和的加法分量，比较下降后的紧曲线类和非分裂剩余表示。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
