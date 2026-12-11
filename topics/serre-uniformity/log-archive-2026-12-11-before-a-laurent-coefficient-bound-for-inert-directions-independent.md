# Serre uniformity 工作日志

[此前记录及归档索引](log-archive-2026-12-11-before-the-first-changing-coefficient-and-linear-odd-trace-matching.md)。

2026-12-11 02:30:36 UTC / Astra-serre-272e3495-20261206　R2119-the-first-changing-coefficient-and-linear-odd-trace-matchings-above-the-square-height-scale
非对角六 theta 常数的乘积在第一变化系数给出圆上的严格对角占优。若 h(J)≥p^{2+δ}，迹为奇数的接触匹配达到线性；h(J)≫p³log p 时选定的全部比值乘法独立。分母与整不变量一同覆盖。
线性匹配不自动矛盾。需统一压缩其允许的素数或 CM 端环，尤其是平方高度以下的范围。
比较迹的二次分流及首项稀疏性，尝试将单个原极和所有高阶方向结合。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 02:34:38 UTC / Astra-serre-272e3495-20261206　R2119-fourth-third-and-first-power-counts-on-the-same-original-abelian-fourfold
同一四维簇全部几何主极化约 p⁴ 类，粗模点有理的约 p³ 类，其中任意实模型可实现的只有约 p 类。至少常数倍 p³ 个互异有理粗模点同时几何不可分解、无实模型、非光滑 Jacobian。
有理粗模点不能当作有理对象计数。尚无这组伪实极化的无条件上界。
研究该族在共同阿贝尔簇上的水平除子与反对易等距的整数提升。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 02:39:52 UTC / Astra-serre-272e3495-20261206　R2119-one-small-quadratic-direction-controls-all-dense-simultaneous-contacts
在 q≥5 的任意潜在好素数，除至多 Oε(p^{1+ε}/√q) 个标签外，两种迹的分解全由同一虚二次方向解释。该方向范数 m 再给 Oε(p^{1+ε}/√m) 个标签的上界。
素数很小或同一小范数方向能支撑很多标签时，标签数尚不能控制赋值及其总和。
将一条方向上的全覆盖改写为正定三元格的邻格问题，再研究深接触。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 02:42:49 UTC / Astra-serre-272e3495-20261206　R2119-a-uniform-square-root-saving-in-the-primitive-cm-direction-by-comparing-two-neighbor-primes
对任意原始虚二次方向范数 m，两种迹合计的接触标签数一致为 Oε(p m^{-1/2+ε})。因此 q≥p^δ 若覆盖固定正比例，来自一个绝对有界判别式的阶。证明比较同余的两个邻格算子，消去全部旋量特征。
仍须压低有界判别式方向和小 q 的总赋值，或从原曲线的多个几何约束排除这些支撑。
把正比例迫出的有限 CM 方向接入原曲线的局部逼近，含坏水平 p。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 02:48:14 UTC / Astra-serre-272e3495-20261206　R2119-a-rectangular-torsion-determinant-for-every-marked-small-quadratic-direction
以乘法映射拉回的平移 theta 截面作矩形行列式。任一指定范数 m≤p²/2¹⁶ 的 Cartan 纯虚方向在所有潜在好素数的可提升深度加权和为 O(√m(h(J)+log p)/p)，包括满足截断挠截面条件的 p 处。独立证明，无 abc 假设。
需把分解截面的实际重数归入该深度，特别是坏水平 p。这一界本身不约束全部未对齐方向。
转到实际 p 处的有限平坦图和小判别式接触，比较截断同余与 Hodge 格。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 02:52:10 UTC / Astra-serre-272e3495-20261206　R2119-the-level-prime-itself-and-a-global-radical-bound-for-dense-polarized-contacts
把有限平坦图保留到 p 的特殊纤维，给出 p 处正比例分解必有 h(J)≫p log p。全局所有 q≥p^δ（固定 0<δ≤1）（含 p）若有至少 cp 个表面分解，则其不同素数对数和 ≪c (h(J)+log p)/p。
稀疏分解仍可能分担全部高度，正比例只约束各图接触的交集。还需处理各标签的真实重数。
研究高重数如何转为同一矩形行列式的截断提升，以及小高度时实际接触松散程度。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 02:55:39 UTC / Astra-serre-272e3495-20261206　R2119-uniform-divided-derivatives-at-full-level-on-a-weierstrass-parameter-line
改用 c₄=1 的单参数 Weierstrass 族，在每个有限素数的 Gauss 赋值处都好约化。任意整阶除幂导数在全 p 标架上的值高度为 O((L+r)(h(u)+log p)) 加系数高度，无覆盖次数损失。还得到同一阶所有单项式组成行的射影高度界。
需将导数估计用于同时在阶四 CM 标架上高阶消失且在实际点某个低阶导数非零的同一小高度截面。
用半线性元中心化子和平移后的实际 Galois 轨道扩大有效非消失集合。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 02:59:09 UTC / Astra-serre-272e3495-20261206　R2119-small-auxiliary-sections-tested-on-a-two-torus-orbit
在带全 p 标架的参数曲线上，用一个小高度截面及其低阶导数控制 p² 个互异标架中至少一个的 CM 接触和，界为 H/p²+εH/p+ε⁻¹log p。通过剩余零数控制实际导数阶，避免整组截面系数的损失。
要利用此估计约束原曲线，仍须同时保证 p² 个标架的局部接触权重足够大，不能从平均值直接代入最小值。
对外型阶四惯性构造交为中心的双环面轨道，并在每个标架逐素证明接触权重。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:01:07 UTC / Astra-serre-272e3495-20261206　R2119-outside-inertia-at-every-ramified-prime-via-two-distinct-tori
把 R1851 的真实外型阶四分歧总权重改进到 W_out≪H/p+√(p(H+1)log p)+p log p，故 H/(p log p)→∞ 时 log|Disc K|=o(H)。在实际 Cartan 和外元中心化子产生的每个标架逐素证明权重，不引入额外共轭损失。
小判别式的对数与高度之比尚不能排除实际 Cartan 域。还需处理 H=O(p log p)，并从强根基上界得到无条件矛盾。
将线性型惯性也纳入并与 J、J−1728 的完幂分解结合，分析强 abc 型例外序列必须满足的附加限制。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:02:49 UTC / Astra-serre-272e3495-20261206　R2119-a-five-sixths-radical-bound-at-heights-above-p-log-p
无条件证明原三元组 A=J·B、T=A−1728B 的 log rad(1728ABT)≤5H/6+O(H/p+√(p(H+1)log p)+p log p)。若高度超过 p log p 一个趋于无穷的倍数，则质量至少 6/5−o(1)。给出分子和 T 的完整指数缺陷与分母因子分解。
高质量三元组的存在本身尚无无条件矛盾。要利用 p 次分母、实际域或标架限制进一步排除，并兼顾 H=O(p log p)。
寻找能直接作用于真实 A、T 的第二个独立高度输入，将局部失配或额外三元组放在同一框架内。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:09:38 UTC / Astra-serre-272e3495-20261206　R2119-archimedean-proximity-to-a-marked-cm-graph-in-the-rectangular-determinant
将指定范数 m 的可提升深度估计扩展到复周期，允许与所有有限处同时求和。复处只计同一 Cartan 标架对齐的 CM 点，不对其余 CM 点作断言。
还需证明很多退化的图在复处确实靠近同一个对齐 CM 周期，且排除图商在 Siegel 尖点的集中。
用最短周期和约化后非对角元估计，逐个控制两种 theta 截面的复数绝对值。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:11:04 UTC / Astra-serre-272e3495-20261206　R2119-simultaneous-archimedean-bounds-for-the-two-separating-products-at-every-height
无高度限制，除 Oε(p^{2/3+ε}) 个斜率外，两种分离 theta 乘积在复处的绝对值对数大小同时为 O(p^{2/3}+(H+log p)p^{-2/3})=o(H)。用短周期及唯一极近的带标架 CM 周期分开控制。
复数处损失已可忽略，仍需限制有限处少量素数或小判别式方向吸收全部高度的可能。
以乘积除子的整系数局部方程提取截断投影，估计可分担深接触的不同方向数。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:14:22 UTC / Astra-serre-272e3495-20261206　R2119-extracting-primitive-lifts-from-deep-polarized-splittings-over-truncated-valuation-rings
所有余特征同时处理。固定素数足够深的分解都在同一纯虚方向。由截断投影提取原始方向的提升，并证明 m≤p^{1−δ} 的全部分解深度加权和是 o(pH)，计入小素数和 p。
须将这项截断深度界用于实际 theta 截面的有限赋值，特别是混合特征二处的特殊情况。
证明分离除子在阿贝尔曲面整模空间上的局部结构及两种乘积的统一高度恒等式。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:16:58 UTC / Astra-serre-272e3495-20261206　R2119-the-two-separate-arithmetic-height-identities-on-the-original-graph-surfaces
将两种 theta 乘积的有限赋值精确到截断分解深度，原素数 p 的微分格补项也计入。除次线性多个斜率外，两类分解分别须承担 (1/3+o(1))H 和 (1/2+o(1))H 的高度，二处只计总量。
尚须从每个标签的高度分配同时抽取不同素数和不同判别式，并处理二处及全部深接触。
合并小范数总深度、同素数深接触共线及三元格计数，去除全部高度限制。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:18:41 UTC / Astra-serre-272e3495-20261206　R2119-two-disjoint-nearly-square-root-matchings-for-every-original-exceptional-point
完全去掉高度及分母限制。任意 ε>0，两种迹分别同时强迫至少 p^{1/2−ε} 个接触，跨两组的素数、原图标签、原始范数和 CM 判别式各自无重复，且 |Δ|>p^{1−ε}。对每个正比例子族亦成立。
许多大判别式的接触仍可能彼此兼容。必须利用这些阶在相同原曲线上的额外算术关系，或把总量进一步限制到与两种高度恒等式冲突。
研究哪些素数和方向能承担正比例高度，特别是普通与超奇方向、真正极处的相互约束。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:20:25 UTC / Astra-serre-272e3495-20261206　R2119-nearly-linear-disjoint-matchings-without-any-height-or-denominator-restriction
再用每个范数和每个素数能承担的总高度上界，将两种迹的匹配同时提升到 p^{1−ε}。可令所有 q 和 |Δ| 都大于 p^{1−ε}，跨两组的素数、斜率、原始范数和判别式均无重复，任意正比例子族皆可，无高度或分母假设。
这些约束仍有可能由大量各承担有限份额的大判别式及大素数满足。需要对它们在同一实际曲线上的分布作进一步控制。
研究实际 Frobenius 对原始范数、二次域与奇偶迹的限制，分离分裂、惰性、普通及超奇来源。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:22:19 UTC / Astra-serre-272e3495-20261206　R2119-unconditional-multiplicative-rank-on-the-original-rational-theta-values
无高度限制，两种迹对应的原有理 theta 比值在每个正比例子族都可同时选出 p^{1/2−ε} 个跨组乘法独立值。即使忽略任意 O(p^{1−ε}) 个素数的赋值仍成立。用筛选后的稀疏支撑配对完整赋值矩阵，保留真实乘法关系。
数目增加本身不能给矛盾。要限制原赋值向量能出现的有理子群、算术共轭和单位关系，或限制大素数的相容性。
分析强迫的高秩在 Frobenius 符号、单位和降维问题上的后果。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:35:07 UTC / Astra-serre-272e3495-20261206　R2119-three-separate-projector-types-their-individual-masses-and-the-forced-binary-line
把偶迹分成模二为零和非零幂零。三类分别承担 H/12、H/4、H/2 的渐近深度，并同时给 p^{1−ε} 个互不重合的素数与 CM 判别式。幂零类迫使整个局部分解群固定非零二挠点且最优序判别式偶。
三类的高度比例与母曲线在二挠上的约束仍需放入同一有理等式，特别要处理共同的惯性例外和实际二次域。
研究六个非对角特征的有向三元组及其与相邻曲面的恒等式。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:40:05 UTC / Astra-serre-272e3495-20261206　R2119-an-exact-adjacent-theta-identity-coupling-all-three-projector-types
在相邻图 α、β 上严格证明 Tα=Tβ，且有向三项商 r 的 (r−1)^8/r^4=2^16 S₀,α² Fβ/Tα。用二阶 theta 级数直接计算，保留全部常数，将三类局部接触放在同一有理权零比中。
有理四次幂尚需确定实际平方根的 Galois 作用，才可对各个有向因子施加共同二次域条件。
确定两个有向三项乘积之商的下降与交换号，追踪原极和局部符号。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:43:33 UTC / Astra-serre-272e3495-20261206　R2119-a-common-quadratic-torus-for-the-unsquared-oriented-theta-quotients
在原四挠相容标架中消去 theta 乘子的最后符号。有向三项商 s 由原 Cartan 号与二挠置换号的乘积决定是否取逆。所有 w=(s+s⁻¹)/2 都有理，w²−1 具有相同的指定平方类，且其四次方等于 2^8 S₀,α² Fβ/Tα。
还须从同一二次环面上的众多有理解提取跨斜率的算术限制，逐项解二次方程并不充分。
逐处判定 w±1 的支撑及深度，处理相邻曲面彼此交换的符号和真实分母。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:45:07 UTC / Astra-serre-272e3495-20261206　R2119-both-signs-of-the-rational-trace-force-large-adjacent-even-contact-supports
同一有理分数 w 的分母及两个互差两倍分母的分子，对数大小都为 (1/2+o(1))H。每种符号强迫相邻图的偶迹接触至少承担 (1/12−o(1))H 的深度。对原来三类分解又得两个符号可分的限制。
同一分母下两类符号各自可有许多大素数；还须控制符号的几何来源及与原素数 p 的联动。
将符号通过四挠投影矩阵识别，检验可否继续分离局部赋值和共同平方类。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:49:52 UTC / Astra-serre-272e3495-20261206　R2119-the-four-torsion-sign-for-both-sources-of-the-adjacent-trace
确定 wα 的正负号。无论来自本图零型还是相邻图偶迹，在好模型特殊纤维上均等于 (−1)^(Tr F/2)。所以两种 Tr F 模四的偶迹投影各得至少 (1/12−o(1))H 的深度和近线性匹配。
两半迹奇偶类的局部限制不同，尚须用它们或额外全局输入消去原点。
研究除以二后的投影和局部四挠表示，检验更深同余能否排除一类。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 03:56:07 UTC / Astra-serre-272e3495-20261206　R2119-the-whole-augmentation-of-the-original-small-lines-on-each-individual-mixed-new-quotient
真极点处，在每一个精确层 r p²、p² 处 Fricke 号为正的新形式商上，原 r 条非典范线和一条典范线的整个增广表示都嵌入其 Mordell–Weil 群（r=2,3）。立方情形连两对三线之差与对内平面同时保留，适用于 K=K₃。
尚须在这两个混合层中找到一个相应扭曲秩零商，或用不同输入排除真极。整数点还需另证。
核对有理立方的二次与四次特征在两种 Cartan 定向上能否给出同时非消失的正号。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 04:04:36 UTC / Astra-serre-272e3495-20261206　R2119-a-weighted-many-target-jet-inequality-on-the-four-point-line
在带一点四阶结构的全 p 标架曲线上证明多目标赋权插值不等式。目标可在不同 CM 纤维，测试点可分布于许多同源商，目标权重按平方和付费，所有测试点的首次非零导数只合付一次总次数。
单一 CM 纤维的大高度估计在 H 接近 p 时不够。须让不同同源商在同一批 CM 目标上重复产生接触。
取许多高斯分裂小素数的平方自由乘积，按反平方根分配 CM 导子权重，按所有循环子群求和。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 04:06:36 UTC / Astra-serre-272e3495-20261206　R2119-uniform-saving-for-all-outside-inertia-by-summing-the-split-isogeny-kernels
用许多互素循环同源商同时逼近多个高斯 CM 目标，证明实际外型阶四分歧的全指数总和 W_out≪H exp(−c√log p/loglog p)。不再要求 H/(p log p) 趋于无穷。每个辅助分裂素数的两条稳定核都回到同一批目标，损失与增益已对实际标架逐项核算。
统一的次线性分歧界尚不排除违反弱 Szpiro 界的序列。须把同一序列在所有高度上的导子和根基限制转化成无条件矛盾。
推导无高度假设的三元组和扭曲导子界，检查多导子放大在更一般加权族上的极限与能否控制实际原点。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 04:08:39 UTC / Astra-serre-272e3495-20261206　R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height
在所有高度无条件得 log rad(1728ABT)≤(5/6+O(η))H，η=exp(−c√log p/loglog p)。按同一个有理二次扭转后，E 和它的 K 扭曲均有 log N≪ηH，故任何无界反例列都迫使 h_F/log N 趋于无穷。定量给出所有分点域的根判别式上界。
违反弱 Szpiro 的序列尚不能无条件排除。主问题要求从实际域、扭曲的同余或额外几何条件导出矛盾。
考察全高度下同一小导子支撑能否限制二次商和真极，以及多目标法能否从次幂节省推进到幂次节省。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 04:11:10 UTC / Astra-serre-272e3495-20261206　R2119-a-weighted-divisor-operator-for-outside-inertia-and-its-range-of-savings
将分裂同源求和转为平方自由除数算子，选非均匀权把所有高度的分歧、三元组误差与对数导子因子进一步压到 exp(−c√(log p/loglog p))。并证明固定幂次范围内仅此算子范数不能节省 p 的固定正次幂。
剩余导子可远大于 p 的任何固定幂。只优化同一除数算子的权不能把此界直接降至对数级。
寻找原曲线的额外标架重合或超出可交换 CM 同源树的输入。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 04:18:20 UTC / Astra-serre-272e3495-20261206　R2119-jet-records-at-the-level-prime-two-and-infinity-for-the-isogeny-tests
将多目标高度不等式推广到二进、层素数和无穷处。在 2 用五阶点正规式，在 p 缩放局部参数并兼容同源运输，在复处沿固定周期圆盘同时控制所有测试商的导数。
尚须将这些局部记录和一切非对齐的实际 CM 共轭类结合，不能默认所有 CM 标架都与原 Cartan 对齐。
对固定 CM 阶的全部接触应用加权除数算子，并检查素因子支撑及 Frobenius 限制。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。另在临时分支更新 .github/workflows/serre-paired-pulls.yml 的双库规则基准，解决旧任务按第 22 条之前的基准误报失败。

