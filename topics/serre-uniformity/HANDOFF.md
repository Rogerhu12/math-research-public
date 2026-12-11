# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5b640dd0fe08e2b38fab6ddb60134adf3e909575。

## 近期已证明

- [**R2119-the-adjoint-weil-chatelet-obstruction-to-descending-the-first-derivatives**](results/R2119-the-adjoint-weil-chatelet-obstruction-to-descending-the-first-derivatives.md) 已证明。第一层 p+1 个实际差分中，在原射影域能由任意有理点提升的方向恰好是原始标记差的 p−2 维空间。剩余三维为无迹伴随表示，给出到二级射影域消失的 Weil–Châtelet 类，并在 p 处全部可检出。

- [**R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice**](results/R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md) 已证明。含原点的实际同源树整球饱和商 D_i 满足 pD_i=D_{i−2}。给出每一个初等因子的精确重数，指数恰为 p^⌈i/2⌉。在普遍同态格先识别边界函数、常数及加法类三个成分，再证明向实际点特化仍饱和。

- [**R2119-a-length-three-bound-for-the-integral-lattice-of-all-marking-maps**](results/R2119-a-length-three-bound-for-the-integral-lattice-of-all-marking-maps.md) 已证明。在满射影 p 塔取所有标记同态的有理张成及其整饱和。用 r 处环面特征与全局 Galois 共轭，证明同态格范数与定四元数函数的一致范数在全部层等价。由 Pan 局部全局相容和 Colmez、Dospinescu、Paškūnas 的剩余长度定理，饱和格模 p 的光滑表示长度至多三。

- [**R2119-a-two-step-bound-for-every-higher-elementary-divisor-of-the-actual-ball**](results/R2119-a-two-step-bound-for-every-higher-elementary-divisor-of-the-actual-ball.md) 已证明。同时饱和到距离 M 时，乘一次 p 把饱和商送入距离 M−2 的饱和商。指数至多 p^⌈M/2⌉，每个 p^j 层均有显式重数上界。证明利用第二球面被排除的额外乘法关系，也适用于首个同余核为循环群的情形。

- [**R2119-the-multiplicative-projection-after-dividing-a-rooted-derivative-relation-by-p**](results/R2119-the-multiplicative-projection-after-dividing-a-rooted-derivative-relation-by-p.md) 已证明。将边反向所得的一阶关系在模曲线同态格中真正除以 p。用相容的 Teichmüller 提升，商点的乘法投影恰为两步向外单位的带权和。证明处理了改变分点提升时的进位项与算术下降。

- [**R2119-the-exact-reduction-rank-of-the-whole-ball-in-the-exceptional-isogeny-tree**](results/R2119-the-exact-reduction-rank-of-the-whole-ball-in-the-exceptional-isogeny-tree.md) 已证明。同时取所有距离 0 到 M 的实际点。M≥2 时每份末边空间在特征零上重数为 (p+1)p^M−2，模 p 后恰为 (p+1)(φ(p^M)+p^(M−2))。删去原点不改该模 p 像。原始标记差格恰是前两层联合饱和格对首个野循环群的范数像模 p。

- [**R2119-correcting-the-sum-of-the-neighbors-on-the-full-kummer-module**](results/R2119-correcting-the-sum-of-the-neighbors-on-the-full-kummer-module.md) 已证明。在满射影三级覆盖上修正所有相邻点的和，下降到非分裂正规化子曲线，用紧曲线的非分裂剩余表示消去修正余项。相邻 m 与 m+1 层饱和商恰为初等 p 群，每份末边空间重数 (p+1)p^(m−1)(p−2)+1_{m≥2}。

- [**R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections**](results/R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections.md) 已证明。在全部实际异常对上，固定距离一的乘法投影独立。距离 m≥2 时唯一关系为全体顶点求和等于零，且原点投影独立于该层。第一同余核一维时，多余关系被精确深度 p²−1 排除，并得到有非零 p 赋值的下降类。

## 当前缺口和工作文件

该三维障碍排除了相应的原域提升，但原始标记本身的乘法方向仍存在，须用更多原点专有结构约束它。

比较更深层不变量的实际 Kummer 条件，并从二进系数素位的共同迹损失导出全局算术障碍。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
