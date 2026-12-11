# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：47d1ef3df285de6eeddc35a8390715f191226faa。

## 近期已证明

- **R2119-all-split-conductor-p-cm-values-are-global-norms-for-p-one-mod-four**（已证明）：[完整证明](results/R2119-all-split-conductor-p-cm-values-are-global-norms-for-p-one-mod-four.md)。完整处理 p≡1 mod4、p 在 F 裂时所有基本 CM 域的 KF 范数，含高斯例外。三处由 Legendre 深度恰三及奇次下降消去，二处用互反律，另证明高斯中心值平方类为 −p。

- **R2119-all-p-divisible-cm-discriminants-and-their-exact-constant-norm-symbol**（已证明）：[完整证明](results/R2119-all-p-divisible-cm-discriminants-and-their-exact-constant-norm-symbol.md)。用任意循环复合度的对角线和二分点定向，一次给出 p≡3 mod4 时全部 p|Δ 的类多项式范数符号。除 Δ=−p^(2a+1) 外 KF 符号全零，该例精确等于 (−1,−pD_K)，清分母时另保留 h(Δ)(B,D_KD_F)。

- **R2119-binary-orientations-remove-the-gaussian-exception-and-every-higher-p-conductor**（已证明）：[完整证明](results/R2119-binary-orientations-remove-the-gaussian-exception-and-every-higher-p-conductor.md)。以 γ₃ 的奇度同源运输证明高斯例外也为实际 p 线二次域的范数。于是 p≡3 mod4 时每一虚二次序的全部 p 次导子层都不产生独立 KF 二次障碍，p 裂和惰皆包含。又分别证明 −H_{−p}(J)、H_{−4p}(J) 的精确范数。

- **R2119-the-conductor-p-cm-value-is-always-a-double-norm-for-p-three-mod-four**（已证明）：[完整证明](results/R2119-the-conductor-p-cm-value-is-always-a-double-norm-for-p-three-mod-four.md)。当 p≡3 mod4 且 p 在任意虚二次 F 分裂，导子 p 的类多项式值同时是两个指定实二次域的全局范数，继而是 KF 的全局范数。证明涵盖全部坏素、无穷处和 CM 根碰撞。故先前奇偶限制在此分支的所有局部符号已自动相消。

- **R2119-ramified-cm-torsion-gives-exact-parity-and-the-1728-square-is-forced**（已证明）：[完整证明](results/R2119-ramified-cm-torsion-gives-exact-parity-and-the-1728-square-is-forced.md)。对导子含 p 的 CM 类多项式，所有好素处 χ_F≠χ_K 的因子必须有偶赋值，类根碰撞不影响此结论。若 p 在 F 分裂，p 处类多项式值为单位。另证明 H_{Dp²}(1728) 总为整数平方，解释在 K 分歧处用 Elkies 负值思路为何不能直接产生矛盾。

- **R2119-a-low-degree-unit-equation-hierarchy-with-negligible-field-discriminant**（已证明）：[完整证明](results/R2119-a-low-degree-unit-equation-hierarchy-with-negligible-field-discriminant.md)。任意无界反例列在次数 1、2、3、4、6 的实际小分点域上分别强迫单位方程根基/高度≤5/6、2/3、1/2、1/3、o(1)，各域的归一判别式对数亦为 o(高度)。完整推导两个 X₀ 参数及统一误差，不假设域固定。

- **R2119-a-scalar-or-simultaneously-inert-dichotomy-for-the-full-mass-of-each-cm-polynomial**（已证明）：[完整证明](results/R2119-a-scalar-or-simultaneously-inert-dichotomy-for-the-full-mass-of-each-cm-polynomial.md)。除 O_Δ(ηH) 的对数质量外，每个固定 CM 类多项式的素因子只能同时惰于实际 K 与 CM 域，或模 p Frobenius 为标量且 q 由导子乘 p 的主范数型表示。惰性支的标记和 q 另满足同一有限域范数关系。可对任意固定有限批不同 CM 序同时要求素数和相对位置分离。

- **R2119-every-fixed-cm-class-polynomial-forces-many-primes-and-distinct-torsion-positions**（已证明）：[完整证明](results/R2119-every-fixed-cm-class-polynomial-forces-many-primes-and-distinct-torsion-positions.md)。对任一固定虚二次序 Δ，B^h H_Δ(J) 的对数大小为 hH+O_Δ(ηH)。每个素数及每个指定的实际 G 共轭类至多贡献 O_Δ(ηH)，即使没有惯性限制。可同时选出 ≫_Δ1/η 个素数和互异的模 p 复乘标架位置。含 2、p 及无穷处。

## 当前缺口和工作文件

这些二次范数在全部实际有理点上恒成立，不能单独排除原点。函数域 Brauer 类是否恒零仍另需证明。

继续实际 B1 的确定 Rédei 分解及其四次覆盖，不把局部评价零误写为函数域恒零。

类数 2、3、4 已排除，类数一和至少五未全清。尚须排除任意单层非分裂正规化子。见 [open.md](open.md)、[GAPS.md](GAPS.md) 和 [results.md](results.md)。终端离线，以远端 git 稀疏检出逐条推送。
