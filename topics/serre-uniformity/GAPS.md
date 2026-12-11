# Serre 一致性的全局剩余缺口

**R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order**（已证明）：[完整证明](results/R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order.md)。B2 的每个真实三次细块在所有允许 p、全部高度和两种 v₃u 情况下都位于 A₁ 的无挠三进形式群，并且 Kummer 值非零。因此每块无限阶，3∥p+1 时至少一条指定有理 Mordell 特征迹无限阶，全部旧整高度例外和挠点候选已消去。

尚须排除这些由同一原 E 实现的无限阶点与同时二三下降。B2 原曲线并未因辅助点无限阶而排除，变化 Mordell 系数和实际域仍需统一约束。

**R2119-two-actual-kummer-detections-share-an-eisenstein-newform**（已证明）：[完整证明](results/R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md)。完整二标记 Jacobian 满足 J(Q₂)[m]=F_pD。细三级覆盖的分量群 p 部至多阶 p，主极化及局部 Tate 对偶迫 D 落在每个 Hecke 二分的一侧。因此两组已排挠的非零实际 D 检测共享基本新形式。变量复三次域唯一二进位且 p 不除类数时，整原点与同域 CM 除子现已落在同一标准秩一商。

尚须在共同商上控制饱和系数及原点、CM 点的局部对数。变化 p-类群、其他二进分裂型与不同辅助水平仍须处理，不能由两两相交推出任意多见证共同支撑。

**R2119-no-eisenstein-constituent-at-the-single-nonsplit-normalizer-level**（已证明）：[完整证明](results/R2119-no-eisenstein-constituent-at-the-single-nonsplit-normalizer-level.md)。对 p≥7，X_ns⁺(p) 的全部特征零组成均无模 p 的 1⊕χ_p Eisenstein 系统。主系列的正规化子反射迫 χ(−1)=1，连同尖点型的温和好化及常核下降，使假设的有理 p 挠与零 Selmer 群矛盾。因此整个二旧 Tate 模的相应局部化为零。

该结论排除了二旧部分，尚须由完整主极化 Jacobian 的二进分量群连接两条实际检测的共同新形式。

**R2119-local-restrictions-on-a-torsion-ternary-block-in-the-second-aligned-family**（已证明）：[完整证明](results/R2119-local-restrictions-on-a-torsion-ternary-block-in-the-second-aligned-family.md)。B2 且 v₃u=0 时，对所有充分大 p，真实三次块挠点强制 J 整、3∥p+1、v_pJ>0、v_pJ≡(p+1)/3 mod3 及 u/8≡5或7 mod12。特别是 9∣p+1 或 3∣v_pJ 的整个高度范围均已证明每块无限阶。

剩余必要条件仍可能同时满足。辅助 Mordell 点无限阶尚未排除原异常曲线，v₃u=1 也须继续处理。

**R2119-an-absolute-exponent-bound-for-the-original-binary-unit**（已证明）：[完整证明](results/R2119-an-absolute-exponent-bound-for-the-original-binary-unit.md)。实际复三次二挠域只有一个二进位且 J 整时，原模单位 t 是 ε^m，指数 m 有绝对有效界，且 h(J)=|m|R_F+O(1)。因此指定原点标准除子的 p-Kummer 值对所有充分大 p 非零，不需类数假设。还得到 h_F h(J)≪√|D_F|log²(2|D_F|)。

变化的 p-类群与整原点、CM 除子的共同特征零支撑仍须处理。单位代表的高度尚不能替代所需的标准高度或全部局部深度。

**R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field**（已证明）：[完整证明](results/R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md)。对任意复三次域且仅一二进位，用最小环类导子的 CM 二同源轨道构造原始 D 配对等于基本单位的 ±12 e w_c h_F 次幂，e 与 p 互素，无须环类迹次数与 p 互素

类群项为零时选得一个确有 CM 标准秩一的基本 Eisenstein 商，非整原点在该商非零；整原点仍有同商支撑问题，比较标量和全部极点深度尚无统一上界

## 完成标准与量词

须排除一列非 CM 的实际曲线 $E_n/\mathbf Q$ 与异常素数 $p_n\to\infty$，其中模 $p_n$ 像为非分裂 Cartan 正规化子。$J$、Cartan 二次域、二三分点域及新形式商均可变化。固定素数或固定域的有限性、密度零和无穷多个正常素数均未给出绝对上界。

## 高度、导子与单位方程

