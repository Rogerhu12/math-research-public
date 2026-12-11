# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6551a4642f4af54fa2f2e5914c25d9235d54e674。

## 近期已证明

- [**R2119-full-joint-translations-for-the-actual-line-divisors-over-all-fundamental-coefficient-torsion**](results/R2119-full-joint-translations-for-the-actual-line-divisors-over-all-fundamental-coefficient-torsion.md) 已证明。对任意有限多个满射辅助线层及不同类型的二挠原点和 CM 检测，加入各层全部系数挠点后，实际 Kummer 平移仍同时取满各自的二秩系数格。每层取 d_r 个独立值，模 π_r 的 a_r 次幂之联合相对次数为 p 的 2Σa_r d_r 次幂。

- [**R2119-independent-full-congruence-images-on-every-finite-list-of-fundamental-levels**](results/R2119-independent-full-congruence-images-on-every-finite-list-of-fundamental-levels.md) 已证明。固定 p，任意有限多个不同的基本分裂辅助层同时看，在共同模 π 表示和圆分行列式之外，所有高阶矩阵完全独立。每个 r 处惯性在联合像中正规生成该层整个 SL₂ 第一同余核，每升一级 π 贡献 p³。即使系数位分歧亦然。

- [**R2119-transcendence-of-the-two-cubic-logarithm-directions-at-every-coefficient-embedding**](results/R2119-transcendence-of-the-two-cubic-logarithm-directions-at-every-coefficient-embedding.md) 已证明。分裂 Steinberg 新形式商任意一组在系数域上线性无关的代数点，在每个有限位同一系数嵌入上的对数值均在代数数上线性无关。任一非挠三次标准点仅有一个二进位时，两坐标之比在每个嵌入超越。允许 p 在三次域分歧和内扭。

- [**R2119-one-linear-system-on-the-direct-support-with-sextic-residues-for-all-inert-opposite-primes**](results/R2119-one-linear-system-on-the-direct-support-with-sextic-residues-for-all-inert-opposite-primes.md) 已证明。整 B2 奇纯三次单位线在 3 恰除 p+1 时，固定 Q(∛2) 内取范数 p 的生成元，求出所有惰性反向素数及 p 为立方的分裂反向素数上另一条实际三分之一点的特征值。它们和全部正向素数的局部条件、二三及 p 的值必须由同一有限域线性系统实现。

- [**R2119-exact-third-sphere-additive-descent-at-the-small-transverse-jump**](results/R2119-exact-third-sphere-additive-descent-at-the-small-transverse-jump.md) 已证明。第三球小横跳 j=n/3−1 时再有一层有限方向。取兼容的二层 Teichmüller 标记，模全有限的 ΔT^(d−2) 空间，只余 d−4 与 d−3 两行，维数分别 n/3−3 与 n/3。用不变导数的一次 Hasse 修正排除更低各行。

- [**R2119-the-last-two-critical-powers-for-the-third-additive-sphere**](results/R2119-the-last-two-critical-powers-for-the-third-additive-sphere.md) 已证明。非循环第二层上第三球的最后临界层完全确定。写 d=n−j，Δ=T^p，则 ΔT^(d−2) 全有限，前一商的充要条件是第 1 至 j+1 号矩为零。中、大横跳时全部有限维数恰为 n(p²−p−d+2)+1。小跳更早的项只允许窄的傅里叶频带。

- [**R2119-a-compulsory-split-prime-on-the-direct-support-from-the-central-character-of-the-other-third**](results/R2119-a-compulsory-split-prime-on-the-direct-support-from-the-central-character-of-the-other-third.md) 已证明。整 B2 奇纯三次单位线、3 恰除 p+1 时，另一条实际三分之一点的 Kummer 特征仅能在正向分裂支撑分歧，二和 p 处为零。3 整除 c 时在三处的 Frobenius 值为 −a_p−m，若非零则正向分裂支撑上 3 的三次剩余向量不在 2 和 p 的张成内。

- [**R2119-a-primitive-original-generator-the-residual-cm-ratio-and-finite-sha-over-the-ramified-coefficient-ring**](results/R2119-a-primitive-original-generator-the-residual-cm-ratio-and-finite-sha-over-the-ramified-coefficient-ring.md) 已证明。复三次域仅一个二进位且 p 不分歧时，若实际原单位检测非零且同商有非挠标准 CM 点，则原点生成整个局部化标准格，每条 CM 迹相对原点的比例模 π 正是单位指数比。普通类群的加法特征嵌入有限标准 Sha 的 π 核。p 除类数时所有整 CM 迹必在 π 倍格，均无非 Wieferich 限制。

## 当前缺口和工作文件

平移满像给出全部位数上的独立性，仍允许每个固定原点具有这些塔。需从实际约化施加反方向约束。

在同一有理素数上用原点的约化和 Frobenius 共轭关系限制这些看似自由的位移。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