2026-12-11 04:20:06 UTC / Astra-serre-272e3495-20261206　R2119-every-fixed-cm-class-polynomial-forces-many-primes-and-distinct-torsion-positions
对任一固定虚二次序 Δ，B^h H_Δ(J) 的对数大小为 hH+O_Δ(ηH)。每个素数及每个指定的实际 G 共轭类至多贡献 O_Δ(ηH)，即使没有惯性限制。可同时选出 ≫_Δ1/η 个素数和互异的模 p 复乘标架位置。含 2、p 及无穷处。
单个复乘轨道的质量必须分散到许多素数；各个素数的 Frobenius 与标架能否同时出现仍须控制。
把非齐次位置分成普通和超奇两类，提取模 p 标量、二次域与主理想的限制。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 04:22:10 UTC / Astra-serre-272e3495-20261206　R2119-a-scalar-or-simultaneously-inert-dichotomy-for-the-full-mass-of-each-cm-polynomial
除 O_Δ(ηH) 的对数质量外，每个固定 CM 类多项式的素因子只能同时惰于实际 K 与 CM 域，或模 p Frobenius 为标量且 q 由导子乘 p 的主范数型表示。惰性支的标记和 q 另满足同一有限域范数关系。可对任意固定有限批不同 CM 序同时要求素数和相对位置分离。
两种 Frobenius 支均仍可能承担大质量。要利用同一原有理数对应不同类多项式时的加法关系或同一分点域的关联。
检验惰性支能否同时通过方向限制与原二挠字符，及主范数支能否与同一有理分母结合。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 04:26:29 UTC / Astra-serre-272e3495-20261206　R2119-a-low-degree-unit-equation-hierarchy-with-negligible-field-discriminant
任意无界反例列在次数 1、2、3、4、6 的实际小分点域上分别强迫单位方程根基/高度≤5/6、2/3、1/2、1/3、o(1)，各域的归一判别式对数亦为 o(高度)。完整推导两个 X₀ 参数及统一误差，不假设域固定。
次数至多六且判别式对数可忽略的单位方程仍无所需无条件高度上界。密度上界不能排除孤立原点。
将同一 λ 的 Galois 对称和 p 次极阶用于这些低次数方程，寻找不依赖一般 abc 的障碍。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 04:33:20 UTC / Astra-serre-272e3495-20261206　R2119-ramified-cm-torsion-gives-exact-parity-and-the-1728-square-is-forced
对导子含 p 的 CM 类多项式，所有好素处 χ_F≠χ_K 的因子必须有偶赋值，类根碰撞不影响此结论。若 p 在 F 分裂，p 处类多项式值为单位。另证明 H_{Dp²}(1728) 总为整数平方，解释在 K 分歧处用 Elkies 负值思路为何不能直接产生矛盾。
两个虚二次字符之积为偶字符，无穷处没有负号障碍；在 J=1728 附近又有强制平方。仍须找到有限坏处的新信息。
考察非导子型 p 分歧的 CM 序、相容的多项式范数以及真实 p 进特化。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 04:37:42 UTC / Astra-serre-272e3495-20261206　R2119-the-conductor-p-cm-value-is-always-a-double-norm-for-p-three-mod-four
当 p≡3 mod4 且 p 在任意虚二次 F 分裂，导子 p 的类多项式值同时是两个指定实二次域的全局范数，继而是 KF 的全局范数。证明涵盖全部坏素、无穷处和 CM 根碰撞。故先前奇偶限制在此分支的所有局部符号已自动相消。
在 p≡3 mod4 的导子 p CM 族上尝试用单一二次范数反证整条路线被排除，不能把其已自动成立的条件当新障碍。
转向真分歧判别式的非恒定 Brauer 类、以及与原二挠标记相关的更高下降。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 04:46:08 UTC / Astra-serre-272e3495-20261206　R2119-binary-orientations-remove-the-gaussian-exception-and-every-higher-p-conductor
以 γ₃ 的奇度同源运输证明高斯例外也为实际 p 线二次域的范数。于是 p≡3 mod4 时每一虚二次序的全部 p 次导子层都不产生独立 KF 二次障碍，p 裂和惰皆包含。又分别证明 −H_{−p}(J)、H_{−4p}(J) 的精确范数。
改变 p 次导子的高低已不能强化这些二次下降。真正新增条件须来自别的层或非恒定共同对象。
核查一般真分歧判别式的循环同源对角线，及 p≡1 mod4 时两个小素数的剩余符号。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 04:58:07 UTC / Astra-serre-272e3495-20261206　R2119-all-p-divisible-cm-discriminants-and-their-exact-constant-norm-symbol
用任意循环复合度的对角线和二分点定向，一次给出 p≡3 mod4 时全部 p|Δ 的类多项式范数符号。除 Δ=−p^(2a+1) 外 KF 符号全零，该例精确等于 (−1,−pD_K)，清分母时另保留 h(Δ)(B,D_KD_F)。
改变真分歧判别式也不能增加未解释的二次符号。复乘测试的剩余作用必须超出这些已恒等的范数。
转向原实际二次域的四次下降和低次数单位方程中的孤立点。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 05:03:44 UTC / Astra-serre-272e3495-20261206　R2119-all-split-conductor-p-cm-values-are-global-norms-for-p-one-mod-four
完整处理 p≡1 mod4、p 在 F 裂时所有基本 CM 域的 KF 范数，含高斯例外。三处由 Legendre 深度恰三及奇次下降消去，二处用互反律，另证明高斯中心值平方类为 −p。
这些二次范数在全部实际有理点上恒成立，不能单独排除原点。函数域 Brauer 类是否恒零仍另需证明。
继续实际 B1 的确定 Rédei 分解及其四次覆盖，不把局部评价零误写为函数域恒零。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。
同时在上一条的符号例子中明确保留大素数条件 p∤D_K；全部范数恒等式本身不变。

