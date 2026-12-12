# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：a3c3d8621c24b0ff78a32063bff0753b75fc233a。

## 近期已证明

- [**R2119-an-invertible-four-angle-system-for-all-distinct-marks-at-arbitrary-height**](results/R2119-an-invertible-four-angle-system-for-all-distinct-marks-at-arbitrary-height.md) 已证明。在六个全异标记上得到全高度的 M p^{−o(1)} 赋值秩与匹配。用一条剩余频率隔离四阶行列式中的正号项，以近对角矩阵证明逐纤维非零。无穷处仅须剔除有界个剖面，即使 H 与 p 同阶也成立。

- [**R2119-all-distinct-theta-marks-and-exact-head-cancellation-with-five-scalar-signs**](results/R2119-all-distinct-theta-marks-and-exact-head-cancellation-with-five-scalar-signs.md) 已证明。六个三坐标全异的偶标记能同时消去三个最短向量的全部竖直和。在固定五素数乘积的标量图上用四个符号乘积，得到任一真极点处精确首阶 b_s d，b_s 为互异的正整数且与 √p 同阶。

- [**R2119-global-two-descent-and-the-original-mordell-rank-up-to-quadratic-height**](results/R2119-global-two-descent-and-the-original-mordell-rank-up-to-quadratic-height.md) 已证明。原始正号三分点在 H≤p^{2−ε} 时无条件保留模 p 秩 p^{1/2−o(1)}。二下降给出每个扭类有理秩 ≪1+六次根基的对数，从饱和指数中完全约去扭类大小。在更大高度可用共同的必分歧素数。

- [**R2119-compulsory-and-forbidden-primes-in-the-actual-companion-parameters**](results/R2119-compulsory-and-forbidden-primes-in-the-actual-companion-parameters.md) 已证明。两个有理伴随族每个六次根基都包括原曲线二挠域惯性阶为三的全部 q∤6p。反向地，二挠 Frobenius 为三循环且不分歧于两个符号的 q∤6p 必有 3|v_q(λ)。同时分歧于两符号的对换素数不能由此强迫正号坏约化。

- [**R2119-one-fixed-cubic-extension-in-all-the-rational-minus-companions**](results/R2119-one-fixed-cubic-extension-in-all-the-rational-minus-companions.md) 已证明。原曲线的二挠点三次扩张同时给出所有负号有理伴随点的同一个非平凡三同源下降类。用两个 Lagrange 预解式直接计算，原点与共轭点的下降类互逆，取负号后仍然非零，限制回固定二次域保持不变。

- [**R2119-a-power-bound-for-the-total-ordinary-exception-in-the-odd-free-matching**](results/R2119-a-power-bound-for-the-total-ordinary-exception-in-the-odd-free-matching.md) 已证明。普通非全分裂例外在六标记族上的总赋值质量 ≤p^{5/6+o(1)}。单边两计数式分别得 p^{7/10+o(1)} 与 p^{5/6+o(1)}，后者用固定实二次域的范数分解。去除全部非全分裂普通项后，保留至少 p^{−o(1)}min(√p,H/p^{5/6}) 个匹配，任意高度至少 p^{1/6−o(1)}。

- [**R2119-the-one-edge-ordinary-products-and-two-variable-binary-forms**](results/R2119-the-one-edge-ordinary-products-and-two-variable-binary-forms.md) 已证明。非全分裂普通三椭圆积去掉连通情形后，无边时赋值为零；单边时由可逆理想上的整自伴随算子得到两个计数式。算子平方为平方数时是 Cp=Arx²+Bsy²+Ersz²，否则是 Cp=A(rx²+2bxy+cry²)+B(cr²−b²)z²，系数有界且有界重数。

- [**R2119-marked-odd-binary-minima-with-prescribed-radical-lines-at-all-small-primes**](results/R2119-marked-odd-binary-minima-with-prescribed-radical-lines-at-all-small-primes.md) 已证明。在任意固定奇平方自由 f 且 fp≡3 mod4 时，可在每个 ℓ|f 预先指定秩一剩余 Gram 形式，并要求约化基形状在固定开集内。仍得 p^{1/2+o(1)} 个不同最小值，可同时分离混合项及两条对角范数。用单环面的 Duke 等分布并显式验算全部行列式分量。

## 当前缺口和工作文件

实际标记能取得足够多的消失素数，仍须控制不全分裂的乘积约化，以及何时消失强迫原曲线的异常素数有界。

分出同一标量图中按二挠标签变化的系数，保留深度下界同时排除普通非全分裂素数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
