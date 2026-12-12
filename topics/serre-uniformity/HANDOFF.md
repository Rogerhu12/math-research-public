# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：7b33ad2d6048f93e2e893e8763ffd55a14bf027c。

## 近期已证明

- [**R2119-all-split-cm-traces-vanish-under-the-inert-first-lift-hypothesis**](results/R2119-all-split-cm-traces-vanish-under-the-inert-first-lift-hypothesis.md) 已证明。对充分大 p，U_f 的惰性 CM 迹全零迫使 R=f/H 的全部普通 CM 迹全零，不限判别式。四对权的组合消去任意阶相切，以二进同源在首个非零位置导出矛盾，遂得所有权全部 Hecke 算子的迹正交。

- [**R2119-tame-hecke-insertions-in-the-ordinary-cm-moment-trace**](results/R2119-tame-hecke-insertions-in-the-ordinary-cm-moment-trace.md) 已证明。对任意 n 素于 p、Q=p^a 及偶 k≥4，Tr(U_Q(f·)T_n|S_k)=−(1/2)∑_{p∤s}s^(k−2)t_{4nQ−s²}(f/H)。普通迹全零则权乘后 U_p 对包括 T_p 的整个 Hecke 代数迹正交。

- [**R2119-ordinary-class-sums-as-traces-of-a-fourier-coefficient-operator**](results/R2119-ordinary-class-sums-as-traces-of-a-fourier-coefficient-operator.md) 已证明。所有 Q=p^a、偶 d≥2，S_{d+2} 上 g↦U_Q(fg) 的迹恰为 −(1/2)∑s^d t_{4Q−s²}(f/H)，亦为 fH^{d(Q−1)/(p−1)−1} 的显式系数和。

- [**R2119-ordinary-cm-traces-from-the-inert-first-lift-kernel**](results/R2119-ordinary-cm-traces-from-the-inert-first-lift-kernel.md) 已证明。若 U_f 的惰性 CM 迹全零，则 R=f/H 的普通 CM 迹在全部 D<p 的分裂判别式均为零。用两对权的投影、同源对应留数和互逆不动点抵消，所有好 Hecke 平移同样成立。

- [**R2119-the-first-lift-trace-kernel-vanishes-at-both-elliptic-invariants**](results/R2119-the-first-lift-trace-kernel-vanishes-at-both-elliptic-invariants.md) 已证明。若第一提升 U_f 的惰性 CM 迹全零，则 f/H 及其来源的所有好 Hecke 平移在 0 与 1728 均为零，无论在该素数是普通还是超奇异。

- [**R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level**](results/R2119-quantitative-rank-of-all-rotation-signs-from-any-class-number-one-level.md) 已证明。任意类数一实际商域 F 给出全部符号秩 ≪A log(2A)，A=1+log(10+V)/log(2P_F)。非立方且全部类数一层合占固定正幂就有 VT≫P^(2+b)。

- [**R2119-boundedly-many-actual-fields-from-one-large-gaussian-or-eisenstein-level**](results/R2119-boundedly-many-actual-fields-from-one-large-gaussian-or-eisenstein-level.md) 已证明。高斯或爱森斯坦子积 ≥(10+V)^κ 即迫使同曲线全部实际商域个数有界（可取并其余各素数），包含任意分母及立方情形。非立方且该子积 ≥P^κ 时无条件 VT≫P^(2+b)。

- [**R2119-a-uniform-short-split-sieve-for-the-actual-negative-signs**](results/R2119-a-uniform-short-split-sieve-for-the-actual-negative-signs.md) 已证明。短分裂范围内，任意 W 的各层同为负号的素数倒数和至多常数倍 loglog(3Y)(W/φ(W))²/W。对 W≥(loglog(3Y))² 一致趋零，含任意分母及立方情形。

## 当前缺口和工作文件

尚须从普通迹和惰性一阶迹全零恢复 f，特别是本征线上普通投影的对角配对。

将迹正交写成各 Hecke 本征方向的显式系数式，寻求非退化性。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
