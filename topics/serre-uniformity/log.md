# Serre uniformity 工作日志

[此前记录及归档索引](log-archive-2026-12-11-before-a-uniform-height-for-the-oriented-trace-and-the-actual-regul.md)。

2026-12-11 22:55:38 UTC / Astra-serre-272e3495-20261206　R2119-a-uniform-height-for-the-oriented-trace-and-the-actual-regulator-at-integral-points
对 p≡3 mod 4，定向迹的高度统一为 (p²−1)H/(24p)+O(p log p)。整点在实际实二次域 T=Q(√(pd)) 中给出正整数 n，满足 nR_T=(p²−1)H/(12p)−log p+O(p exp(−H/p))，确定奇偶及 p 部，并给出 T 的类数下界。证明按直线合并 eta 乘积后同时约化全部参数。
类数和单位指数可以共同增长。尚需把实际迹的实处精度与有限处条件结合，并处理非整原点。
控制真实 Pell 指数的整除和原始标记在 p 及其他素数处的变化，检验与实处精度能否相容。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-11 23:01:31 UTC / Astra-serre-272e3495-20261206　R2119-the-large-odd-pell-index-on-the-original-curve-at-every-prime-one-modulo-four
对所有 p≡1 mod 4，原曲线上有两个有理坐标 t,v，分别与 j 生成全函数域，满足 t²−pv²=4p。写 J=A/B^p，得到 pX²=Y²+4B^{(p²−1)/12} 和精确分母。整点强制 Q(√p) 的负范数基本单位的奇指数 n≫√p H/log p≫p^{3/2}/log p，给出其精确 p 部。无需指定 Cartan 域。
单独的 Pell 方程有任意大指数。要利用同一个 n 在 CM 剩余圆盘中的受限位置和标记曲线上的提升。
用两个有理普通 CM 点的二同源关系计算基准指数，并由二进导数提取实际单位指数的限制。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-11 23:04:33 UTC / Astra-serre-272e3495-20261206　R2119-an-exact-two-isogeny-calibration-and-logarithmic-dyadic-contact-with-both-ordinary-cm-points
对 p≡1 mod 4 的普通二进分支，两个有理 CM 标记在 Q(√p) 中的有符号单位指数满足 ν₃=(3(2/p)−2)ν₁。对 p≡5 mod 8 的奇整点，用实际指数差精确确定两个 v₂(J−Jᵢ)，特别 2^{v₂(J−Jᵢ)}≪pH/log p。关键是二同源分布关系、p 处定号与二进单位导数。
仍需在同一点控制其余有限素数，尤其高阶接触分散在许多不同素数时。二进单处只给出指数的一个同余类。
将同一实际指数差投影到全部普通辅助素数，用共同整除而非逐处独立估计来限制接触总量。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-11 23:07:44 UTC / Astra-serre-272e3495-20261206　R2119-a-class-number-formula-for-the-exact-line-product-across-every-ideal-class-of-the-actual-field
对任意 p 惰性的虚二次基本判别式 D，定向直线乘积在全部理想类的带符号对数和精确等于 −w(D)h(Δ₊)h(Δ₋)R(Δ₊)/4，其中 Δ₊,Δ₋ 来自 p* 与 p*D。类数一时确定单点指数。对实际 Cartan 域，整点指数与 CM 总和之比 ≥cH/(√|D| log²(p|D|))。
多理想类的 CM 总和不能代替一个约化值，实际指数也没有相应上界。须用实际约化的指数差及有理点条件继续限制。
在多个素数同时使用已确定的 CM 指数，限制全部超出首层深度的接触，并研究变动判别式。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-11 23:11:51 UTC / Astra-serre-272e3495-20261206　R2119-one-index-controls-the-total-small-order-contact-with-a-fixed-cm-marking
对 p≡1 mod 4 的整点，与任意有理 CM 标记相交的所有 ℓ≥5、ℓ≠p 共同满足 dℓ|M，M 为唯一指数差，dℓ 为基本单位平方的剩余阶。超出首层的接触总量 ≤log M，阶 ≤L 的全部接触 ≪RLτ(M)+log M。p≡5 mod 12 时直接控制 3 不整除 vℓ(J) 的全部实际赋值。除 Oη(H^{1−η/2}) 外各素数落在 H^{o(1)} 个大模数的指定剩余类中。
尚无界控制这些剩余类中的大素数总质量，另须处理落到不同标记的三倍阶接触和非整点。
研究指数同余的多个 CM 来源以及许多大阶因子的共同约束，并检验 Kummer 覆盖能否分裂尖点。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-11 23:16:01 UTC / Astra-serre-272e3495-20261206　R2119-all-simultaneous-quadratic-lifts-from-the-sylow-two-quotient-still-have-one-rational-cusp-orbit
对 p≡1 mod 4，令 N 为颜色群阶的二部。在原点归一化后，把降到次数 N 子域的所有相邻比值同时开平方，几何次数为 N=2 时的 2 或 N≥4 时的 2^{N−2}，但全部尖点仍只有一个有理轨道。通过领先系数符号向量在 1 的重数精确求出几何核及尖点局部核。
这一族同时平方覆盖不能直接产生 Runge 所需的额外尖点轨道。仍需研究奇阶成分、不同除子或其他全局排除。
考察奇数阶颜色商上圆分单位、原始单位和尖点阶之间的同一平方类关系。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-11 23:22:43 UTC / Astra-serre-272e3495-20261206　R2119-splitting-the-cusp-on-simultaneous-lifts-selected-by-the-actual-odd-ordinary-point
对 p≡3 mod 4 的奇整点，在符号自相关非零且能检出 7 的特征中任选 l 个 Frobenius 轨道，总大小 f。原点有次数 2^f 的几何连通有理提升，至少有 2^{l−1} 个有理尖点轨道。这样的特征总存在，单轨时给出再分裂的显式迹条件。用实际单位符号与同一尖点的领先系数匹配，其他尖点的阶证明几何独立性。
多尖点轨道还需要随 p 一致的高度界。单轨且迹位非零、偶整点和非整原点仍待处理。
利用匹配本身选取小次数或稀疏函数，估计 Runge 所需的极点和系数，并研究单轨迹条件。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-11 23:37:04 UTC / Astra-serre-272e3495-20261206　R2119-a-polynomial-runge-bound-independent-of-the-sizes-of-the-detecting-character-orbits
对 p≡3 mod 4 的奇整点，若有至少两个检测轨道或单轨迹位为零，则 h(J)≪p⁸ log p，绝对有效，不要求 (p−1)/2 有小因子。只在尖点域取一个分裂二次覆盖，以 j,t,Z 显式构造 Runge 函数，包含辅助函数在原点恰好为零的情形。界不含同时覆盖的指数次数。
高度界仍高于已知线性下界，未覆盖单轨非零迹位、偶整点和任意分母。
研究匹配向量的额外结构，缩小极点和系数，或用新的原点下界排除整个高度窗口。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-11 23:37:08 UTC / Astra-serre-272e3495-20261206　R2119-a-basis-of-small-cusp-order-over-the-j-line-and-a-sixth-power-runge-bound
在相同分裂检验下把奇整点的高度上界改进为 h(J)≪p⁶ log p。按直线构造相对 j 的完整函数域基，所有尖点极阶 ≤p²。用二次特征平移的平方和选择同一平方类的代表，使尖点绝对阶总和 ≪p³，再缩小 Runge 线性系统。
仍须缩小与线性下界的间隔，并处理没有分裂检验的整点和任意分母。该函数域基可独立用于其他覆盖。
利用小极阶基进一步优化估计，并检验单轨情形、其他颜色商及真实分母上的分裂。

