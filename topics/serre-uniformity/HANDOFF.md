# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1fad690f5ba85fd3f0524c55834c655ef33dec05。

## 近期已证明

- [**R2119-the-first-lift-trace-kernel-vanishes-at-both-elliptic-invariants**](results/R2119-the-first-lift-trace-kernel-vanishes-at-both-elliptic-invariants.md) 已证明。若第一提升 U_f 的惰性 CM 迹全零，则 f/H 及其来源的所有好 Hecke 平移在 0 与 1728 均为零，无论在该素数是普通还是超奇异。

- [**R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level**](results/R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md) 已证明。任意类数一实际商域 F 给出全部符号秩 ≪A log(2A)，A=1+log(10+V)/log(2P_F)。非立方且全部类数一层合占固定正幂就有 VT≫P^(2+b)。

- [**R2119-boundedly-many-actual-fields-from-one-large-gaussian-or-eisenstein-level**](results/R2119-boundedly-many-actual-fields-from-one-large-gaussian-or-eisenstein-level.md) 已证明。高斯或爱森斯坦子积 ≥(10+V)^κ 即迫使同曲线全部实际商域个数有界（可取并其余各素数），包含任意分母及立方情形。非立方且该子积 ≥P^κ 时无条件 VT≫P^(2+b)。

- [**R2119-a-uniform-short-split-sieve-for-the-actual-negative-signs**](results/R2119-a-uniform-short-split-sieve-for-the-actual-negative-signs.md) 已证明。短分裂范围内，任意 W 的各层同为负号的素数倒数和至多常数倍 loglog(3Y)(W/φ(W))²/W。对 W≥(loglog(3Y))² 一致趋零，含任意分母及立方情形。

- [**R2119-continuity-at-the-joint-octahedral-transition-for-bounded-sign-rank**](results/R2119-continuity-at-the-joint-octahedral-transition-for-bounded-sign-rank.md) 已证明。非立方、商域符号秩有界，若爱森斯坦或高斯子积占固定正幂，则无条件 VT≫P^(2+b)，无需限制 V 大小。恰两域且含爱森斯坦者无需子积占比。

- [**R2119-short-split-primes-correct-arbitrarily-many-rotation-signs**](results/R2119-short-split-primes-correct-arbitrarily-many-rotation-signs.md) 已证明。非立方且爱森斯坦子积 P_M≥P^κ，若四次分歧根基 V 的 1/2+ε 次幂小于常数倍 P_M^(1/6)，则 P²≪(10+VT)^(1−δ)(10+V)^(1/2+2ε)，不限制商域个数。

- [**R2119-common-support-with-every-small-inert-cm-trace-without-class-number-loss**](results/R2119-common-support-with-every-small-inert-cm-trace-without-class-number-loss.md) 已证明。任意有理来源与每一个惰性极大阶 CM 迹在总权至少 log(p−1)−log Y−o(log p) 的阶上逐标签共享 Y p^(−o(1)) 个单零系统，Y=p^(1/8)D^(−1/4)≥p^δ。短纯元同时计入所有理想类。

- [**R2119-finite-inert-trace-test-for-all-pure-lift-polynomials**](results/R2119-finite-inert-trace-test-for-all-pure-lift-polynomials.md) 已证明。任意 d≤p−1 的纯提升多项式的惰性 CM 迹组成显式半整数权尖点形式，判别式界为 ⌊(3+(2d+1)(p+1)²)/4⌋。真本征线只需基本判别式，给出形式 Shimura 像。

## 当前缺口和工作文件

这只限制了有理函数分子的两个零点，仍可能有正维核。

对投影后的一般次数算子沿模曲线取留数，考察普通 CM 点处的闭合同源。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