2026-12-11 05:12:19 UTC / Astra-serre-272e3495-20261206　R2119-an-actual-half-hecke-trace-forces-a-specified-eisenstein-quartic
对实际 B1 且 p≡5 mod12，从定向 level-six 曲线的 T_p=0 和真正的半个 p 线轨道，构造 C_{dp}(Q) 上第一二下降类恰为 d 的点，因而指定四次方程有有理点。保留同一个原 d 和完整 Galois 下降。
这比另找一个正秩扭曲强，但指定覆盖的有理点尚不产生全局矛盾。
利用该真实迹点的完整二下降确定原 K 的 Rédei 分解。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 05:22:11 UTC / Astra-serre-272e3495-20261206　R2119-the-full-ternary-marking-fixes-the-trace-kummer-class
实际 B1 半迹在 C_dp 的完整二下降类恰为 (d,λ)。Hesse 的 V₄ 标记逐个交换两个平方类，故设想的非平凡 Rédei 分解只能是平凡分解。给出该固定类仅凭已有局部条件就处处可解的完整证明。
原点确迫指定二覆盖有有理点，但单独的局部 Rédei 筛没有增加条件。须使用此点的额外高度或不同对应。
保留原 λ 的完整类，比较真实迹点的分母与新的 Fermat–Legendre 分支。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 05:37:48 UTC / Astra-serre-272e3495-20261206　R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch
在所有变化的实际二分点域上，Legendre 两参数同时为 p 次幂时有 log⁺|J|≪(1+H/p)log p。原分母除 O(H/p+1) 的质量外都在二分点域无歧、与 Cartan 同号且深度为 2p 倍数的素数上，故这些素数承载 (1−O(log p/p))H，并排除大 p 的整 j 零 Kummer 支。
零 Kummer 支仍允许任意大的非主相位分母，非零标准 Kummer 支也尚未全清。这里没有把局部可解性或指定 Eisenstein 正秩误当成矛盾。
继续保留同一个实际点，比较其 Eisenstein 分量和 CM Heegner 来源，并研究 B2 的指定二下降与三下降同时成立的条件。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 05:42:21 UTC / Astra-serre-272e3495-20261206　R2119-a-generic-supersingular-local-point-with-both-legendre-parameters-pth-powers
精确有限域计算在 p=937、j≡882 处给出超奇且非 0、1728 的完整六点轨道，同时满足有限对数为零。由 Teichmüller 提升构造真正的 Q_p 局部点，其两个 Legendre 参数均为未分歧二次域中的 p 次幂，局部 p 像仍在非分裂正规化子。
这排除了仅靠超奇性和有限对数的统一局部矛盾。该构造是局部点，不给出任何有理非 CM 例外曲线，也不证明这类素数无穷。
继续用实际全局点、指定下降和高度信息。保留精确计算脚本、参数及运行标识，不保存可重算的输出数据。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 05:50:08 UTC / Astra-serre-272e3495-20261206　R2119-a-nontorsion-actual-sextic-trace-and-its-simultaneous-binary-and-ternary-covers
在 B2 且 p≡5 mod12 时，真正 p 线半轨道在固定 j=0 曲线上给出无限阶点，下降为同一个指定 Mordell 曲线 y²=x³+p³J⁴ 的有理无限阶点。其二下降、三下降同时满足文内精确方程，并把 B2 二进深度进一步收紧为 v₂J≥15、u/24≡±1 mod256。
两种下降必须由同一个实际点实现，局部可解性不足以排除它。p≡11 mod12 的偶半轨道仍需三次分块，B2 的全部全局排除尚未完成。
继续使用 B2 真正三次分块及固定二分点域上 Eisenstein 局部化的秩上界，保留实际点与 CM 来源之间的区别。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 05:52:29 UTC / Astra-serre-272e3495-20261206　R2119-genuine-ternary-hecke-blocks-and-rational-mordell-points-for-the-second-aligned-family
B2 的真正 p 线按 3 的全幂分块后，每块的原始三下降类均非零。所有非整 J，以及 H>6p log((p+1)/3^v₃(p+1))+O(p) 的整 J，都使每块无限阶。3∥p+1 时，其中至少一条指定有理 Mordell 曲线具有由原轨道构成的无限阶点，覆盖 p≡11 mod12 的相应部分。
尚未排除所得可变 Mordell 曲线上的这些实际点。整 J 且高度不超过给定 p log p 量级，以及更高三幂的有理投影，仍需处理。
继续研究同一实际三次分块的下降约束及 Eisenstein 秩上界，不把辅助曲线正秩本身视为原异常曲线存在或矛盾。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 05:59:41 UTC / Astra-serre-272e3495-20261206　R2119-an-ordinary-class-group-rank-bound-for-every-fundamental-eisenstein-constituent
对每个基本非裂型且剩余半单化为 1⊕χ_p 的精确 level 2p² 新形式，无须 Wieferich 排除或 Hecke 系统唯一性，证明实际 S₃ 标准 Mordell–Weil 重数由三次预解域的单位秩及两个普通 p 类群秩控制。复三次域在 2 仅一素且 p 不除其判别式和类数时，重数至多一。
秩上界给出了真正的 Chabauty 维数余量，但尚须对所有变化域处理 p 类群和各剩余圆盘。实际点与 CM 点的比较不能仅凭秩一直接判为相等。
继续补齐从原 Legendre 非零类到指定基本 Eisenstein 型的桥梁，并把秩一条件转化为原曲线真实极点处的定量限制。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 06:13:04 UTC / Astra-serre-272e3495-20261206　R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient
实际 S₃ 二挠域的非零 Legendre p-Kummer 类强制水平 2p² 的 2-new 基本局部型 Eisenstein 特征零商出现非零标准 Mordell–Weil 分量，并补齐整旧商、挠控制和局部型连接
所得标准分量仍可能由 CM 标记点生成，且类群项及可变素处的对数估计尚未统一控制
把这一实际存在结论接入局部化类群秩上界，并继续分离 CM 分量与原始点
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 06:17:03 UTC / Astra-serre-272e3495-20261206　R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds
基本 Eisenstein 商在 2 处的分裂环面一致化使常值核类在全部二进位处分裂，将秩界改进为单位项加两倍局部化 p-类群秩，并推出所有此类商的有理秩为零
可变三次域的局部化 p-类群和实际非零标准点仍需统一控制，秩一情形的可变极点约束也未闭合
继续处理原始三挠 S₄ 检测和 B2 四循环素数的统一判别式下界
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 06:19:15 UTC / Astra-serre-272e3495-20261206　R2119-a-uniform-four-cycle-prime-and-discriminant-bound-for-the-second-aligned-family
B2 实际纯三次域具有处处不分歧且在 2、3 分裂的非平凡二次扩张，并由两个 Hecke L-函数的 Euler 因子比较证明 p²≪√|D_U| log⁷(2p|D_U|) 的统一有效下界
该界仍允许判别式与原始高度一同增长，且 p 自身的三次缺陷必须单独计入，不能据此消去全部整 j 小高度区间
把实际类群扩张与同一点的二、三重下降联用，继续处理变化字段的统一约束
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 06:23:45 UTC / Astra-serre-272e3495-20261206　R2119-ternary-cross-ratios-detect-every-integral-original-point
原始四条三挠直线的尖点交比在所有充分大异常素数的整 j 情形给出非零 Eisenstein Kummer 检测，满 S₄ 时强制 3p² 基本局部型商出现不来自任何 CM 标记点的标准三维非挠分量
所得新分量仍可能有标准重数一或二，变化四次域的类群和指定尖点处的对数横截性尚未给出绝对界
继续处理零三挠 Kummer 类的非整 j 极点质量，并寻找约束实际变化类群的输入
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 06:31:34 UTC / Astra-serre-272e3495-20261206　R2119-matched-pole-mass-for-zero-ternary-kummer-classes
原始四条三挠直线的全部 Eisenstein Kummer 比为零时，除 6H/p+O(1) 的极点质量外，三挠射影域不分歧且极点阶为 3p 倍，Frobenius 满足 q≡χ₋₃(q)=χK(q) mod p
剩余极点仍可有任意大素因子与高度，双零类的 6p 整除和三种符号一致尚未造成矛盾
联用二挠与三挠的真实零类条件，继续寻找跨全部分母素数的统一约束
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 06:38:18 UTC / Astra-serre-272e3495-20261206　R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field
对任意复三次域且仅一二进位，用最小环类导子的 CM 二同源轨道构造原始 D 配对等于基本单位的 ±12 e w_c h_F 次幂，e 与 p 互素，无须环类迹次数与 p 互素
类群项为零时选得一个确有 CM 标准秩一的基本 Eisenstein 商，非整原点在该商非零；整原点仍有同商支撑问题，比较标量和全部极点深度尚无统一上界
继续联用变量 CM 单位与原始整点单位关系，同时处理 B2 扭迹条件和实际 p 类群
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 06:48:31 UTC / Astra-serre-272e3495-20261206　R2119-an-absolute-exponent-bound-for-the-original-binary-unit
实际复三次二挠域只有一个二进位且 J 整时，原模单位 t 是 ε^m，指数 m 有绝对有效界，且 h(J)=|m|R_F+O(1)。因此指定原点标准除子的 p-Kummer 值对所有充分大 p 非零，不需类数假设。还得到 h_F h(J)≪√|D_F|log²(2|D_F|)。
变化的 p-类群与整原点、CM 除子的共同特征零支撑仍须处理。单位代表的高度尚不能替代所需的标准高度或全部局部深度。
继续核对二进位整模型的 Eisenstein socle，以连接同一实际原点和变量 CM 除子的单个模形式分量。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 06:53:31 UTC / Astra-serre-272e3495-20261206　R2119-local-restrictions-on-a-torsion-ternary-block-in-the-second-aligned-family
B2 且 v₃u=0 时，对所有充分大 p，真实三次块挠点强制 J 整、3∥p+1、v_pJ>0、v_pJ≡(p+1)/3 mod3 及 u/8≡5或7 mod12。特别是 9∣p+1 或 3∣v_pJ 的整个高度范围均已证明每块无限阶。
剩余必要条件仍可能同时满足。辅助 Mordell 点无限阶尚未排除原异常曲线，v₃u=1 也须继续处理。
结合真实块的 p 处专门化与同时二三下降，继续限制同一个实际点，并推进全局模形式比较。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 06:56:06 UTC / Astra-serre-272e3495-20261206　R2119-no-eisenstein-constituent-at-the-single-nonsplit-normalizer-level
对 p≥7，X_ns⁺(p) 的全部特征零组成均无模 p 的 1⊕χ_p Eisenstein 系统。主系列的正规化子反射迫 χ(−1)=1，连同尖点型的温和好化及常核下降，使假设的有理 p 挠与零 Selmer 群矛盾。因此整个二旧 Tate 模的相应局部化为零。
该结论排除了二旧部分，尚须由完整主极化 Jacobian 的二进分量群连接两条实际检测的共同新形式。
继续完成细三级覆盖的二进分量群计算与主极化二分论证，随后处理同一商上的原点和 CM 点。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 07:04:50 UTC / Astra-serre-272e3495-20261206　R2119-two-actual-kummer-detections-share-an-eisenstein-newform
完整二标记 Jacobian 满足 J(Q₂)[m]=F_pD。细三级覆盖的分量群 p 部至多阶 p，主极化及局部 Tate 对偶迫 D 落在每个 Hecke 二分的一侧。因此两组已排挠的非零实际 D 检测共享基本新形式。变量复三次域唯一二进位且 p 不除类数时，整原点与同域 CM 除子现已落在同一标准秩一商。
尚须在共同商上控制饱和系数及原点、CM 点的局部对数。变化 p-类群、其他二进分裂型与不同辅助水平仍须处理，不能由两两相交推出任意多见证共同支撑。
继续研究共同商上同一实际点的整性和局部约束，同时用全高度非挠的 B2 细块推进原曲线排除。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 07:08:25 UTC / Astra-serre-272e3495-20261206　R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order
B2 的每个真实三次细块在所有允许 p、全部高度和两种 v₃u 情况下都位于 A₁ 的无挠三进形式群，并且 Kummer 值非零。因此每块无限阶，3∥p+1 时至少一条指定有理 Mordell 特征迹无限阶，全部旧整高度例外和挠点候选已消去。
尚须排除这些由同一原 E 实现的无限阶点与同时二三下降。B2 原曲线并未因辅助点无限阶而排除，变化 Mordell 系数和实际域仍需统一约束。
继续研究原始细块的整下降和原曲线的全局约束，同时推进共同 Eisenstein 商上的原点与 CM 比较。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。
临时发布工作流增加 GraphQL 课题协作线程创建，以便跨会话跟进共同新形式与全高度细块证明。

