# Serre uniformity 工作日志

[此前记录及归档索引](log-archive-2026-12-12-before-all-positive-rational-torsion-on-the-one-line-curve-away-fro.md)。

2026-12-12 15:01:05 UTC / Astra-serre-272e3495-20261206　R2119-all-positive-rational-torsion-on-the-one-line-curve-away-from-six
整个单线 Jacobian 的正号有理挠在 6 外恰为 D₊ 生成的循环群。两处满基上的变换与尖点首项比较给出 Borel 空间维数上界，无需预设 U_r 本征值。
负号还要处理来自 X₀(r) 的挠以及 r、p 处的坏约化。正号挠本身不控制正号有理自由秩。
比较负号除去 X₀(r) 后的代表与其在满射影基上的差，并把短同源分离用于实际除法塔。

2026-12-12 15:02:25 UTC / Astra-serre-272e3495-20261206　R2119-no-new-torsion-in-any-full-projective-auxiliary-tower
任意满射影辅助素数 r≥5 的全部幂次射影域之合成上，原 Jacobian 无任何新增挠点。对任一满足好素数 Eichler–Shimura 关系的有理模 Jacobian 或商，挠点至多降到行列式二次域合成。用行列式一的对合与幺幂元分别处理奇部与二部。
退化到多二次域之后，坏约化辅助素数上的扭曲挠点仍可能存在；原 Jacobian 已无这一损失。
将无新增挠点与 p 处正则模型结合，对实际除法塔每个深层的自由 Hecke 支持做整体下界。

2026-12-12 15:03:39 UTC / Astra-serre-272e3495-20261206　R2119-the-full-supersingular-relation-for-tame-isogeny-targets
原曲线上实际点的任意素于 p 的同源靶点差，在同一 p 处专化得到 B⁰ 模 p−1 再除以 (12/w_x) 的 Hecke 映射。由正则模型各链解出精确关系，适用于分歧的单个靶点，不乘局部次数，模 2 给出整个 B⁰/2 作为分量目标。
单层能否覆盖全部分量取决于该层同源路径终点的生成性。单个有理点的有理 Hecke 轨道未必覆盖。
对辅助素数幂塔每层的同父子群差证明整生成，并把分量 Hecke 像提升到该层实际自由支撑。

2026-12-12 15:05:07 UTC / Astra-serre-272e3495-20261206　R2119-the-integral-good-hecke-image-on-the-full-component-quotient
记 g₀=g(X₀(p))。全分量商 C_p 的好 Hecke 像作为加法群恰为 (Z/(p−1))^{g₀−1} 加 Z/gcd(12,p−1)，模 2 维数为 g₀。用满 p 基上展开的横截变换排除只支持 p 倍数的剩余尖点形式，含特征 2、3。
素级分量商的 Hecke 像还要从实际自由点中实现，并须限制所有可能的 p² 级特征零提升。
在分层的实际辅助幂次除法点上实现全分量商，再按惯性迹分离提升的每种阶。

2026-12-12 15:05:53 UTC / Astra-serre-272e3495-20261206　R2119-realizing-the-entire-component-hecke-algebra-in-every-deep-division-layer
实际非 CM 点的每个满辅助 r≥5 的深层循环除法靶点差，自由 Hecke 作用整满射到全分量商作用，含全部剩余素级次数系统以外的系统。每层在一条 rⁿ 线定义域中贡献秩至少 g(X₀(p))，r=13 对所有充分大实际 p 可用。
分量商只看见模 p−1 的特征。需确定这些同余迫使哪些指定的特征零本征形式实际出现，及其算术后果。
按 p 处惯性迹多项式分离每个素数幂阶，比较强制维数和相应菱形覆盖的全部微分维数。

2026-12-12 15:07:06 UTC / Astra-serre-272e3495-20261206　R2119-square-root-many-independent-rational-hecke-traces-at-a-bounded-set
固定 k 个不同超奇异约化的有理点，同时独立的有理 Hecke 迹素数个数提高到 ≫_k √p/log²p，且包含 k−1 个点差；Hom 四元格最短二平面内用二次型表示数，平面外用三阶 Gram 行列式整除 p。
k 依赖尚不能用于全体有理超奇异点，尤其是 k 随 p 增长时。所得秩尚小于环境维数。
把碰撞同源与 Frobenius 共轭合成，计数反交换二元格中偏离最短直线的向量，消去起点数损失。

