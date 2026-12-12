# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：35b002112b821cc089057e402cda1be50facbfa4。

## 近期已证明

- [**R2119-a-class-number-test-for-every-detectable-rotation-order**](results/R2119-a-class-number-test-for-every-detectable-rotation-order.md) 已证明。给出每个满足孤立不等式的实际旋转阶 d 的判据。去掉二与 p 的环导子 c、对应阶类数 h_c、Λ=max(1,h_K² log p/√D) 满足 h_cΛ²≫d 或 c√DΛ≫p。若 h_c≤c₀d 且 c√D≤c₀p，则原 j 整且高至多常数倍 p² log p·max{√(h_c/d),c√D/p}。在此前大旋转各支上得到明确的对数损失。

- [**R2119-simultaneous-primitive-frequencies-by-isolation-of-a-single-cusp-direction**](results/R2119-simultaneous-primitive-frequencies-by-isolation-of-a-single-cusp-direction.md) 已证明。任意 m|p−1、d|p+1，令 E₀=2(p−1)(p+1)·2^{ω(m)+ω(d)}/(md)。若 E₀<p，固定真尖的首项在阶恰为 m 与 d 的频率上必有非零项，权重可取任意非零数。复单位权时这些项的平均模方与 p 之差至多 E₀。这消去了大旋转时主系列指数上的次幂损失。

- [**R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift**](results/R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift.md) 已证明。二挠 S₃ 域与 Cartan 共用二次域 K、二处惰性时，若二挠三次角与阶至少 (p+1)/6 的实际旋转之积在二处未歧，则去 p 环导子 c 满足 D³c²≥p^{2−o(1)}。在二处两边均无三次惯性时，两个互补的三次接触积分别有此下界，总积 U 满足 D³U≥p^{2−o(1)}。二处同时三次分歧时，对指定方向成立。

- [**R2119-nearly-quadratic-conductor-barriers-and-cancellation-of-all-odd-quartic-contacts**](results/R2119-nearly-quadratic-conductor-barriers-and-cancellation-of-all-odd-quartic-contacts.md) 已证明。二处惰性且有三次惯性、二挠符号未歧时，取 C 为 6p 外非三倍正接触与奇阶真极点的素数积，已无需满 p 惯性。二处分歧时分别有只计额外符号分歧或只计奇阶真极点的判据。在每个适用行 M=DC² 至少满足 MD²≥p^{2−o(1)}，且 M≤p^{2−ε} 时原 j 必整。计奇阶极点的两行因此还强迫整性范围内的奇极点积回到一。

- [**R2119-double-fourier-rank-at-one-physical-cusp-with-missing-principal-series**](results/R2119-double-fourier-rank-at-one-physical-cusp-with-missing-principal-series.md) 已证明。固定同一真尖，在复数和每个合格剩余域上同时对乘法特征与原始旋转角作双 Fourier 检测。逆角配对后，首项矩阵秩至少 φ(d)/2−1。即使丢掉少于该数的任意主系列字符，仍有非零首项，在复数上至少为常数倍 1/p。循环置换定理因而只需高阶主系列。

- [**R2119-independent-ordered-poles-after-reducing-the-marked-angular-vectors-at-p**](results/R2119-independent-ordered-poles-after-reducing-the-marked-angular-vectors-at-p.md) 已证明。在两种 Hurwitz 标记上，设正则主系列特征的指数为 A=(p−1)/ord α，局部旋转角的指数为 B=(p+1)/ord χ。对 M=Dc²，使用模 p 有理函数在相反根处不同的极点阶，得到非零系统数 ≫ min{√(p/((A+B)h_c)), p/√M}，在右侧充分大时成立。标记的约化使用 p 本身，独立性结论在特征零。

- [**R2119-trace-rank-and-the-two-fifths-threshold-with-both-dyadic-types**](results/R2119-trace-rank-and-the-two-fifths-threshold-with-both-dyadic-types.md) 已证明。同一标记的 Gram 矩阵只需控制迹和平方迹，得到每个主系列、每个指定旋转角的非零复系统数 ≫ (p/h_c²)^{1/3}。在共同二次域的分歧混合支和两条无共同域要求的二进支上，必要界统一提高为 M D^{3/2} log⁶(2D) log²(2M) ≫ p/log³ p，所以 M≫p^{2/5}/log^{22/5}p。

- [**R2119-two-dyadic-power-exclusions-without-a-common-quadratic-field**](results/R2119-two-dyadic-power-exclusions-without-a-common-quadratic-field.md) 已证明。无需二挠与 Cartan 共用二次域。令 W 为 2p 外二挠符号分歧而 Cartan 域未歧的素数积。二处 Cartan 域分歧且符号限制到该域未歧时取 C=W，对全部 p 成立。二处惰性、二挠符号未歧且有三阶惯性、p 处满惯性时取 C=W 乘 6p 外非三倍正接触的素数积。两支 M=DC² 均有 MD² log⁸(2D) log²(2M) ≫ p/log⁴ p，M≤c₀p/log²p 时原 j 整。

## 当前缺口和工作文件

类数与第二个几何截断仍允许 c 或 D 很大。共同二次域时二处两个三次角也并不总能相消。

将二处的三次惯性精确转化为原 j 的二进赋值，并检查缺少三次惯性的分支能否改用另一处标记。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