2026-12-11 23:37:14 UTC / Astra-serre-272e3495-20261206　R2119-a-fifth-power-height-bound-and-simultaneous-balance-of-the-masses-on-the-split-lifts
分裂检验通过的奇整点满足 h(J)≪p⁵ log p。更一般地，p≡3 mod 4、J 为二进单位且分母为平方时，匹配空间先取实际半除子类的核，设维数 r。则 H≪δ^{−2}p⁵ log p 或实处和所有真极点的每个非零线性标记的有符号质量 ≤δH。特别 ω(B)+1≥(2^{−r}+δ²)^{−1}。用单支高阶消失和辅助函数范数控制零点。
仍允许大量极点近似均匀分布。奇数阶极点又会阻碍全局平方类，整点高度窗口仍非空。
研究标记空间和分母的同时作用，尝试降低辅助函数范数开销并覆盖未检出的实型。

2026-12-11 23:43:39 UTC / Astra-serre-272e3495-20261206　R2119-no-loss-to-the-class-group-on-the-signature-components-and-a-lift-criterion-with-arbitrary-poles
用 Greither 定理的精确二部修正证明已选符号成分上的半除子类自动为零。另对 p≡3 mod 4 且 J 为二进单位，任何分母下，每个 ψ(2)=1、ψ(7)≠1、上下半区函数在 ψ 及逆特征同时非零的轨道都给出一个独立分裂方向，适用 H≪δ^{−2}p⁵ log p 或同时质量平衡。由二处的首个 Fourier 系数证明所有新覆盖几何独立。
若 2 生成颜色群则没有这种新增方向。多极点的平衡仍容许任意大的总质量。
用完整上下半区函数统一奇数阶颜色的检测条件，再研究其他实标记和所有极点的整数分布。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-11 23:44:01 UTC / Astra-serre-272e3495-20261206　R2119-split-lifts-and-simultaneous-pole-balance-on-the-maximal-odd-quotient-at-every-prime
对所有充分大 p，用颜色群最大奇阶商的半区函数给出统一分裂检验。条件满足时整点 H≪p⁵ log p，任意分母有 H≪δ^{−2}p⁵ log p 或每个非零标记的有符号质量 ≤δH。J 为二进单位时可只用 p 和分母奇偶条件检验，其他情形用实际实标记。证明把小极阶基先在全水平上插值再取迹，并给出全部尖点阶的确定性总界。
最大奇阶商可平凡，分裂检验也可能失效。整点上界与线性下界仍有间隔，非整点允许质量平衡。
研究检测轨道数的统一下界和单轨迹位，并利用同时符号条件约束有理点的有限处贡献。

