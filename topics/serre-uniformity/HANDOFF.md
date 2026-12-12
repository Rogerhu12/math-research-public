# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1d450044177007a30aa89a43dbc931817d2645cf。

## 近期已证明

- [**R2119-the-exact-reduction-image-of-the-rational-module-at-each-pole**](results/R2119-the-exact-reduction-image-of-the-rational-module-at-each-pole.md) 已证明。p≡1 mod8 时在任一真极点 r，整个局部化有理 Mordell–Weil 模约化像恰等于尖点上两个显式算子像所生成的群。不同真极点的完整约化映射经尖点域上的 Galois 平移完全相同。任意好素数处也给出实际约化必须满足的 Hecke 生成检验。

- [**R2119-the-full-localized-rational-mordell-weil-module-at-two**](results/R2119-the-full-localized-rational-mordell-weil-module-at-two.md) 已证明。任意 p≡1 mod8，模二 Eisenstein 局部化后所有有理除子减次数倍尖点的自由格由任一实际点或奇类数 CM 迹在整 Hecke 环上自由生成。次数零子格恰为次数理想 I=(A−2,Tℓ−1−ℓ)，含挠的整个有理 Mordell–Weil 模为二生成一关系，确定所有系数模 I 的值。

- [**R2119-all-rational-torsion-is-cuspidal-including-the-dyadic-part**](results/R2119-all-rational-torsion-is-cuspidal-including-the-dyadic-part.md) 已证明。对每个 p>73 证明 J_ns⁺(p)(Q) 的全部有理挠点均来自尖点，包括二主部，且群循环、阶等于 gcd(e/d,dθ′(1))。有理二挠在分量群的 Mazur 生成元核中，尖点余不变量反向控制同一生成元余核。

- [**R2119-no-missing-dyadic-eisenstein-lift-for-any-rational-source**](results/R2119-no-missing-dyadic-eisenstein-lift-for-any-rational-source.md) 已证明。任意 p≡1 mod8，每个实际有理点和每个奇类数惰性 CM 迹的自由 Hecke 轨道都含全部模二 Eisenstein 提升，二次扭和允许的高次主系列一个不漏。所有这些形式在每一这样的虚二次扭上同时非消失。尖点 Frobenius 恒等式完全去除挠损。

- [**R2119-parity-of-dyadic-lift-multiplicities-and-the-gross-factor**](results/R2119-parity-of-dyadic-lift-multiplicities-and-the-gross-factor.md) 已证明。p≡3 mod8 的素级模二 Hecke 局部几何长度为奇数当且仅当来自导子二类群核上非平凡的二面体特征。每个这样的系统恰有一个四次惯性自扭提升。由 T₂ 特征多项式零根重数给出实际点检测整个 Gross 因子的充分条件。

- [**R2119-a-common-rank-one-eisenstein-factor-for-every-rational-source**](results/R2119-a-common-rank-one-eisenstein-factor-for-every-rational-source.md) 已证明。p≡9 mod16 时，每个实际点和所有奇类数惰性 CM 迹在同一预先指定的素级二次扭因子上均非挠，该因子在系数域上秩恰一。每个这样的素级二进 Eisenstein 提升都出现，四次型至多漏一个。一般 p≡1 mod8 至多损失 v₂(p−1)−2 个行列式长度。

- [**R2119-harmonic-truncation-for-every-local-type-at-every-true-pole**](results/R2119-harmonic-truncation-for-every-local-type-at-every-true-pole.md) 已证明。每个真极点 ℓ，无论归一深度 H 大小，原有理点 Hecke 轨道在每一种局部型中至少含 ≫min(p,√(pH)) 个相异本征形式，故有理秩 ≫min(p²,p^{3/2}√H)。用全部尖点的初段独立、两组共轭赋值均值和长度随 Hecke 乘子变化的截断。

- [**R2119-large-rational-hecke-rank-at-every-true-pole-of-depth-one-or-more**](results/R2119-large-rational-hecke-rank-at-every-true-pole-of-depth-one-or-more.md) 已证明。无条件覆盖全部非整实际 j。任一真极点即强制原有理 Hecke 秩 ≥ p exp((1/log2−o(1))(loglog p)²)，不要求深度增大；相对密度一的 p 上强制全部 (p−1)/2 阶主系列，秩 ≫ p²/loglog p。可任意指定约 log₂log p 个满素幂同时整除被检测阶。

## 当前缺口和工作文件

需证明同时满足全部约化检验的实际非 CM 候选不存在。单个极点处的必要条件尚不能控制全部分母。

用 Kummer 理论检验上述条件能在两个剩余类上各排除哪些素数，并研究统一性。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