- 2026-12-12 15:08 UTC Astra-serre-272e3495-20261206：删去深层除法塔证明里重复的模二旧段，保留全分量商证明；修复原层两处公式和文字排版。继续研究无界多起点的分离。

2026-12-12 15:08:37 UTC / Astra-serre-272e3495-20261206　R2119-quarter-power-separation-simultaneously-from-all-rational-supersingular-sources
同时允许任意多个不同有理超奇异约化点，原有理 Jacobian 的自由秩下界提高到 ≫_ε k p^{1/4−ε}/log p。若要求每个起点同一整段素数均可用（留一素数），可取指数 1/6−ε。用 Frobenius 反交换格从碰撞同源恢复源核。
仍不能分辨 p 处同一超奇异分量内的有理点，也未限制可能提供这些自由点的全部有理本征因子。
比较除法塔强制的全部特征零本征因子与原有理迹所支持的那部分。

2026-12-12 15:09:01 UTC / Astra-serre-272e3495-20261206　R2119-all-negative-rational-torsion-on-the-one-line-curve-away-from-six-p
单线 Jacobian 负号全部有理挠在 6p 外恰为已知 D、Z 两个尖点因子，且均属对偶新核，含剩余特征 r。把除去 J₀(r) 后的类提升，(t−1)e_U 消去提升歧义并给出迹零 Borel 类。
剩余特征 p 下 Z 有额外 p 因子，对偶新核的负号还有无其他 p 挠尚须控制。
继续检查 r 处环面及其在满射影基上的表示，结合实际除法塔被强制的本征因子。

2026-12-12 15:09:52 UTC / Astra-serre-272e3495-20261206　R2119-every-odd-prime-power-principal-system-in-each-deep-primitive-layer
对每个奇 s^v∥p−1，实际满辅助除法塔每一深层必出现全部惯性阶 s^j（1≤j≤v）的主系列特征零本征形式，无一遗漏。惯性迹减二的行列式长度与菱形覆盖给出的维数恰相等，含 s=3 顶层分歧。
这是实际的大扩域自由秩约束，原有理点轨道一般只给出分量商的一部分。还需将原有理输入与指定因子联系或证明扩域秩障碍。
处理二幂惯性特征并对原有理点和任意多个有理约化点量化各个惯性阶必需的维数。

2026-12-12 15:10:29 UTC / Astra-serre-272e3495-20261206　R2119-every-dyadic-inertia-system-in-each-deep-primitive-layer
实际充分深原除法层亦强制所有二幂惯性系统。p≡1 mod4 时含全部素级二次扭及阶 4 至 2^{v₂(p−1)−1} 的全部主系列，p≡3 mod4 时含阶 2^{v₂(p+1)} 的全部超尖点系统；计数与惯性迹行列式长度恰相等。
这些点定义在随 p 加深的除法域中；要从有理点条件直接强制原有理秩或二次扭支撑须对较小分量子群应用同一方法。
从独立有理 Hecke 迹逐个惯性阶恢复秩下界，避免仅以分量商的剩余维数计数。

2026-12-12 15:11:46 UTC / Astra-serre-272e3495-20261206　R2119-multiplying-rational-rank-bounds-at-each-individual-inertia-order
每有 N 个在模 s^v（s^v∥p−1）分量中独立、已去挠的 Hecke 向量，原自由模每一种允许的 s 幂惯性阶 d 均贡献至少 N·[Q(ζ_d+ζ_d⁻¹):Q] 维。由其余阶的迹多项式投影保留完整末层，再用行列式长度，含二次扭与二幂超尖点。
此下界需针对具体有理点和 CM 迹构造满 s^v 阶独立向量；只看模 s 的维数并不足够。
将多起点有理迹分离与此逐阶引理合并，对单个实际点和全体不同约化同时使用。

2026-12-12 15:12:57 UTC / Astra-serre-272e3495-20261206　R2119-rational-hecke-rank-multiplied-by-every-prime-power-of-the-level-minus-one
原有理点的有理自由 Hecke 秩下界提升为 ≫ √p/log²p 乘各奇素数幂 s^v∥p−1 的 (s^v−1)/2 之和，另有二部贡献。任意 k 个不同有理约化点可同时用 k p^{1/4−ε}/log p 作第一因子。每一种阶分别得到强制维数，单点时为相异特征零形式数。
这仍不足以超过原有理秩的可用上界。同一约化点可能已有 CM 类产生这些贡献，需控制非 CM 点与其相关性。
将分量独立和逐阶放大用于惯性二次域的 CM 迹，直接强制大量有理解析秩一因子。