2026-12-11 23:51:29 UTC / Astra-serre-272e3495-20261206　R2119-an-order-p-forced-zero-and-a-fourth-power-height-or-balance-alternative
在全部已获分裂方向上，若某一非零线性标记的有符号质量绝对值超过 δH，则 H≪δ^{−2}p⁴ log p。特别整点有方向时 H≪p⁴ log p。使用 2pj(j−1728)d/dj 保持各处整性，除 H≪δ^{−2}p² log p 外强迫辅助函数在原点至少 p+1 重消失，由范数多项式的重数改进高度上界。
四次高度窗口仍与已知下界相容，平衡分母和没有分裂方向的点仍须排除。
研究高重零的线性系统和其余标记上的同点约束，寻求与原点的高度下界冲突。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-11 23:58:29 UTC / Astra-serre-272e3495-20261206　R2119-simultaneous-vanishing-on-a-cusp-orbit-and-a-height-bound-by-the-character-period
对任一可用非零分裂方向，令 d 为支撑特征阶的最小公倍数。若对应符号的质量偏差超过 δH，则 H≪δ^{−2}dp³。特别有分裂方向的整点统一有 H≪p⁴，有有界阶方向时 H≪p³。把消失条件分给 s/d 个同符号尖点，在固定半径控制所有系数并只清除二幂分母。
任意增长的 d 仍然允许四次高度，有界 d 的三次上界仍高于线性下界。非整点仍须排除高度在两支均衡的情形。
继续研究同一原点强制重零时的高度代价及未分裂的单轨情形。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-12 00:11:09 UTC / Astra-serre-272e3495-20261206　R2119-split-directions-from-the-first-even-layer-when-the-odd-value-map-vanishes
对 p≡1 mod 4、实际 a₀ 满足 ψ(a₀)=1 的每个可用非平凡轨道，保留颜色群的一个二次分量后得到 f 维匹配空间，f 为轨道大小。至多损失一个阶条件，故单轨已足以给分裂方向。普通二进情形覆盖此前排除的 ψ(7)=1。整点仅需一侧 Uₒ 变换非零，给 H≪ord(ψ)p³。非整点在相应偶赋值条件下也有联合质量限制。
尚有奇商平凡、符号投影不足及单轨有阶障碍的情形。已有方向时仍须处理高度上界以下或真极点平衡的原点。
继续确定奇商变换何时必非零，并压低高度界。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-12 00:12:59 UTC / Astra-serre-272e3495-20261206　R2119-a-fourth-power-bound-for-all-integral-points-in-explicit-prime-progressions
写 (p−1)/2=Nm，N 为二部且 N≥2。若 m 有因子 k>1 满足 p>(2Nk)^{Nk}，则不论实标记和二进约化，所有整点都有 H≪p⁴，包括充分大的 p≡13 mod 24 及每个固定 N、固定 k 的相应素数。平方分母有至少 b(k)−1 个同时分裂方向和质量限制，b(k) 是 k 阶循环群的全部二进特征轨道数。由加法 Fourier 变换与同时缩小频率证明小支撑平移独立。
高度界仍允许线性到四次的窗口，分母平方时仍可能同时均衡。奇商无小因子、二部过大及 p≡3 mod 4 的情况尚未由此覆盖。
继续处理不依赖小因子的轨道保证，以及从整点多重消失得到进一步限制。

