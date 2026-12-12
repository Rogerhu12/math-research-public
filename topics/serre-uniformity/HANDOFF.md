# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：eac68259098d82098ff59d2c67e926f9f42a9110。

## 近期已证明

- [**R2119-short-split-primes-correct-arbitrarily-many-rotation-signs**](results/R2119-short-split-primes-correct-arbitrarily-many-rotation-signs.md) 已证明。非立方且爱森斯坦子积 P_M≥P^κ，若四次分歧根基 V 的 1/2+ε 次幂小于常数倍 P_M^(1/6)，则 P²≪(10+VT)^(1−δ)(10+V)^(1/2+2ε)，不限制商域个数。

- [**R2119-common-support-with-every-small-inert-cm-trace-without-class-number-loss**](results/R2119-common-support-with-every-small-inert-cm-trace-without-class-number-loss.md) 已证明。任意有理来源与每一个惰性极大阶 CM 迹在总权至少 log(p−1)−log Y−o(log p) 的阶上逐标签共享 Y p^(−o(1)) 个单零系统，Y=p^(1/8)D^(−1/4)≥p^δ。短纯元同时计入所有理想类。

- [**R2119-finite-inert-trace-test-for-all-pure-lift-polynomials**](results/R2119-finite-inert-trace-test-for-all-pure-lift-polynomials.md) 已证明。任意 d≤p−1 的纯提升多项式的惰性 CM 迹组成显式半整数权尖点形式，判别式界为 ⌊(3+(2d+1)(p+1)²)/4⌋。真本征线只需基本判别式，给出形式 Shimura 像。

- [**R2119-two-pure-lines-exhaust-the-full-lift-eigenspace-in-the-generic-range**](results/R2119-two-pure-lines-exhaust-the-full-lift-eigenspace-in-the-generic-range.md) 已证明。以完备群代数中的双交换子和两个非零斜率排除高次真本征向量。正规化子中一般局部范围内的系统在全提升上恰有两条互换的纯线，每个符号各一维。

- [**R2119-improved-common-support-by-homogeneous-interpolation**](results/R2119-improved-common-support-by-homogeneous-interpolation.md) 已证明。齐次行列式和对偶格将任意两有理点的共同特征系下界提升到 p^(1/16−ε)，保留逐惯性标签及全体阶的加权结论。

- [**R2119-all-normalizer-system-coincidences-and-the-two-possible-lift-degrees**](results/R2119-all-normalizer-system-coincidences-and-the-two-possible-lift-degrees.md) 已证明。刻画正规化子全部权标的同系可能和纯本征线的最小次数。Hu–Wang 范围内全提升的真本征向量仅余两种次数，每个 Frobenius 符号维数至多二。

- [**R2119-common-hecke-support-for-every-pair-of-rational-sources-at-every-large-prime**](results/R2119-common-hecke-support-for-every-pair-of-rational-sources-at-every-large-prime.md) 已证明。任意两个原有理点在每个充分大 p 共有至少 p^{1/40−ε} 个特征零系统，无剩余类、p−1 光滑性和约化分量条件。在按 log s 加权至少 39/40−ε 的惯性阶上每个标号均有该共同下界。对任意充分大 s|p−1 另有逐阶下界。

- [**R2119-strict-second-and-eighth-powers-for-the-entire-eisenstein-product**](results/R2119-strict-second-and-eighth-powers-for-the-entire-eisenstein-product.md) 已证明。对全部商域为 Q(√−3) 的实际正规化深度积 P，无共同 CM 比较假设。非立方 J 满足 AB≫P^{2+c}，立方 J 满足 B≫D_F≫P^{8+c}，绝对有效。A 是去六非三倍赋值根，B 是 J−1728 去六正奇赋值根，F 是三线旋转域。用短段十二次迹和长段四循环同时比较。

## 当前缺口和工作文件

符号纠正的短分裂范围仍不足以覆盖任意大的 V。

在有限符号秩下用带标号的对数卷积处理转折点，消去 V 的额外上界。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