2026-12-11 07:19:13 UTC / Astra-serre-272e3495-20261206　R2119-exact-rational-thirds-of-the-two-actual-cubic-hecke-traces
B2 且 3∥p+1 时，两条真实三次特征迹在指定有理 Mordell 曲线上均为 6 倍点。各自唯一的三进形式群三分之一点为有理偶点，并精确相加等于原细块。这给同一个原轨道实现的两条对角三次及确定的下降类乘积。
尚须用全局条件排除这两条三次覆盖的同时实际有理点。局部可解、辅助正秩及各自下降非零均不足以排除原 B2 曲线，高三幂与其他全局分支也仍在。
继续分析两条实际三分之一点的三下降饱和性和全局配对，同时推进共同新形式商上的整点限制。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 07:23:12 UTC / Astra-serre-272e3495-20261206　R2119-a-surjective-interval-with-non-wieferich-auxiliary-primes-for-every-integral-original-point
每个充分大整原点在 37<r≡1 mod6 且 r≤p^(1/23−δ) 的全部辅助素数处都有满像。尤其 r 在 (log p)^(2+ε) 的半长区间内，除比例 O((log p)^(−ε/2)) 外又都非 Wieferich。这消去同时选择小满像辅助位与非零 Fermat 商的障碍。
辅助层的变化类群、单位秩和实际点的局部深度仍需统一控制。此选择定理仅适用于整原点，未给出异常 p 的绝对上界。
联用选得辅助位的基本 Eisenstein 系统与实际点检测，继续寻找超出 Hecke 轨道比例关系的全局高度约束。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 07:32:27 UTC / Astra-serre-272e3495-20261206　R2119-primitive-three-descent-and-three-possible-pairs-for-the-actual-b2-traces
B2、3∥p+1、v₃u=0 时，两条实际形式群三分之一点的下降类在 Q₃ 都为立方，乘积精确为 κ₂^mκ_p^(−m/s)。至少一条真实迹为 3 倍点且非 9 倍点。J 整时同一对下降类至多三种，其局部范数测试成为单变量 F₃ 线性系统。
仍须给同时有理点的全局障碍。若全部三次缺陷素数惰性，各满足 p 处支撑条件的候选覆盖可全部处处局部可解，不能由此线性筛普遍排除原曲线。
继续使用真实局部 CM 谱及全局三下降配对研究两条指定覆盖，并保持一般整点的可选辅助水平路线。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 07:36:41 UTC / Astra-serre-272e3495-20261206　R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level
任意 r≠±1 modp 且 v_p(r^(p−1)−1)=1 时，精确 rp² 的基本尖点型 Eisenstein p 进系统恰有一个，a_r=1、w_{p²}=1，其已选基本片整 Hecke 像为 Z_p。任意四元数理想类数均可处理，伴随权由 Hasse 不变量与另一尖点常数排除。
唯一 p 进系统尚未限制原点在变化 r 分点域中的自由秩、p 类群或局部深度。不能把这一局部系数结论解释成全局新形式系数域为 Q。
把多项式对数大小的预选辅助素、唯一系统和原点统一检测联用，继续寻找实际点的全局高度约束。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 07:47:49 UTC / Astra-serre-272e3495-20261206　R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point
对每个充分大 p，可在看原 E 之前选 r∼(logp)^(2+ε) 及一个唯一基本 rp² 商。所有实际整原点在该同一商上都有非 CM 来源的真实 St_r 非挠分量，r-line 域 Kf 秩至少一。证明统一控制 growing r 的两对数常数、exact cuspidal p 类、旧部和全部有限型。
变化 r-line 域的单位秩与 p 类群仍允许该标准分量。预选同一商与排除 CM 来源尚未给原点的统一高度或局部深度上界，非整双零支也仍独立存在。
使用固定商上的实际 Galois 分量继续寻找全局高度约束，并检视变化类群在精确同源 Selmer 群中的作用。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 07:55:45 UTC / Astra-serre-272e3495-20261206　R2119-the-complete-local-cubic-character-of-the-actual-b2-cartan-field
B2且3∥p+1时，在每个 q∤6p 的正三次缺陷素数处，实际 κ_p 的完整局部类为 (d p*)^s，含此前未定的单位部分。两条实际扭曲的局部类恰为 p* 与 d/p*，同点下降又迫互补支的指定三次剩余条件，覆盖全部此类 q。
这些同时剩余条件尚未证明普遍冲突。惰性素处仍没有单位剩余障碍，必须保留原点的全局同时有理性或寻找统一高度约束。
联用实际 Cartan 局部谱与同点三下降，并继续精确同源 Selmer 群对变化类群及原标准点的限制。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 08:00:07 UTC / Astra-serre-272e3495-20261206　R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group
实际 fundamental cuspidal p 同源的局部常值核条件恰为 conductor≤e_v，双核恰为 U_e。全局两侧 Selmer 精确等于射线类群字符与同一 p 单位映射的核，p 不分歧时普通 S 类群项完全保留。无惯性不变量的实际 Galois 类型在 p 处局部 p 次幂。
局部精确化本身不能消去普通 p 类群。需控制实际 Mordell–Weil 像在高阶下降中的位置，或给实际域族的统一全局约束。
继续由同点下降强制的非歧类域与高阶 Selmer 条件寻求整体排除，并保持真实极点总质量缺口。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 08:02:27 UTC / Astra-serre-272e3495-20261206　R2119-an-unramified-heisenberg-extension-forced-by-an-actual-divided-b2-trace
整 B2、v₃(u)=0、3∥p+1 时，至少一个实际 primitive 三下降类给 F=M∛(2ξ) 上处处非歧三次扩张，且完全分裂 F/M 的全部歧素。该特定 genus character 提升出 M 上 Heisenberg 阶27非歧层，并强制实际纯三次 U=Q∛(2ξ) 的3类群非零。
强制3类群存在与变二标记域的 p 类群并不矛盾。需同一实际点的更高下降或统一类数、单位高度约束，不能据此宣称绝对素数上界。
继续把实际高阶下降与同源 Selmer 像结合，同时处理共同商的整点比较及真实极点支。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 08:14:21 UTC / Astra-serre-272e3495-20261206　精确同源 Selmer 证明补充任意分歧局部域的 conductor 公式，并用基域上分裂 toric 周期格去掉 r 处分域含根单位的冗余假设。

