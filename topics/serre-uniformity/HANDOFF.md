# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：2068542f9a621f5efd8abb578c4ad4881f960b8e。

## 近期已证明

- [**R2119-the-final-wild-layers-with-arbitrary-poles-and-an-exact-finite-count**](results/R2119-the-final-wild-layers-with-arbitrary-poles-and-an-exact-finite-count.md) 已证明。真极点在中间反圆分域全分裂。全深度 Miller 赋值给出模 p^h 的全支撑类群关系。固定前 h 层后，最后 h−1 层通过全部赋值条件的域数由射线类群和普通类群的有限线性问题精确给出，包含导子看不见的极点，且不重复计数。

- [**R2119-integral-reflection-and-two-specializations-of-the-same-minus-class-module**](results/R2119-integral-reflection-and-two-specializations-of-the-same-minus-class-module.md) 已证明。纯圆分子塔上，反射类群与负类群有任意 j≤h 的模 p^j 完美配对。对同一个负类群令 γ=1 和 γ=1+p，分别恢复底层实际类群与反射类群的相应截断。混合塔上的偏差全落在反圆分增广理想内。

- [**R2119-the-global-to-local-unit-quotient-is-free-on-the-entire-mixed-tower**](results/R2119-the-global-to-local-unit-quotient-is-free-on-the-entire-mixed-tower.md) 已证明。在圆分与反圆分合成的整个中间塔，普通单位的温和 ω 分量向唯一 p 位局部单位分裂单射，商是秩一自由群环，反射只反转反圆分方向。故全部中间域上都没有该分量的非零本地平凡单位根式。

- [**R2119-the-entire-mixed-class-module-and-its-mandatory-growth**](results/R2119-the-entire-mixed-class-module-and-its-mandatory-growth.md) 已证明。中间域的温和 ω 类群在全部子群上，取不变元与取余不变元都精确给出下层类群。设底层该分量 p 秩为 r，则整个类群分量有 r 阶方阵呈示，每个特征特化都恰需 r 个生成元，类数的 p 赋值至少 r(1+(p+1)(p^{h−1}−1)/(p−1))。

- [**R2119-two-explicit-ratios-present-the-whole-middle-unit-module**](results/R2119-two-explicit-ratios-present-the-whole-middle-unit-module.md) 已证明。在 K(μ_{p^h}) 与反圆分中间域的合成域，整个温和 ω 单位分量由同一个根式的两个比值生成，恰有一条群环关系。任意两层之间相应单位范数满射且理想类不主化。同样的上同调消失不能再容纳独立的第三条交换方向。

- [**R2119-one-full-doubled-field-and-one-count-with-unrestricted-deep-pole-support**](results/R2119-one-full-doubled-field-and-one-count-with-unrestricted-deep-pole-support.md) 已证明。在反圆分中间域上先清除极点理想，整点与任意个满足赋值和理想类条件的深极点共用整个 p^{2h−1} 次域。h_K=o(p^{4h−1}) 时同一 (K,p) 的这些原点合计 O(p^{4h−1})，也可取满足不等式的更低层最小值。

- [**R2119-the-weighted-unit-lattice-through-all-attained-depths**](results/R2119-the-weighted-unit-lattice-through-all-attained-depths.md) 已证明。任意已达深度 n，K(μ_{p^n}) 的每个真极点赋值深度精确为 v_p(−v_r(j))−1。相应单位根式候选群的阶等于 p^{n+浅极点数} 乘一个显式加权类群商的阶。扣除 p 处规范后给出域的数目上界。

- [**R2119-the-full-doubled-anticyclotomic-field-of-an-integral-source**](results/R2119-the-full-doubled-anticyclotomic-field-of-an-integral-source.md) 已证明。整点的整个双倍层反圆分域（次数 p^{2h−1}）只由 K,p,h 决定，无任何类数假设。先在已知的中间域上除圆分差，再取反圆分范数，得到整个单位格的生成元；另用同一根式付单位根。由此排除反射类群主化，消去全部未分歧扭转。

## 当前缺口和工作文件

此处计算的是满足必要条件的域。即使类群关系自动成立，仍须令原曲线在同一个域上实现这些 Tate 系数、良约化素数的迹及整数单位值。

在 p 不除 h_K 时求出所有通过条件的精确数，比较指定 Frobenius 与原曲线的附加关系。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