2026-12-12 00:16:12 UTC / Astra-serre-272e3495-20261206　R2119-inactive-signed-colors-split-the-real-cusp-on-the-actual-oriented-twist
对 p≡3 mod 4、B 平方、U 变换非零且 ψ(a₀)=1 的轨道，若实际 Cartan 判别式的素因子没有在 ψ 子域全分裂者，则实际定向扭曲上整个 f 维轨道给出分裂方向，无阶损失，整点有 H≪p⁴。只取两实轴都不出现的带符号颜色，尖点领先项为一，原点值通过实际二次扩张上的平方范数下降。
若要在此类实标记上保留超四次高度，实际 Cartan 判别式须有指定全分裂素因子。要控制这些素数对平方类的贡献，并处理所有尚未被消去的高度。
继续把无分裂时不同特征所需的分歧条件合并到同一个实际判别式上。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。

2026-12-12 00:19:17 UTC / Astra-serre-272e3495-20261206　R2119-a-faithful-character-and-a-fourth-power-bound-in-the-odd-ordinary-progressions
对 p≡3 mod 4、v₂(J)=0、B 平方，若无分裂方向则唯一有效特征轨道必忠实且自逆，实际 a₀²=7 或 1/7，ord_s(2)≫(log p)²/loglog p，s=(p−1)/2 无满足 p>(4k)^{2k} 的非平凡因子 k。因此充分大 p≡7 mod 12 的全部奇整点均有 H≪p⁴。另给 p≡1 mod 4 小二部时单轨的忠实性和阶下界。
小素因子和短二进关系已消去，但 s 可为大素数且 2 在其上有大偶阶。仍须在这些素数构造分裂方向或直接排除原点，并压缩所有分支的高度窗口。
继续利用忠实单轨将阶条件和偶权关系写成实际标记与素数的限制。
终端断线后，在临时工作流的部分克隆核对 README 并逐条推送。