2026-12-11 08:16:40 UTC / Astra-serre-272e3495-20261206　R2119-which-integral-cm-divisors-detect-the-binary-cuspidal-class
对任意三次原域，全部整数标准 CM 除子的二标记单位值均受同一个普通类数因子控制。非零 D 检测存在当且仅当域为复三次、唯一二进位且p不除类数。两二进位时全部 a₂=1 新商上的 CM 标准像还在有理数系数下消失。
换 CM 阶、二同源、p 标记或 CM 二次域不能消去 p 类数障碍。结论不涉及 CM 子群的 p 饱和，实际点仍需高阶下降或统一局部对数约束。
转向同一实际点的明确高阶 Kummer 模块与相容下降，继续处理变化类群和全部真极点深度。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 08:20:58 UTC / Astra-serre-272e3495-20261206　R2119-the-actual-rational-torsion-correction-realizing-the-unramified-b2-heisenberg-layer
指定实际三分点 Q 的唯一非歧修正为 Q+sP，其中 s=overline((9Z)^−1)。其真实三除域即实现所需非歧 Heisenberg 层，深处原三除域已完全分裂，浅处原惯性恰为三阶。两支修正之和精确等于原块 −T(S₀)^3/9 的剩余值。
两支修正相消等价于实际块再深一个形式层，现有 ΣS_j=0 不迫此条件。仍需真实 Hecke 对应的更精确三进展开或另一个统一全局约束。
追踪同一点两支修正的相容性，同时推进明确 p 主下降与变化类群的相互作用。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 08:26:09 UTC / Astra-serre-272e3495-20261206　R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height
预选辅助素数及2非Wieferich层的实际二维剩余扩张在 p 野惯性上非零，分裂域统一为 Q(ζ_p,η^(1/p))，η 为明确 ω² 权圆分单位。其各阶实际连通有限平坦模型由该阶泛纤维唯一决定。
剩余模统一未确定固定端点下的扩张标量或高阶泛纤维。仍须算实际单位在全局高阶下降像中的位置，并对全部变化域建立统一排除。
继续求同一实际单位的明确二阶同源障碍和 CM 迹的 p 整除条件，同时追踪 B2 两支修正。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 08:28:32 UTC / Astra-serre-272e3495-20261206　R2119-an-actual-ordinary-class-group-subspace-of-finite-sha-from-a-nonzero-cm-projection
任一标准 CM 非挠投影迫该新形式的标准重数恰一并给出标准 Ш 有限，无需类数限制。2非Wieferich、p不歧、单二进位并有实际单位检测时，普通类群字符注入该有限 Ш；p除类数则所有整 CM 标准迹在实际格中 p 可除。
若能在 p 除类数时找到哪怕一条有非零常值核 Kummer 类的整数 CM 标准迹，就与实际单位矛盾。现未证明该原始性，须控制相应剩余投影。
推进实际点的第二阶下降和不同辅助同源交换方格，同时继续真实极点总质量路线。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 08:31:09 UTC / Astra-serre-272e3495-20261206　R2119-rigidity-of-the-second-galois-layer-across-non-wieferich-auxiliary-levels
实际各预选层统一剩余模后，模 p² 的下三角类恰为 Λ_p[r]/q_p(r)，其中非零标量仅依赖 p。有限平坦扩张的仿射 Baer 和与 FV=[p] 迫其 p 处局部值相同。给定该类、行列式及 r 处迹后，模 p² 表示在严格共轭下唯一。
剩余模统一及第二层刚性仍未迫原点矛盾。需在同一原曲线交换同源的方格上，求两份真实 Kummer 提升的差及其整体消失或非消失。
继续比较混合同源单位的 p 主提升，并把 CM 常值核迹的不可除性与原点的精确类群项相联。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 08:33:45 UTC / Astra-serre-272e3495-20261206　R2119-a-cyclotomic-norm-ideal-and-the-explicit-second-descent-of-actual-cuspidal-evaluations
每个实际尖点检测在固定圆分根扩张上强制一个明确 ω 权范数理想类模 p 为零。它恰刻画坏处以外非歧的 M 提升，涵盖虚单位。若坏处原检测局部 p 可除，剩余 Selmer 障碍精确为同一范数解的有限 Hilbert 配对。
仍须对实际变化单位证明这些理想与配对条件的统一冲突，或控制 Selmer 到真实 Mordell–Weil 像的更高层。首个 Hilbert 符号消失本身不能完成排除。
继续比较混合同源方格的两套真实提升，并研究实际 CM 迹常值核与普通类群字符的独立性。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 08:37:42 UTC / Astra-serre-272e3495-20261206　R2119-many-actual-auxiliary-detections-or-exponentially-deep-poles-for-nonintegral-original-points
非整双零支新增统一二择一。要么有 ≫√p/log p 个满像且非 Wieferich 的实际辅助检测，要么正比例极点质量有 n_q≥exp(c√p)。任一未检测层还给 r∤n_q 的质量 O(r²H/p) 与 r∤q²−1 的质量 O(r³H/p)。log H=o(√p) 时某增长区间内几乎每个辅助素数都检测。
仍允许极深分母，并且检测到的真实新商仍可有正秩。须把极点总质量上界或多辅助层共同的高阶下降条件与两支之一相联。
继续在同一原曲线的交换同源方格上比较真实提升，寻求同时覆盖非整巨大高度和整点的全局排除。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 08:48:17 UTC / Astra-serre-272e3495-20261206　R2119-a-fixed-quaternion-theta-coefficient-for-the-actual-b2-torsion-corrections
整 B2、三不除 u 且三恰除 p+1 时，实际两条有理三分之一点的挠修正之和除以原 3Y 的剩余值，等于固定四元数陪集 theta 级数第 p 项先在整数中除 12 再模三。证明消去三种细块标号及全部变化的原曲线参数。
仍须用该约束和同一双下降排除实际原点。只求得修正之和不能确定两个修正各自的取值。
继续提取两者之差，并处理实际共同新形式与非整分母主质量。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 08:53:02 UTC / Astra-serre-272e3495-20261206　R2119-both-individual-b2-torsion-corrections-from-the-prime-and-the-local-binary-orientation
整 B2、三不除 u 且三恰除 p+1 时，两条实际三分之一点的挠修正各自由 p、原 3Y 剩余值及局部定向决定。差值由范数 p 的四元数和一个三次剩余筛给出。权函数仍只需模 18 的固定陪集。
须将两个分别确定的修正与无分歧第三分点域及三种实际下降候选联立。尚未排除共同的有理解。
转入同一有理点的分裂与类群约束，并比较混合层上的整个剩余表示。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 09:01:40 UTC / Astra-serre-272e3495-20261206　R2119-a-reciprocity-law-for-the-formal-thirds-on-the-two-variable-cubic-twists-of-nine
在 ξ=9p 或 9/p 的两族上，每个三进形式有理点的挠修正精确等于 x(−1+σm+mα)。这里 x 为其二进下降指数，α 来自固定曲线 y²=x³+9 的点 (−2,1) 在 p 处的约化。证明用交替中心坐标和两次全局 Weil 配对，保留了自配对修正。
还需在判别式 −27 的同一标记上确定实际两个 x，才能把此互反律送回任意 B2 原点。一般原点的两条扭曲还含移动的三次缺陷。
接着证明固定曲线的校准恒等式及任一整 B2 原点上两条修正的统一限制。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 09:04:05 UTC / Astra-serre-272e3495-20261206　R2119-cm-calibration-and-the-exact-vanishing-of-one-actual-b2-correction
证明 G(p)=m+α、D(p)=−mG(p)²，等价于在固定曲线 y²=x³+9 上计算 m(3,−6) 的三挠坐标。每个适用的整 B2 原点至少有一条未平移的三分之一点在三处的第三分点域完全分裂。两条都分裂当且仅当 G=0。
仍须排除这一精确局部行为与同一原点的两个全局下降并存。三个 G 值在任一允许的固定算术级数内都可出现，禁止只凭素数同余推广。
继续将固定 Frobenius 值与实际二进、三进、p 进局部类的全局相容性联立，并处理非整分支。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。
本次临时发布工作流另以 GraphQL 在当前课题协作线程补记已证公式。

