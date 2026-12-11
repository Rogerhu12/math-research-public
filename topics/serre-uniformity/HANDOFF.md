# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1014f43e216565fbaee8125b677a7733745adfd6。

## 近期已证明

- [**R2119-the-nonzero-coarse-descent-branch-is-empty-on-the-pure-cubic-unit-line**](results/R2119-the-nonzero-coarse-descent-branch-is-empty-on-the-pure-cubic-unit-line.md) 已证明。整 B2 的 J=6912c³(1−c³) 线上，若 9 整除 p+1，则 k 必为零。显式计算源点减去三挠点后的二次 π 下降，并用接触处的局部立方条件同时消去有理三次特征的各分量。

- [**R2119-a-fixed-quadratic-cm-logarithm-reads-the-first-regular-coefficient-on-the-binary-annulus**](results/R2119-a-fixed-quadratic-cm-logarithm-reads-the-first-regular-coefficient-on-the-binary-annulus.md) 已证明。j=54000 的一对共轭 CM 标记在 Q(√3) 上给出反不变点。其对数除以 2√3 后模四恰为 m+2A，亦等于中心的一阶系数模四。固定二次点与每个非零二挠标准检测共享一个基本商，二次域上重数恰一。

- [**R2119-simultaneous-nonprimitive-slopes-for-the-full-frobenius-fixed-locus**](results/R2119-simultaneous-nonprimitive-slopes-for-the-full-frobenius-fixed-locus.md) 已证明。对 log p>10^7 的实际基本型分裂 Eisenstein 商，所有被二进 Frobenius 固定的非分裂标记，在同一批系数二进位上的斜率均非单位。这批位点按次数加权至少占 0.006。第三 Hecke 系数平方在指定迹域上相对次数至少千时比例超过 0.10。

- [**R2119-a-positive-proportion-of-nonprimitive-dyadic-slopes-on-every-large-fundamental-eisenstein-factor**](results/R2119-a-positive-proportion-of-nonprimitive-dyadic-slopes-on-every-large-fundamental-eisenstein-factor.md) 已证明。对 log p>3·10^12 的每个实际基本型分裂 Eisenstein 商，按局部次数加权的二进环域斜率截断赋值均值至少 10^−7。证明将所有二进位的第三 Hecke 系数同余，与实共轭界和指定 p 位的剩余值联合比较。

- [**R2119-exact-rank-and-saturation-for-all-exceptional-prime-vertices-at-a-fixed-distance**](results/R2119-exact-rank-and-saturation-for-all-exceptional-prime-vertices-at-a-fixed-distance.md) 已证明。在 p 处二次扭后良好时，所有实际 p^m 同源顶点、全部 p 标记和 r^(l−1)≥p^10 的末边空间同时达到特征零秩上界。固定 m 的整个生成格 p 饱和，每个 W_l 重数恰为 (p+1)φ(p^m)。不同 m 的有理秩可相加。

- [**R2119-the-missing-differential-term-in-the-higher-tame-characters-of-the-exceptional-tower**](results/R2119-the-missing-differential-term-in-the-higher-tame-characters-of-the-exceptional-tower.md) 已证明。在 p^m 同源层给出其余驯性分量产生满长度野惯性块的深度判据。最低次取差项消失时，显式一致化元的次项恰好补足，得到精确跃点 B_m−j。另处理 m≥2 的临界跃点和取迹核。

- [**R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime**](results/R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md) 已证明。在 p 处二次扭后良好时，对每个 m≥1 的原 p^m 同源层和所有 r 深度 j≤N，同时检出至少两条长度 φ(p^m) 的野惯性块。所得实际点在联合射影域上给出秩至少 2φ(p^m)((r+1)r^(N−1)−1) 的 p 饱和格。

- [**R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height**](results/R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height.md) 已证明。复三次二分点域只有一个二进位时，除绝对有限多个整 J，原二挠单位只能是正基本单位的一、二、三或四次幂。给出所有非本原行的显式参数。二惰性时仅余一次或 J=−256b³ 的三次行。

## 当前缺口和工作文件

这排除了该整参数线上的非零粗下降分支。没有排除零分支、浅层及其他单位参数行。

对零分支继续比较两个有理扭曲上实际点的三除障碍及接触处的额外限制。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
