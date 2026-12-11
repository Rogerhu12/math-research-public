# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：7cb21ddade72afcdf54029cd0e3ec37f095636f5。

## 近期已证明

- [**R2119-exact-rank-and-saturation-for-all-exceptional-prime-vertices-at-a-fixed-distance**](results/R2119-exact-rank-and-saturation-for-all-exceptional-prime-vertices-at-a-fixed-distance.md) 已证明。在 p 处二次扭后良好时，所有实际 p^m 同源顶点、全部 p 标记和 r^(l−1)≥p^10 的末边空间同时达到特征零秩上界。固定 m 的整个生成格 p 饱和，每个 W_l 重数恰为 (p+1)φ(p^m)。不同 m 的有理秩可相加。

- [**R2119-the-missing-differential-term-in-the-higher-tame-characters-of-the-exceptional-tower**](results/R2119-the-missing-differential-term-in-the-higher-tame-characters-of-the-exceptional-tower.md) 已证明。在 p^m 同源层给出其余驯性分量产生满长度野惯性块的深度判据。最低次取差项消失时，显式一致化元的次项恰好补足，得到精确跃点 B_m−j。另处理 m≥2 的临界跃点和取迹核。

- [**R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime**](results/R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md) 已证明。在 p 处二次扭后良好时，对每个 m≥1 的原 p^m 同源层和所有 r 深度 j≤N，同时检出至少两条长度 φ(p^m) 的野惯性块。所得实际点在联合射影域上给出秩至少 2φ(p^m)((r+1)r^(N−1)−1) 的 p 饱和格。

- [**R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height**](results/R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height.md) 已证明。复三次二分点域只有一个二进位时，除绝对有限多个整 J，原二挠单位只能是正基本单位的一、二、三或四次幂。给出所有非本原行的显式参数。二惰性时仅余一次或 J=−256b³ 的三次行。

- [**R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking**](results/R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking.md) 已证明。基本型分裂商的指定环域斜率若不被 2 整除，模二表示必从 Q(√−2) 的导子 p 射线特征诱导。p≡11,17 模 24 时斜率必偶。斜率为单位还强制范数三的剩余特征非平凡。

- [**R2119-a-laurent-coefficient-bound-for-inert-directions-independent-of-the-level**](results/R2119-a-laurent-coefficient-bound-for-inert-directions-independent-of-the-level.md) 已证明。未分歧三次圆盘的计数可只依赖环域对数导数在 v₂u=1 处的最小系数赋值 h。给出绝对公式。h<2 时每支至多五个。斜率非单位且首个正 Laurent 系数为单位时三支合计至多五个，斜率赋值不超过一时合计至多两个。

- [**R2119-ramified-binary-directions-on-the-canonical-order-three-annulus**](results/R2119-ramified-binary-directions-on-the-canonical-order-three-annulus.md) 已证明。三次全分歧且由特殊纤维三阶群指定标记的圆盘上，若环域斜率是单位，固定对数方向在全部深度合计至多留下四个参数。方向不等于 2 模 8 时至多两个。给出 CM 环面单位首位的独立检验。

- [**R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test**](results/R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test.md) 已证明。原点满足 v₂J=8 时，在分裂环面商上给出三条共轭分支统一的对数方向检验。固定商及方向后，每支至多 4(p−1)(p−3)+4 个参数。环域斜率为单位时三支合计至多三个，首项比在 F₄ 外时至多一个。

## 当前缺口和工作文件

这说明原点确能在增长的域上产生所有预期分量。末层零迹仍妨碍回到原始层。尚须处理 p 处真正加性约化及从这些格导出全局矛盾。

检验各层最高次差分能否在固定底域同时下降，结合此前射线类群限制研究层间的必然关系。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