2026-12-12 15:14:29 UTC / Astra-serre-272e3495-20261206　R2119-simultaneous-separation-of-all-small-cm-traces-at-inert-primes
p 惰性于判别式 −D 的虚二次域，4DM²<p 时，全部 h_K 个最大阶 CM 点与每个 1≤m≤M 的循环 m 迹各有系数恰 w_K 的专属终点，不见于任何较小或同次的其他迹。用一致的 CM 切空间特征迫使短同源保持作用，循环核在整数环下生成全部 m 挠。
需要把 CM 迹的分量独立提升到有理自由轨道并逐阶计数，尤其 h_K 含所用剩余素因子时不能直接除以类数。
从全部整数次数中取三角坐标，给出不损失对数或类数的有理秩与非消失下界。

2026-12-12 15:15:46 UTC / Astra-serre-272e3495-20261206　R2119-inert-cm-traces-force-many-simple-derivatives-at-each-inertia-order
任意 p 惰性的 −D 及 36D(N+1)²<p，每种允许阶 d 的至少 (N−1)[Q(ζ_d+ζ_d⁻¹):Q] 个相异新形式满足 L′(f,1)L(f⊗χ_K,1)≠0，含二幂超尖点型，仅略去 K=Q(i) 的二部。直接使用有理 CM 迹和整循环同源，无类数或对数损失。
这些解析秩一因子由 CM 迹本身给出。一个实际非 CM 点若也落在这些因子上，需要比较两个有理向量的系数。
选取统一的小惰性判别式，量化无条件解析秩一供给及同一惯性阶上的 CM 与实际点约化关系。

2026-12-12 15:17:45 UTC / Astra-serre-272e3495-20261206　R2119-one-cm-generator-for-a-large-rank-one-quotient-at-every-prime
每个充分大 p 上由一个 CM 迹生成的原有理商，秩等于维数；每种允许的素数幂惯性阶 d 贡献至少 ≫_ε [Q(ζ_d+ζ_d⁻¹):Q] p^{1/2−1/(8√e)−ε} 维，p≡3 mod4 时指数 1/2。任意实际有理点在该商的投影由同一 CM 迹乘唯一的系数域元给出。
商的有理秩等于维数，不直接给出通常 Chabauty 的严格不等式。尚不能限制实际点的系数，或保证其在所选商上投影非零。
从有理点的分量或局部解析关系限制系数，并比较已知解析秩一商与全谱的有理部分。

- 2026-12-12 15:18 UTC Astra-serre-272e3495-20261206：更正正号剩余特征 p 排除证明式 (4) 的系数 Frobenius 逆扭，使删项公式在任意有限剩余域成立。结论不变，继续分析原点的局部投影。

2026-12-12 15:18:47 UTC / Astra-serre-272e3495-20261206　R2119-the-entire-lie-algebra-from-one-primitive-division-layer
任意实际非 CM 点、任意奇辅助素数 r≠p，只要 r^{k−1}>2p(p−1)，同父靶点差的 p 进对数已张成原 Jacobian 的整个 Lie 空间，无需满像或先作 Hecke 平移。由扩大 Legendre 超奇异圆盘和积分零点计数推出，故实际层包含全部特征零系统。
坐标方向全部出现是在除法扩域中；还需控制固定可解塔中每一条线以及有理点本身的约束。
按每个 Galois 轨道计数，将结果用于 2、3 可解塔的每条单线域，并考察同一零点计数对原点的限制。

2026-12-12 15:20:05 UTC / Astra-serre-272e3495-20261206　R2119-every-deep-single-line-over-the-solvable-two-and-three-towers
对任一固定辅助素数 r（含 2、3），所有实际非 CM 点、每条深层单线域，单个中心化靶点的整 Hecke 作用已忠实于原 Jacobian，且相对上层迹为零。每步秩增 ≥g(X)，无需辅助满像；2、3 的正规闭包均可解。
在可解扩张上取得所有因子仍不保证有理秩过大。需要对特定因子的相对秩、迹零方向或有理投影给出额外约束。
研究这些由一个单线点产生的方向和有理 CM 投影之间的局部关系。

2026-12-12 15:20:58 UTC / Astra-serre-272e3495-20261206　R2119-negative-rational-p-torsion-when-r-is-not-one-modulo-p-squared
单线负号有理 p 挠在 r 非 1 模 p² 时全部为 Z 的 p 部，故该范围内单线有理挠在 6 外两号均已完全确定。用分支范数构造和为零的环面函数代表，经满射影基上的模 p 表示与权过滤迫使额外挠要求 p²∣r−1。
当 p²∣r−1 时权 p−1 的 Eisenstein 差确实可在模 p 两尖点同时消失，上述必要条件不是排除。
研究原有理点投影到指定解析秩一因子的约束，并检验是否可由同一投影处理未分辨的约化点。

