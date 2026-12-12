# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：bc382fa42a8bec1dad194657ff020a2ebf75880c。

## 近期已证明

- [**R2119-a-simultaneous-unipotent-with-arbitrarily-deep-euler-divisibility-on-the-entire-lower-jacobian**](results/R2119-a-simultaneous-unipotent-with-arbitrarily-deep-euler-divisibility-on-the-entire-lower-jacobian.md) 已证明。对剩余像阶被 p 整除的一组不可约系统，可同步提升非平凡幺幂元，使下层整个 Jacobian 上 T_q−2 被预定 p 次幂整除。相应分裂素数的提升同时强制全部指定非零野投影的比例至少 ∏(1−1/Q_i)。不要求不同表示的高阶像独立。

- [**R2119-a-height-free-count-from-one-rotation-character-on-all-markings**](results/R2119-a-height-free-count-from-one-rotation-character-on-all-markings.md) 已证明。只固定实际旋转的一个可检出商，阶 d。原有理 j 的总数至多 (43/3)d p^{2n−1}(p−1)，同时计入任意高度、整点和所有分母。首个双倍层的纯 p 商在 h_K=o(p³)、无浅极点且 p 不除类数时唯一，故同一实际域合计 O(p³)；极点任意时温和层也给出不依赖分母的计数。

- [**R2119-simultaneous-inert-kummer-detection-beyond-the-full-lower-torsion-tower**](results/R2119-simultaneous-inert-kummer-detection-beyond-the-full-lower-torsion-tower.md) 已证明。每个在温和域上绝对不可约、行列式圆分且原迹 Kummer 类非零的二维剩余商，在加入整个低层 Jacobian 的全部 p 幂挠点和 H_p 后仍保留非零 Kummer 同态。指定惰性共轭后，两两不同至剩余共轭的 s 个系统同时检出的相对比例至少 (1−1/p)^s。

- [**R2119-a-finite-kummer-test-for-nonzero-wild-support-in-a-designated-residual-system**](results/R2119-a-finite-kummer-test-for-nonzero-wild-support-in-a-designated-residual-system.md) 已证明。浅极点 q 降层的 p 除点还有指定约化。分裂处由 (F−1)κ(F)、惰性处由 κ(F²) 非零可强制指定剩余系统上有非零野投影，即使相应 Euler 算子高度整除。用行列式奇偶拆开 Hecke 消去元，避免把交换分支的算子误作与野平移交换。

- [**R2119-two-possible-pole-depths-for-one-marking-and-simultaneous-rank-growth-otherwise**](results/R2119-two-possible-pole-depths-for-one-marking-and-simultaneous-rank-growth-otherwise.md) 已证明。固定实际旋转商、反射和一个 Tate 尖点后，只要有一个匹配的野权点空间为一维，该处极点阶至多两种，深极点至多一种。阈值为 (3/4+o(1))p²，不依赖局部对数大小。超过两种就强制每个匹配系统两方向至少各两维，且相应复乘野差为主除子。

- [**R2119-all-shallow-digits-and-single-valued-recovery-at-the-middle-pair**](results/R2119-all-shallow-digits-and-single-valued-recovery-at-the-middle-pair.md) 已证明。实际浅极点的每一对相反首位 a,p−a 都满足整 Hecke 恒等式，强制 T_a 作用后的负向系数被 q^{e−1−2⌊ae/p⌋} 整除。偶 e 时全部半数方向同时受限。中间对只差一位，若相应首项赋值小于 e−k_a，则由 CM 数据唯一恢复整个局部 Tate 参数，包括 e=1。

- [**R2119-unconditional-integral-hecke-transport-of-the-two-opposite-shallow-jets**](results/R2119-unconditional-integral-hecke-transport-of-the-two-opposite-shallow-jets.md) 已证明。任一实际浅极点 q，写极点阶 pe、d 为 e 的最小正模 p 余数。满标记 CM 迹的第 p−d 方向除以相应分歧因子后，在整个整微分格上被 q^{e−1−2⌊e/p⌋} 整除。零投影与秩一投影同时成立，不损失 Hecke 同余指数。e≥2 时无条件得到一个指定纯极部，唯一边界有 Cartier 修正。

- [**R2119-ramified-cm-lifts-in-both-gaussian-orientations-and-the-common-unit-residue**](results/R2119-ramified-cm-lifts-in-both-gaussian-orientations-and-the-common-unit-residue.md) 已证明。反射素数 r 的两种 i 稳定标记分别由判别式 −r、−4r 的主类提升。每个碰撞把同一个单位指数 a 限定到显式离散对数，含不能除去类数的情形。p≡1 mod8 时有 h_f a≡c_{r,f} mod4，p≡5 mod8 时有模二式且导子二须修正定标。

## 当前缺口和工作文件

这仍是哪些 Frobenius 条件可迫使野支撑。须让它在实际曲线的极点中出现，或直接用实际点的乘法信息。

比较环类域与实际二倍层的 Kummer 根式，并检验整点时的单位和类群。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
