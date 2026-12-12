# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：d88367f4327c20419b80f250f57f275729ad25db。

## 近期已证明

- [**R2119-marked-odd-binary-minima-with-prescribed-radical-lines-at-all-small-primes**](results/R2119-marked-odd-binary-minima-with-prescribed-radical-lines-at-all-small-primes.md) 已证明。在任意固定奇平方自由 f 且 fp≡3 mod4 时，可在每个 ℓ|f 预先指定秩一剩余 Gram 形式，并要求约化基形状在固定开集内。仍得 p^{1/2+o(1)} 个不同最小值，可同时分离混合项及两条对角范数。用单环面的 Duke 等分布并显式验算全部行列式分量。

- [**R2119-counting-connected-ordinary-triples-over-the-two-odd-scalar-gluings**](results/R2119-counting-connected-ordinary-triples-over-the-two-odd-scalar-gluings.md) 已证明。两符号间有界次数同源在三个椭圆因子间连通时，普通三椭圆积的参数和判别式对总数至多 p^{1/2+o(1)}。用三个可逆理想的小代表把半线性作用有理化，再按二列式计数。去掉这些项后仍有半次幂规模匹配。

- [**R2119-half-power-residual-mordell-rank-at-every-height-by-formal-division**](results/R2119-half-power-residual-mordell-rank-at-every-height-by-formal-division.md) 已证明。任意高度及任意极点集，实际标记的伴随曲线上的有理三分点在立方扭直和与共同根式域中均有 ≥p^{1/2−o(1)} 的模 p 秩。有限处占优时用小参数修改，在固定 μ 内保留全部点数的 1/2−o(1)；实处占优时对任意多项式规模独立子集保留同比例。

- [**R2119-a-small-rational-change-forcing-mordell-inertia-at-all-true-poles**](results/R2119-a-small-rational-change-forcing-mordell-inertia-at-all-true-poles.md) 已证明。非整 j 时每组 μ 只用一个高度 ≤2H/p 的有理参数修改三个标记的表达式，使每个真极点上新判别式阶为 (6b+g)d+2·1_{6|gd}，永不被六整除。仍有原二挠、判别式平方类及有理三分点，且全部有理 p 分点在好模型上强制落入形式群。

- [**R2119-simultaneous-full-mordell-splitting-and-the-cubic-residue-of-the-vertical-frequency**](results/R2119-simultaneous-full-mordell-splitting-and-the-cubic-residue-of-the-vertical-frequency.md) 已证明。若原三分点模 p 秩 ≤p^{1/2−ε}，固定 μ=1 后可同时保留几乎所有参数及 1−o(1) 的高度质量，使每个保留真极点满足 6|d、每条保留 Mordell 曲线局部好且模 p 全分裂。同一素数处 D_{f−2}(Z_r)/D₂(Z_r) 在所有保留角上具有相同三次剩余类。

- [**R2119-an-eisenstein-norm-condition-on-almost-all-pole-mass-from-small-mordell-rank**](results/R2119-an-eisenstein-norm-condition-on-almost-all-pole-mass-from-small-mordell-rank.md) 已证明。若有理三分点的模 p 秩 ≤p^{1/2−ε}，则 1−o(1) 的高度质量在 q≡1 mod 3p 且 q=N(1+pα) 的真极点上，α 为非零 Eisenstein 整数，q≥(p−1)²，某个所选 g 满足 6|gd。利用少量立方扭共同分点的剩余值碰撞，覆盖任意高度。

- [**R2119-mordell-rank-over-the-actual-cubic-radicals-and-a-twist-sensitive-residual-bound**](results/R2119-mordell-rank-over-the-actual-cubic-radicals-and-a-twist-sensitive-residual-bound.md) 已证明。按 Δ 的立方扭分块，有理三分点在各块及共同立方根式域上的总秩 ≥p^{1/2−o(1)}。若 H≤p^{3/2−ε} 则模 p 仍有同量级。更一般仅需 H 除以每块非六倍赋值素数的对数质量加一满足此界，因每个非挠点本身已支付该质量。

- [**R2119-two-independent-mordell-points-and-a-rational-third-from-the-three-odd-marks**](results/R2119-two-independent-mordell-points-and-a-rational-third-from-the-three-odd-marks.md) 已证明。三个奇粘合标记给出二挠与原曲线在 K 上同构的伴随曲线，其有理判别式 Δ 的平方类固定。Mordell 曲线 y²=x³−1728Δ 及其 K 扭均有非挠有理点，且迹显式被三整除。真极点上两符号的形式深度分别是 (b+g/6)d 和 gd/6，实处用有限的低次挠点排除所有退化。

## 当前缺口和工作文件

标记合同条件已经具备，还需把多个小素数的标量符号组合成在所有真极点和无穷处均可分离的原域值。

在最短三方向各指定一组根线，以不同标量符号消去全异标记的三个首项；并继续单边普通三椭圆积的计数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
