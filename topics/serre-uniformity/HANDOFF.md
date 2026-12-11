# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：072035b911dcaebead255e789bfdc0b6e0c79eba。

## 近期已证明

- [**R2119-a-second-lift-forces-dyadic-classes-even-at-full-induction-depth**](results/R2119-a-second-lift-forces-dyadic-classes-even-at-full-induction-depth.md) 已证明。当基本型商在模 2 上已完整诱导时，任何另一相同剩余系统、相同 p 型的提升都给出非零 Sha[2]，同号也可以。对原整系数模型及两个负扭曲，若同余深度为 t≤1，则每个相应素位的维数至少为剩余次数乘 ⌈et/2⌉。没有此类只可能在单一分裂提升且局部系数域等于型域时。

- [**R2119-opposite-steinberg-signs-and-the-ramification-module-at-two**](results/R2119-opposite-steinberg-signs-and-the-ramification-module-at-two.md) 已证明。在固定基本型和二进剩余系统内，二处分裂新形式数减非分裂数恰为零或一。仅 Q(√−2) 诱导系统多一个，且任意多个好 Hecke 算子的联合特征多项式模 2 只差指定的 CM 一次因子。由此得到全部反号同余深度之和的下界。

- [**R2119-the-two-primary-lower-bound-passes-to-the-original-isogeny-class**](results/R2119-the-two-primary-lower-bound-passes-to-the-original-isogeny-class.md) 已证明。在同一基本型 Eisenstein 有理同源类内，二主 Sha 的大小下界适用于每个原始商。整化同源的局部比为 2^(3a+c−4m) 且指数非负。因而 log p>10^7 时原商的二主 Sha 大小至少 2^(0.00075φ(p+1))，允许群本身无穷。

- [**R2119-exponentially-many-classes-killed-by-two-on-a-fundamental-eisenstein-factor-and-two-twists**](results/R2119-exponentially-many-classes-killed-by-two-on-a-fundamental-eisenstein-factor-and-two-twists.md) 已证明。对 p≡2 mod3、二处分裂且含指定 Eisenstein 同余的基本型商，取整系数环作用的同源模型。该模型及 −1、−2 两个扭曲的 Sha[2] 维数均至少为系数次数的 0.0015 倍（log p>10^7），p 分裂于 Q(√−2) 时直接有四分之一的下界。无需假设整个 Sha 有限。

- [**R2119-the-adjoint-weil-chatelet-obstruction-to-descending-the-first-derivatives**](results/R2119-the-adjoint-weil-chatelet-obstruction-to-descending-the-first-derivatives.md) 已证明。第一层 p+1 个实际差分中，在原射影域能由任意有理点提升的方向恰好是原始标记差的 p−2 维空间。剩余三维为无迹伴随表示，给出到二级射影域消失的 Weil–Châtelet 类，并在 p 处全部可检出。

- [**R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice**](results/R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md) 已证明。含原点的实际同源树整球饱和商 D_i 满足 pD_i=D_{i−2}。给出每一个初等因子的精确重数，指数恰为 p^⌈i/2⌉。在普遍同态格先识别边界函数、常数及加法类三个成分，再证明向实际点特化仍饱和。

- [**R2119-a-length-three-bound-for-the-integral-lattice-of-all-marking-maps**](results/R2119-a-length-three-bound-for-the-integral-lattice-of-all-marking-maps.md) 已证明。在满射影 p 塔取所有标记同态的有理张成及其整饱和。用 r 处环面特征与全局 Galois 共轭，证明同态格范数与定四元数函数的一致范数在全部层等价。由 Pan 局部全局相容和 Colmez、Dospinescu、Paškūnas 的剩余长度定理，饱和格模 p 的光滑表示长度至多三。

- [**R2119-a-two-step-bound-for-every-higher-elementary-divisor-of-the-actual-ball**](results/R2119-a-two-step-bound-for-every-higher-elementary-divisor-of-the-actual-ball.md) 已证明。同时饱和到距离 M 时，乘一次 p 把饱和商送入距离 M−2 的饱和商。指数至多 p^⌈M/2⌉，每个 p^j 层均有显式重数上界。证明利用第二球面被排除的额外乘法关系，也适用于首个同余核为循环群的情形。

## 当前缺口和工作文件

完整诱导且只有一个提升时没有可比较的一阶差。这个分支能否共存于许多二进位仍需分析。

研究分歧点差在实际商上的投影与同一剩余系统内的重数，进一步约束二进环域斜率。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
