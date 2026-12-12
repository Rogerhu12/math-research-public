# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4089f265ce8d6fb7344231cedc73393d666fadf8。

## 近期已证明

- [**R2119-one-shallow-prime-interpolates-all-projected-divisors-and-finite-local-data**](results/R2119-one-shallow-prime-interpolates-all-projected-divisors-and-finite-local-data.md) 已证明。任意有限组同一 K 的惰性 p，给定所有有限处相容单位及本地规范，可由同一个浅极点同时实现全部首层根式、指定射线余数及投影除子。分裂、惰性任选，还能在各有限分点层及阿贝尔域指定恒等或复共轭。无类数假设。

- [**R2119-one-ordinary-character-and-the-exact-pole-directions-with-hidden-inertia-kernel**](results/R2119-one-ordinary-character-and-the-exact-pole-directions-with-hidden-inertia-kernel.md) 已证明。h≥2 且满足两个加权主化条件时，所有实际源（允许浅极点）共用一个无极点的规范化角色。完整角色恰由逐极点方向修正；固定惯性后，余下的歧义由圆分层指定理想类的关系核精确给出。

- [**R2119-all-leading-divisor-tests-when-the-actual-class-number-is-prime-to-p**](results/R2119-all-leading-divisor-tests-when-the-actual-class-number-is-prime-to-p.md) 已证明。若 p 不除 h_K 且极点满足必要分裂，给定深度下通过全部首项赋值检验的域数恰为 ∏φ(p^{max(0,2h−s_q)})。每个相应惯性选择都能通过；整点情形整个两生成元单位呈示也在抽象域上自动成立。

- [**R2119-the-final-wild-layers-with-arbitrary-poles-and-an-exact-finite-count**](results/R2119-the-final-wild-layers-with-arbitrary-poles-and-an-exact-finite-count.md) 已证明。真极点在中间反圆分域全分裂。全深度 Miller 赋值给出模 p^h 的全支撑类群关系。固定前 h 层后，最后 h−1 层通过全部赋值条件的域数由射线类群和普通类群的有限线性问题精确给出，包含导子看不见的极点，且不重复计数。

- [**R2119-integral-reflection-and-two-specializations-of-the-same-minus-class-module**](results/R2119-integral-reflection-and-two-specializations-of-the-same-minus-class-module.md) 已证明。纯圆分子塔上，反射类群与负类群有任意 j≤h 的模 p^j 完美配对。对同一个负类群令 γ=1 和 γ=1+p，分别恢复底层实际类群与反射类群的相应截断。混合塔上的偏差全落在反圆分增广理想内。

- [**R2119-the-global-to-local-unit-quotient-is-free-on-the-entire-mixed-tower**](results/R2119-the-global-to-local-unit-quotient-is-free-on-the-entire-mixed-tower.md) 已证明。在圆分与反圆分合成的整个中间塔，普通单位的温和 ω 分量向唯一 p 位局部单位分裂单射，商是秩一自由群环，反射只反转反圆分方向。故全部中间域上都没有该分量的非零本地平凡单位根式。

- [**R2119-the-entire-mixed-class-module-and-its-mandatory-growth**](results/R2119-the-entire-mixed-class-module-and-its-mandatory-growth.md) 已证明。中间域的温和 ω 类群在全部子群上，取不变元与取余不变元都精确给出下层类群。设底层该分量 p 秩为 r，则整个类群分量有 r 阶方阵呈示，每个特征特化都恰需 r 个生成元，类数的 p 赋值至少 r(1+(p+1)(p^{h−1}−1)/(p−1))。

- [**R2119-two-explicit-ratios-present-the-whole-middle-unit-module**](results/R2119-two-explicit-ratios-present-the-whole-middle-unit-module.md) 已证明。在 K(μ_{p^h}) 与反圆分中间域的合成域，整个温和 ω 单位分量由同一个根式的两个比值生成，恰有一条群环关系。任意两层之间相应单位范数满射且理想类不主化。同样的上同调消失不能再容纳独立的第三条交换方向。

## 当前缺口和工作文件

对预先选定的有限素数做 Frobenius 插值，仍能让一个新的分母素数通过。要排除原点，需控制真正极点自身或把检验素数与原曲线联动。

把注意力移到真极点在本身的根式单位与 Tate 比值，另分析强制类群增长的反射奇偶。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