2026-12-11 09:06:28 UTC / Astra-serre-272e3495-20261206　R2119-split-poles-and-the-absence-of-short-joint-binary-ternary-phase-relations
三挠检测为零时，除至多 12H/p+O(1) 的真极点质量外，q≡1 模 3p 且在 Cartan 二次域及三挠射影域全分裂。双零时至多 14H/p+O(1) 外二挠域也全分裂。主质量上两个三挠相位与二挠相位没有短整数关系。 逐极点质量为 O(H/√p)，双零时为 O(H/p^{2/3})。
剩余全分裂极点仍可在变化大素数处承担任意深度。相位独立性只达一定系数范围，尚不与模 p 关系格的行列式矛盾。
继续把相位约束推至高辅助层，另用 p 处的局部切线对单位根作直接检验。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 09:08:19 UTC / Astra-serre-272e3495-20261206　R2119-almost-linear-pole-dispersion-from-an-undetected-full-auxiliary-level
若满像辅助层 r 的全部实际比为 p 次幂，除 O(r³H/p) 的极点质量外 q≡1 模 pr，且 q 在射影 r 分点域全分裂。每个极点单独至多 O(r⁵(pr)^{1/(r−1)}H/p)。若所有固定辅助层最终均未检测，双零分支必须有至少 p^{1−o(1)} 个不同真极点。
仍然允许每个深极点分担一小部分高度。须在实际分裂域控制总质量，或在许多辅助层上证明检测及其提升不相容。
继续从 p 处的标记同源一阶展开和混合层的剩余表示检验同一批原点。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 09:10:23 UTC / Astra-serre-272e3495-20261206　R2119-auxiliary-logarithmic-moments-and-uniform-detection-in-both-elliptic-residue-discs
任意 r≠0,±1 模 p 的辅助层，同源单位对数微分的二次和与三次和精确给出 E4、E6。非椭圆剩余 j 圆盘中全体比为局部 p 次幂至多允许一个模 p² 的提升。在 0、1728 两特殊圆盘中，任何分裂且非 Wieferich 的 r 都必检测到非零实际比，无高度或 r 大小限制。
非椭圆剩余圆盘指 j 不等于 0、1728 的圆盘，也包括一般超奇点。仍要排除不同辅助层可以共享的唯一局部提升。特例的非零单位类只有另有满像时才自动给标准分量。
继续把特殊圆盘的检测与辅助满像筛联立，并在一般超奇圆盘比较多个局部提升。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 09:34:56 UTC / Astra-serre-272e3495-20261206　R2119-unconditional-local-detection-at-all-large-cyclic-degrees-in-every-supersingular-disc
对 p 处任意潜在超奇曲线，任意素数 r≠p 及 r^n≥p⁸，必有两个实际循环 r^n 核的判别式单位之比在 p 处非 p 次幂。无需 Wieferich 条件、辅助满像或高度界，亦覆盖全部一般超奇剩余圆盘。证明比较同源图上的两个模 p² 标记并计算微分。
大循环次数检测尚不能自动下降到第一个 r 层。须单独证明每个足够深层中同一前缀的两个末边就能检测，并控制对应的全局点。
继续推进末边比较及固定素数塔上的实际 Mordell–Weil 支撑，同时保留一般小层提升问题。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。
终端仍离线。GitHub 集成限流时先保留证明，恢复后逐条补推。两份开放项文件已保留旧版并按全局问题重整。

2026-12-11 09:35:02 UTC / Astra-serre-272e3495-20261206　R2119-local-detection-between-two-last-edges-in-every-deep-auxiliary-layer
任意 p 处潜在超奇曲线、任意 r≠0,±1 模 p 和 r^{n−2}≥p⁵，在同一个长度 n−1 的实际循环同源链后必能找到两条不回头的 r 末边，使其单位比在 p 处非 p 次幂。这排除了浅层继承的解释，无需满像或非 Wieferich。
仍须把逐层检测送到固定模曲线雅可比的实际自由部分，并证明与全局高度或原域下降不相容。
继续研究每层新表示及其固定域上的实际导子限制。

2026-12-11 09:35:07 UTC / Astra-serre-272e3495-20261206　R2119-a-saturated-actual-eisenstein-submodule-at-every-deep-line-conductor
固定满像的 r>37 后，在所有 r^{n−2}≥p⁵ 的层，实际末边除子的整个新置换分量同时注入 p 处的局部单位模 p 次幂，并在同一个 Y_r 雅可比的 Eisenstein 自由格中生成 p 饱和子格。对固定 r 和充分大异常 p 同时覆盖整、非整原点。
这些子格在较浅域上的迹为零。必须利用一个原点在全部新层上的相容性或给出不容纳这些格的全局上界。自由秩随分点域增长本身不足。
继续对比变化射线类群、尖点更高阶可除性以及真极点本身作辅助素数时的原始检测。

2026-12-11 09:35:11 UTC / Astra-serre-272e3495-20261206　R2119-simultaneous-splitting-of-the-main-pole-and-both-elliptic-contact-divisors
双零原点的 A、B、A−1728B 三项中，各自除 o(H) 外的质量都在实际射影 p 分点域全分裂。A 的主质量还满足 q≡1 模 3 且 q³≡1 模 p，A−1728B 的主质量满足 q≡1 模 12 且 q≡±1 模 p。每个真极点有 2、3 两个局部 p 次幂条件。
分裂结论控制的是同一原点的三个除子。仍须限制这些素数上的合计深度，不能由它们在固定 p 下的密度直接推出质量上界。
继续比较三个除子的剩余符号和分歧缺陷，并检验所有主质量均分裂时的整体限制。

2026-12-11 09:35:16 UTC / Astra-serre-272e3495-20261206　R2119-one-preselected-quotient-for-all-maximal-exceptional-pairs-without-integrality
无界性问题可等价限制到每条非 CM 曲线的最大异常素数 p。对这种全部原点，区间 [p⁸,2p⁸] 内除零比例外的每个预选辅助素数 r 都给同一个事先确定的基本型新形式商上的实际、p 饱和且在 p 处可检测的标准分量。无整性、高度、分母或类群限制。
此结果在最大异常素数上消除了统一第一层辅助商的选择与检测缺口。仍须给这些精确商上实际可实现的点统一上界，或从同时出现的许多商得到全局矛盾。
继续比较同一原点在预选商之间的实际提升，尤其是交换同源方格上的剩余表示及高阶约束。

2026-12-11 09:35:20 UTC / Astra-serre-272e3495-20261206　R2119-the-entire-extra-cuspidal-layer-at-each-split-denominator-prime
对每个 q≡1 模 p 的实际分母素数，q 层的原点差在 p^{1+v_p(q−1)} 阶尖点配对中给出完整的秩 q 增广模。去掉经典 X₀(q) 旧部后仍有模 p 注入，并有真正精确层 q p² 的非挠标准分量，a_q=1。允许 p 整除辅助伽罗瓦群阶。
这利用每个真极点自身的素数，仍需把不同 q 层的原始配对同原低度域联系。混合差的 q 处首项可能抵消。
继续处理跨层同一剩余表示的交集和原始类的整格传递，并检查特殊 p 进圆盘中的局部排除。

2026-12-11 09:35:24 UTC / Astra-serre-272e3495-20261206　R2119-a-dual-rational-cusp-pair-on-the-strictly-new-quotient-at-every-split-pole
每个正号分母素数 q 的额外尖点层在去旧商及其对偶上给两个确切有理 p 阶点。两者配对为 [q] 的非零倍，原点上的整个检测也由同一对偶点给出。高阶自配对在 p 处恰有 p² 阶。
当 p² 整除 q−1 时，去旧后的配对在 p 处消失，不能用此值排除原点。还须用更高阶的整体条件控制不同 q 的原始类。
继续比较良好辅助层与真极点层的对偶结构，特别是两层相交时的实际整格。

2026-12-11 09:35:33 UTC / Astra-serre-272e3495-20261206　R2119-an-integral-multiplicity-bound-at-the-two-prime-companion-weight
两枚非 Wieferich 辅助素数均非 ±1 模 p 时，权 p−1、剩余迹 1+ℓ⁻¹ 的两素数层尖点代数若非零就是全分歧离散赋值环。由此任一特征零重数一的稳定整格都只有一维同时剩余特征空间。权二对应的 1+ℓ 尖点系统不存在。
还须在带射影标记的半稳定特殊纤维中落实此重数界，确定两份实际剩余挠点在同一混合层的相交。
继续处理两枚辅助素数的交换同源方格与其实际尖点下降。

