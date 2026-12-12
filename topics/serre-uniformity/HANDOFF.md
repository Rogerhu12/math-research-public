# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：5b956187378a56f850e72ac11e6ceb71aae36c62。

## 近期已证明

- [**R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign**](results/R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign.md) 已证明。非立方二次过渡时删去所有 M=Q(√−3) 层后，M 必为其余至少三个实际商域的奇乘积，其他非平凡组合导子≥T^(5/7+a)，非恒等负层积≥T^(3/7+a)。前三组之外仍有 P^a 总权。

- [**R2119-a-small-conductor-relation-among-actual-rotation-signs-at-transition**](results/R2119-a-small-conductor-relation-among-actual-rotation-signs-at-transition.md) 已证明。非立方 VT=P^(2+o(1)) 迫所有实际商域生成的群中有非平凡二次字符的导子 P^o(1)，允许无界秩。用三循环乘积作正下界，仅对非主项求和。

- [**R2119-products-of-three-cycle-primes-in-every-logarithmic-interval-above-the-cubic-threshold**](results/R2119-products-of-three-cycle-primes-in-every-logarithmic-interval-above-the-cubic-threshold.md) 已证明。任意非立方 j 的三循环素数平方自由乘积，在 T²≤H^u 的每个固定窗 (H^u,H^v) 都有固定正倒数质量，可删多项式支撑。用极限支撑最小元上的圆周加法。

- [**R2119-one-weight-and-the-exact-supersingular-value-of-the-split-trace-form**](results/R2119-one-weight-and-the-exact-supersingular-value-of-the-split-trace-form.md) 已证明。全部普通迹只需权 p+1 的单个 Z_h^*。两种符号的半整权尖点形式在超奇异集上的限制各自单射，并求出普通迹形式的精确取值。

- [**R2119-octahedral-power-saving-with-a-small-cubic-resolvent-conductor**](results/R2119-octahedral-power-saving-with-a-small-cubic-resolvent-conductor.md) 已证明。由三次域上 Hecke 次凸性和所有二次扭的导子互补，非立方任意分母及任意多商域 P²≪(10+VT)^(1−c)(2T)^C，故 VT≤P^(2+b) 迫 T≥P^a。

- [**R2119-a-split-trace-form-and-a-linear-ordinary-discriminant-test**](results/R2119-a-split-trace-form-and-a-linear-ordinary-discriminant-test.md) 已证明。普通 CM 迹的导数为权 2p+3/2 的四级加空间尖点形式，判别式只需 D≤p。故惰性一阶核强迫所有普通迹消失对每个 p>37 成立。

- [**R2119-strict-separation-of-the-ternary-and-quartic-radicals-at-transition**](results/R2119-strict-separation-of-the-ternary-and-quartic-radicals-at-transition.md) 已证明。非立方任意分母，VT≤P^(2+b) 迫 T≤P^(1−c)、V≥P^(1+c)。每个非 M 系数 r 均有 T≤r^(4/3)P^(2/3−c)，只有三个非 M 域则 T≤P^(7/9−c)。

- [**R2119-fixed-cm-reduction-test-for-all-poles-and-rational-cm-contacts**](results/R2119-fixed-cm-reduction-test-for-all-poles-and-rational-cm-contacts.md) 已证明。固定 CM 秩一商的共同约化检验不需要未知 Mordell–Weil 格指数。所有极点或与有理 CM 点碰撞的好素数须共享足够多 Hecke 因子，两种情形的必要秩分别至少 p^(1/8−1/(16√e)−o(1))、p^(3/8−o(1))，后者要求 p 顶点不同。

## 当前缺口和工作文件

M 的负号需要三挠四循环或其他检验，三循环乘积全在其核内，须弥补这一个符号。

以低代价三循环乘积限制符号秩，并检测四循环在临界窗的质量。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。各素数塔在阿贝尔闭包上已完全分离，指数已归为实际非裂深度乘积的欧拉函数公式。须排除该乘积无界，尤其是单个大素数的情形。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。最近一次断线时仿射提升分裂与迹秩定理已远程快进提交，部分克隆恢复后已同步。
