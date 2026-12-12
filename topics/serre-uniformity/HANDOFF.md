# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：487b59b4e428f33471cd84dc78ee592808451157。

## 近期已证明

- [**R2119-the-first-wild-field-of-an-integral-source-is-the-reflected-unit-line**](results/R2119-the-first-wild-field-of-an-integral-source-is-the-reflected-unit-line.md) 已证明。整 j 的首个反圆分 p 次域只由 (K,p) 决定，无须 p 不除 h_K。在 K(ζ_p) 上其根式恰为普通单位的 ω ε_K 直线，在 p 处必须非零。因而 h_K=o(p³) 时同一 (K,p) 所有整 j 合计 O(p³)，与 p 类秩无关。

- [**R2119-dyadic-interpolation-at-all-depths-by-ring-class-units**](results/R2119-dyadic-interpolation-at-all-depths-by-ring-class-units.md) 已证明。在二处三阶惯性盘，导子整除 2^m 的 2^m 个 CM 值决定 V(P) 模 2^{k+m}，故给出同一个单位指数的任意高精度余数。用三组二次域类数与单位即能再测第三项，含二阶项为偶的分支。

- [**R2119-the-conductor-four-cm-pair-and-the-second-dyadic-coefficient**](results/R2119-the-conductor-four-cm-pair-and-the-second-dyadic-coefficient.md) 已证明。p≡17 mod24 且 h(−4p) 被八整除时，判别式 −48 的一对 CM 值给出模单位在三阶惯性盘的二阶项奇偶性 ρ=(p−1)/8+[v₂(h(−4p))=3]。ρ 奇则 v₂(b_P)=k+1−v，偶则至少 k+2−v；由此排除部分整点距离并确定相应反射符号。

- [**R2119-the-rational-squareclass-of-the-unit-and-the-exact-dyadic-reflection-test**](results/R2119-the-rational-squareclass-of-the-unit-and-the-exact-dyadic-reflection-test.md) 已证明。二次模单位的有理平方类精确等于有理二挠覆盖乘相应尖点分歧字符。p≡17 mod24、二处三阶惯性、v₂(ε−1)=3 时，同一个单位指数满足 v₂(b_P)=k−3。所有反射分歧素数的共同符号因此由二进盘决定，恰在 v₂(j)=4 且 v₂(j−54000)=7 时反转。

- [**R2119-the-cubic-dyadic-disk-and-the-real-kummer-bit**](results/R2119-the-cubic-dyadic-disk-and-the-real-kummer-bit.md) 已证明。整点 p≡1 mod8、二处超奇异时，若射影惯性平凡则 v₂(j)≥15 且是三的倍数。三阶惯性时只余 4 或 ≥13 且三不整除，分别与判别式 −12、−3 的有理 CM 标记模四、模十六相等，并确定实 Kummer 位。

- [**R2119-a-simultaneous-unipotent-with-arbitrarily-deep-euler-divisibility-on-the-entire-lower-jacobian**](results/R2119-a-simultaneous-unipotent-with-arbitrarily-deep-euler-divisibility-on-the-entire-lower-jacobian.md) 已证明。对剩余像阶被 p 整除的一组不可约系统，可同步提升非平凡幺幂元，使下层整个 Jacobian 上 T_q−2 被预定 p 次幂整除。相应分裂素数的提升同时强制全部指定非零野投影的比例至少 ∏(1−1/Q_i)。不要求不同表示的高阶像独立。

- [**R2119-a-height-free-count-from-one-rotation-character-on-all-markings**](results/R2119-a-height-free-count-from-one-rotation-character-on-all-markings.md) 已证明。只固定实际旋转的一个可检出商，阶 d。原有理 j 的总数至多 (43/3)d p^{2n−1}(p−1)，同时计入任意高度、整点和所有分母。首个双倍层的纯 p 商在 h_K=o(p³)、无浅极点且 p 不除类数时唯一，故同一实际域合计 O(p³)；极点任意时温和层也给出不依赖分母的计数。

- [**R2119-simultaneous-inert-kummer-detection-beyond-the-full-lower-torsion-tower**](results/R2119-simultaneous-inert-kummer-detection-beyond-the-full-lower-torsion-tower.md) 已证明。每个在温和域上绝对不可约、行列式圆分且原迹 Kummer 类非零的二维剩余商，在加入整个低层 Jacobian 的全部 p 幂挠点和 H_p 后仍保留非零 Kummer 同态。指定惰性共轭后，两两不同至剩余共轭的 s 个系统同时检出的相对比例至少 (1−1/p)^s。

## 当前缺口和工作文件

首个域的选择已消去，真正的排除仍要使唯一单位线与实际迹不相容。高层有可能出现未分歧扭转，非整点还会增加极点处的单位因子。

在全部已达正规化子深度上用 Miller 单位取范数，并比较根式的圆分作用，另检验深极点理想能否主化。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
