# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：947093d0c088c7d0ef2e983d59398c68fecdb5ca。

## 近期已证明

- [**R2119-inert-bad-primes-and-binary-words-of-supersingular-paths**](results/R2119-inert-bad-primes-and-binary-words-of-supersingular-paths.md) 已证明。导子二顶点处，所有惰性且 3 或 5 模 8 的实际坏素 q 均满足 q≥2|A_a|+1，A_a 由严格类群的共同核给出。三、五两处均强制忠实性。

- [**R2119-two-local-ramification-tables-for-the-critical-ternary-rotation-field**](results/R2119-two-local-ramification-tables-for-the-critical-ternary-rotation-field.md) 已证明。临界且立方三旋转判别式多项式时，仅余两张分歧表。小指数时 r,s 均在 F 惰性且 两素数的指数和一，大指数时均为 7 模 12、在 F 分歧且等尺度。其余层积均为次幂量。

- [**R2119-level-rigidity-for-the-odd-ternary-identity-and-mixed-parity-exclusion**](results/R2119-level-rigidity-for-the-odd-ternary-identity-and-mixed-parity-exclusion.md) 已证明。奇三旋转恒等式强制 J 整且全部层积 P/(rs) 为次幂量，s≡1 mod4 时 P/r=r^{o(1)}，故混合奇偶在退化序列中三旋转判别式必超多项式。

- [**R2119-height-from-any-ramified-product-of-the-original-binary-ternary-and-outer-characters**](results/R2119-height-from-any-ramified-product-of-the-original-binary-ternary-and-outer-characters.md) 已证明。任意异常素集合积 n 上，二挠号、可用的三处实号和外号任意乘积若在所选素有分歧且剥后导子 D 在近二次范围，则 J 整且 h(J)≪ n^{1+ε} min(n,D)。

- [**R2119-many-simple-central-zeros-for-every-negative-sign-type**](results/R2119-many-simple-central-zeros-for-every-negative-sign-type.md) 已证明。同一近二次导子范围任取负号指定型，精确解析秩一的不同复系统数也至少常数乘 max(1,n^{1−ε}/D)。

- [**R2119-near-linear-multiplicity-for-every-regular-type-with-bounded-twist**](results/R2119-near-linear-multiplicity-for-every-regular-type-with-bounded-twist.md) 已证明。任意平方自由 n=MR 指定全部正则局部型，正号且 D 在近二次范围时中心非零不同复系统数至少 max(1,n^{1−ε}/D) 乘常数。

- [**R2119-a-quantitative-regular-cuspidal-line-at-any-specified-cusp**](results/R2119-a-quantitative-regular-cuspidal-line-at-any-specified-cusp.md) 已证明。任意指定原始频率、任一正规化子外号，存在正则尖型使复重叠平方至少 c/s，允许行列式扭。

- [**R2119-primitive-angular-points-are-all-elliptic-subvarieties-of-the-marked-quotient**](results/R2119-primitive-angular-points-are-all-elliptic-subvarieties-of-the-marked-quotient.md) 已证明。固定 p-图的本原五元解逐一对应主极化商上全部度 g 的椭圆子曲线，微分条件自动，正交互补恰好等权配对。

## 当前缺口和工作文件

需在不计算每个严格类群的情况下刻画共同核，并限制惰性坏素。

用 X₀(16) 的二单位相对指标把严格类群的检验转到 p 上的二次符号。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。断线时双域下界、分歧迹及二进深盘定理已远程快进提交，恢复后已同步。
