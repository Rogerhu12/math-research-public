# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：cbe65b6709d7151c7d77bbbcbbfa36c15ab944bc。

## 近期已证明

- [**R2119-exponentially-many-bounded-valuations-on-completely-split-primes-by-moving-the-anharmonic-target**](results/R2119-exponentially-many-bounded-valuations-on-completely-split-primes-by-moving-the-anharmonic-target.md) 已证明。固定一个合适的奇粘合交比，移动有理目标，即在任意高度得到 exp(cH/√p) 个独立模 p 范数一类，支撑在同一扭好且 F 全分裂的大素数。选取的非零赋值绝对值有绝对常数界，根式在所有有理椭圆分点域上仍有满秩。证明用射影距离按素数计数。

- [**R2119-half-power-anharmonic-rank-on-completely-split-good-primes-at-every-height**](results/R2119-half-power-anharmonic-rank-on-completely-split-good-primes-at-every-height.md) 已证明。在所有实际异常素数及任意高度，三个标记之差的交比给出 p^{1/2−o(1)} 个独立原域范数一值，匹配同规模 F=K Q(E[2]) 完全分裂且同一扭有好约化的素数。每个匹配处有一个指定的有理交比轨道。实处用齐次多项式和奇偶频率控制全部退化。

- [**R2119-an-anharmonic-test-for-complete-splitting-and-its-first-term-at-all-poles**](results/R2119-an-anharmonic-test-for-complete-splitting-and-its-first-term-at-all-poles.md) 已证明。用奇粘合的三个逐标记商构造交比 t，取勒让德 j 函数在两个自由有理轨道的比值并除以共轭。新范数一值的非单位支撑（除固定有限集）全在 F=K Q(E[2]) 完全分裂，乘积约化也适用。真极点处减一的深度是 (b_r+g_r)(−v_q(j)/p)，其中 g_r 是 μ 与 f−μ 中的奇数。

- [**R2119-odd-gluing-radicals-survive-all-rational-elliptic-division-fields**](results/R2119-odd-gluing-radicals-survive-all-rational-elliptic-division-fields.md) 已证明。原域中每个范数一类的 p 幂根式在同时加入所有有理椭圆曲线的挠点、分点及指定上同调域后仍无损，允许模 p 满射的任意辅助曲线及旧定理的全部混合基本层。故小高度时有 p^{1/2−o(1)} 条满 Z_p 平移，任意高度时有同秩及显式指数界。

- [**R2119-half-power-valuation-rank-modulo-p-at-good-primes-without-a-class-group-loss**](results/R2119-half-power-valuation-rank-modulo-p-at-good-primes-without-a-class-group-loss.md) 已证明。若 H≤(2/3−ε)p log p，奇粘合范数一值在同一有理扭的好素数上模 p 赋值秩 ≥p^{1/2−o(1)}，完全无类群损失。关键是逐标记的射影高度使 h(W_r)≤6H+O(log p)，好素数上除去十六次幂后用行列式控制剩余秩。另得任意高度的辅助模数界。

- [**R2119-removing-all-nonscalar-inertia-from-the-odd-gluing-matching**](results/R2119-removing-all-nonscalar-inertia-from-the-odd-gluing-matching.md) 已证明。新原域匹配可全部落在同一有理二次扭的好素数上。对每个参数，分裂且四阶惯性处三标记全不消失，三或六阶惯性处绝对赋值的总对数代价 ≤96 log(fp)。用高斯格模二的特征向量及 Eisenstein 三椭圆积的联合形变理想证明，秩下界不变。

- [**R2119-a-single-frobenius-lift-through-the-full-two-primary-class-tower**](results/R2119-a-single-frobenius-lift-through-the-full-two-primary-class-tower.md) 已证明。同号辅助 ℓ≡3 mod4 在原 K 惰性时，每个分歧 r（包括二、三）均为模 ℓ 平方。设 d=v₂(ℓ+1)，原二类群中每个阶 2^k≥4 的循环因子再给出次数 2^{min(k,d)−1} 的独立 Kummer 扩张，所有 Frobenius 像被唯一指定。三分歧时另给三挠的理想平方检验。

- [**R2119-common-signs-without-a-discriminant-cutoff-and-own-level-inertness**](results/R2119-common-signs-without-a-discriminant-cutoff-and-own-level-inertness.md) 已证明。若有一个异常素数 p_*≡1 mod4，则任何辅助非分裂正规化子 ℓ≡1 mod4 自动同号，仅可能在 ℓ=5 相差五次分圆二次号，无判别式门槛。所有同号辅助 ℓ≥5 都在 K 惰性。辅助 ℓ≥11 必在自身商域惰性。

## 当前缺口和工作文件

指数秩来自移动目标，没有把原先固定的三个标记的秩放大。一般等变交比也适用，必须把素数或同余进一步同原曲线紧密关联。

用辅助扭点域的原始元替换有理目标，检验能否强制原 p 分点全分裂；并继续原自由标记的消失条件。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
