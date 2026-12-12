# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：859da12250d6882c80b1a823d831bbc784eaa7ef。

## 近期已证明

- [**R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level**](results/R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md) 已证明。任意类数一实际商域 F 给出全部符号秩 ≪A log(2A)，A=1+log(10+V)/log(2P_F)。非立方且全部类数一层合占固定正幂就有 VT≫P^(2+b)。

- [**R2119-boundedly-many-actual-fields-from-one-large-gaussian-or-eisenstein-level**](results/R2119-boundedly-many-actual-fields-from-one-large-gaussian-or-eisenstein-level.md) 已证明。高斯或爱森斯坦子积 ≥(10+V)^κ 即迫使同曲线全部实际商域个数有界（可取并其余各素数），包含任意分母及立方情形。非立方且该子积 ≥P^κ 时无条件 VT≫P^(2+b)。

- [**R2119-a-uniform-short-split-sieve-for-the-actual-negative-signs**](results/R2119-a-uniform-short-split-sieve-for-the-actual-negative-signs.md) 已证明。短分裂范围内，任意 W 的各层同为负号的素数倒数和至多常数倍 loglog(3Y)(W/φ(W))²/W。对 W≥(loglog(3Y))² 一致趋零，含任意分母及立方情形。

- [**R2119-continuity-at-the-joint-octahedral-transition-for-bounded-sign-rank**](results/R2119-continuity-at-the-joint-octahedral-transition-for-bounded-sign-rank.md) 已证明。非立方、商域符号秩有界，若爱森斯坦或高斯子积占固定正幂，则无条件 VT≫P^(2+b)，无需限制 V 大小。恰两域且含爱森斯坦者无需子积占比。

- [**R2119-short-split-primes-correct-arbitrarily-many-rotation-signs**](results/R2119-short-split-primes-correct-arbitrarily-many-rotation-signs.md) 已证明。非立方且爱森斯坦子积 P_M≥P^κ，若四次分歧根基 V 的 1/2+ε 次幂小于常数倍 P_M^(1/6)，则 P²≪(10+VT)^(1−δ)(10+V)^(1/2+2ε)，不限制商域个数。

- [**R2119-common-support-with-every-small-inert-cm-trace-without-class-number-loss**](results/R2119-common-support-with-every-small-inert-cm-trace-without-class-number-loss.md) 已证明。任意有理来源与每一个惰性极大阶 CM 迹在总权至少 log(p−1)−log Y−o(log p) 的阶上逐标签共享 Y p^(−o(1)) 个单零系统，Y=p^(1/8)D^(−1/4)≥p^δ。短纯元同时计入所有理想类。

- [**R2119-finite-inert-trace-test-for-all-pure-lift-polynomials**](results/R2119-finite-inert-trace-test-for-all-pure-lift-polynomials.md) 已证明。任意 d≤p−1 的纯提升多项式的惰性 CM 迹组成显式半整数权尖点形式，判别式界为 ⌊(3+(2d+1)(p+1)²)/4⌋。真本征线只需基本判别式，给出形式 Shimura 像。

- [**R2119-two-pure-lines-exhaust-the-full-lift-eigenspace-in-the-generic-range**](results/R2119-two-pure-lines-exhaust-the-full-lift-eigenspace-in-the-generic-range.md) 已证明。以完备群代数中的双交换子和两个非零斜率排除高次真本征向量。正规化子中一般局部范围内的系统在全提升上恰有两条互换的纯线，每个符号各一维。

## 当前缺口和工作文件

首要剩余情形为全部类数一乘积只有 P 的任意小幂，特别是唯一异常素数给出变化的大类数域。

尝试用非主理想幂的真实迹或独立于类数一域的低导子正系数检验。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
