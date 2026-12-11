# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：9df2e69d1e299c362afa32373eb3b3d4e33579db。

## 近期已证明

- [**R2119-counting-independently-varying-pole-orders-on-an-arbitrary-prescribed-support**](results/R2119-counting-independently-varying-pole-orders-on-an-arbitrary-prescribed-support.md) 已证明。固定任意 n 个分母素数，指数向量可独立变化。在 D/2≤d_q≤D 及每个极点充分深时，若 3n≤(log₂p)/8，则实际 J 总数 ≤s^{n−1}(3n−1)^n，s=(p−1)/2，与 D 无关。任意 n 还有关于 log D 的多项式界。单个深坐标的投影无需其余坐标同时深。

- [**R2119-four-cm-contacts-force-a-simultaneous-degree-sixteen-splitting-condition-on-the-large-pell-index-factors**](results/R2119-four-cm-contacts-force-a-simultaneous-degree-sixteen-splitting-condition-on-the-large-pell-index-factors.md) 已证明。三四对齐的两行在 H≤cp log R 时，p 对 −3、−7、−11、−19 四域全部惰性。除对数大小 O(H/p) 的互素因子外，Pell 指数差全部素因子在十六次实复合域完全分裂并满足模 lcm(12,R) 的指定同余，R 是 2+√3 模 p 的整阶。

- [**R2119-all-remaining-relative-norm-images-in-the-good-projective-tower**](results/R2119-all-remaining-relative-norm-images-in-the-good-projective-tower.md) 已证明。好约化至扭曲的原射影局部塔全部奇数步和剩余偶数步范数像已算清。一步商的剩余维数是 4p^{i−1}，有理挠点与该范数像交零。任意 2l+1 步的像是一步像的 p^l 倍，第一层起的 2l 步恰给深度 l(p+1)+1。

- [**R2119-simultaneous-lower-bounds-for-the-two-coordinates-of-the-short-eisenstein-factor**](results/R2119-simultaneous-lower-bounds-for-the-two-coordinates-of-the-short-eisenstein-factor.md) 已证明。整 B2 奇参数的短因子 η=u+vω 及其去立方版本都满足 min(|v|,|2u−v|)≫p^{1/4}/log^{3/8}p。用连续两阶 Padé 整逼近，对任意小乘子同时给出 |ηa³−η̄b³| 的四分之一次幂型下界。

- [**R2119-a-large-cube-in-the-eisenstein-order-of-conductor-p-with-both-small-residue-classes-prescribed**](results/R2119-a-large-cube-in-the-eisenstein-order-of-conductor-p-with-both-small-residue-classes-prescribed.md) 已证明。整 B2 奇参数 c 上有 c−ω=ηξ³，短因子满足 log Nη≪H/p。ξ 的各定向素因子都有导子 p 的阶内生成元，同时规定其模二、模三的值。相反乘积只有一个素因子时还给出短因子的九次幂检验。

- [**R2119-a-prime-power-order-restriction-on-all-thirteen-aligned-pell-rows-by-counting-singular-branches**](results/R2119-a-prime-power-order-restriction-on-all-thirteen-aligned-pell-rows-by-counting-singular-branches.md) 已证明。用有理函数双有理性和奇点分支计数，在十三行同时限制每个 Pell 指数素幂。除 O((H+log p)/p) 的对数质量，剩余阶足够大时有两种含精确二部的整除条件，去掉辅助模数乘因子。非 1 模 r 的素幂还有 jlog ℓ 权。

- [**R2119-a-common-pell-modulus-for-every-aligned-three-and-four-row-and-every-aligned-eight-row**](results/R2119-a-common-pell-modulus-for-every-aligned-three-and-four-row-and-every-aligned-eight-row.md) 已证明。三四对齐五行及八级对齐八行共同满足 U=163∏_{3≤q≤89}q 整除 n−n₀，乘积取奇素数。两组还分别有 4U 与 8U 整除。用至 30319 的实际惰性迹逐行筛选，复算通过。

- [**R2119-a-prime-power-cost-in-the-aligned-pell-index-even-when-both-cm-fields-are-inert**](results/R2119-a-prime-power-cost-in-the-aligned-pell-index-even-when-both-cm-fields-are-inert.md) 已证明。三四对齐 n₀=0,−1 两行，对 (3/ℓ)=−1 的每个奇素数 ℓ≥5，令 β=v_ℓ(m)，a=v₂(m)。全部 aβ+β²log ℓ 的和 ≪(H+log p)/p，零行再多一因子 a。即使相反两域同时惰性，三进标量条件仍排除多组接触全为标量。

## 当前缺口和工作文件

对单个任意分母点仍须给出矛盾，尤其是许多方向分别承担少量质量时。

利用不同极点赋值向量构成的整数格比较相对稀疏性。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