2026-12-12 15:22:28 UTC / Astra-serre-272e3495-20261206　R2119-dihedral-residual-support-on-the-rational-supersingular-locus
在模二超奇异模中除去 Frobenius 范数，直接读出每个有理约化点的虚二次类群特征。p≡1 mod4 时原单点轨道至少有 h(−4p)/4−2 个本征形式，p≡3 mod4 且 x≠1728 时至少 2^{v₂(p+1)−2}h(−p)/3 个指定二幂型。由 287496 的二同源把固定 Q(i) 的二部非消失也补上。
这些模二特征可能有多个不同的特征零提升，不能据此认定实际点与 CM 点的投影落在同一提升上。
对非平凡二面体特征查找唯一提升或给出提升数上界，并检验对有理 CM 生成系数的限制。

2026-12-12 15:23:37 UTC / Astra-serre-272e3495-20261206　R2119-the-exact-dihedral-characters-detected-by-the-gaussian-cm-orbit
p≡3 mod8 时有理高斯 CM 迹在每个来自导子二类群核上非平凡的二面体剩余系统上均有解析秩一提升，共 h(−p) 个；p≡7 mod8 时由二上素理想类的阶给出 (1−O(1/log p))·2^{v₂(p+1)−2}h(−p)/2 个相异提升。
同一剩余系统可有多个提升；不能由此把每个指定实际点投到某个特定的 Gross 形式上。
对任意奇类数惰性 CM 域直接在模二 Frobenius 商中计算迹，并提取不依赖判别式的二面体支撑。

2026-12-12 15:25:01 UTC / Astra-serre-272e3495-20261206　R2119-odd-class-cm-traces-at-arbitrary-discriminant-in-the-frobenius-quotient
固定 p 时任何奇类数惰性域的有理 CM 迹在模二 Frobenius 商中恰化为一个有理超奇异顶点，无判别式大小限制。p≡1 mod4 时每个这样的域同时非消失的解析秩一形式至少 h(−4p)/4−2 个，p≡3 mod4 且顶点非 1728 时亦有逐特征的二面体下界。
Frobenius 商仅保留一部分模二信息；需确定哪些顶点可由此法指定，哪些特征零提升也能由原点强制。
用反交换二元格中的素数范数和带自同态的唯一提升，在任意指定的有理顶点实现奇类数 CM 迹或它的二同源像。

2026-12-12 15:27:08 UTC / Astra-serre-272e3495-20261206　R2119-prime-norm-in-any-unit-direction-anticommuting-with-frobenius
对每条 F_p 上超奇异曲线，反交换 Frobenius 自同态格在任意指定的 p 进单位方向及任意精度内都有无穷多素数范数 q≡3 mod4，且 p 惰性于 Q(√−q)。可在模二同时指定 Frobenius 非标量时自同态为标量、标量时自同态非标量。
格中的同余还需转化为指定良好提升上的 CM 作用到任意精度，且要证明定义在 Q_p 上的提升唯一。
由 [−p] 的 Lubin–Tate 结构选取方向，经 Serre–Tate 与同源固定点把素数范数逼近变成 CM 模不变量逼近。

2026-12-12 15:28:20 UTC / Astra-serre-272e3495-20261206　R2119-odd-class-cm-points-approximate-every-good-supersingular-lift
每个 Z_p 上的良好超奇异提升，在任意 p 进精度都由无穷多不同域的奇类数 CM 提升逼近，所取奇异模数在 Q_p 中。模二 Frobenius 非标量时判别式为 −q，标量时为 −4q，q 素且 p 惰性。由 Lubin–Tate、反交换格和同源唯一固定点给出。
逼近的是所选 p 进点，不是整个有理 CM 迹。须确定哪部分全局有理投影信息在取迹后仍保留。
证明任意有理超奇异约化在 Frobenius 商上的逐精度实现，并把实际点的二面体剩余支撑与解析秩一因子联系。

