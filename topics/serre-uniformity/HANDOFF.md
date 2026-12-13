# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：ef9724529af165f51972ada53628f624486c5ed0。

## 近期已证明

- [**R2119-testing-the-whole-plus-space-gives-exactly-the-ramified-shimura-obstruction**](results/R2119-testing-the-whole-plus-space-gives-exactly-the-ramified-shimura-obstruction.md) 已证明。全部权 p−1/2 的 tame plus 测试精确等价于权 p/2 的分歧 Shimura 测试。证明两权均可提升、U_p 互换，额外整权导数分量的留数和自动消失

- [**R2119-a-small-normalized-quadratic-residue-supplies-split-primes-immediately-past-the-square-root**](results/R2119-a-small-normalized-quadratic-residue-supplies-split-primes-immediately-past-the-square-root.md) 已证明。任意负基本判别式，L(1,χ) 相对截断欧拉积足够小时，√D·D^ε 至 D 的每个二倍区间有满指数分裂素数。实际增强乘积超过 D^(1/4+δ) 则比值有正下界，L(1,χ)≫1/log D

- [**R2119-a-dyadic-obstruction-from-sums-over-half-the-lines**](results/R2119-a-dyadic-obstruction-from-sums-over-half-the-lines.md) 已证明。p≡7 mod 8，二次扭后在 2 好超奇异，p 处非高斯且 Frobenius 在二挠标量，则 H(⁴√−p) 模二上素理想的类群二秩至少 2h/3−h/ord(𝔭₂)。用两半线集，不需模四 CM 接触

- [**R2119-a-ramified-shimura-coefficient-obstruction-for-the-inert-first-lift-kernel**](results/R2119-a-ramified-shimura-coefficient-obstruction-for-the-inert-first-lift-kernel.md) 已证明。惰性一阶核与判别式 p* 的 Shimura 像在超奇异自对偶配对下正交。每个剩余系统维数至多对应 Shimura 核维数，存在该系统的非零正空间本征向量满足 b_p=0

- [**R2119-common-ramification-needed-to-lower-the-real-quadratic-conductor**](results/R2119-common-ramification-needed-to-lower-the-real-quadratic-conductor.md) 已证明。双实际域的乘积导子 D 与共同分歧 M 满足 log_U D+C log M loglog U/log² U≥8√e−o(1)。允许短负素数在指数 a 以下完全任意，Vinogradov 指数只损 O(a)。

- [**R2119-full-scalar-depth-and-counting-small-ordinary-frobenius-fields**](results/R2119-full-scalar-depth-and-counting-small-ordinary-frobenius-fields.md) 已证明。任意多域与任意大判别式，普通模型真迹 a 和判别式分解 −Db² 在外陪集与非惰性旋转处分担完整层数。全部 D≤Z 且所收层积≥U 的素数计数≪3^ω(P) X√Z/U。

- [**R2119-split-trace-zero-sparsity-beyond-every-fixed-power-of-the-attained-level**](results/R2119-split-trace-zero-sparsity-beyond-every-fixed-power-of-the-attained-level.md) 已证明。单个或同域多层 N 在 log D≤(2a−ε) log X log N/loglog N 时，X^a 至 X^b 的分裂真零迹素数倒数和节省对数幂。判别式可超过任意固定幂。

- [**R2119-ordinary-primes-with-a-prescribed-moving-frobenius-field**](results/R2119-ordinary-primes-with-a-prescribed-moving-frobenius-field.md) 已证明。实际 Cartan 层增长且判别式为多项式时，普通素数具有任一指定不同 Frobenius 域的倒数质量趋零，层≥Y^δ 时有幂节省，可同时排除小判别式域。含潜在好与 K 惰支。

## 当前缺口和工作文件

扩大到同层同支持的全部互补权形式没有新条件

需改用带额外结构的迹或求分歧 Shimura 像在各局部 Hecke 环上的大小

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。断线时双域下界、分歧迹及二进深盘定理已远程快进提交，恢复后已同步。
