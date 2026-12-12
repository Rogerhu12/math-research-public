# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：2616938dfb30d343c930e7ba61d1d6e999a54d69。

## 近期已证明

- [**R2119-products-of-three-cycle-primes-in-every-logarithmic-interval-above-the-cubic-threshold**](results/R2119-products-of-three-cycle-primes-in-every-logarithmic-interval-above-the-cubic-threshold.md) 已证明。任意非立方 j 的三循环素数平方自由乘积，在 T²≤H^u 的每个固定窗 (H^u,H^v) 都有固定正倒数质量，可删多项式支撑。用极限支撑最小元上的圆周加法。

- [**R2119-one-weight-and-the-exact-supersingular-value-of-the-split-trace-form**](results/R2119-one-weight-and-the-exact-supersingular-value-of-the-split-trace-form.md) 已证明。全部普通迹只需权 p+1 的单个 Z_h^*。两种符号的半整权尖点形式在超奇异集上的限制各自单射，并求出普通迹形式的精确取值。

- [**R2119-octahedral-power-saving-with-a-small-cubic-resolvent-conductor**](results/R2119-octahedral-power-saving-with-a-small-cubic-resolvent-conductor.md) 已证明。由三次域上 Hecke 次凸性和所有二次扭的导子互补，非立方任意分母及任意多商域 P²≪(10+VT)^(1−c)(2T)^C，故 VT≤P^(2+b) 迫 T≥P^a。

- [**R2119-a-split-trace-form-and-a-linear-ordinary-discriminant-test**](results/R2119-a-split-trace-form-and-a-linear-ordinary-discriminant-test.md) 已证明。普通 CM 迹的导数为权 2p+3/2 的四级加空间尖点形式，判别式只需 D≤p。故惰性一阶核强迫所有普通迹消失对每个 p>37 成立。

- [**R2119-strict-separation-of-the-ternary-and-quartic-radicals-at-transition**](results/R2119-strict-separation-of-the-ternary-and-quartic-radicals-at-transition.md) 已证明。非立方任意分母，VT≤P^(2+b) 迫 T≤P^(1−c)、V≥P^(1+c)。每个非 M 系数 r 均有 T≤r^(4/3)P^(2/3−c)，只有三个非 M 域则 T≤P^(7/9−c)。

- [**R2119-fixed-cm-reduction-test-for-all-poles-and-rational-cm-contacts**](results/R2119-fixed-cm-reduction-test-for-all-poles-and-rational-cm-contacts.md) 已证明。固定 CM 秩一商的共同约化检验不需要未知 Mordell–Weil 格指数。所有极点或与有理 CM 点碰撞的好素数须共享足够多 Hecke 因子，两种情形的必要秩分别至少 p^(1/8−1/(16√e)−o(1))、p^(3/8−o(1))，后者要求 p 顶点不同。

- [**R2119-one-common-field-for-all-one-mod-four-coefficients-at-the-quadratic-transition**](results/R2119-one-common-field-for-all-one-mod-four-coefficients-at-the-quadratic-transition.md) 已证明。对 r≡1 mod 4，W(g)≪(rV)^(1/4+ε) 对一切固定 K_r 的符号成立。非立方 VT≤P^(2+b) 时每个该类 r≥TP^c 且共享唯一商域。

- [**R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field**](results/R2119-dihedral-positive-series-for-all-signs-over-a-three-mod-four-field.md) 已证明。任意 j、r≡3 mod 4、K 为该实际商域时，任意固定 K 的符号 g 的负层积满足 W(g)²≪rV D_K^(−1/4)(rV)^ε。取射影旋转满二部角与两个有理因子。

## 当前缺口和工作文件

未控制这些乘积的所有商域符号。大导子频率可用 Burgess，小导子频率仍可能改变目标符号。

对八面体正级数剔除全部大导子扭，强迫小导子二次关系。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
