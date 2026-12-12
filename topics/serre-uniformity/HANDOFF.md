# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：8df3361469e457729df8b5acfd98c7c3d2b450e3。

## 近期已证明

- [**R2119-one-cubic-surface-of-small-height-for-both-actual-mordell-twist-parameters**](results/R2119-one-cubic-surface-of-small-height-for-both-actual-mordell-twist-parameters.md) 已证明。所有实际 λ_r 同时由两个固定的可分二元三次型表示，一个可约，另一个不可约且分裂域恰为原二挠域。等式定义同一光滑三次曲面，系数高度 ≪1+log N_E，曲面有有理 Eckardt 点，其切平面截出三条共轭直线。

- [**R2119-excluding-every-positive-sign-transposition-for-individual-odd-all-distinct-marks**](results/R2119-excluding-every-positive-sign-transposition-for-individual-odd-all-distinct-marks.md) 已证明。每个全异标记的两图比值在 K 分裂而二挠为对换时都是单位，普通及超奇异均成立。用固定椭圆投影与其共轭的提升深度相等，并用特征向量排除交换两平面上同时奇。加权族全高度的半次幂秩只余 F 全分裂和负号对换两类。

- [**R2119-all-distinct-mark-rank-in-the-binary-standard-representation**](results/R2119-all-distinct-mark-rank-in-the-binary-standard-representation.md) 已证明。用全异标记中指定二挠标签所在的坐标赋权 (1,2,−3)。在 F 的赋值向量上任意高度保留 M p^{−o(1)} 的秩，完全排除含三循环的分解群。有限处只须固定一个覆盖至少三分之一质量的环面标签；无穷处原行列式只乘非零整数。

- [**R2119-an-invertible-four-angle-system-for-all-distinct-marks-at-arbitrary-height**](results/R2119-an-invertible-four-angle-system-for-all-distinct-marks-at-arbitrary-height.md) 已证明。在六个全异标记上得到全高度的 M p^{−o(1)} 赋值秩与匹配。用一条剩余频率隔离四阶行列式中的正号项，以近对角矩阵证明逐纤维非零。无穷处仅须剔除有界个剖面，即使 H 与 p 同阶也成立。

- [**R2119-all-distinct-theta-marks-and-exact-head-cancellation-with-five-scalar-signs**](results/R2119-all-distinct-theta-marks-and-exact-head-cancellation-with-five-scalar-signs.md) 已证明。六个三坐标全异的偶标记能同时消去三个最短向量的全部竖直和。在固定五素数乘积的标量图上用四个符号乘积，得到任一真极点处精确首阶 b_s d，b_s 为互异的正整数且与 √p 同阶。

- [**R2119-global-two-descent-and-the-original-mordell-rank-up-to-quadratic-height**](results/R2119-global-two-descent-and-the-original-mordell-rank-up-to-quadratic-height.md) 已证明。原始正号三分点在 H≤p^{2−ε} 时无条件保留模 p 秩 p^{1/2−o(1)}。二下降给出每个扭类有理秩 ≪1+六次根基的对数，从饱和指数中完全约去扭类大小。在更大高度可用共同的必分歧素数。

- [**R2119-compulsory-and-forbidden-primes-in-the-actual-companion-parameters**](results/R2119-compulsory-and-forbidden-primes-in-the-actual-companion-parameters.md) 已证明。两个有理伴随族每个六次根基都包括原曲线二挠域惯性阶为三的全部 q∤6p。反向地，二挠 Frobenius 为三循环且不分歧于两个符号的 q∤6p 必有 3|v_q(λ)。同时分歧于两符号的对换素数不能由此强迫正号坏约化。

- [**R2119-one-fixed-cubic-extension-in-all-the-rational-minus-companions**](results/R2119-one-fixed-cubic-extension-in-all-the-rational-minus-companions.md) 已证明。原曲线的二挠点三次扩张同时给出所有负号有理伴随点的同一个非平凡三同源下降类。用两个 Lagrange 预解式直接计算，原点与共轭点的下降类互逆，取负号后仍然非零，限制回固定二次域保持不变。

## 当前缺口和工作文件

同一三次曲面仍有二维变化空间。需利用模来源约束其中的特定有理点，不可由光滑或系数小直接推断有限性。

比较三次曲面的有理投影、伴随点的二覆盖与原始 theta 商所给的固定高次幂。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
