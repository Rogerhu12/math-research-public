# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：648bac7cee8cd271b36100274414392b05c8fd39。

## 近期已证明

- [**R2119-unconditional-integral-hecke-transport-of-the-two-opposite-shallow-jets**](results/R2119-unconditional-integral-hecke-transport-of-the-two-opposite-shallow-jets.md) 已证明。任一实际浅极点 q，写极点阶 pe、d 为 e 的最小正模 p 余数。满标记 CM 迹的第 p−d 方向除以相应分歧因子后，在整个整微分格上被 q^{e−1−2⌊e/p⌋} 整除。零投影与秩一投影同时成立，不损失 Hecke 同余指数。e≥2 时无条件得到一个指定纯极部，唯一边界有 Cartier 修正。

- [**R2119-ramified-cm-lifts-in-both-gaussian-orientations-and-the-common-unit-residue**](results/R2119-ramified-cm-lifts-in-both-gaussian-orientations-and-the-common-unit-residue.md) 已证明。反射素数 r 的两种 i 稳定标记分别由判别式 −r、−4r 的主类提升。每个碰撞把同一个单位指数 a 限定到显式离散对数，含不能除去类数的情形。p≡1 mod8 时有 h_f a≡c_{r,f} mod4，p≡5 mod8 时有模二式且导子二须修正定标。

- [**R2119-all-tame-principal-parts-of-the-wild-difference-at-a-shallow-pole**](results/R2119-all-tame-principal-parts-of-the-wild-difference-at-a-shallow-pole.md) 已证明。在每个浅极点 q，高层野差为主除子会给出 p−1 个指定极部的函数；第 j 个在各父点有纯 j(q−χ_K(q))/p 阶极部，系数保留野方向。模 q 全部检验等价于在分歧整数环模 q 上平凡，特征零有收敛级数的充要判据。含 q=2p−1 和惰性父点相交。

- [**R2119-a-class-number-formula-for-the-unit-of-the-actual-maximal-order-trace**](results/R2119-a-class-number-formula-for-the-unit-of-the-actual-maximal-order-trace.md) 已证明。p≡1 mod4 的二次模单位在每个惰性最大阶迹上的指数由 h(p)h(−pd) 与定标项精确给出，尤其适用于实际符号域。单个点相对平均值的偏差为全局单位，各实对数由部分理想 ζ 和给出。p≡1 mod8 时定标函数本身是范数一函数的平方。

- [**R2119-the-exact-rank-of-gaussian-unit-values-and-one-exponent-at-all-contacts**](results/R2119-the-exact-rank-of-gaussian-unit-values-and-one-exponent-at-all-contacts.md) 已证明。每个 p≡1 mod4，二次特征模单位在 1728 的 e 个 i 稳定标记处，模 Q(√p) 的乘法秩精确为 e−1。最后的二次权由高斯两条轴上的判别式商检出。所有整点碰撞必须满足同一个单位指数；任意两个不相容的余数均可由正密度反射素数集强制。任意标记也有统一的排除。

- [**R2119-all-dyadic-depths-at-actual-gaussian-collisions**](results/R2119-all-dyadic-depths-at-actual-gaussian-collisions.md) 已证明。p≡1 mod8 时，整点在 1728 上的 i 稳定标记碰撞通过前 k−1 层检验后，第 k 层仍有正密度的严格新排除，允许事先指定有限阿贝尔完全分裂。对固定附加域，在相应单位根式分裂素数中可通过比例为 O_p,L(2^{−k})。

- [**R2119-arbitrary-division-at-one-shallow-prime-with-the-required-wild-field**](results/R2119-arbitrary-division-at-one-shallow-prime-with-the-required-wild-field.md) 已证明。固定实际温和商后，对分裂与惰性两型各有正密度的单个浅导子使满标记迹被任意预定 p 次幂整除。若 p 不除类数，还能同时实现指定 p 处野特征与该浅处分歧的二面体扩张。故仅用低层整除及这些域条件不能去掉浅极点。

- [**R2119-a-full-level-division-test-with-the-actual-shallow-euler-factors**](results/R2119-a-full-level-division-test-with-the-actual-shallow-euler-factors.md) 已证明。首个双倍层的野投影全消失，强制原层满标记迹扣尖点后在实际温和域上可被 p 整除。浅极点恰给出算子 T_q−1−χ_K(q)，没有未知的类群平移。推到原正规化子，整 j 时得到最大阶复乘迹在有理点群上的整除性。

## 当前缺口和工作文件

指定极部是否为主仍须判别。e=1 时两方向不强制单独消失，但在整个整格上必须由同一个 Hecke 算子和一个局部单位相联。

把 e=1 的两项首系数写成可在剩余域直接计算的条件，并研究更多首位进展。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
