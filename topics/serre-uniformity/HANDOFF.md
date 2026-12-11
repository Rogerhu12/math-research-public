# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：a981bd7bc85a180bb7a211b873dd20ae7270f9e6。

## 近期已证明

- [**R2119-a-fixed-quadratic-cm-logarithm-reads-the-first-regular-coefficient-on-the-binary-annulus**](results/R2119-a-fixed-quadratic-cm-logarithm-reads-the-first-regular-coefficient-on-the-binary-annulus.md) 已证明。j=54000 的一对共轭 CM 标记在 Q(√3) 上给出反不变点。其对数除以 2√3 后模四恰为 m+2A，亦等于中心的一阶系数模四。固定二次点与每个非零二挠标准检测共享一个基本商，二次域上重数恰一。

- [**R2119-simultaneous-nonprimitive-slopes-for-the-full-frobenius-fixed-locus**](results/R2119-simultaneous-nonprimitive-slopes-for-the-full-frobenius-fixed-locus.md) 已证明。对 log p>10^7 的实际基本型分裂 Eisenstein 商，所有被二进 Frobenius 固定的非分裂标记，在同一批系数二进位上的斜率均非单位。这批位点按次数加权至少占 0.006。第三 Hecke 系数平方在指定迹域上相对次数至少千时比例超过 0.10。

- [**R2119-a-positive-proportion-of-nonprimitive-dyadic-slopes-on-every-large-fundamental-eisenstein-factor**](results/R2119-a-positive-proportion-of-nonprimitive-dyadic-slopes-on-every-large-fundamental-eisenstein-factor.md) 已证明。对 log p>3·10^12 的每个实际基本型分裂 Eisenstein 商，按局部次数加权的二进环域斜率截断赋值均值至少 10^−7。证明将所有二进位的第三 Hecke 系数同余，与实共轭界和指定 p 位的剩余值联合比较。

- [**R2119-exact-rank-and-saturation-for-all-exceptional-prime-vertices-at-a-fixed-distance**](results/R2119-exact-rank-and-saturation-for-all-exceptional-prime-vertices-at-a-fixed-distance.md) 已证明。在 p 处二次扭后良好时，所有实际 p^m 同源顶点、全部 p 标记和 r^(l−1)≥p^10 的末边空间同时达到特征零秩上界。固定 m 的整个生成格 p 饱和，每个 W_l 重数恰为 (p+1)φ(p^m)。不同 m 的有理秩可相加。

- [**R2119-the-missing-differential-term-in-the-higher-tame-characters-of-the-exceptional-tower**](results/R2119-the-missing-differential-term-in-the-higher-tame-characters-of-the-exceptional-tower.md) 已证明。在 p^m 同源层给出其余驯性分量产生满长度野惯性块的深度判据。最低次取差项消失时，显式一致化元的次项恰好补足，得到精确跃点 B_m−j。另处理 m≥2 的临界跃点和取迹核。

- [**R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime**](results/R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md) 已证明。在 p 处二次扭后良好时，对每个 m≥1 的原 p^m 同源层和所有 r 深度 j≤N，同时检出至少两条长度 φ(p^m) 的野惯性块。所得实际点在联合射影域上给出秩至少 2φ(p^m)((r+1)r^(N−1)−1) 的 p 饱和格。

- [**R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height**](results/R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height.md) 已证明。复三次二分点域只有一个二进位时，除绝对有限多个整 J，原二挠单位只能是正基本单位的一、二、三或四次幂。给出所有非本原行的显式参数。二惰性时仅余一次或 J=−256b³ 的三次行。

- [**R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking**](results/R2119-even-annulus-slopes-and-a-residual-dihedral-exception-at-the-distinguished-binary-marking.md) 已证明。基本型分裂商的指定环域斜率若不被 2 整除，模二表示必从 Q(√−2) 的导子 p 射线特征诱导。p≡11,17 模 24 时斜率必偶。斜率为单位还强制范数三的剩余特征非平凡。

## 当前缺口和工作文件

固定实二次点与变化三次标准点位于不同 Galois 型。共同商本身尚不提供两个对数之间的比例，三组同时检测也仍未解决。

继续沿 CM 二次下降以及同一基本单位的三次行检验原点条件。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
