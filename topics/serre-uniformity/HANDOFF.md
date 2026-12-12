# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6961456b6a154e0c0e216b68ff1bfb4afc922c62。

## 近期已证明

- [**R2119-the-quadratic-unit-logarithm-and-the-common-cubic-disk-rule**](results/R2119-the-quadratic-unit-logarithm-and-the-common-cubic-disk-rule.md) 已证明。对所有 p≡1 mod8，h(p)log₂(η_p)/√p≡h(−4p)−(p−1) mod16。故二处三阶惯性且 v₂(ε−1)≤4 时统一有 v₂(b_P)=k−3，原来分开的导子二与四两种判据合一。

- [**R2119-depth-weighted-reflected-ideal-classes-at-every-true-pole**](results/R2119-depth-weighted-reflected-ideal-classes-at-every-true-pole.md) 已证明。在 K(ζ_p) 的 ω ε_K 理想类分量，每个真极点 r 给出按 p^{u_r} 加权的类，u_r=v_p(−v_r(j))−1。所有加权类必须有系数全为单位的关系。精确计算相应根式空间维数；足够深的极点即使位置、数目都未知，也不增大首层域及原点计数。

- [**R2119-the-ordinary-unit-line-through-the-entire-attained-cartan-depth**](results/R2119-the-ordinary-unit-line-through-the-entire-attained-cartan-depth.md) 已证明。若整点实际达到正规化子深度 h，则前 h 个反圆分 p 主层逐层只由 (K,p) 决定。各层 K(μ_{p^n}) 的指定单位格在圆分群环上自由秩一，与本地单位格同构。证明在范数前先在子群上精确除以 p^{n−1}，再算整格行列式。

- [**R2119-exact-dyadic-logarithms-at-every-gaussian-reflection**](results/R2119-exact-dyadic-logarithms-at-every-gaussian-reflection.md) 已证明。固定 H′ 及任意阿贝尔条件，r≡−1 mod 2^t 的任一反射定向给同一个单位指数的余数精确均匀分布；已有二次符号后每多一位仍均分。固定二进盘给出的指数时，分裂型的全部 i 稳定标记也至多有 (p−1)/2^{t+1} 比例通过。

- [**R2119-the-first-wild-field-of-an-integral-source-is-the-reflected-unit-line**](results/R2119-the-first-wild-field-of-an-integral-source-is-the-reflected-unit-line.md) 已证明。整 j 的首个反圆分 p 次域只由 (K,p) 决定，无须 p 不除 h_K。在 K(ζ_p) 上其根式恰为普通单位的 ω ε_K 直线，在 p 处必须非零。因而 h_K=o(p³) 时同一 (K,p) 所有整 j 合计 O(p³)，与 p 类秩无关。

- [**R2119-dyadic-interpolation-at-all-depths-by-ring-class-units**](results/R2119-dyadic-interpolation-at-all-depths-by-ring-class-units.md) 已证明。在二处三阶惯性盘，导子整除 2^m 的 2^m 个 CM 值决定 V(P) 模 2^{k+m}，故给出同一个单位指数的任意高精度余数。用三组二次域类数与单位即能再测第三项，含二阶项为偶的分支。

- [**R2119-the-conductor-four-cm-pair-and-the-second-dyadic-coefficient**](results/R2119-the-conductor-four-cm-pair-and-the-second-dyadic-coefficient.md) 已证明。p≡17 mod24 且 h(−4p) 被八整除时，判别式 −48 的一对 CM 值给出模单位在三阶惯性盘的二阶项奇偶性 ρ=(p−1)/8+[v₂(h(−4p))=3]。ρ 奇则 v₂(b_P)=k+1−v，偶则至少 k+2−v；由此排除部分整点距离并确定相应反射符号。

- [**R2119-the-rational-squareclass-of-the-unit-and-the-exact-dyadic-reflection-test**](results/R2119-the-rational-squareclass-of-the-unit-and-the-exact-dyadic-reflection-test.md) 已证明。二次模单位的有理平方类精确等于有理二挠覆盖乘相应尖点分歧字符。p≡17 mod24、二处三阶惯性、v₂(ε−1)=3 时，同一个单位指数满足 v₂(b_P)=k−3。所有反射分歧素数的共同符号因此由二进盘决定，恰在 v₂(j)=4 且 v₂(j−54000)=7 时反转。

## 当前缺口和工作文件

更深的基本单位仍要用高阶插值。同一指数在反射与分裂两处给出严格余数，但尚未强制实际的素因子违反。

继续在高层处理非整点反射理想的整格，核对剩余野层的未分歧扭转能否满足全部单位条件。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
