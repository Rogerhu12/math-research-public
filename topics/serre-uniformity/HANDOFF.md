# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：bd133abe7ab349801e102868b90cb1a40f5ed9ea。

## 近期已证明

- [**R2119-the-entire-mixed-class-module-and-its-mandatory-growth**](results/R2119-the-entire-mixed-class-module-and-its-mandatory-growth.md) 已证明。中间域的温和 ω 类群在全部子群上，取不变元与取余不变元都精确给出下层类群。设底层该分量 p 秩为 r，则整个类群分量有 r 阶方阵呈示，每个特征特化都恰需 r 个生成元，类数的 p 赋值至少 r(1+(p+1)(p^{h−1}−1)/(p−1))。

- [**R2119-two-explicit-ratios-present-the-whole-middle-unit-module**](results/R2119-two-explicit-ratios-present-the-whole-middle-unit-module.md) 已证明。在 K(μ_{p^h}) 与反圆分中间域的合成域，整个温和 ω 单位分量由同一个根式的两个比值生成，恰有一条群环关系。任意两层之间相应单位范数满射且理想类不主化。同样的上同调消失不能再容纳独立的第三条交换方向。

- [**R2119-one-full-doubled-field-and-one-count-with-unrestricted-deep-pole-support**](results/R2119-one-full-doubled-field-and-one-count-with-unrestricted-deep-pole-support.md) 已证明。在反圆分中间域上先清除极点理想，整点与任意个满足赋值和理想类条件的深极点共用整个 p^{2h−1} 次域。h_K=o(p^{4h−1}) 时同一 (K,p) 的这些原点合计 O(p^{4h−1})，也可取满足不等式的更低层最小值。

- [**R2119-the-weighted-unit-lattice-through-all-attained-depths**](results/R2119-the-weighted-unit-lattice-through-all-attained-depths.md) 已证明。任意已达深度 n，K(μ_{p^n}) 的每个真极点赋值深度精确为 v_p(−v_r(j))−1。相应单位根式候选群的阶等于 p^{n+浅极点数} 乘一个显式加权类群商的阶。扣除 p 处规范后给出域的数目上界。

- [**R2119-the-full-doubled-anticyclotomic-field-of-an-integral-source**](results/R2119-the-full-doubled-anticyclotomic-field-of-an-integral-source.md) 已证明。整点的整个双倍层反圆分域（次数 p^{2h−1}）只由 K,p,h 决定，无任何类数假设。先在已知的中间域上除圆分差，再取反圆分范数，得到整个单位格的生成元；另用同一根式付单位根。由此排除反射类群主化，消去全部未分歧扭转。

- [**R2119-the-quadratic-unit-logarithm-and-the-common-cubic-disk-rule**](results/R2119-the-quadratic-unit-logarithm-and-the-common-cubic-disk-rule.md) 已证明。对所有 p≡1 mod8，h(p)log₂(η_p)/√p≡h(−4p)−(p−1) mod16。故二处三阶惯性且 v₂(ε−1)≤4 时统一有 v₂(b_P)=k−3，原来分开的导子二与四两种判据合一。

- [**R2119-depth-weighted-reflected-ideal-classes-at-every-true-pole**](results/R2119-depth-weighted-reflected-ideal-classes-at-every-true-pole.md) 已证明。在 K(ζ_p) 的 ω ε_K 理想类分量，每个真极点 r 给出按 p^{u_r} 加权的类，u_r=v_p(−v_r(j))−1。所有加权类必须有系数全为单位的关系。精确计算相应根式空间维数；足够深的极点即使位置、数目都未知，也不增大首层域及原点计数。

- [**R2119-the-ordinary-unit-line-through-the-entire-attained-cartan-depth**](results/R2119-the-ordinary-unit-line-through-the-entire-attained-cartan-depth.md) 已证明。若整点实际达到正规化子深度 h，则前 h 个反圆分 p 主层逐层只由 (K,p) 决定。各层 K(μ_{p^n}) 的指定单位格在圆分群环上自由秩一，与本地单位格同构。证明在范数前先在子群上精确除以 p^{n−1}，再算整格行列式。

## 当前缺口和工作文件

当 p 不除底层相应类数时该分量全程为零。非零时有强制增长但仍需与该域实际类数、反射配对或原退出方向不相容。

在圆分子塔上比较两个不同特化的整反射配对，检验可变 K 的类群及其射线条件。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
