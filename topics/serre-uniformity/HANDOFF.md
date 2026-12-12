# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：099c96b77020af01a5bed3eb90b5e9742e291195。

## 近期已证明

- [**R2119-a-finite-kummer-test-for-nonzero-wild-support-in-a-designated-residual-system**](results/R2119-a-finite-kummer-test-for-nonzero-wild-support-in-a-designated-residual-system.md) 已证明。浅极点 q 降层的 p 除点还有指定约化。分裂处由 (F−1)κ(F)、惰性处由 κ(F²) 非零可强制指定剩余系统上有非零野投影，即使相应 Euler 算子高度整除。用行列式奇偶拆开 Hecke 消去元，避免把交换分支的算子误作与野平移交换。

- [**R2119-two-possible-pole-depths-for-one-marking-and-simultaneous-rank-growth-otherwise**](results/R2119-two-possible-pole-depths-for-one-marking-and-simultaneous-rank-growth-otherwise.md) 已证明。固定实际旋转商、反射和一个 Tate 尖点后，只要有一个匹配的野权点空间为一维，该处极点阶至多两种，深极点至多一种。阈值为 (3/4+o(1))p²，不依赖局部对数大小。超过两种就强制每个匹配系统两方向至少各两维，且相应复乘野差为主除子。

- [**R2119-all-shallow-digits-and-single-valued-recovery-at-the-middle-pair**](results/R2119-all-shallow-digits-and-single-valued-recovery-at-the-middle-pair.md) 已证明。实际浅极点的每一对相反首位 a,p−a 都满足整 Hecke 恒等式，强制 T_a 作用后的负向系数被 q^{e−1−2⌊ae/p⌋} 整除。偶 e 时全部半数方向同时受限。中间对只差一位，若相应首项赋值小于 e−k_a，则由 CM 数据唯一恢复整个局部 Tate 参数，包括 e=1。

- [**R2119-unconditional-integral-hecke-transport-of-the-two-opposite-shallow-jets**](results/R2119-unconditional-integral-hecke-transport-of-the-two-opposite-shallow-jets.md) 已证明。任一实际浅极点 q，写极点阶 pe、d 为 e 的最小正模 p 余数。满标记 CM 迹的第 p−d 方向除以相应分歧因子后，在整个整微分格上被 q^{e−1−2⌊e/p⌋} 整除。零投影与秩一投影同时成立，不损失 Hecke 同余指数。e≥2 时无条件得到一个指定纯极部，唯一边界有 Cartier 修正。

- [**R2119-ramified-cm-lifts-in-both-gaussian-orientations-and-the-common-unit-residue**](results/R2119-ramified-cm-lifts-in-both-gaussian-orientations-and-the-common-unit-residue.md) 已证明。反射素数 r 的两种 i 稳定标记分别由判别式 −r、−4r 的主类提升。每个碰撞把同一个单位指数 a 限定到显式离散对数，含不能除去类数的情形。p≡1 mod8 时有 h_f a≡c_{r,f} mod4，p≡5 mod8 时有模二式且导子二须修正定标。

- [**R2119-all-tame-principal-parts-of-the-wild-difference-at-a-shallow-pole**](results/R2119-all-tame-principal-parts-of-the-wild-difference-at-a-shallow-pole.md) 已证明。在每个浅极点 q，高层野差为主除子会给出 p−1 个指定极部的函数；第 j 个在各父点有纯 j(q−χ_K(q))/p 阶极部，系数保留野方向。模 q 全部检验等价于在分歧整数环模 q 上平凡，特征零有收敛级数的充要判据。含 q=2p−1 和惰性父点相交。

- [**R2119-a-class-number-formula-for-the-unit-of-the-actual-maximal-order-trace**](results/R2119-a-class-number-formula-for-the-unit-of-the-actual-maximal-order-trace.md) 已证明。p≡1 mod4 的二次模单位在每个惰性最大阶迹上的指数由 h(p)h(−pd) 与定标项精确给出，尤其适用于实际符号域。单个点相对平均值的偏差为全局单位，各实对数由部分理想 ζ 和给出。p≡1 mod8 时定标函数本身是范数一函数的平方。

- [**R2119-the-exact-rank-of-gaussian-unit-values-and-one-exponent-at-all-contacts**](results/R2119-the-exact-rank-of-gaussian-unit-values-and-one-exponent-at-all-contacts.md) 已证明。每个 p≡1 mod4，二次特征模单位在 1728 的 e 个 i 稳定标记处，模 Q(√p) 的乘法秩精确为 e−1。最后的二次权由高斯两条轴上的判别式商检出。所有整点碰撞必须满足同一个单位指数；任意两个不相容的余数均可由正密度反射素数集强制。任意标记也有统一的排除。

## 当前缺口和工作文件

需在实际浅极点上检出一个非零向量，或从所有系统上的零向量恢复更强的整体限制。高层野对数约束仍然保留。

研究任意深度整个低层扭点域上的 Kummer 独立性，并在检出单一权后控制全部局部候选。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
