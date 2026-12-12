# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：6bbdb963ded69997e693da7da56e56b5c370a799。

## 近期已证明

- [**R2119-half-power-valuation-rank-modulo-p-at-good-primes-without-a-class-group-loss**](results/R2119-half-power-valuation-rank-modulo-p-at-good-primes-without-a-class-group-loss.md) 已证明。若 H≤(2/3−ε)p log p，奇粘合范数一值在同一有理扭的好素数上模 p 赋值秩 ≥p^{1/2−o(1)}，完全无类群损失。关键是逐标记的射影高度使 h(W_r)≤6H+O(log p)，好素数上除去十六次幂后用行列式控制剩余秩。另得任意高度的辅助模数界。

- [**R2119-removing-all-nonscalar-inertia-from-the-odd-gluing-matching**](results/R2119-removing-all-nonscalar-inertia-from-the-odd-gluing-matching.md) 已证明。新原域匹配可全部落在同一有理二次扭的好素数上。对每个参数，分裂且四阶惯性处三标记全不消失，三或六阶惯性处绝对赋值的总对数代价 ≤96 log(fp)。用高斯格模二的特征向量及 Eisenstein 三椭圆积的联合形变理想证明，秩下界不变。

- [**R2119-a-single-frobenius-lift-through-the-full-two-primary-class-tower**](results/R2119-a-single-frobenius-lift-through-the-full-two-primary-class-tower.md) 已证明。同号辅助 ℓ≡3 mod4 在原 K 惰性时，每个分歧 r（包括二、三）均为模 ℓ 平方。设 d=v₂(ℓ+1)，原二类群中每个阶 2^k≥4 的循环因子再给出次数 2^{min(k,d)−1} 的独立 Kummer 扩张，所有 Frobenius 像被唯一指定。三分歧时另给三挠的理想平方检验。

- [**R2119-common-signs-without-a-discriminant-cutoff-and-own-level-inertness**](results/R2119-common-signs-without-a-discriminant-cutoff-and-own-level-inertness.md) 已证明。若有一个异常素数 p_*≡1 mod4，则任何辅助非分裂正规化子 ℓ≡1 mod4 自动同号，仅可能在 ℓ=5 相差五次分圆二次号，无判别式门槛。所有同号辅助 ℓ≥5 都在 K 惰性。辅助 ℓ≥11 必在自身商域惰性。

- [**R2119-half-power-rank-in-the-actual-cartan-field-at-every-height-and-every-prime**](results/R2119-half-power-rank-in-the-actual-cartan-field-at-every-height-and-every-prime.md) 已证明。对每个充分大实际异常 p、任意整或非整 j，通过奇标量粘合在原虚二次域 K 内得到 p^{1/2+o(1)} 个范数一值，乘法秩 p^{1/2+o(1)}，并匹配同规模 K 分裂素数。实处完整竖直级数中一个独占频率保证至多常数个参数例外。无高度、极点数量或小分裂素数假设。

- [**R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field**](results/R2119-first-odd-gluing-term-at-every-true-pole-over-the-actual-cartan-field.md) 已证明。奇标量粘合的三个典范偶标记归一化乘积与共轭之商 W_r 属于原域 K，范数一且 h(W_r)≪H。任一真极点 q 有 v_q(W_r−1)=b_r(−v_q(j)/p)，其中 b_r=(r+μ²−fμ)/(2f)≈√p，首项系数为显式非零分圆差。无小分裂素数前提。

- [**R2119-an-odd-scalar-gluing-with-even-binary-lattice-at-every-exceptional-prime**](results/R2119-an-odd-scalar-gluing-with-even-binary-lattice-at-every-exceptional-prime.md) 已证明。按 p mod 8 取 f=7,17,3,5 之一，在原域 K 上用 f 处标量及 p 处无迹旋转同时粘合。得到 p^{1/2+o(1)} 个不同偶二元最小值 r≈√p/40 和共轭主极化三维簇。典范三个偶标记的角向上标均为零或纯竖直，并算出共轭周期相位。

- [**R2119-all-height-rank-over-the-cartan-field-from-one-small-split-prime-of-the-polarization-discriminant**](results/R2119-all-height-rank-over-the-cartan-field-from-one-small-split-prime-of-the-polarization-discriminant.md) 已证明。若 −8p 有奇分裂素数 ℓ≤p^{1/4−ε}，原 K 中 U₂ 的乘法秩在一切高度和任意极点集下均 ≥(√p/ℓ)p^{−o(1)}，且给出同规模的分裂素数匹配。故每个 [X^c,X] 内除 O_{c,η}(1) 个 p 外秩至少 p^{1/2−η}。

## 当前缺口和工作文件

好素数上已产生许多独立分歧类，仍需证明它们受原椭圆曲线的额外全局约束；大高度下行列式估计本身不控制模 p 秩。

检验这些范数一类的根式扩张与原椭圆曲线全部除法域的交，并推进要求全分裂的自由标记构造。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
