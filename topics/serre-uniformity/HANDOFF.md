# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：acdc56b67f676d63999c5e3fc2dc0ac9123356d0。

## 近期已证明

- [**R2119-ramified-cm-lifts-in-both-gaussian-orientations-and-the-common-unit-residue**](results/R2119-ramified-cm-lifts-in-both-gaussian-orientations-and-the-common-unit-residue.md) 已证明。反射素数 r 的两种 i 稳定标记分别由判别式 −r、−4r 的主类提升。每个碰撞把同一个单位指数 a 限定到显式离散对数，含不能除去类数的情形。p≡1 mod8 时有 h_f a≡c_{r,f} mod4，p≡5 mod8 时有模二式且导子二须修正定标。

- [**R2119-all-tame-principal-parts-of-the-wild-difference-at-a-shallow-pole**](results/R2119-all-tame-principal-parts-of-the-wild-difference-at-a-shallow-pole.md) 已证明。在每个浅极点 q，高层野差为主除子会给出 p−1 个指定极部的函数；第 j 个在各父点有纯 j(q−χ_K(q))/p 阶极部，系数保留野方向。模 q 全部检验等价于在分歧整数环模 q 上平凡，特征零有收敛级数的充要判据。含 q=2p−1 和惰性父点相交。

- [**R2119-a-class-number-formula-for-the-unit-of-the-actual-maximal-order-trace**](results/R2119-a-class-number-formula-for-the-unit-of-the-actual-maximal-order-trace.md) 已证明。p≡1 mod4 的二次模单位在每个惰性最大阶迹上的指数由 h(p)h(−pd) 与定标项精确给出，尤其适用于实际符号域。单个点相对平均值的偏差为全局单位，各实对数由部分理想 ζ 和给出。p≡1 mod8 时定标函数本身是范数一函数的平方。

- [**R2119-the-exact-rank-of-gaussian-unit-values-and-one-exponent-at-all-contacts**](results/R2119-the-exact-rank-of-gaussian-unit-values-and-one-exponent-at-all-contacts.md) 已证明。每个 p≡1 mod4，二次特征模单位在 1728 的 e 个 i 稳定标记处，模 Q(√p) 的乘法秩精确为 e−1。最后的二次权由高斯两条轴上的判别式商检出。所有整点碰撞必须满足同一个单位指数；任意两个不相容的余数均可由正密度反射素数集强制。任意标记也有统一的排除。

- [**R2119-all-dyadic-depths-at-actual-gaussian-collisions**](results/R2119-all-dyadic-depths-at-actual-gaussian-collisions.md) 已证明。p≡1 mod8 时，整点在 1728 上的 i 稳定标记碰撞通过前 k−1 层检验后，第 k 层仍有正密度的严格新排除，允许事先指定有限阿贝尔完全分裂。对固定附加域，在相应单位根式分裂素数中可通过比例为 O_p,L(2^{−k})。

- [**R2119-arbitrary-division-at-one-shallow-prime-with-the-required-wild-field**](results/R2119-arbitrary-division-at-one-shallow-prime-with-the-required-wild-field.md) 已证明。固定实际温和商后，对分裂与惰性两型各有正密度的单个浅导子使满标记迹被任意预定 p 次幂整除。若 p 不除类数，还能同时实现指定 p 处野特征与该浅处分歧的二面体扩张。故仅用低层整除及这些域条件不能去掉浅极点。

- [**R2119-a-full-level-division-test-with-the-actual-shallow-euler-factors**](results/R2119-a-full-level-division-test-with-the-actual-shallow-euler-factors.md) 已证明。首个双倍层的野投影全消失，强制原层满标记迹扣尖点后在实际温和域上可被 p 整除。浅极点恰给出算子 T_q−1−χ_K(q)，没有未知的类群平移。推到原正规化子，整 j 时得到最大阶复乘迹在有理点群上的整除性。

- [**R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps**](results/R2119-the-vanishing-of-the-last-wild-torsion-class-by-inertia-at-the-cusps.md) 已证明。在首个双倍层 p²、h_K>1、任意浅极点导子下，野差 (σ−1)D 的类只要是挠点就精确为零。用补偿复乘基变换后的惯性在全部尖点上传递，迫使这条类下降，再排除下一层的两个可能剩余特征。故 t<gonality 即有野支撑。

## 当前缺口和工作文件

局部对数条件还需实际强制不相容。另一方面浅极点的每一野方向已有精确极部，可和实际极点处的分离级数联立。

把零投影与秩一投影统一为整 Hecke 算子，检测分歧处野迹的必要消失。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
