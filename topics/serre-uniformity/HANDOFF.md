# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：4b59a0c9c63a7658118bfb93d196d78eddf2a5a4。

## 近期已证明

- [**R2119-simultaneous-tate-shafarevich-relations-modulo-all-pairwise-intersections-or-a-large-integral-point-lattice-defect**](results/R2119-simultaneous-tate-shafarevich-relations-modulo-all-pairwise-intersections-or-a-large-integral-point-lattice-defect.md) 已证明。原非循环塔标记的 Sha 关系模去所有两两交域带来的关系后，所得子群与固定点格和的饱和商的阶之积 ≥p^{aN}，直和含 N 个独立阶 p^{⌈a/2⌉} 因子，a=⌊(r−s+1)/2⌋。非分裂方向出现低阶关系还强迫大秩。

- [**R2119-the-exact-common-field-of-two-omitted-directions-and-a-joint-mordell-weil-lattice-obstruction**](results/R2119-the-exact-common-field-of-two-omitted-directions-and-a-joint-mordell-weil-lattice-obstruction.md) 已证明。非循环原塔 m=b+r，删去横面两方向后的交域，有理范数像恰为无挠补的 p^{b−2+⌈r/2⌉} 倍。横面内一族模 p^s 互异的 N+1 条线若指定 Sha 像阶均 ≤p^D，固定点格之和的饱和商至少含 N 个阶 p^{⌊(r−s+1)/2⌋−D} 的独立因子，取指数为正时。

- [**R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product**](results/R2119-signed-descent-and-an-exact-twenty-fourth-power-for-every-individual-norm-product.md) 已证明。任意原点及所有符号颜色，若 B 为分母的 p 次方根，π=(1−ζ)(1−ζ⁻¹)，则有同一 X∈Q(ζ)⁺ 使 V_i=B^{2p(p+1)}(σ_iπ)^{12}(σ_iX)^{24}，X 在 p 为单位。取半纤维后比值范数为负一，由 p±1 两个乘法函数确定其在 p 的精确剩余。全部定向分母理想本身生成的普通类群子群阶整除 D_p/24^{s−1}。

- [**R2119-a-second-eisenstein-factor-and-a-split-test-at-three-on-the-aligned-rows-of-odd-half-index**](results/R2119-a-second-eisenstein-factor-and-a-split-test-at-three-on-the-aligned-rows-of-odd-half-index.md) 已证明。三四对齐 n₀=1,−3 若 p≡1 模三，则 H≫p log R，且 v=(n+1)/2 的每个素因子 ≥R/2−1。低高度时在惰性类由短指标的 Eisenstein 整数精确恢复长指标坏部分。

- [**R2119-a-gaussian-factor-at-two-aligned-rows-and-the-full-order-in-the-pell-index**](results/R2119-a-gaussian-factor-at-two-aligned-rows-and-the-full-order-in-the-pell-index.md) 已证明。三四对齐 n₀=1,−2 的两行，若 p≡1 模四则 R|2m/3，H≫p log R。H≤cp log log p 时还把高斯坏因子逐项恢复为短指数的高斯数，并强制短指数与原指数差的 Pell 系数被 p 及短范数的乘积整除。

- [**R2119-an-exact-quarter-power-for-every-proper-eisenstein-cube-divisor**](results/R2119-an-exact-quarter-power-for-every-proper-eisenstein-cube-divisor.md) 已证明。整 B2 奇参数线 c−ω=ηξ³ 上，从 c−ω 除去任意非单位立方后，余因子 u+vω 的 min(|v|,|2u−v|)≫|u+vω|^{1/4}。同时允许一族小乘子，以公因子控制范围。指数达到四分之一且无对数损失。

- [**R2119-effective-individual-pole-depths-and-total-height-from-a-lattice-of-pole-exponents**](results/R2119-effective-individual-pole-depths-and-total-height-from-a-lattice-of-pole-exponents.md) 已证明。任意非整单点、任意 d≥3 整除 (p−1)/2，用包含全部极点指数向量的任意有理子空间，同时上界每个极点深度及完整高度，只付一次类群指数。p≡1 模三，分母 B^{pD}，最小极点 q 时有 D≪p q log B·log(2p q log B)，与极点个数无关。n 个独立极点、最大 Q 时 H≤(Cn)^{Cn}p²Q(log Q)^{n+2}。

- [**R2119-the-full-pell-order-and-a-small-signed-index-at-the-coefficient-prime-on-all-thirteen-rows**](results/R2119-the-full-pell-order-and-a-small-signed-index-at-the-coefficient-prime-on-all-thirteen-rows.md) 已证明。全部十三行都有 log gcd(R,m)≪H/p，R 为相应 Pell 元模 p 的阶，m 为指数差。若 H≤cp log R，则 m=BL，B≤R^{1/4} 为含固定模数的偶数，L>1 的每个素因子 ≡±1 模 R/gcd(R,2)。因此在 p 处原 J 等于指数 n₀±B 的序列值模 p。

## 当前缺口和工作文件

待约束扣除所有两两交域限制后剩余的共同关系。

研究这些关系是否由低层上同一有理类完全生成以及限制核能否压低。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。本地部分克隆和远程稀疏检出交替使用，逐条提交并推送。
