# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：b0ab8738a86ec84ed0b0f9d7b2e83bd797990621。

## 近期已证明

- **R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch**（已证明）：[完整证明](results/R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch.md)。在所有变化的实际二分点域上，Legendre 两参数同时为 p 次幂时有 log⁺|J|≪(1+H/p)log p。原分母除 O(H/p+1) 的质量外都在二分点域无歧、与 Cartan 同号且深度为 2p 倍数的素数上，故这些素数承载 (1−O(log p/p))H，并排除大 p 的整 j 零 Kummer 支。

- **R2119-the-full-ternary-marking-fixes-the-trace-kummer-class**（已证明）：[完整证明](results/R2119-the-full-ternary-marking-fixes-the-trace-kummer-class.md)。实际 B1 半迹在 C_dp 的完整二下降类恰为 (d,λ)。Hesse 的 V₄ 标记逐个交换两个平方类，故设想的非平凡 Rédei 分解只能是平凡分解。给出该固定类仅凭已有局部条件就处处可解的完整证明。

- **R2119-an-actual-half-hecke-trace-forces-a-specified-eisenstein-quartic**（已证明）：[完整证明](results/R2119-an-actual-half-hecke-trace-forces-a-specified-eisenstein-quartic.md)。对实际 B1 且 p≡5 mod12，从定向 level-six 曲线的 T_p=0 和真正的半个 p 线轨道，构造 C_{dp}(Q) 上第一二下降类恰为 d 的点，因而指定四次方程有有理点。保留同一个原 d 和完整 Galois 下降。

- **R2119-all-split-conductor-p-cm-values-are-global-norms-for-p-one-mod-four**（已证明）：[完整证明](results/R2119-all-split-conductor-p-cm-values-are-global-norms-for-p-one-mod-four.md)。完整处理 p≡1 mod4、p 在 F 裂时所有基本 CM 域的 KF 范数，含高斯例外。三处由 Legendre 深度恰三及奇次下降消去，二处用互反律，另证明高斯中心值平方类为 −p。

- **R2119-all-p-divisible-cm-discriminants-and-their-exact-constant-norm-symbol**（已证明）：[完整证明](results/R2119-all-p-divisible-cm-discriminants-and-their-exact-constant-norm-symbol.md)。用任意循环复合度的对角线和二分点定向，一次给出 p≡3 mod4 时全部 p|Δ 的类多项式范数符号。除 Δ=−p^(2a+1) 外 KF 符号全零，该例精确等于 (−1,−pD_K)，清分母时另保留 h(Δ)(B,D_KD_F)。

- **R2119-binary-orientations-remove-the-gaussian-exception-and-every-higher-p-conductor**（已证明）：[完整证明](results/R2119-binary-orientations-remove-the-gaussian-exception-and-every-higher-p-conductor.md)。以 γ₃ 的奇度同源运输证明高斯例外也为实际 p 线二次域的范数。于是 p≡3 mod4 时每一虚二次序的全部 p 次导子层都不产生独立 KF 二次障碍，p 裂和惰皆包含。又分别证明 −H_{−p}(J)、H_{−4p}(J) 的精确范数。

- **R2119-the-conductor-p-cm-value-is-always-a-double-norm-for-p-three-mod-four**（已证明）：[完整证明](results/R2119-the-conductor-p-cm-value-is-always-a-double-norm-for-p-three-mod-four.md)。当 p≡3 mod4 且 p 在任意虚二次 F 分裂，导子 p 的类多项式值同时是两个指定实二次域的全局范数，继而是 KF 的全局范数。证明涵盖全部坏素、无穷处和 CM 根碰撞。故先前奇偶限制在此分支的所有局部符号已自动相消。

- **R2119-ramified-cm-torsion-gives-exact-parity-and-the-1728-square-is-forced**（已证明）：[完整证明](results/R2119-ramified-cm-torsion-gives-exact-parity-and-the-1728-square-is-forced.md)。对导子含 p 的 CM 类多项式，所有好素处 χ_F≠χ_K 的因子必须有偶赋值，类根碰撞不影响此结论。若 p 在 F 分裂，p 处类多项式值为单位。另证明 H_{Dp²}(1728) 总为整数平方，解释在 K 分歧处用 Elkies 负值思路为何不能直接产生矛盾。

## 当前缺口和工作文件

零 Kummer 支仍允许任意大的非主相位分母，非零标准 Kummer 支也尚未全清。这里没有把局部可解性或指定 Eisenstein 正秩误当成矛盾。

继续保留同一个实际点，比较其 Eisenstein 分量和 CM Heegner 来源，并研究 B2 的指定二下降与三下降同时成立的条件。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