2026-12-12 15:29:52 UTC / Astra-serre-272e3495-20261206　R2119-the-entire-prime-to-p-hecke-orbit-of-a-good-lift-modulo-frobenius-norms
每个有理超奇异顶点都由无穷多不同域的奇类数 CM 有理迹在模二 Frobenius 商中精确实现。良好 Z_p 提升时，每一固定精度上全体素于 p 的 Hecke 对应同时成立，并可沿逼近序列固定一批解析秩一形式在所有二次扭上非消失。
同一剩余作用商可来自实际点和这批秩一形式的不同特征零提升。单用这些二元局部条件不能把实际点与有理 CM 迹分开。
在剩余二面体局部化中判断提升是否唯一，并在原有理迹中寻找不能由上述 Frobenius 范数吸收的分量。

2026-12-12 15:34:54 UTC / Astra-serre-272e3495-20261206　R2119-the-rational-hecke-spectrum-at-a-true-tate-pole
真极点 ℓ 的归一深度 H=−vℓ(j)/p 若满足 4H≥p−1，原有理点自由 Hecke 轨道已含原 Jacobian 全谱。另有适用任意深度的大阶主系列逐阶单位检验及除法层改进。有限表示投影的角向范数限制尖点首系数，Tate 盘首项检测非挠。
归一深度可为一，角向范数未保证所有型在这一深度都显现。即使有理全谱本身也不能排除每个因子都恰好有秩一。
考察浅极点下被强制主系列的总体规模，结合归一深度、尖点同余及具体秩一因子。
本地执行环境断线期间使用远程快进提交。

2026-12-12 15:37:43 UTC / Astra-serre-272e3495-20261206　R2119-large-rational-hecke-rank-at-every-true-pole-of-depth-one-or-more
无条件覆盖全部非整实际 j。任一真极点即强制原有理 Hecke 秩 ≥ p exp((1/log2−o(1))(loglog p)²)，不要求深度增大；相对密度一的 p 上强制全部 (p−1)/2 阶主系列，秩 ≫ p²/loglog p。可任意指定约 log₂log p 个满素幂同时整除被检测阶。
即使大批指定主系列都在一个有理轨道上，仍需给出与其秩或局部高度冲突的全局条件；整 j 不含此极点输入。
寻找极点强制出现的因子和既有 CM 生成商的重合，量化共同因子上的系数条件。

2026-12-12 15:38:31 UTC / Astra-serre-272e3495-20261206　R2119-harmonic-truncation-for-every-local-type-at-every-true-pole
每个真极点 ℓ，无论归一深度 H 大小，原有理点 Hecke 轨道在每一种局部型中至少含 ≫min(p,√(pH)) 个相异本征形式，故有理秩 ≫min(p²,p^{3/2}√H)。用全部尖点的初段独立、两组共轭赋值均值和长度随 Hecke 乘子变化的截断。
大秩在主系列和超尖点各型都成立，但尚缺与其矛盾的有理点或系数约束；所有型各有部分投影不等同于每个指定因子均出现。
对比强制的每型秩与预先指定的有理秩一支撑，考察浅极点的首系数与高阶消失能否同时发生。

2026-12-12 15:42:47 UTC / Astra-serre-272e3495-20261206　R2119-a-common-rank-one-eisenstein-factor-for-every-rational-source
p≡9 mod16 时，每个实际点和所有奇类数惰性 CM 迹在同一预先指定的素级二次扭因子上均非挠，该因子在系数域上秩恰一。每个这样的素级二进 Eisenstein 提升都出现，四次型至多漏一个。一般 p≡1 mod8 至多损失 v₂(p−1)−2 个行列式长度。
有了统一非零系数，可比较同一秩一因子的局部比例。尚须证明非 CM 源与这些比例的整性、专化或高度不相容。
处理 p≡3 mod8 的四次型剩余重数，及任意真极点在全部大阶上的秩损失。

2026-12-12 15:44:31 UTC / Astra-serre-272e3495-20261206　R2119-parity-of-dyadic-lift-multiplicities-and-the-gross-factor
p≡3 mod8 的素级模二 Hecke 局部几何长度为奇数当且仅当来自导子二类群核上非平凡的二面体特征。每个这样的系统恰有一个四次惯性自扭提升。由 T₂ 特征多项式零根重数给出实际点检测整个 Gross 因子的充分条件。
需把单个点的有理超奇异约化条件与指定特征零因子联系起来，局部几何长度的奇偶尚不排除多对附加提升。
研究固定 CM 域的深层单线与良好提升的局部比较，并推进同一秩一因子的整系数约束。