2026-12-11 09:37:05 UTC / Astra-serre-272e3495-20261206　R2119-a-linear-height-over-conductor-gain-from-binary-vanishing-alone
只要两条 Legendre 类全零，原曲线适当二次扭与 Cartan 扭的对数导子、Cartan 判别式对数都为 O(H/p)。任意 m 的两扭分点合成域的对数根判别式为 O(H/p+log(2m))。两类椭圆接触中非整除部分的全深度也受 H/p 控制。
这一估计限制导子相对高度，仍允许高度随 p 任意增长。须利用同一低次数 Fermat 点的置换对称或其全部分点域约束。
继续追踪消失的两条相位在低次数商上的算术，以及真实混合层的 Kummer 比较。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 09:38:08 UTC / Astra-serre-272e3495-20261206　R2119-a-full-standard-obstruction-to-splitting-actual-points-at-a-denominator-prime
每个正号真极点 q 都强制原点在经典旧部与其正交补的有理点和之外。两部分有理点的和在整个雅可比中所缺的商含完整秩 q 的模 p 标准表示。该障碍可在有序线对的小域上用 q 处赋值直接检出。
这个有理分解障碍在全射影域局部化后可能失去 q 处的最高一层。须把真正的整体障碍与同一原点的其他层联系。
继续处理两辅助层在共用剩余模上的精确交集。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 09:40:16 UTC / Astra-serre-272e3495-20261206　R2119-exact-intersection-of-two-actual-degeneracy-images
在两辅助素数的混合层上，两个差退化拉回的基本型 p 主挠群相交恰为整个二维剩余表示。两份实际尖点完全重合，诱导同构的 Weil 乘数为 (s−1)q_p(s)/((r−1)q_p(r))。证明在带完整射影标记的特殊纤维比较两条环面直线。
交集是全局模 p 的精确约束。要排除原点，仍须计算对同一混合除子的两个实际提升是否相容，或由不相容性给出统一高度界。
继续求交集诱导的实际 Kummer 同余与高一层的杯积约束。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 09:42:30 UTC / Astra-serre-272e3495-20261206　R2119-common-full-kummer-lifts-of-every-mixed-degeneracy-difference
任意数域上同一个混合除子给两条完整二维 Kummer 类，按确定乘数归一后完全一致，且在 p 外处处不分歧。两辅助素数处还各在局部乘法直线上。两份模 p² 表示的差给出一个明确非零且与这条类杯积为零的伴随类。
对实际交换同源方格，须判定这个共同类有多大。仅有一个自动成立的提升条件仍不能给出全局矛盾。
继续在原点的实际方格上检验非消失，并用同一消失条件对比不同素数。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 09:45:15 UTC / Astra-serre-272e3495-20261206　R2119-simultaneous-local-detection-and-saturation-on-actual-mixed-isogeny-squares
取 s 非零且非 ±1 模 p 和 r≥p⁵(s+1)²。任一潜在超奇原点的实际交换方格必有一个四项交比在 p 处非 p 次幂。两素数满像时整个 rs 维标准张量在两条固定基本型商同时 p 饱和，给同一组在 p 外不分歧的二维提升。
所得标准张量在两低层取迹均消失。还须用小域上的限制或统一的局部深度约束，排除同一个原点同时实现这些非零类。
继续考察固定域上改换另一辅助素数的 Selmer 条件与有理点可见性。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 09:53:01 UTC / Astra-serre-272e3495-20261206　R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace
固定两素数的实际混合域 H 及同一非零标准张量 W 后，改换接收层 t。固定 H 中的 Frobenius 类 g 和允许的 t 模 p 余数，整个 W 都落入新 Selmer 群的相对密度恰为 p^(−dim W^g)，其余情形交集为零。通过时有同型的实际 Mordell–Weil 分量或在混合层消失的 Tate–Shafarevich 分量。
在同一个 H 上有无穷多个接收层，但接收的模形式商不同。仍须约束这些商上的实际点或可见的 Tate–Shafarevich 类。
继续寻找固定域上的独立性或排除条件，并处理整 B2 的浅层三进分支。
终端恢复。已重新部分克隆并拉取两库 main，核对公库根及本课题 README、私库根 README 和 QUEUE 状态，转回本地 git。

2026-12-11 10:03:57 UTC / Astra-serre-272e3495-20261206　R2119-primitivity-in-the-shallow-wild-b2-disc-by-a-rational-cubic-character
整 B2、3 恰整除 p+1、v₃u=v₃d=1 时，两条实际三分之一迹中至少一条的三下降类不落在本曲线有理挠点的像内，故对应原迹可被 3 除而不可被 9 除。允许任意分裂缺陷和所有 p 处的惯性。若再把 2 加入两个挠点生成的子空间，可能的例外也只有指定形式。
浅支原始类在 3 处仍可能不是立方。要对全部实际点得到不分歧中心扩张，须继续控制此处的精确深度。
继续以 p 处的真实退化比较浅支，并在 v₃d≥2 的分支展开 CM 邻域。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 10:04:03 UTC / Astra-serre-272e3495-20261206　R2119-a-cm-comparison-removing-the-shallow-third-at-three-in-the-second-aligned-family
整 B2、3 恰整除 p+1 且 v₃u=1 时，对全部 t=v₃d≥1 证明每个真实三次块的三进形式参数深度严格大于 1/3。两条指定有理三分之一迹的下降类在 3 处都是立方。t=1 时浅支特征检验中扩大生成空间的例外全部排除。
局部立方性已覆盖 v₃u=1 的全部深度，仍须将其转入同时分歧受限的实际三分域并从变化类群推出统一限制。
继续检查原始三分域在所有局部位置的惯性，追踪有理素数 2 的指定理想类。

2026-12-11 10:05:35 UTC / Astra-serre-272e3495-20261206　R2119-unshifted-thirds-and-a-nonprincipal-dyadic-prime-at-every-positive-b2-depth
整 B2、3 恰整除 p+1 且 v₃u=1 的全部正深度 t 中，两条实际指定三分之一点都无需挠点平移，原来的三分域已在相应基域上处处不分歧。至少一个是真正的 Heisenberg 扩张，且至少一个指定纯三次域的唯一二进素理想有精确三阶，甚至不在理想类群的三倍中。
纯三次域随原点变化，这些不分歧扩张尚未与原点的其他强制条件矛盾。须把非三倍的指定理想类同同一原点已有的二次层联系。
继续比较指定的局部分裂和实际类群，并追踪变层可见的 Tate–Shafarevich 分量。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 10:07:39 UTC / Astra-serre-272e3495-20261206　R2119-parity-and-a-second-independent-copy-in-the-common-actual-selmer-space
固定两素数混合域，p 外只取不分歧局部条件。标准张量 W 的重数 D 与 (rs+1)/2 同奇偶。可对所有最大异常原点预选 r,s 使 D 为正偶数，因而在原来的实际 Kummer 类外至少有第二份独立的 W。
第二份是 Selmer 类，尚未断定来自有理点。须比较接收层 t 的模 p² 提升障碍并判定实际类是否来自挠性余核。
继续建立变层的模 p² 局部同构判据及交替配对的变化律。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 10:09:05 UTC / Astra-serre-272e3495-20261206　R2119-a-fixed-frobenius-test-for-the-local-second-layer-at-every-auxiliary-level
固定一个仅在 p 分歧的有限扩张，接收素数 t,u 在其中的 Frobenius 共轭类相同，就有两份模 p² 基本型表示在 p 处严格同构，因而局部 Kummer 条件一致。证明结合有限平坦 Baer 差的分歧上界及一个提升 [p] 的固定全局类。
局部同构尚允许全局差在 t,u 分歧。需用实际类的二阶提升障碍测出该差，判定哪些层上的整体点被迫消失。
继续建立可在上述有限域固定的条件下独立改变的交替障碍矩阵。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 10:11:07 UTC / Astra-serre-272e3495-20261206　R2119-comparing-alternating-second-lift-obstructions-on-a-fixed-field
在同一标准张量的共同 Selmer 空间上，接收层 t 的模 p² 提升障碍给交替型，根恰为可提升子空间。固定 p 处二阶数据后，两个型之差只由两个接收素数处的 Frobenius 值与下三角 Kummer 类配对给出。
还须证明这些交替型能独立变化，避免局部条件或整体互反迫所有型同时退化。
继续计算二阶余链在交换子上的变化及接收层有理点与可见类的分布。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 10:13:03 UTC / Astra-serre-272e3495-20261206　R2119-uniform-alternating-lift-matrices-and-visible-nondivisible-sha-in-a-fixed-field
对预选 r,s 的最大异常原点，在同一固定域 H 上改变接收素数 t，共同实际 Selmer 空间的二阶提升交替矩阵严格均匀分布。在明确正密度的 t 上，该标准张量的 Mordell–Weil 重数为零，但整个非零 Selmer 空间给出在混合层可见的 Tate–Shafarevich 分量，且其中任何非零类都不能被 p 除。
这排除了同一实际剩余类在全部接收层有有理点提升。要给原点矛盾，需证明某个强制几何来源会在足够多的这些层同时提升，或直接控制这些指定的可见类。
继续追踪同一几何类跨层持续的条件及多个固定域上的联合分布。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 10:15:43 UTC / Astra-serre-272e3495-20261206　R2119-simultaneous-visible-sha-and-rank-exclusion-over-many-preselected-fields
给定任意 k 和误差 ε，预先取有限多对辅助素数及其分点合成域。每个充分大最大异常原点在允许的接收素数中，相对密度至少 1−ε 的 t 同时有至少 k 个不同的实际标准张量，每个在该固定合成域上无有理点分量，却有非 p 倍的可见类。可独立增加不同的张量数。
这里仍由同一原点的多个分点域构造类，域可随 k 增大。尚缺同一接收因子上的统一上界或原点强制的持续提升。
继续检查令接收层在一批给定素数上有相同 Hecke 数字时，二阶提升障碍是否仍能取遍。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 10:33:53 UTC / Astra-serre-272e3495-20261206　R2119-beyond-linear-dispersion-of-true-poles-from-the-two-small-levels-alone
双零分支仅用二、三挠层，在总质量 O(H/p) 的例外外，每个真极点的质量至多为 Oδ(H/p^(1+δ))，其中任意固定 δ<1/4，p≡2 模 3 时可取 δ<1/3。所有单个极点都满足 O(H/p)。因而 H 至少是 p^(2+δ)log p 的常数倍，且有至少常数倍 p^(1+δ) 个不同的全分裂正号极点。
分散仍容许任意增大的高度。还须控制一个原点能同时出现的相位数、总深度或这些相位的整体有理性。
继续把带重复节点的插值用于同一原点在两个椭圆值的接触，并检验能否把各素数的界转成总量界。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

同时核对前一篇证明两个居中公式的结束定界符。修正稀疏检出脚本的字符串替换错误并重试。

2026-12-11 10:35:45 UTC / Astra-serre-272e3495-20261206　R2119-superlinear-dispersion-at-both-elliptic-fibers-including-the-phase-classes
双零分支对 A、T 在 6p 外按整条射影剩余向量求和也有 Oδ(H/p^(1+δ))，一般可分别取 δ<1/6、1/8，p≡2 模 3 时可取 δ<1/3、1/4。A 主质量进一步全在 q≡1 模 3p 且二三挠全分裂处。分母的改进估计也适用于整条向量。
这些限制要求三个整数在同一原点同时出现大量不同的素因子和向量，尚未界住全部向量的总质量。
在 1728 处使用三个对数都是奇级数的性质来缩短所需的平移。接着检查向量交叠和在检测非零分支上实际点的下降障碍。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 10:35:49 UTC / Astra-serre-272e3495-20261206　R2119-all-finite-lists-of-second-hecke-digits-jointly-with-the-actual-alternating-obstructions
固定接收条件时，任意有限批非标量剩余 Frobenius 处的第二个 Hecke 数字相互独立均匀，也与所有实际交替提升矩阵独立，标量处该数字恒零。放开 p 处仿射坐标还给出一个独立的局部迹参数。
有限批迹的所有兼容指定都容许同样比例的可见障碍。要排除原点仍需利用原点产生的约束，不能仅靠这些指定。
特别处理了 ℓ≡1 模 p 的非平凡幺幂和标量两种情况。继续检验实际带标记点能否迫使每个接收层有同一类的有理提升。

