# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：8b5d698ade1e66caa598bc8592d55a82ddfe6cca。

## 近期已证明

- [**R2119-a-closed-count-for-all-final-wild-layers-over-any-intermediate-field**](results/R2119-a-closed-count-for-all-final-wild-layers-over-any-intermediate-field.md) 已证明。仅固定前 h−1 层、h≥2 时，无需普通单位基点或类群假设。满支撑关系可先消掉整个圆分加权和，再取类群商。通过全部首项检验的域数等于三个显式指数因子乘一个有限域仿射空间比例，含理想类在中间域主化的情形。

- [**R2119-one-actual-tate-period-realizes-all-the-interpolated-local-characters**](results/R2119-one-actual-tate-period-realizes-all-the-interpolated-local-characters.md) 已证明。用同一个有理 J=1728−d(A/q^P)² 的真正 Tate 参数，在唯一极点同时实现所有指定 p 的局部匹配，含模 p² 对角的非分歧值及二挠符号域。仍可用另一处良约化让全部大于 37 的剩余像满射。

- [**R2119-reflection-parity-and-even-elementary-divisors-in-the-mixed-class-module**](results/R2119-reflection-parity-and-even-elementary-divisors-in-the-mixed-class-module.md) 已证明。混合类群的最小关系阵可取反射不变系数。纯反圆分特化的每一个初等因子赋值皆偶；混合时直到显式阈值前亦然。相应类数下界从 r(1+(p+1)(p^{h−1}−1)/(p−1)) 加强到 r(1+(p+2)(p^{h−1}−1)/(p−1))。

- [**R2119-one-shallow-prime-interpolates-all-projected-divisors-and-finite-local-data**](results/R2119-one-shallow-prime-interpolates-all-projected-divisors-and-finite-local-data.md) 已证明。任意有限组同一 K 的惰性 p，给定所有有限处相容单位及本地规范，可由同一个浅极点同时实现全部首层根式、指定射线余数及投影除子。分裂、惰性任选，还能在各有限分点层及阿贝尔域指定恒等或复共轭。无类数假设。

- [**R2119-one-ordinary-character-and-the-exact-pole-directions-with-hidden-inertia-kernel**](results/R2119-one-ordinary-character-and-the-exact-pole-directions-with-hidden-inertia-kernel.md) 已证明。h≥2 且满足两个加权主化条件时，所有实际源（允许浅极点）共用一个无极点的规范化角色。完整角色恰由逐极点方向修正；固定惯性后，余下的歧义由圆分层指定理想类的关系核精确给出。

- [**R2119-all-leading-divisor-tests-when-the-actual-class-number-is-prime-to-p**](results/R2119-all-leading-divisor-tests-when-the-actual-class-number-is-prime-to-p.md) 已证明。若 p 不除 h_K 且极点满足必要分裂，给定深度下通过全部首项赋值检验的域数恰为 ∏φ(p^{max(0,2h−s_q)})。每个相应惯性选择都能通过；整点情形整个两生成元单位呈示也在抽象域上自动成立。

- [**R2119-the-final-wild-layers-with-arbitrary-poles-and-an-exact-finite-count**](results/R2119-the-final-wild-layers-with-arbitrary-poles-and-an-exact-finite-count.md) 已证明。真极点在中间反圆分域全分裂。全深度 Miller 赋值给出模 p^h 的全支撑类群关系。固定前 h 层后，最后 h−1 层通过全部赋值条件的域数由射线类群和普通类群的有限线性问题精确给出，包含导子看不见的极点，且不重复计数。

- [**R2119-integral-reflection-and-two-specializations-of-the-same-minus-class-module**](results/R2119-integral-reflection-and-two-specializations-of-the-same-minus-class-module.md) 已证明。纯圆分子塔上，反射类群与负类群有任意 j≤h 的模 p^j 完美配对。对同一个负类群令 γ=1 和 γ=1+p，分别恢复底层实际类群与反射类群的相应截断。混合塔上的偏差全落在反圆分增广理想内。

## 当前缺口和工作文件

这给出最后 h 层的必要条件数目。首层的本地原始性可能全靠极点，须单独计算；全局问题还缺少对曲线自身单位的控制。

研究 p 分歧阿贝尔群中的反射挠元与原单位的调节子，固定实际而非抽象标记。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
