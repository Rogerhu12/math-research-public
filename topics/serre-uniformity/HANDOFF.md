# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：1e99fd51aa64e49231cfd8d79f43939f293db945。

## 近期已证明

- [**R2119-effective-individual-pole-depths-and-total-height-from-a-lattice-of-pole-exponents**](results/R2119-effective-individual-pole-depths-and-total-height-from-a-lattice-of-pole-exponents.md) 已证明。任意非整单点、任意 d≥3 整除 (p−1)/2，用包含全部极点指数向量的任意有理子空间，同时上界每个极点深度及完整高度，只付一次类群指数。p≡1 模三，分母 B^{pD}，最小极点 q 时有 D≪p q log B·log(2p q log B)，与极点个数无关。n 个独立极点、最大 Q 时 H≤(Cn)^{Cn}p²Q(log Q)^{n+2}。

- [**R2119-the-full-pell-order-and-a-small-signed-index-at-the-coefficient-prime-on-all-thirteen-rows**](results/R2119-the-full-pell-order-and-a-small-signed-index-at-the-coefficient-prime-on-all-thirteen-rows.md) 已证明。全部十三行都有 log gcd(R,m)≪H/p，R 为相应 Pell 元模 p 的阶，m 为指数差。若 H≤cp log R，则 m=BL，B≤R^{1/4} 为含固定模数的偶数，L>1 的每个素因子 ≡±1 模 R/gcd(R,2)。因此在 p 处原 J 等于指数 n₀±B 的序列值模 p。

- [**R2119-full-rational-selmer-height-after-removing-a-transverse-direction-throughout-the-noncyclic-upper-half**](results/R2119-full-rational-selmer-height-after-removing-a-transverse-direction-throughout-the-noncyclic-upper-half.md) 已证明。非循环第二局部层，在第 m=b+r 层，1≤r≤b，删去上 r 步中任一模 p 非轴的原始方向，剩下中间域的有理范数仍恰为无挠补的 p^{m−2} 倍。若所删方向非分裂，指定 Selmer 线在该域的 Sha 像阶为 p^d 且 d<r，则总秩 ≥(1−1/p)p^{b+3(r−d)−3}。

- [**R2119-uniqueness-for-the-oriented-cubic-source-character-at-small-rational-denominators**](results/R2119-uniqueness-for-the-oriented-cubic-source-character-at-small-rational-denominators.md) 已证明。令 x=a/b 既约，R 为 a²+ab+b² 在三以外赋值不被三整除的素数积。当 b≤κR^{1/8} 时，定向三次源特征唯一确定 x。对整参数及较高的有理竞争者又有分母 ≫|x−ω|^{1/3}，无需固定支撑方向。整 B2 奇参数从实际特征可在这一范围唯一恢复。

- [**R2119-sharp-relative-norms-and-every-invariant-selmer-height-in-the-noncyclic-projective-tower**](results/R2119-sharp-relative-norms-and-every-invariant-selmer-height-in-the-noncyclic-projective-tower.md) 已证明。非循环第二局部层情形，在所有起点相对 l+1 步的范数可除界均最优，全部距离的各级像可明算。原第 m 层到有理域范数恰为无挠补的 p^{m−2} 倍，故 Selmer 不变群的增长循环项为 p^{m−2} 阶。临界算术矩阵已复算。

- [**R2119-counting-independently-varying-pole-orders-on-an-arbitrary-prescribed-support**](results/R2119-counting-independently-varying-pole-orders-on-an-arbitrary-prescribed-support.md) 已证明。固定任意 n 个分母素数，指数向量可独立变化。在 D/2≤d_q≤D 及每个极点充分深时，若 3n≤(log₂p)/8，则实际 J 总数 ≤s^{n−1}(3n−1)^n，s=(p−1)/2，与 D 无关。任意 n 还有关于 log D 的多项式界。单个深坐标的投影无需其余坐标同时深。

- [**R2119-four-cm-contacts-force-a-simultaneous-degree-sixteen-splitting-condition-on-the-large-pell-index-factors**](results/R2119-four-cm-contacts-force-a-simultaneous-degree-sixteen-splitting-condition-on-the-large-pell-index-factors.md) 已证明。三四对齐的两行在 H≤cp log R 时，p 对 −3、−7、−11、−19 四域全部惰性。除对数大小 O(H/p) 的互素因子外，Pell 指数差全部素因子在十六次实复合域完全分裂并满足模 lcm(12,R) 的指定同余，R 是 2+√3 模 p 的整阶。

- [**R2119-all-remaining-relative-norm-images-in-the-good-projective-tower**](results/R2119-all-remaining-relative-norm-images-in-the-good-projective-tower.md) 已证明。好约化至扭曲的原射影局部塔全部奇数步和剩余偶数步范数像已算清。一步商的剩余维数是 4p^{i−1}，有理挠点与该范数像交零。任意 2l+1 步的像是一步像的 p^l 倍，第一层起的 2l 步恰给深度 l(p+1)+1。

## 当前缺口和工作文件

上界仍含极点的大小及指数子空间的代价，尚不能处理任意高的素数而指数很浅的原点。

寻找能在许多浅极点同时使用的界，并检查是否可省去局部估计中素数大小的因子。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
