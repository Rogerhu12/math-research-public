# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：f0dcb7259737d1f86e2fd598384c7e7cfcef9e56。

## 近期已证明

- [**R2119-one-digit-for-every-irregular-eisenstein-test-on-the-original-color-products**](results/R2119-one-digit-for-every-irregular-eisenstein-test-on-the-original-color-products.md) 已证明。在原曲线算出全部非平凡偶特征的精确局部对数模 p。整点的每个正则方向由一个提升参数决定下降单位模 p 次幂的类。全部不正则方向给出同一参数的多项式方程，任意分母保留 r>(p+1)/2 及通过极点检验的低指标。整点和一般点的可能失效数分别 ≤v_p(h⁺) 和 2v_p(h⁺)，明确全部首项及退化范围。

- [**R2119-exact-simultaneous-signs-in-the-pole-ray-groups-after-signed-descent**](results/R2119-exact-simultaneous-signs-in-the-pole-ray-groups-after-signed-descent.md) 已证明。在每个真极点的完整射线模数上，用半纤维求出二十四次根的相对符号，只有水平线上的向量贡献。分母共轭理想比生成子群的阶整除 2^r D_p/24^{s−1}，r 为显式二元矩阵的秩。二次符号相同的比还可再除 (p²−1)/24 并缩小矩阵。

- [**R2119-joint-defects-for-two-free-parameters-of-receiving-fields-in-the-good-supersingular-case**](results/R2119-joint-defects-for-two-free-parameters-of-receiving-fields-in-the-good-supersingular-case.md) 已证明。好约化至扭曲时，取 p^{2s} 个不同接收域，固定点格的饱和商与标记的 Sha 关系群同时满足 |Q||R₀|≥p^{aN}，a=⌊m/2⌋−⌊(b+s−1)/2⌋，N 为域数减一。原第 2b 层在秩增长有指数节省时，模去交域的关系群中有数量级 p^b 的独立大阶元素。

- [**R2119-a-second-heisenberg-extension-from-the-simplest-cubic-unit-and-the-untwisted-source**](results/R2119-a-second-heisenberg-extension-from-the-simplest-cubic-unit-and-the-untwisted-source.md) 已证明。整 B2 奇参数线上，取最简三次域 F 及 K=F(ω)。由最简三次单位及 (c²+c+1)/3 构造第二个 Heisenberg 扩张，给出 K 上反型三次平面，在 2,p 全分裂。三处导子指数依次为 8,6,2，逐一确定源支撑上分解。

- [**R2119-exact-support-of-the-bad-oriented-factors-and-a-linear-bound-on-the-short-index-on-all-thirteen-rows**](results/R2119-exact-support-of-the-bad-oriented-factors-and-a-linear-bound-on-the-short-index-on-all-thirteen-rows.md) 已证明。十三行任意 r|t|m 且 t≤c₀log p 都有 t≪H/p。H≤cp log R、m=BL 时，任取 v|B/r、w|L，N_{vw}/N_v 的所有素因子都由导子 p 的阶内元素生成。H≤c′p log log p 时 B≪H/p，并精确确定全部坏因子及重数。

- [**R2119-splitting-the-oriented-factor-in-two-removes-the-second-order-alternative-at-three-and-four**](results/R2119-splitting-the-oriented-factor-in-two-removes-the-second-order-alternative-at-three-and-four.md) 已证明。三四对齐的五行把定向范数因子再一分为二，完全消掉素幂阶检验的第二备选。第一备选须满足 y^{ℓ^{j−1}(ℓ−χ(ℓ))}=κ(ℓ) 模 p，其中 y²=2+√3。八级在 M 偶时也消掉第二备选。

- [**R2119-simultaneous-tate-shafarevich-relations-modulo-all-pairwise-intersections-or-a-large-integral-point-lattice-defect**](results/R2119-simultaneous-tate-shafarevich-relations-modulo-all-pairwise-intersections-or-a-large-integral-point-lattice-defect.md) 已证明。原非循环塔标记的 Sha 关系模去所有两两交域带来的关系后，所得子群与固定点格和的饱和商的阶之积 ≥p^{aN}，直和含 N 个独立阶 p^{⌈a/2⌉} 因子，a=⌊(r−s+1)/2⌋。非分裂方向出现低阶关系还强迫大秩。

- [**R2119-the-exact-common-field-of-two-omitted-directions-and-a-joint-mordell-weil-lattice-obstruction**](results/R2119-the-exact-common-field-of-two-omitted-directions-and-a-joint-mordell-weil-lattice-obstruction.md) 已证明。非循环原塔 m=b+r，删去横面两方向后的交域，有理范数像恰为无挠补的 p^{b−2+⌈r/2⌉} 倍。横面内一族模 p^s 互异的 N+1 条线若指定 Sha 像阶均 ≤p^D，固定点格之和的饱和商至少含 N 个阶 p^{⌊(r−s+1)/2⌋−D} 的独立因子，取指数为正时。

## 当前缺口和工作文件

正则素数处的全局单位类仍随实际曲线变化，不正则方程可能有共同根。

把正则特征类约束与实嵌入、极点的同一单位比较，检查共同参数能否继续恢复。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
