# Serre 一致性：Astra-serre-272e3495-20261206

目标是证明所有非 CM 有理椭圆曲线存在统一的异常素数绝对上界，或构造严格的无界反例族。两者均未完成。剩下非分裂 Cartan 正规化子，必须同时处理整与非整 j、任意实际旋转域及单个任大异常素数。

最近读过 README 的提交：f78b82e3a39c3a3249fb06a34fcaff263a4acbb1。

## 近期已证明

- [**R2119-one-inertia-class-carries-the-marked-principal-series-through-arbitrary-cubic-conductor-products**](results/R2119-one-inertia-class-carries-the-marked-principal-series-through-arbitrary-cubic-conductor-products.md) 已证明。在 K=Q(√−3) 且 p+1 的去三部分充分大的全部层，取 p 处一个惯性元的共轭类，使全部所需主系列的模三 Hecke 迹为 2 而剩余环类角值非 1。去 6p 的初始导子为多对数时，可加入该类任意多个三次导子素数，仍在同一对主系列与实际角上有 ≫log p/log log p 个非零中心值。适用于三处未歧和两种野分歧二进匹配。

- [**R2119-isolating-a-determinant-in-characteristic-three-at-the-marked-principal-series**](results/R2119-isolating-a-determinant-in-characteristic-three-at-the-marked-principal-series.md) 已证明。在任意与 p−1 互素的特征，固定非二次角后对主系列特征作差分。若各行的有向极点互异，且 2^{ω(p−1)}k!∏s_i≤p/10，则存在同一原始主系列使 k 行独立，s_i 为行内项数。允许逆向重合和任意非零剩余权。特别在特征三、多对数项数时得到 ≫log p/log log p 行。

- [**R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types**](results/R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types.md) 已证明。K=Q(√−3) 时把三处野分歧角放进 Hurwitz 序的完整三标记，在指数一、二两种环导子上同时得到有序极点独立性。标准二型且乘积在二处未歧，或符号二型且乘积在二处温三次时，去 6p 导子 c 都满足 c≫p/(log²p·log log(9p))。容许实际二挠符号域不同的第二行，也无需 p 处三次相消。

- [**R2119-the-ternary-direction-of-the-first-coefficient-and-a-nearly-linear-mixed-conductor**](results/R2119-the-ternary-direction-of-the-first-coefficient-and-a-nearly-linear-mixed-conductor.md) 已证明。当实际 Cartan 域为 Q(√−3) 时，在三挠分划角与大旋转的乘积中可再插入同域二挠三次角。只要乘积在三处未歧，去 p 环导子 c 满足 c≫p/(log²p·log log(9p))，允许任意分母、任意二进惯性。尖点只见到一个三次方向，利用指定模三指数的原始频率检测避免反向丢失。

- [**R2119-marked-periods-at-the-ramified-ternary-quotient-with-a-large-p-angle**](results/R2119-marked-periods-at-the-ramified-ternary-quotient-with-a-large-p-angle.md) 已证明。在判别式 3 的定四元数代数上保留三处四阶剩余特征与 p 处完整标记。对三处分歧的虚二次域、三处未歧的环类角、p 惰性且局部角指数 B，得到每个指数 A 的正则主系列有 ≫min{√(p/((A+B)h_c)),p/(c√D)} 个非零系统。阶大于四的主系列在同一嵌入消去相应有理点分量。

- [**R2119-a-class-number-test-for-every-detectable-rotation-order**](results/R2119-a-class-number-test-for-every-detectable-rotation-order.md) 已证明。给出每个满足孤立不等式的实际旋转阶 d 的判据。去掉二与 p 的环导子 c、对应阶类数 h_c、Λ=max(1,h_K² log p/√D) 满足 h_cΛ²≫d 或 c√DΛ≫p。若 h_c≤c₀d 且 c√D≤c₀p，则原 j 整且高至多常数倍 p² log p·max{√(h_c/d),c√D/p}。在此前大旋转各支上得到明确的对数损失。

- [**R2119-simultaneous-primitive-frequencies-by-isolation-of-a-single-cusp-direction**](results/R2119-simultaneous-primitive-frequencies-by-isolation-of-a-single-cusp-direction.md) 已证明。任意 m|p−1、d|p+1，令 E₀=2(p−1)(p+1)·2^{ω(m)+ω(d)}/(md)。若 E₀<p，固定真尖的首项在阶恰为 m 与 d 的频率上必有非零项，权重可取任意非零数。复单位权时这些项的平均模方与 p 之差至多 E₀。这消去了大旋转时主系列指数上的次幂损失。

- [**R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift**](results/R2119-relative-cubic-orientations-with-large-rotation-and-one-cyclic-shift.md) 已证明。二挠 S₃ 域与 Cartan 共用二次域 K、二处惰性时，若二挠三次角与阶至少 (p+1)/6 的实际旋转之积在二处未歧，则去 p 环导子 c 满足 D³c²≥p^{2−o(1)}。在二处两边均无三次惯性时，两个互补的三次接触积分别有此下界，总积 U 满足 D³U≥p^{2−o(1)}。二处同时三次分歧时，对指定方向成立。

## 当前缺口和工作文件

任意给定大素数未必落在该类，除掉三次惯性的步骤也不能直接除掉二次分歧。当前列数足够检测整性，但复端尚有 log log p 损失。

将同一惯性类用于实际导子的真极点与正接触，利用每个低层方向的有理性和尖点检测，再研究如何用更多剩余类提高秩数。

全局仍须同时处理整与非整 j、变化的实际 Cartan 域和单个任大素数。变化类群、共同商上的整点比较及全部极点深度是当前缺口。全局准确命题见 [GAPS.md](GAPS.md)，具体分支见 [open.md](open.md)，证明索引见 [results.md](results.md)。终端中断时用远程稀疏检出推送，现已恢复本地部分克隆。