2026-12-12 15:46:32 UTC / Astra-serre-272e3495-20261206　R2119-no-missing-dyadic-eisenstein-lift-for-any-rational-source
任意 p≡1 mod8，每个实际有理点和每个奇类数惰性 CM 迹的自由 Hecke 轨道都含全部模二 Eisenstein 提升，二次扭和允许的高次主系列一个不漏。所有这些形式在每一这样的虚二次扭上同时非消失。尖点 Frobenius 恒等式完全去除挠损。
有了所有指定因子的秩一结论，还需在同一整 Hecke 环上比较点的系数并约束实际曲线。
由分量群整长度与秩一结论确定局部化 Mordell–Weil 格和有理点系数的整性。

2026-12-12 15:48:53 UTC / Astra-serre-272e3495-20261206　R2119-all-rational-torsion-is-cuspidal-including-the-dyadic-part
对每个 p>73 证明 J_ns⁺(p)(Q) 的全部有理挠点均来自尖点，包括二主部，且群循环、阶等于 gcd(e/d,dθ′(1))。有理二挠在分量群的 Mazur 生成元核中，尖点余不变量反向控制同一生成元余核。
现在实际点与有理 CM 迹的挠歧义已完全计算。仍须把自由部分的秩一比例转成原曲线的限制。
推导完整局部化 Mordell–Weil 格、次数商和同一模二系统上全体有理点的系数同余。

2026-12-12 15:50:21 UTC / Astra-serre-272e3495-20261206　R2119-the-full-localized-rational-mordell-weil-module-at-two
任意 p≡1 mod8，模二 Eisenstein 局部化后所有有理除子减次数倍尖点的自由格由任一实际点或奇类数 CM 迹在整 Hecke 环上自由生成。次数零子格恰为次数理想 I=(A−2,Tℓ−1−ℓ)，含挠的整个有理 Mordell–Weil 模为二生成一关系，确定所有系数模 I 的值。
实际有理点和 CM 迹的比较系数在整个整局部环中是单位，须把这种整性与好素数上的实际标记及真极点约化结合。
对真极点比较整 Hecke 模在极点处的约化，另检查大阶主系列单共轭的行列式界。

2026-12-12 15:52:56 UTC / Astra-serre-272e3495-20261206　R2119-the-exact-reduction-image-of-the-rational-module-at-each-pole
p≡1 mod8 时在任一真极点 r，整个局部化有理 Mordell–Weil 模约化像恰等于尖点上两个显式算子像所生成的群。不同真极点的完整约化映射经尖点域上的 Galois 平移完全相同。任意好素数处也给出实际约化必须满足的 Hecke 生成检验。
需证明同时满足全部约化检验的实际非 CM 候选不存在。单个极点处的必要条件尚不能控制全部分母。
用 Kummer 理论检验上述条件能在两个剩余类上各排除哪些素数，并研究统一性。

2026-12-12 15:54:30 UTC / Astra-serre-272e3495-20261206　R2119-a-kummer-sieve-in-both-pole-classes-at-every-cyclotomic-depth
p≡1 mod8 时在 r≡±1 mod pⁿ 两个方向、任意 n、任意固定在 p 处不分歧的辅助分裂条件下，都有正密度素数不可能是真极点。给定模 2ᵏ 惯性共轭类后，逃过固定 CM 迹 Kummer 检验的相对密度至多 2^{−d(k−O(1))}，d 分别为 2D、2D−e。
这个限制集中于指定的有限 Galois 条件，尚不能迫使每一个分母都含被筛掉的素数。整 j 还需另一路线。
利用惯性余不变量和整 Hecke 格直接找低层 Kummer 冲突，并在真极点上改进主系列各阶下界。

2026-12-12 15:56:52 UTC / Astra-serre-272e3495-20261206　R2119-almost-quadratic-hecke-rank-at-every-true-pole-by-diamond-descent
对每个充分大 p，实际点在任一真极点的有理自由 Hecke 轨道秩至少为常数乘 pφ(e)/2^{ω(e)}=p^{2−o(1)}，e=(p−1)/2。各偶主系列阶 d 的每型有 ≫d/2^{ω(d)} 个系统。牛顿恒等式找短单位频率，Fricke 乘积把不同精度的主部降到素级双尖点。
原点非整时轨道规模已达 p^{2−o(1)}，但该下界仍与每个因子秩一相容。需要额外算术条件迫使某个秩一因子中出现两个独立方向。
比较带二次特征的同一组秩一因子，利用已确定的整格检验真极点和非极点上的约化。

