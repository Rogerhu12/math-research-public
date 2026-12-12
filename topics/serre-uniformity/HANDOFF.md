# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：959c1fbb7fac48ae77ab285368155ba3b0235f17。

## 近期已证明

- [**R2119-a-common-rank-one-eisenstein-factor-for-every-rational-source**](results/R2119-a-common-rank-one-eisenstein-factor-for-every-rational-source.md) 已证明。p≡9 mod16 时，每个实际点和所有奇类数惰性 CM 迹在同一预先指定的素级二次扭因子上均非挠，该因子在系数域上秩恰一。每个这样的素级二进 Eisenstein 提升都出现，四次型至多漏一个。一般 p≡1 mod8 至多损失 v₂(p−1)−2 个行列式长度。

- [**R2119-harmonic-truncation-for-every-local-type-at-every-true-pole**](results/R2119-harmonic-truncation-for-every-local-type-at-every-true-pole.md) 已证明。每个真极点 ℓ，无论归一深度 H 大小，原有理点 Hecke 轨道在每一种局部型中至少含 ≫min(p,√(pH)) 个相异本征形式，故有理秩 ≫min(p²,p^{3/2}√H)。用全部尖点的初段独立、两组共轭赋值均值和长度随 Hecke 乘子变化的截断。

- [**R2119-large-rational-hecke-rank-at-every-true-pole-of-depth-one-or-more**](results/R2119-large-rational-hecke-rank-at-every-true-pole-of-depth-one-or-more.md) 已证明。无条件覆盖全部非整实际 j。任一真极点即强制原有理 Hecke 秩 ≥ p exp((1/log2−o(1))(loglog p)²)，不要求深度增大；相对密度一的 p 上强制全部 (p−1)/2 阶主系列，秩 ≫ p²/loglog p。可任意指定约 log₂log p 个满素幂同时整除被检测阶。

- [**R2119-the-rational-hecke-spectrum-at-a-true-tate-pole**](results/R2119-the-rational-hecke-spectrum-at-a-true-tate-pole.md) 已证明。真极点 ℓ 的归一深度 H=−vℓ(j)/p 若满足 4H≥p−1，原有理点自由 Hecke 轨道已含原 Jacobian 全谱。另有适用任意深度的大阶主系列逐阶单位检验及除法层改进。有限表示投影的角向范数限制尖点首系数，Tate 盘首项检测非挠。

- [**R2119-the-entire-prime-to-p-hecke-orbit-of-a-good-lift-modulo-frobenius-norms**](results/R2119-the-entire-prime-to-p-hecke-orbit-of-a-good-lift-modulo-frobenius-norms.md) 已证明。每个有理超奇异顶点都由无穷多不同域的奇类数 CM 有理迹在模二 Frobenius 商中精确实现。良好 Z_p 提升时，每一固定精度上全体素于 p 的 Hecke 对应同时成立，并可沿逼近序列固定一批解析秩一形式在所有二次扭上非消失。

- [**R2119-odd-class-cm-points-approximate-every-good-supersingular-lift**](results/R2119-odd-class-cm-points-approximate-every-good-supersingular-lift.md) 已证明。每个 Z_p 上的良好超奇异提升，在任意 p 进精度都由无穷多不同域的奇类数 CM 提升逼近，所取奇异模数在 Q_p 中。模二 Frobenius 非标量时判别式为 −q，标量时为 −4q，q 素且 p 惰性。由 Lubin–Tate、反交换格和同源唯一固定点给出。

- [**R2119-prime-norm-in-any-unit-direction-anticommuting-with-frobenius**](results/R2119-prime-norm-in-any-unit-direction-anticommuting-with-frobenius.md) 已证明。对每条 F_p 上超奇异曲线，反交换 Frobenius 自同态格在任意指定的 p 进单位方向及任意精度内都有无穷多素数范数 q≡3 mod4，且 p 惰性于 Q(√−q)。可在模二同时指定 Frobenius 非标量时自同态为标量、标量时自同态非标量。

- [**R2119-odd-class-cm-traces-at-arbitrary-discriminant-in-the-frobenius-quotient**](results/R2119-odd-class-cm-traces-at-arbitrary-discriminant-in-the-frobenius-quotient.md) 已证明。固定 p 时任何奇类数惰性域的有理 CM 迹在模二 Frobenius 商中恰化为一个有理超奇异顶点，无判别式大小限制。p≡1 mod4 时每个这样的域同时非消失的解析秩一形式至少 h(−4p)/4−2 个，p≡3 mod4 且顶点非 1728 时亦有逐特征的二面体下界。

## 当前缺口和工作文件

有了统一非零系数，可比较同一秩一因子的局部比例。尚须证明非 CM 源与这些比例的整性、专化或高度不相容。

处理 p≡3 mod8 的四次型剩余重数，及任意真极点在全部大阶上的秩损失。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
