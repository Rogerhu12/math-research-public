# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1d0af5e8481334346a462cc9cd27d462597fe6e7。

## 近期已证明

- [**R2119-the-two-primary-lower-bound-passes-to-the-original-isogeny-class**](results/R2119-the-two-primary-lower-bound-passes-to-the-original-isogeny-class.md) 已证明。在同一基本型 Eisenstein 有理同源类内，二主 Sha 的大小下界适用于每个原始商。整化同源的局部比为 2^(3a+c−4m) 且指数非负。因而 log p>10^7 时原商的二主 Sha 大小至少 2^(0.00075φ(p+1))，允许群本身无穷。

- [**R2119-exponentially-many-classes-killed-by-two-on-a-fundamental-eisenstein-factor-and-two-twists**](results/R2119-exponentially-many-classes-killed-by-two-on-a-fundamental-eisenstein-factor-and-two-twists.md) 已证明。对 p≡2 mod3、二处分裂且含指定 Eisenstein 同余的基本型商，取整系数环作用的同源模型。该模型及 −1、−2 两个扭曲的 Sha[2] 维数均至少为系数次数的 0.0015 倍（log p>10^7），p 分裂于 Q(√−2) 时直接有四分之一的下界。无需假设整个 Sha 有限。

- [**R2119-the-adjoint-weil-chatelet-obstruction-to-descending-the-first-derivatives**](results/R2119-the-adjoint-weil-chatelet-obstruction-to-descending-the-first-derivatives.md) 已证明。第一层 p+1 个实际差分中，在原射影域能由任意有理点提升的方向恰好是原始标记差的 p−2 维空间。剩余三维为无迹伴随表示，给出到二级射影域消失的 Weil–Châtelet 类，并在 p 处全部可检出。

- [**R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice**](results/R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md) 已证明。含原点的实际同源树整球饱和商 D_i 满足 pD_i=D_{i−2}。给出每一个初等因子的精确重数，指数恰为 p^⌈i/2⌉。在普遍同态格先识别边界函数、常数及加法类三个成分，再证明向实际点特化仍饱和。

- [**R2119-a-length-three-bound-for-the-integral-lattice-of-all-marking-maps**](results/R2119-a-length-three-bound-for-the-integral-lattice-of-all-marking-maps.md) 已证明。在满射影 p 塔取所有标记同态的有理张成及其整饱和。用 r 处环面特征与全局 Galois 共轭，证明同态格范数与定四元数函数的一致范数在全部层等价。由 Pan 局部全局相容和 Colmez、Dospinescu、Paškūnas 的剩余长度定理，饱和格模 p 的光滑表示长度至多三。

- [**R2119-a-two-step-bound-for-every-higher-elementary-divisor-of-the-actual-ball**](results/R2119-a-two-step-bound-for-every-higher-elementary-divisor-of-the-actual-ball.md) 已证明。同时饱和到距离 M 时，乘一次 p 把饱和商送入距离 M−2 的饱和商。指数至多 p^⌈M/2⌉，每个 p^j 层均有显式重数上界。证明利用第二球面被排除的额外乘法关系，也适用于首个同余核为循环群的情形。

- [**R2119-the-multiplicative-projection-after-dividing-a-rooted-derivative-relation-by-p**](results/R2119-the-multiplicative-projection-after-dividing-a-rooted-derivative-relation-by-p.md) 已证明。将边反向所得的一阶关系在模曲线同态格中真正除以 p。用相容的 Teichmüller 提升，商点的乘法投影恰为两步向外单位的带权和。证明处理了改变分点提升时的进位项与算术下降。

- [**R2119-the-exact-reduction-rank-of-the-whole-ball-in-the-exceptional-isogeny-tree**](results/R2119-the-exact-reduction-rank-of-the-whole-ball-in-the-exceptional-isogeny-tree.md) 已证明。同时取所有距离 0 到 M 的实际点。M≥2 时每份末边空间在特征零上重数为 (p+1)p^M−2，模 p 后恰为 (p+1)(φ(p^M)+p^(M−2))。删去原点不改该模 p 像。原始标记差格恰是前两层联合饱和格对首个野循环群的范数像模 p。

## 当前缺口和工作文件

在任意同源模型上所得下界只针对二主部总大小。尚未得到与之相斥的上界，原始有理点也未被排除。

比较二进相反符号和 CM 分歧点在整格上的作用，继续限制可能实现这些类的原商。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
