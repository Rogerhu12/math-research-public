# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：97d226a5b9670e747741d96810a09b7c932675ef。

## 近期已证明

- [**R2119-joint-defects-for-two-free-parameters-of-receiving-fields-in-the-good-supersingular-case**](results/R2119-joint-defects-for-two-free-parameters-of-receiving-fields-in-the-good-supersingular-case.md) 已证明。好约化至扭曲时，取 p^{2s} 个不同接收域，固定点格的饱和商与标记的 Sha 关系群同时满足 |Q||R₀|≥p^{aN}，a=⌊m/2⌋−⌊(b+s−1)/2⌋，N 为域数减一。原第 2b 层在秩增长有指数节省时，模去交域的关系群中有数量级 p^b 的独立大阶元素。

- [**R2119-a-second-heisenberg-extension-from-the-simplest-cubic-unit-and-the-untwisted-source**](results/R2119-a-second-heisenberg-extension-from-the-simplest-cubic-unit-and-the-untwisted-source.md) 已证明。整 B2 奇参数线上，取最简三次域 F 及 K=F(ω)。由最简三次单位及 (c²+c+1)/3 构造第二个 Heisenberg 扩张，给出 K 上反型三次平面，在 2,p 全分裂。三处导子指数依次为 8,6,2，逐一确定源支撑上分解。

- [**R2119-exact-support-of-the-bad-oriented-factors-and-a-linear-bound-on-the-short-index-on-all-thirteen-rows**](results/R2119-exact-support-of-the-bad-oriented-factors-and-a-linear-bound-on-the-short-index-on-all-thirteen-rows.md) 已证明。十三行任意 r|t|m 且 t≤c₀log p 都有 t≪H/p。H≤cp log R、m=BL 时，任取 v|B/r、w|L，N_{vw}/N_v 的所有素因子都由导子 p 的阶内元素生成。H≤c′p log log p 时 B≪H/p，并精确确定全部坏因子及重数。

- [**R2119-splitting-the-oriented-factor-in-two-removes-the-second-order-alternative-at-three-and-four**](results/R2119-splitting-the-oriented-factor-in-two-removes-the-second-order-alternative-at-three-and-four.md) 已证明。三四对齐的五行把定向范数因子再一分为二，完全消掉素幂阶检验的第二备选。第一备选须满足 y^{ℓ^{j−1}(ℓ−χ(ℓ))}=κ(ℓ) 模 p，其中 y²=2+√3。八级在 M 偶时也消掉第二备选。

- [**R2119-simultaneous-tate-shafarevich-relations-modulo-all-pairwise-intersections-or-a-large-integral-point-lattice-defect**](results/R2119-simultaneous-tate-shafarevich-relations-modulo-all-pairwise-intersections-or-a-large-integral-point-lattice-defect.md) 已证明。原非循环塔标记的 Sha 关系模去所有两两交域带来的关系后，所得子群与固定点格和的饱和商的阶之积 ≥p^{aN}，直和含 N 个独立阶 p^{⌈a/2⌉} 因子，a=⌊(r−s+1)/2⌋。非分裂方向出现低阶关系还强迫大秩。

- [**R2119-the-exact-common-field-of-two-omitted-directions-and-a-joint-mordell-weil-lattice-obstruction**](results/R2119-the-exact-common-field-of-two-omitted-directions-and-a-joint-mordell-weil-lattice-obstruction.md) 已证明。非循环原塔 m=b+r，删去横面两方向后的交域，有理范数像恰为无挠补的 p^{b−2+⌈r/2⌉} 倍。横面内一族模 p^s 互异的 N+1 条线若指定 Sha 像阶均 ≤p^D，固定点格之和的饱和商至少含 N 个阶 p^{⌊(r−s+1)/2⌋−D} 的独立因子，取指数为正时。

- [**R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product**](results/R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product.md) 已证明。任意原点及所有符号颜色，若 B 为分母的 p 次方根，π=(1−ζ)(1−ζ⁻¹)，则有同一 X∈Q(ζ)⁺ 使 V_i=B^{2p(p+1)}(σ_iπ)^{12}(σ_iX)^{24}，X 在 p 为单位。取半纤维后比值范数为负一，由 p±1 两个乘法函数确定其在 p 的精确剩余。全部定向分母理想本身生成的普通类群子群阶整除 D_p/24^{s−1}。

- [**R2119-a-second-eisenstein-factor-and-a-split-test-at-three-on-the-aligned-rows-of-odd-half-index**](results/R2119-a-second-eisenstein-factor-and-a-split-test-at-three-on-the-aligned-rows-of-odd-half-index.md) 已证明。三四对齐 n₀=1,−3 若 p≡1 模三，则 H≫p log R，且 v=(n+1)/2 的每个素因子 ≥R/2−1。低高度时在惰性类由短指标的 Eisenstein 整数精确恢复长指标坏部分。

## 当前缺口和工作文件

需限制交域之外这些关系的共同增长。

研究更小的局部试验是否能检测这些关系。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
