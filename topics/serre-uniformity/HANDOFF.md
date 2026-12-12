# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：63ecb77d53a044c59cfba64f617e2b00e1c6d3ea。

## 近期已证明

- [**R2119-harmonic-truncation-for-every-local-type-at-every-true-pole**](results/R2119-harmonic-truncation-for-every-local-type-at-every-true-pole.md) 已证明。每个真极点 ℓ，无论归一深度 H 大小，原有理点 Hecke 轨道在每一种局部型中至少含 ≫min(p,√(pH)) 个相异本征形式，故有理秩 ≫min(p²,p^{3/2}√H)。用全部尖点的初段独立、两组共轭赋值均值和长度随 Hecke 乘子变化的截断。

- [**R2119-large-rational-hecke-rank-at-every-true-pole-of-depth-one-or-more**](results/R2119-large-rational-hecke-rank-at-every-true-pole-of-depth-one-or-more.md) 已证明。无条件覆盖全部非整实际 j。任一真极点即强制原有理 Hecke 秩 ≥ p exp((1/log2−o(1))(loglog p)²)，不要求深度增大；相对密度一的 p 上强制全部 (p−1)/2 阶主系列，秩 ≫ p²/loglog p。可任意指定约 log₂log p 个满素幂同时整除被检测阶。

- [**R2119-the-rational-hecke-spectrum-at-a-true-tate-pole**](results/R2119-the-rational-hecke-spectrum-at-a-true-tate-pole.md) 已证明。真极点 ℓ 的归一深度 H=−vℓ(j)/p 若满足 4H≥p−1，原有理点自由 Hecke 轨道已含原 Jacobian 全谱。另有适用任意深度的大阶主系列逐阶单位检验及除法层改进。有限表示投影的角向范数限制尖点首系数，Tate 盘首项检测非挠。

- [**R2119-the-entire-prime-to-p-hecke-orbit-of-a-good-lift-modulo-frobenius-norms**](results/R2119-the-entire-prime-to-p-hecke-orbit-of-a-good-lift-modulo-frobenius-norms.md) 已证明。每个有理超奇异顶点都由无穷多不同域的奇类数 CM 有理迹在模二 Frobenius 商中精确实现。良好 Z_p 提升时，每一固定精度上全体素于 p 的 Hecke 对应同时成立，并可沿逼近序列固定一批解析秩一形式在所有二次扭上非消失。

- [**R2119-odd-class-cm-points-approximate-every-good-supersingular-lift**](results/R2119-odd-class-cm-points-approximate-every-good-supersingular-lift.md) 已证明。每个 Z_p 上的良好超奇异提升，在任意 p 进精度都由无穷多不同域的奇类数 CM 提升逼近，所取奇异模数在 Q_p 中。模二 Frobenius 非标量时判别式为 −q，标量时为 −4q，q 素且 p 惰性。由 Lubin–Tate、反交换格和同源唯一固定点给出。

- [**R2119-prime-norm-in-any-unit-direction-anticommuting-with-frobenius**](results/R2119-prime-norm-in-any-unit-direction-anticommuting-with-frobenius.md) 已证明。对每条 F_p 上超奇异曲线，反交换 Frobenius 自同态格在任意指定的 p 进单位方向及任意精度内都有无穷多素数范数 q≡3 mod4，且 p 惰性于 Q(√−q)。可在模二同时指定 Frobenius 非标量时自同态为标量、标量时自同态非标量。

- [**R2119-odd-class-cm-traces-at-arbitrary-discriminant-in-the-frobenius-quotient**](results/R2119-odd-class-cm-traces-at-arbitrary-discriminant-in-the-frobenius-quotient.md) 已证明。固定 p 时任何奇类数惰性域的有理 CM 迹在模二 Frobenius 商中恰化为一个有理超奇异顶点，无判别式大小限制。p≡1 mod4 时每个这样的域同时非消失的解析秩一形式至少 h(−4p)/4−2 个，p≡3 mod4 且顶点非 1728 时亦有逐特征的二面体下界。

- [**R2119-the-exact-dihedral-characters-detected-by-the-gaussian-cm-orbit**](results/R2119-the-exact-dihedral-characters-detected-by-the-gaussian-cm-orbit.md) 已证明。p≡3 mod8 时有理高斯 CM 迹在每个来自导子二类群核上非平凡的二面体剩余系统上均有解析秩一提升，共 h(−p) 个；p≡7 mod8 时由二上素理想类的阶给出 (1−O(1/log p))·2^{v₂(p+1)−2}h(−p)/2 个相异提升。

## 当前缺口和工作文件

大秩在主系列和超尖点各型都成立，但尚缺与其矛盾的有理点或系数约束；所有型各有部分投影不等同于每个指定因子均出现。

对比强制的每型秩与预先指定的有理秩一支撑，考察浅极点的首系数与高阶消失能否同时发生。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
