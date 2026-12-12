# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4b156ecf84ba4cec2b979a693bd5dec6cbe963fe。

## 近期已证明

- [**R2119-the-rational-squareclass-of-the-unit-and-the-exact-dyadic-reflection-test**](results/R2119-the-rational-squareclass-of-the-unit-and-the-exact-dyadic-reflection-test.md) 已证明。二次模单位的有理平方类精确等于有理二挠覆盖乘相应尖点分歧字符。p≡17 mod24、二处三阶惯性、v₂(ε−1)=3 时，同一个单位指数满足 v₂(b_P)=k−3。所有反射分歧素数的共同符号因此由二进盘决定，恰在 v₂(j)=4 且 v₂(j−54000)=7 时反转。

- [**R2119-the-cubic-dyadic-disk-and-the-real-kummer-bit**](results/R2119-the-cubic-dyadic-disk-and-the-real-kummer-bit.md) 已证明。整点 p≡1 mod8、二处超奇异时，若射影惯性平凡则 v₂(j)≥15 且是三的倍数。三阶惯性时只余 4 或 ≥13 且三不整除，分别与判别式 −12、−3 的有理 CM 标记模四、模十六相等，并确定实 Kummer 位。

- [**R2119-a-simultaneous-unipotent-with-arbitrarily-deep-euler-divisibility-on-the-entire-lower-jacobian**](results/R2119-a-simultaneous-unipotent-with-arbitrarily-deep-euler-divisibility-on-the-entire-lower-jacobian.md) 已证明。对剩余像阶被 p 整除的一组不可约系统，可同步提升非平凡幺幂元，使下层整个 Jacobian 上 T_q−2 被预定 p 次幂整除。相应分裂素数的提升同时强制全部指定非零野投影的比例至少 ∏(1−1/Q_i)。不要求不同表示的高阶像独立。

- [**R2119-a-height-free-count-from-one-rotation-character-on-all-markings**](results/R2119-a-height-free-count-from-one-rotation-character-on-all-markings.md) 已证明。只固定实际旋转的一个可检出商，阶 d。原有理 j 的总数至多 (43/3)d p^{2n−1}(p−1)，同时计入任意高度、整点和所有分母。首个双倍层的纯 p 商在 h_K=o(p³)、无浅极点且 p 不除类数时唯一，故同一实际域合计 O(p³)；极点任意时温和层也给出不依赖分母的计数。

- [**R2119-simultaneous-inert-kummer-detection-beyond-the-full-lower-torsion-tower**](results/R2119-simultaneous-inert-kummer-detection-beyond-the-full-lower-torsion-tower.md) 已证明。每个在温和域上绝对不可约、行列式圆分且原迹 Kummer 类非零的二维剩余商，在加入整个低层 Jacobian 的全部 p 幂挠点和 H_p 后仍保留非零 Kummer 同态。指定惰性共轭后，两两不同至剩余共轭的 s 个系统同时检出的相对比例至少 (1−1/p)^s。

- [**R2119-a-finite-kummer-test-for-nonzero-wild-support-in-a-designated-residual-system**](results/R2119-a-finite-kummer-test-for-nonzero-wild-support-in-a-designated-residual-system.md) 已证明。浅极点 q 降层的 p 除点还有指定约化。分裂处由 (F−1)κ(F)、惰性处由 κ(F²) 非零可强制指定剩余系统上有非零野投影，即使相应 Euler 算子高度整除。用行列式奇偶拆开 Hecke 消去元，避免把交换分支的算子误作与野平移交换。

- [**R2119-two-possible-pole-depths-for-one-marking-and-simultaneous-rank-growth-otherwise**](results/R2119-two-possible-pole-depths-for-one-marking-and-simultaneous-rank-growth-otherwise.md) 已证明。固定实际旋转商、反射和一个 Tate 尖点后，只要有一个匹配的野权点空间为一维，该处极点阶至多两种，深极点至多一种。阈值为 (3/4+o(1))p²，不依赖局部对数大小。超过两种就强制每个匹配系统两方向至少各两维，且相应复乘野差为主除子。

- [**R2119-all-shallow-digits-and-single-valued-recovery-at-the-middle-pair**](results/R2119-all-shallow-digits-and-single-valued-recovery-at-the-middle-pair.md) 已证明。实际浅极点的每一对相反首位 a,p−a 都满足整 Hecke 恒等式，强制 T_a 作用后的负向系数被 q^{e−1−2⌊ae/p⌋} 整除。偶 e 时全部半数方向同时受限。中间对只差一位，若相应首项赋值小于 e−k_a，则由 CM 数据唯一恢复整个局部 Tate 参数，包括 e=1。

## 当前缺口和工作文件

基本单位在二处更深时需确定模单位的第二项。一次符号等价于已有八次检验，真正的新限制还包括高阶单位比较。

用导子四的两个 CM 值和类数测量二进二阶项，再把该盘与各反射素数的高阶离散对数联立。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