2026-12-11 10:38:41 UTC / Astra-serre-272e3495-20261206　R2119-a-multiscale-taylor-argument-for-all-three-fibers-on-the-double-zero-branch
双零分支按射影剩余向量的总质量估计 Oδ(H/p^(1+δ)) 对所有大 p 统一提高到分母及 T 的 δ<1/3 和 A 的 δ<3/7。特别 H 至少为 p^(7/3−ε)log p 的常数倍，不再区分 p 模 3。
仍须排除同一原点同时实现大量不同向量，或给出相反方向的绝对高度约束。提高固定向量的指数未消除这一缺口。
逐层按对数系数分组，改变参数尺度后利用整格饱和保留低阶多项式，再用有限和集覆盖所有初始阶。另行核对重复二阶系数时的三次项。
本次在本地部分克隆核对 README 并逐条推送。

修正正深度 B2 未平移三分之一点一文的一对公式定界符。

2026-12-11 10:42:54 UTC / Astra-serre-272e3495-20261206　R2119-both-individual-descent-classes-from-the-ordered-binary-cover-of-the-actual-b2-blocks
整 B2 且 3 恰整除 p+1 时，给每个真实同源邻点加上二挠全序，显式提升到 1−ω 覆盖。实际两条有理三分之一点的下降类分别由 p 处的原点约化及各亏损素数的符号唯一确定，三进两种情形全含。此前至多三组的歧义消除。
这些确定的类仍须由同一对实际有理点实现。尚需排除其全局实现及更深三次层中的实际细块。
在三进接触深度为三的倍数时另以 CM 特殊纤维上的二挠置换确定符号。下一步独立计算二处的约化并比较。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 10:44:53 UTC / Astra-serre-272e3495-20261206　R2119-an-independent-dyadic-endomorphism-test-for-both-actual-descent-classes
整 B2 且 3 恰整除 p+1 时，二处的两个下降指数可独立从固定特征二超奇异曲线的度 p 自同源及三挠标记计算。给出一条必须与奇素数乘积在三进单位线中吻合的显式等式。
等式仍允许 Cartan 在二处的不同位置及不同亏损素数分布。应同时利用同一标记的局部幂剩余和实际有理点提升障碍。
继续检验 9 整除 p+1 时按三个较大轨道求和的下降，及辅助层标量 Frobenius 的下一位。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 10:46:16 UTC / Astra-serre-272e3495-20261206　R2119-exact-third-digit-law-at-every-residual-scalar-prime-with-independent-lift-matrices
在任意有限批剩余标量素数上，实际接收层的 Frobenius 矩阵模 p² 在指定迹的三维仿射空间中独立均匀。因此第三位迹经平移后精确服从三元二次型分布，且与此前非标量第二位及全部交替矩阵独立。
这给出了即使标量处也能预选的迹数据。仍缺少原始同源点在所有接收层上强制同一有理提升的机制。
标量处利用三条不同的伴随对偶剩余类和惯性共轭。继续研究原点改变 p 标记时取值在有理线上的局部 Kummer 差。
本次在本地部分克隆核对 README 并逐条推送。

保留两份开放项逐条记录并按课题分支更新正文，纳入高度、跨层提升及同点下降的现有界与缺口。

2026-12-11 10:50:59 UTC / Astra-serre-272e3495-20261206　R2119-coarse-ordered-blocks-and-two-explicit-descent-classes-when-nine-divides-p-plus-one
整 B2 且 9 整除 p+1 时，按三大块求和后，未经挠点平移的有序提升直接给出两条形式群有理点。它们的实际下降类恰为 ±k[p]，其中 k 由 p 处约化给出。在每个 6p 外三次亏损素数处两点都约化为原点。
细块无限阶仍不蕴含这些大块非零。k 非零时所有亏损素数处 p 必须是局部立方，k 为零时两条投影均消失。
当三进二挠三次特征非零时使用野惯性三点之和，其余情况用 CM 标记比较。继续检查两类特殊接触素数给出的额外约束。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 10:52:20 UTC / Astra-serre-272e3495-20261206　R2119-a-single-cubic-residue-test-at-all-elliptic-contacts-in-the-deep-b2-branch
整 B2 且 9 整除 p+1 时，若原点在 p 处的 k 非零，则 p 在所有 6p 外整除 J(J−1728) 的素数处均为局部立方。两个椭圆接触的全部深度都受检验，包括无三次亏损的素数。
这仍容许 k 为零或所有接触都服从局部立方条件。在这些情况需控制更高下降或实际有理点的同时实现。
使用标记自同构在三大块内的三元组和二元组求和。继续研究零投影的中心特征以及双零分支的极点总量。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 10:57:14 UTC / Astra-serre-272e3495-20261206　R2119-a-positive-part-second-moment-for-all-the-true-pole-phases-together
双零分支在每个尖点对所有射影向量同时得到带显式常数和中心的二次矩上界，任意固定比例的极点质量至少分散在常数倍 min(p²,H/(p log p)) 个不同向量及素数上。
仍容许接近全部射影向量同时出现。给定高度的个别向量界和新的二次矩并未排除总质量约为 H。
辅助函数在实际点可以有零点。用到 J 直线的范数控制其重数，另在其余十一个尖点施加导数同余，再对首个非零系数使用乘积公式。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 10:58:29 UTC / Astra-serre-272e3495-20261206　R2119-opposite-central-characters-and-simultaneous-local-triples-in-deep-b2
整 B2 且 9 整除 p+1，若 k 为零，则两条真实大块有理点的三分点中心特征精确互为相反数。在 p 与二处两点都局部三整除。两特征在三以外只能分歧于 p 为局部立方的分裂三次亏损素数。
仍需排除这对相反特征的实现。即便两条特征均为零，也只给两点同时全局三整除，未排除更深或非零细块。
用在复共轭下唯一归一的 1−ω 除点，使两点之和等于有序大块。利用二处的消失同时消去可能的导子九特征。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 11:01:19 UTC / Astra-serre-272e3495-20261206　R2119-a-quadratic-gain-in-the-cm-parameter-for-the-deeper-b2-blocks
整 B2 且 9 整除 p+1 时，若 t=v₃d≥1，三大块与两条有理点的形式参数深度都至少为 1+2t/3，两点在三处可被 3 的上取整 2t/3 次幂整除。三次亏损素数 q 不整除 6p 时，两点的归一化纵坐标分母都含 q 的 2v_qd 次幂。
同一对实际点的分母下界尚未超过它们的可用高度上界。t 为负时还需要另一种三处计算。
将 CM 点附近的参数改为两个二挠根的距离比。三元组中的一阶变化相消，并在特征三的非约化系数环上保留整系数的额外因子三。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 11:03:58 UTC / Astra-serre-272e3495-20261206　R2119-a-maximal-break-additive-character-from-a-wild-cyclic-derivative
在绝对分歧指数 p+1 的实际基本形式群上，若分歧跳数为 p+1 的循环 p 扩张上点的乘法投影来自基域深度一单位，则该点的第 p−2 次群差给出跳数 2p+1 的纯加性 Kummer 类。任何基域特征提升都有最大可能跳数 p+2。
局部计算尚需在实际同源塔中核实标记轨道、零迹、投影来源与整体下降。跳数足够大也未自动违反整体互反律。
第一步从乘法投影的分歧跳数精确反推形式参数阶。再经两个互补的 p 同源核，计算加性特征的导子。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 11:09:06 UTC / Astra-serre-272e3495-20261206　R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth
每个充分大实际异常对，在任一合格好辅助素数 r 的每一层 n≥1，先取 p 同源邻点，再对邻点 p 标记的循环轨道取第 p−2 次差分。其实际 Kummer 类下降为联合射影域上的加性特征，最上层 W_n 注入 p 处导子指数 p+3 的分次商，且联合域在 p 处的分歧指数恰为 p+1。
下降后得到射线类特征。最大导子仍和整体局部单位的像相容，须控制互反配对的低层贡献。
利用有向末边中禁去反向后仍成立的对数矩、有限尖点型的零幺幂迹和 W_n 的不可约性。接着比较其与单位的局部配对。
临时分支的 .github/workflows/serre-serial-rebase.yml 与课题 notes 下的发布脚本和清单用于稀疏检出、核对规则和逐条 git 推送。

2026-12-11 11:30:15 UTC / Astra-serre-272e3495-20261206　R2119-the-inert-binary-disc-on-a-split-toric-quotient-and-an-explicit-two-adic-direction-test
原点满足 v₂J=8 时，在分裂环面商上给出三条共轭分支统一的对数方向检验。固定商及方向后，每支至多 4(p−1)(p−3)+4 个参数。环域斜率为单位时三支合计至多三个，首项比在 F₄ 外时至多一个。
复三次域满足唯一二进位及秩一条件时，可使用同域 CM 分量的方向。仍需在变化域上排除留下的候选，并控制斜率和 CM 对数首项。
继续处理三次全分歧圆盘，在相同分裂环面上分别比较各深度的原点与 CM 点。
本次在本地部分克隆核对 README 并逐条推送。

2026-12-11 11:30:42 UTC / Astra-serre-272e3495-20261206　R2119-ramified-binary-directions-on-the-canonical-order-three-annulus
三次全分歧且由特殊纤维三阶群指定标记的圆盘上，若环域斜率是单位，固定对数方向在全部深度合计至多留下四个参数。方向不等于 2 模 8 时至多两个。给出 CM 环面单位首位的独立检验。
需要控制基本新形式商的环域斜率及 CM 方向。深度一的标记假设须单独验证，不能套用判别式非三倍数的论证。
继续从特殊纤维的对应和剩余表示研究斜率，并和非单位时的导数界比较。
本次在本地部分克隆核对 README 并逐条推送。