[全高度导子估计](results/R2119-five-sixths-and-unbounded-height-over-log-conductor-at-every-height.md)已证明 $H=h(J)\gg p$，原点的适当二次扭及其 Cartan 扭的对数导子都是 $o(H)$。[低次数单位方程层级](results/R2119-a-low-degree-unit-equation-hierarchy-with-negligible-field-discriminant.md)把同一原点送入次数至多六、根判别式对数可忽略的单位方程。

一个足够的剩余命题是在该层级的同一归一化下，对这族实际参数证明绝对 $c>0$ 的下界
$$
 \operatorname{rad}_F(\lambda)\ge c\,h(\lambda)-O(1+\log\operatorname{rd}F).
$$
已有 CM 素因子分散、theta 接触和乘法独立性都未给出这个下界。高度无界时，很多不同大素数仍可分别承担少量质量。

## 非零检测、实际新形式与变化类群

整 $J$ 的二挠和三挠检测均不能全零。[二挠连接定理](results/R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md)在实际 $S_3$ 二挠域上给出某个基本型 $2p^2$ Eisenstein 商的非零标准分量。[局部化类群秩界](results/R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md)对每个这样的商给出有理秩零及三次域上的单位项加两倍局部化 $p$-类群项。非零分量位于三次扩张上，与有理秩零相容。

必须统一控制这些变化的 $p$-类群，或绕开它们。复三次域只有一个二进位且类群项零时仍允许标准重数一。[变量三次域 CM 构造](results/R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md)在该情形给出一个确有 CM 标准秩一的商。非整原点在该商非零。[主极化二分定理](results/R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md)现已证明两条非零实际检测有共同基本商。[原单位指数界](results/R2119-an-absolute-exponent-bound-for-the-original-binary-unit.md)使整原点的指定检测对充分大 p 非零，因此在上述唯一二进位、p 不除类数及 p 不分歧的情形，整原点与同域 CM 除子也位于同一标准秩一商。仍须排除该共同商上的实际整点。

秩一比较还要求对同一商、同一原点和所有剩余圆盘作统一控制。真极点处须限制 CM 对数的可除深度。定性非零、每个固定素数的有限深度及另一个商的中心值都没有给出这个限制。

[三挠交比检测](results/R2119-ternary-cross-ratios-detect-every-integral-original-point.md)在满 $S_4$ 分支上产生 $3p^2$ 商的标准三维非挠分量，并排除全部 CM 标记来源。这仍允许正秩。类群项零时重数一或二也未给出指定尖点处的模素数横截性。$J$ 为有理立方时不得套用满 $S_4$ 的结论。

## 非整 j 的零类分支

有非零类时回到相应实际新形式商。双零时，[二挠极点定理](results/R2119-uniform-height-and-matched-pole-mass-on-the-zero-legendre-kummer-branch.md)和[三挠极点定理](results/R2119-matched-pole-mass-for-zero-ternary-kummer-classes.md)证明除 $O(H/p)$ 的质量外，两个分点域均不分歧，极点阶为 $6p$ 的倍数，二挠、三挠及 Cartan 三种符号一致。这些允许的极点仍承担 $\sim H$ 的总质量。

须给它们的总深度一个与该主质量不相容的统一上界，或直接排除相应的 Fermat 六次点。固定 $p$ 的低次点有限性仍允许每个 $p$ 各有一个孤立原点。

## 对齐分支与辅助对象

[B2 判别式下界](results/R2119-a-uniform-four-cycle-prime-and-discriminant-bound-for-the-second-aligned-family.md)在实际纯三次域 $U$ 上强制非平凡处处不分歧二次扩张，并证明
$$
 p^2\ll\sqrt{|D_U|}\log^7(2p|D_U|).
$$
它缩小了小判别式范围，仍允许判别式、三次缺陷与高度共同增长。整 $J$ 必须保留 $p$ 自身的三次缺陷。

B1、B2 的明确 Mordell 点和同时下降必须由同一个原点实现。[三进形式群定理](results/R2119-every-genuine-ternary-hecke-block-in-b2-has-infinite-order.md)已在 B2 的全部 p、全部高度和两种三进情形证明每个真实三次细块无限阶，消去了全部旧高度及挠点例外。仍须排除这些实际无限阶点的同时下降。辅助曲线正秩、局部范数可解或扩域中新标准分量都未排除原点。增加固定辅助素所见的秩增长也可发生在普通非 CM 同源轨道中。

当前缺口尚未归结为已知可证明的统一存在性命题。所需结论仍必须覆盖所有允许的实际 Cartan 域与单个任大异常素数。


[此前缺口和证明记录](GAPS-before-variable-cubic-cm-20261211.md)。
