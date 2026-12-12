# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：0c2963022203c67d2fdae512911f216811932791。

## 近期已证明

- [**R2119-an-ordinary-triple-trace-bound-for-both-odd-free-theta-gluings**](results/R2119-an-ordinary-triple-trace-bound-for-both-odd-free-theta-gluings.md) 已证明。六自由标记乘积在 K 分裂而 F 不全分裂的普通素数处，椭圆乘不可分曲面时赋值为零；三椭圆积时，对每个实际 CM 判别式，绝对赋值乘 log q 之和 ≤576 log(fp)。用共轭投影迹作为两边 Serre–Tate 非对角项的共同整数界，独立于类数及接触深度。

- [**R2119-all-height-free-theta-product-rank-by-eliminating-one-angle**](results/R2119-all-height-free-theta-product-rank-by-eliminating-one-angle.md) 已证明。任意高度下六个自由偶标记的原域乘积比有 p^{1/2−o(1)} 秩，匹配同规模原域分裂素数，实际标记消失且非乘积时全分裂。实处联合两个粘合得到一元行列式，在指定频率上系数为无零的 Jacobi 乘积。

- [**R2119-six-free-binary-marks-and-an-exact-pole-depth-for-two-small-gluings**](results/R2119-six-free-binary-marks-and-an-exact-pole-depth-for-two-small-gluings.md) 已证明。取两个小素数处的标量粘合和六个自由标记，直接得到原域范数一 theta 乘积比。真极点处减一深度为 (t−s+1)/(2f) 乘原来的单位深度，重数 p^{o(1)}。除乘积约化外非单位必来自全分裂处的自由偶标记消失。

- [**R2119-exponentially-many-bounded-valuations-on-completely-split-primes-by-moving-the-anharmonic-target**](results/R2119-exponentially-many-bounded-valuations-on-completely-split-primes-by-moving-the-anharmonic-target.md) 已证明。固定一个合适的奇粘合交比，移动有理目标，即在任意高度得到 exp(cH/√p) 个独立模 p 范数一类，支撑在同一扭好且 F 全分裂的大素数。选取的非零赋值绝对值有绝对常数界，根式在所有有理椭圆分点域上仍有满秩。证明用射影距离按素数计数。

- [**R2119-half-power-anharmonic-rank-on-completely-split-good-primes-at-every-height**](results/R2119-half-power-anharmonic-rank-on-completely-split-good-primes-at-every-height.md) 已证明。在所有实际异常素数及任意高度，三个标记之差的交比给出 p^{1/2−o(1)} 个独立原域范数一值，匹配同规模 F=K Q(E[2]) 完全分裂且同一扭有好约化的素数。每个匹配处有一个指定的有理交比轨道。实处用齐次多项式和奇偶频率控制全部退化。

- [**R2119-an-anharmonic-test-for-complete-splitting-and-its-first-term-at-all-poles**](results/R2119-an-anharmonic-test-for-complete-splitting-and-its-first-term-at-all-poles.md) 已证明。用奇粘合的三个逐标记商构造交比 t，取勒让德 j 函数在两个自由有理轨道的比值并除以共轭。新范数一值的非单位支撑（除固定有限集）全在 F=K Q(E[2]) 完全分裂，乘积约化也适用。真极点处减一的深度是 (b_r+g_r)(−v_q(j)/p)，其中 g_r 是 μ 与 f−μ 中的奇数。

- [**R2119-odd-gluing-radicals-survive-all-rational-elliptic-division-fields**](results/R2119-odd-gluing-radicals-survive-all-rational-elliptic-division-fields.md) 已证明。原域中每个范数一类的 p 幂根式在同时加入所有有理椭圆曲线的挠点、分点及指定上同调域后仍无损，允许模 p 满射的任意辅助曲线及旧定理的全部混合基本层。故小高度时有 p^{1/2−o(1)} 条满 Z_p 平移，任意高度时有同秩及显式指数界。

- [**R2119-half-power-valuation-rank-modulo-p-at-good-primes-without-a-class-group-loss**](results/R2119-half-power-valuation-rank-modulo-p-at-good-primes-without-a-class-group-loss.md) 已证明。若 H≤(2/3−ε)p log p，奇粘合范数一值在同一有理扭的好素数上模 p 赋值秩 ≥p^{1/2−o(1)}，完全无类群损失。关键是逐标记的射影高度使 h(W_r)≤6H+O(log p)，好素数上除去十六次幂后用行列式控制剩余秩。另得任意高度的辅助模数界。

## 当前缺口和工作文件

每个判别式的代价已降为对数，仍须限制每个参数处出现的不同判别式数。二挠三循环和对换给出不同的模二限制。

先以小次数符号间同源及模二酉矩阵限制三循环的判别式，再处理对换与超奇异情形。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
