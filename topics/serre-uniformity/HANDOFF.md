# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：c38996c9a01cb89e5df719825640d48ae666bbb1。

## 近期已证明

- [**R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types**](results/R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types.md) 已证明。K=Q(√−3) 时把三处野分歧角放进 Hurwitz 序的完整三标记，在指数一、二两种环导子上同时得到有序极点独立性。标准二型且乘积在二处未歧，或符号二型且乘积在二处温三次时，去 6p 导子 c 都满足 c≫p/(log²p·log log(9p))。容许实际二挠符号域不同的第二行，也无需 p 处三次相消。

- [**R2119-the-ternary-direction-of-the-first-coefficient-and-a-nearly-linear-mixed-conductor**](results/R2119-the-ternary-direction-of-the-first-coefficient-and-a-nearly-linear-mixed-conductor.md) 已证明。当实际 Cartan 域为 Q(√−3) 时，在三挠分划角与大旋转的乘积中可再插入同域二挠三次角。只要乘积在三处未歧，去 p 环导子 c 满足 c≫p/(log²p·log log(9p))，允许任意分母、任意二进惯性。尖点只见到一个三次方向，利用指定模三指数的原始频率检测避免反向丢失。

- [**R2119-marked-periods-at-the-ramified-ternary-quotient-with-a-large-p-angle**](results/R2119-marked-periods-at-the-ramified-ternary-quotient-with-a-large-p-angle.md) 已证明。在判别式 3 的定四元数代数上保留三处四阶剩余特征与 p 处完整标记。对三处分歧的虚二次域、三处未歧的环类角、p 惰性且局部角指数 B，得到每个指数 A 的正则主系列有 ≫min{√(p/((A+B)h_c)),p/(c√D)} 个非零系统。阶大于四的主系列在同一嵌入消去相应有理点分量。

- [**R2119-a-class-number-test-for-every-detectable-rotation-order**](results/R2119-a-class-number-test-for-every-detectable-rotation-order.md) 已证明。给出每个满足孤立不等式的实际旋转阶 d 的判据。去掉二与 p 的环导子 c、对应阶类数 h_c、Λ=max(1,h_K² log p/√D) 满足 h_cΛ²≫d 或 c√DΛ≫p。若 h_c≤c₀d 且 c√D≤c₀p，则原 j 整且高至多常数倍 p² log p·max{√(h_c/d),c√D/p}。在此前大旋转各支上得到明确的对数损失。

- [**R2119-simultaneous-primitive-frequencies-by-isolation-of-a-single-cusp-direction**](results/R2119-simultaneous-primitive-frequencies-by-isolation-of-a-single-cusp-direction.md) 已证明。任意 m|p−1、d|p+1，令 E₀=2(p−1)(p+1)·2^{ω(m)+ω(d)}/(md)。若 E₀<p，固定真尖的首项在阶恰为 m 与 d 的频率上必有非零项，权重可取任意非零数。复单位权时这些项的平均模方与 p 之差至多 E₀。这消去了大旋转时主系列指数上的次幂损失。

- [**R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift**](results/R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift.md) 已证明。二挠 S₃ 域与 Cartan 共用二次域 K、二处惰性时，若二挠三次角与阶至少 (p+1)/6 的实际旋转之积在二处未歧，则去 p 环导子 c 满足 D³c²≥p^{2−o(1)}。在二处两边均无三次惯性时，两个互补的三次接触积分别有此下界，总积 U 满足 D³U≥p^{2−o(1)}。二处同时三次分歧时，对指定方向成立。

- [**R2119-nearly-quadratic-conductor-barriers-and-cancellation-of-all-odd-quartic-contacts**](results/R2119-nearly-quadratic-conductor-barriers-and-cancellation-of-all-odd-quartic-contacts.md) 已证明。二处惰性且有三次惯性、二挠符号未歧时，取 C 为 6p 外非三倍正接触与奇阶真极点的素数积，已无需满 p 惯性。二处分歧时分别有只计额外符号分歧或只计奇阶真极点的判据。在每个适用行 M=DC² 至少满足 MD²≥p^{2−o(1)}，且 M≤p^{2−ε} 时原 j 必整。计奇阶极点的两行因此还强迫整性范围内的奇极点积回到一。

- [**R2119-double-fourier-rank-at-one-physical-cusp-with-missing-principal-series**](results/R2119-double-fourier-rank-at-one-physical-cusp-with-missing-principal-series.md) 已证明。固定同一真尖，在复数和每个合格剩余域上同时对乘法特征与原始旋转角作双 Fourier 检测。逆角配对后，首项矩阵秩至少 φ(d)/2−1。即使丢掉少于该数的任意主系列字符，仍有非零首项，在复数上至少为常数倍 1/p。循环置换定理因而只需高阶主系列。

## 当前缺口和工作文件

在二处射影未歧且二挠三次分歧的情形，三处野分歧的两个低层标记可能同时不满足二进匹配。大导子也未被排除。

把同一曲线的二处匹配还原为具体方向的支撑积，分别核对正接触、非三倍极点及奇阶极点。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