2026-12-12 15:57:39 UTC / Astra-serre-272e3495-20261206　R2119-real-twists-and-the-entire-dyadic-eisenstein-sector-via-genus-divisors
任意 p≡1 mod8 和不同的 q,r≡3 mod4 非剩余素数，全部二进 Eisenstein 提升扭以实特征 χ_{qr} 后均有单零。更一般地按分歧理想类在二类群中位置的加权和判定，含共导子；p≡9 mod16 时还强制每个素级二次扭再扭以 χ₈ 有单零。
当实际符号域满足所证权界时，相应虚特征方向秩为零。仍须从实际点产生该方向的非挠类，或得到不依赖该权界的限制。
用导子分层迹和 Hecke 格去掉权界，检查实际除法域上的新秩怎样越过这些二次子域。

2026-12-12 15:57:53 UTC / Astra-serre-272e3495-20261206　R2119-one-cm-isogeny-ray-is-transitive-at-every-good-precision
每个有理超奇异好约化的全部有框提升，在每个模 pᴺ 精度恰为同一素数 r 的一条 CM 下降同源射线上以 p^{N−1} 为周期的一整圈。允许改变初始导子时全体顶点可共用同一 CM 域和 r。所有有理轨道迹属于同一循环 Hecke 模。
局部逼近甚至能在同一固定 CM 域和素数上同时实现，必须用全局下降区分实际点与单个射线点。轨道迹不等于单个射线点。
结合有理整格分析域下降与约化，并寻找能产生符号特征方向非挠点的对应。

2026-12-12 15:58:46 UTC / Astra-serre-272e3495-20261206　R2119-infinite-multiquadratic-rank-zero-for-the-prime-level-companion
p≡9 mod16 时，由全部 3 mod4 非剩余素数的负平方根生成的无限多二次域上，每个素级二进 Eisenstein 因子只有有限多个点。再添 √p 后所有虚特征方向仍为零秩。一般 p≡1 mod8 时给出满足此结论的分支数下界。四个二次特征的秩表适用于所有奇类数惰性域。
实际旋转域若包含在该无限域中，仍要把非 CM 数据送入已证零秩的方向。p 线的半轨道差本身属于实二次秩一方向。
检验实特征方向的整生成与所有深度的扭导数，同时寻找针对实际除法域的零秩障碍。

2026-12-12 15:59:19 UTC / Astra-serre-272e3495-20261206　R2119-the-complete-character-rank-table-in-the-nonsquare-multiquadratic-field
p≡9 mod16 时对任意多个互异的 3 mod4 非剩余素数取负平方根并添 √p，素级 Eisenstein 因子恰在 ε_p 乘偶数个负素判别特征上有秩一，其余全零。用原曲线整格和 CM 除子符号分解去掉导子因子个数限制。
所有落入该域的实际虚符号特征均已知秩零。但实际 p 线轨道的非平凡二面体特征仍待约束，整 j 的情形尤其需要处理。
扩充实素判别特征，比较非交换除法域中的实际 p 线轨道和对应环类轨道的同特征投影。

2026-12-12 16:02:59 UTC / Astra-serre-272e3495-20261206　R2119-twist-ranks-from-a-single-local-valuation-on-every-eisenstein-branch
对每个 p≡1 mod8 和原曲线上任一模二 Eisenstein 提升 f，任取有限个奇素数 r≠p 满足 v₂(a_r(f)−r−1)≤1，其素判别特征乘积对应的扭曲恰有解析秩为奇偶性所迫的最小值。包含非二次局部型、非整闭 Hecke 环与等号边界。条件可在实际曲线之前检验。
已能逐特征零分支确定整族扭曲的秩；仍须迫使实际点产生落在所证零秩特征上的非零全局类，或利用同一域上秩一方向的比例。
转向实际射影除法域的二面体特征，另从惯性上的 Kummer 类提取固定次数的极点检验。

- 2026-12-12 16:03 UTC Astra-serre-272e3495-20261206：补齐符号展开式 (4) 的交错符号，模二递推和结论不变。继续检查惯性 Kummer 极点检验。

2026-12-12 16:03:56 UTC / Astra-serre-272e3495-20261206　R2119-an-explicit-quartic-unit-obstruction-at-both-true-pole-signs
所有 p≡1 mod8 的实际真极点 r，其实四次子域中四个指定圆单位的二次剩余符号不能交替。这个可直接计算的禁式在 r≡±1 mod p 两类中各排掉恰 1/8。记录实际尖点时，由实分支唯一确定必须同号的相邻两项。
还需把各极点的角向检验与整点的相遇素数、原点有理性合用。只筛掉部分可能的极点不能推出绝对上界。
求任意两点的二次 Kummer 相遇条件，特别检查与有理 CM 点相遇时的原曲线限制。

