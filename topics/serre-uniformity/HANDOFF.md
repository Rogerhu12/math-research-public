# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：93bd03b4e2fd719a74ca6c3bf66b4b88fcb7a060。

## 近期已证明

- [**R2119-a-fixed-genus-fifteen-obstruction-to-cubic-radicals-over-the-actual-label-fields**](results/R2119-a-fixed-genus-fifteen-obstruction-to-cubic-radicals-over-the-actual-label-fields.md) 已证明。任意固定数域 M 上，当 p 充分大，三个原始 w_i=ω²(r_i−ω)/(r_i−ω²) 在 M K Q(E[2],ω) 中都不是立方。否则给出同一条亏格 15 三角曲线的有界次数点；由 Faltings 和二倍闭点除子的极点次数排除所有不在同一纤维的三次点。

- [**R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values**](results/R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md) 已证明。原三个 theta 比值的所有两两商有相容的十六次根，恰按原二挠标签置换和 Cartan 符号取逆。根加倒数在遗漏标签的三次子域内生成该域，且高度一致 ≫H/√p。两个图上相同的八级标记消去全部 theta 乘子。

- [**R2119-one-cubic-surface-of-small-height-for-both-actual-mordell-twist-parameters**](results/R2119-one-cubic-surface-of-small-height-for-both-actual-mordell-twist-parameters.md) 已证明。所有实际 λ_r 同时由两个固定的可分二元三次型表示，一个可约，另一个不可约且分裂域恰为原二挠域。等式定义同一光滑三次曲面，系数高度 ≪1+log N_E，曲面有有理 Eckardt 点，其切平面截出三条共轭直线。

- [**R2119-excluding-every-positive-sign-transposition-for-individual-odd-all-distinct-marks**](results/R2119-excluding-every-positive-sign-transposition-for-individual-odd-all-distinct-marks.md) 已证明。每个全异标记的两图比值在 K 分裂而二挠为对换时都是单位，普通及超奇异均成立。用固定椭圆投影与其共轭的提升深度相等，并用特征向量排除交换两平面上同时奇。加权族全高度的半次幂秩只余 F 全分裂和负号对换两类。

- [**R2119-all-distinct-mark-rank-in-the-binary-standard-representation**](results/R2119-all-distinct-mark-rank-in-the-binary-standard-representation.md) 已证明。用全异标记中指定二挠标签所在的坐标赋权 (1,2,−3)。在 F 的赋值向量上任意高度保留 M p^{−o(1)} 的秩，完全排除含三循环的分解群。有限处只须固定一个覆盖至少三分之一质量的环面标签；无穷处原行列式只乘非零整数。

- [**R2119-an-invertible-four-angle-system-for-all-distinct-marks-at-arbitrary-height**](results/R2119-an-invertible-four-angle-system-for-all-distinct-marks-at-arbitrary-height.md) 已证明。在六个全异标记上得到全高度的 M p^{−o(1)} 赋值秩与匹配。用一条剩余频率隔离四阶行列式中的正号项，以近对角矩阵证明逐纤维非零。无穷处仅须剔除有界个剖面，即使 H 与 p 同阶也成立。

- [**R2119-all-distinct-theta-marks-and-exact-head-cancellation-with-five-scalar-signs**](results/R2119-all-distinct-theta-marks-and-exact-head-cancellation-with-five-scalar-signs.md) 已证明。六个三坐标全异的偶标记能同时消去三个最短向量的全部竖直和。在固定五素数乘积的标量图上用四个符号乘积，得到任一真极点处精确首阶 b_s d，b_s 为互异的正整数且与 √p 同阶。

- [**R2119-global-two-descent-and-the-original-mordell-rank-up-to-quadratic-height**](results/R2119-global-two-descent-and-the-original-mordell-rank-up-to-quadratic-height.md) 已证明。原始正号三分点在 H≤p^{2−ε} 时无条件保留模 p 秩 p^{1/2−o(1)}。二下降给出每个扭类有理秩 ≪1+六次根基的对数，从饱和指数中完全约去扭类大小。在更大高度可用共同的必分歧素数。

## 当前缺口和工作文件

该定理排除三个单独的立方类消失，但不能直接排除三者相乘成共同域的立方。必须控制三次旋转下的范数或使模构造强迫某个固定覆盖提升。

把旋转范数和正号三分点下降类精确比较，再扩展固定覆盖排除到多个互异分支集。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