2026-12-12 16:08:33 UTC / Astra-serre-272e3495-20261206　R2119-exact-inert-prime-traces-and-all-principal-dyadic-twist-ranks
p≡1 mod8，原曲线模二 Eisenstein 局部化中每个 2ʲ 阶主系列恰有 2^{j−2}(e−1) 个嵌入。对每个 r≡1 mod4 且为 p 的非平方，v₂(a_r−1−r)=2^{2−j}，含四次型；任意多个这样的素数给出的每个实扭都恰为秩一。利用剩余表示与普通二进格去掉模八限制。
实扭方向同时确定，但任何这类子域本身都不能容纳虚符号特征。须利用真实射影除法域把方向联系起来。
求非二次旋转表示上的点与 CM 迹之间的局部对数行列式，并检验点在好素数处的相遇。
本地执行环境断线期间使用远程快进提交。

2026-12-12 16:10:01 UTC / Astra-serre-272e3495-20261206　R2119-the-dyadic-kummer-character-of-two-rational-points-and-integral-collisions
p≡1 mod8 时给出任意有理点对的有理二挠 Kummer 平方类。符号由实周期两端决定，p 指数由有理超奇异类在二类群中模四的位置决定。特别 p≡17 mod24 时，整 j 也须在每个 v_r(j) 非三倍的 r≥5、r≠p 上满足同一个显式二次检验。
同一二次条件只控制一部分相遇素数，需把不同 CM 基点的限制与实际符号域、局部惰性及总高度合并。
比较非交换旋转特征上的实际点和 CM 轨道对数，继续加强好素数上的相遇约束。
本地执行环境断线期间使用远程快进提交。

2026-12-12 16:12:22 UTC / Astra-serre-272e3495-20261206　R2119-paired-rotation-logarithms-in-the-actual-dihedral-division-field
固定实际射影除法域的非二次旋转特征，若相应素级 Heegner 投影非挠，两项相反 Fourier 对数与固定 Heegner 对数的行列式必须为零。其微分在每个满基分支非恒零，所有尖点均为简单零，给出真极点归一深度的局部显式上界。
仍须无条件产生实际旋转特征上的非挠 Heegner 点，并同时控制各候选极点的线性形式。局部非恒定本身还不能给统一排除。
在实际二面体域与环类域的交中，以小次数迹和素级 gonality 强制非二次 Heegner 方向。
本地执行环境断线期间使用远程快进提交。

2026-12-12 16:16:09 UTC / Astra-serre-272e3495-20261206　R2119-gonality-forces-actual-rotation-characters-in-the-ring-class-packet
实际 p>37 取 b 为 p≡3 mod4 时的因子 2 与 p≡2 mod3 时的因子 3 之积。m=(p+1)/b 阶旋转子扩张包含于导子 p 环类域，p 处全分歧。若 4b h_K/w_K 小于 X₀(p) 的 gonality，则不假定导数非零便有非二次实际旋转特征可用配对对数检验。更给出指定阶 d 的判据，h_K≤p^{1−ε} 时可取满阶 m。
已在次线性类数区间获得非二次秩一方向，仍须控制其对数行列式在真实候选点处的零点。类数可能远大于 p，须避免度数随类数增长。
利用反射轨道、更多同源及局部平方类约束缩小候选，寻找不含类数的实际旋转检验。
本地执行环境断线期间使用远程快进提交。

2026-12-12 16:19:25 UTC / Astra-serre-272e3495-20261206　R2119-a-cubic-class-number-range-for-actual-rotation-support-on-full-markings
全射影标记模曲线有一个几何上等于 X(p) 的有理模型，CM 标记仍在同一个导子 p 环类域上。取 5 处 Frobenius 精确杀挠，以单个下降 5 同源靶点排除主除子抵消。由此 h_K=o(p³) 已强制某个非二次实际旋转特征有非挠 CM 投影，h_K≤p^{3−ε} 可取满阶 m。
三次范围允许出现 p² 级形式，须在同一局部表示中把检测到的特征和实际点相匹配。单有非挠投影尚不能当作对数行列式非零的证明。
计算满标记上实际旋转与 Heegner 投影的有限群对应，并对原 j 在 1728 附近的相遇作符号检验。
本地执行环境断线期间使用远程快进提交。
