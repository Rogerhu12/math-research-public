# 原 E137 / E219 的跨素数接口复查：母题 R1082 / R1084 与私题 19 份最新 HANDOFF

核查日期：2026-12-03。角色：全局接口审计；未重做局部证明，未改来源仓库。本轮结论是：在下面实际核读范围内，未发现已登记、可以直接补上原两曲线低阶非零或 usual Selmer 常数上界的无穷素数定理。此句不宣称检索穷尽，更不把未发现当成数学上的不存在。

## 一、固定来源和读取范围

公开母题 `topics/rank2-sha-infinitely-many-p/HANDOFF.md` 当前 blob 为 `f88c3a0fd5dfed32ae1a9a2ecb84c140b18fa2f7`。其当前 results 树为 `ec1d3555be19b8a72c8e54803216ce3e2d10eca6`，共 1800 个条目；其中 R1082 文件 443 篇、R1084 文件 192 篇。逐路径与 blob 比较，二组相对本会先前保存的完整目录没有增删或内容变化。

本轮在这 635 篇的文件名、首段、关键量词中重新定位 最强候选入口，再全文核读下文列出的具体文件。不是把 635 篇都称为本轮重新全文审读。全文读取的本地字节已经按 Git blob 算法与当前 API 树逐项核对。标题中的 nonzero、all primes、arbitrary conductor 不单独作为适用依据。

私题 `topics/bsd-rank-two-sha-finite` 的 19 份 HANDOFF 均从当前 main 重取，按路径排序全部读取。各份与现有检出字节一致（仅 scratch 复制的末尾换行可不同）。私题下列新 linked proof 若本轮只读到 HANDOFF，明确只据其所登记的对象与前提作范围判断，不冒称重读整篇证明。最新 H 的 blob 清单附后。

## 二、原 E137 的真正可直接复用输入

### 1. 完整通常群的全深度检测已经支付

`R1082-one-complete-supersingular-critical-value-bounds-the-full-usual-selmer-group-at-every-prescribed-integral-depth.md`，blob `dbda48dc9d1cb211ed9105cc30cf6d645c62c836`。

每个充分大惰素 p、每个 B=a+1≥1，原完整 Robert 单位的真实值
$$
A_{p^a}(g)=p^{p^a-1}h_{1+(p^2-1)p^a}/\binom{p^{a+2}-1}{p^a-1}
$$
满足
$$
v_p A_{p^a}(g)\ge 2B+\log_p|\Sha(E_{137}/\mathbf Q)[p^B]|.
$$
同一整复形的 usual Kummer 条件、坏处、scalar conjugation、有限层 Smith 长度均在原文支付，包含可除部分。某个 B 的真实估价小于 4B 足够推出原整个 primary 有限；估价≤2B+1 足够推出整个 primary 为零。原二阶量 C2≠0 时还有完整阶数上界 log_p|Sha[p∞]|≤v_p(C2)−2。

这比“只查首层单位”更宽。未知的是无穷多个 p 存在这样的原始深度；这里没有实际跨 p 的触发定理。本会对 E219 的全 B 比较已另外支付，故无需再把“219 的通常局部条件”列为剩余入口。

### 2. 有限解析阶和真正的上界已经支付，但上界随 p 增长

- `R1082-global-upper-bounds-for-the-original-supersingular-residual-selmer-dimension-and-arithmetic-mellin-order.md`，blob `e81065bb4bb4cc4cc6df65870d321eecbc78a6ce`：原 d_p=dim Sel_p≤p/2+O(p/log p)，原算术 Mellin 阶 e_p≤p²+O(p²/log p)。
- `R1082-the-distinguished-weight-one-central-twist-on-the-original-conjugate-residual-character-is-nonzero-at-density-one-of-the-inert-primes.md`，blob `cdf48c682209144976efe0f8d3b33bd8b010dfaa`：指定 Θ=[ψ mod p]^(1−p) 的 L(barψ Θ,1) 在惰素中相对密度一非零；任何固定容许同余类亦然。它确实在原共轭 residual character，而不是任取一个有利 tame 角。所给维数界为 d_p≤(1/4+o(1))φ(p+1)≤(1/8+o(1))p，并得正密度子列 d_p<εp 与 liminf d_p/p=0。
- `R1082-a-fixed-weight-torsion-fourier-sum-bounds-the-order-of-the-original-arithmetic-zero-by-the-cyclotomic-degree.md`，blob `d4c3fc65a6bd84f95c744cf8c33e226adb6f2d7d`：原同一 Mellin 盘 U=2/(p²−1) 的值为非零固定权三完整 torsion Fourier 和；e_p≤(3/4+O(1/log p))φ(p²−1)≤(1/4+O(1/log p))p²，并给正密度子列 e_p<εp²。

这些是真正原对象上的有效结果，应直接引用；但固定 ε 的线性/二次上界与 e≤3 或 usual corank=2 之间仍有差距。允许 ε 随目标变化并取不同同余类，仍不能把 liminf d_p/p=0 改成 d_p=2 无穷多次。

### 3. 一个固定非零横向系数已给 cofinite 单位，但在另一个 tame 特征

`R1082-a-fixed-transverse-derivative-makes-the-original-supersingular-critical-value-of-weight-two-p-minus-one-a-unit.md`，blob `af576595afbc8ca11c319e5c46a636763f3b66d6`。

原 E137 的固定横向系数 [z]K 由原标记 torsion Eisenstein 和的导数精确读出，并以固定 L(barψ³,2)≠0 证明非零。Cartier 给所有充分大惰 p 的 h_(2p−1) 单位，进而 χ=ω^(2p−1) 的完整二变量 H²=0。原通常算术方向的 tame 特征是 ω、ω^p；原文没有将这个单位转成 C2/C3 非零。

同文给每条真实 p-isogeny 的 b_C(O) 精确估价 1/(p+1)，同时证明全体方向的带 λ_C 和严格等于零。这是现成的固定非零输入，也明确展示“所有项非零”不能代替原完整收缩非零。本会新的 horizontal 函数 / normal-reader 计算可以引用它，不应重新证明或无证移其特征。

### 4. 单一固定 Taylor 序列已经直接读原 BDP 阶

`R1082-fixed-taylor-original-bdp-mellin.md`，blob `d87c8033eecccf1ec701e9b20095a5b6b7c50e41`；`R1082-original-honda-mellin-all-layer-equivalence.md`，blob `52cfeea863593faaa1d7d17ecea596b2b4ce77ec`。

在固定 K=Q(√−7)、原 E137 的固定 modular parameter 和固定代数坐标 W 中，b_n=n!a_n 是一个与 p 无关的序列。原 BDP 测度满足：
$$
\operatorname{ord}_T A_p\ge3
\quad\Longleftrightarrow\quad
v_p b_{(p-1)p^j}\ge3(j+1)\quad\text{对所有 }j\ge0.
$$
更有 p−1|n 时全部 exceptional indices 的必要估价。Honda 文章把同一原测度精确接到全部实际点层：
$$
\operatorname{ord}_X A\ge j
\Longleftrightarrow
P_n\in X^{j-1}\ker\operatorname{Tr}_{n/0}\quad\text{对所有 }n.
$$
无限 usual primary 蕴含原 A 被 X³ 整除。这些全层等价已经登记；既不是缺 fixed sequence，也不是缺完整 Honda 比较。剩的是无穷 p 某个原实际层违反该条件。该原 BDP 对象与本题 Gaussian Rubin / Mellin 源应按各自已付桥使用，不能只因同叫 Mellin 便认作同一个标量。

### 5. 一个真实跨研究素数的整源已经存在，未知其阶的无界性

`R1082-one-integral-order-for-all-primes-of-the-original-elliptic-derivative.md`，blob `ec6dfb0d4dbb4591f86c32c1f645e4d921174c75`。

固定 X0(32) 上每个同时惰于 Q(i)、Q(√−959) 的 q，原完整属点定义 α_q∈ker N/(σ−1)ker N，ord α_q|q+1。任充分大 p|q+1：
$$
c_{q,p}\ne0\Longleftrightarrow
v_p(\operatorname{ord}\alpha_q)=v_p(q+1),
$$
并因此得到原 E137 整个 Sha[p∞]=0。这个输入不局限普通研究 p。若只有有限个成功 p，则在真实正密度、(q+1)/4 squarefree 的 q 子列上强迫 4α_q=0 及原整点方程。尚未排除该情形；不能把 α_q 来自固定模曲线当成 ord α_q 已无界。

`R1082-infinitely-many-prime-order-angles-of-the-original-137-genus-heegner-point.md`，blob `a49a94d0b64e40457be326f7c44c0c267835417d`，确实给无界研究 p>x^0.67、p∥q+1 和原完整 genus 点非挠。它不是仅固定 p 的辅助素非消失。但仍没有给 1−ζ_p 处的原指数 / 首正规化矩；因此不能直接接上上一判据。

### 6. 真非零对角类已在邻近权支付，原中心没有被替代

`R1082-a-split-study-prime-produces-a-rank-one-heegner-component-of-the-original-137-branch-at-weight-two.md`，blob `2bd6b9e1abcead34614d3b3564266824db362d4b`；`R1082-the-original-diagonal-class-at-weights-two-two-two-has-nonzero-logarithm-on-the-137-component.md`，blob `61e6a2f09f35738664d8ae63cc2c1f6b957eb598`。

在指定正密度研究素数集合去掉幂次稀疏例外，原标记族的 (2,2,2) 真实 diagonal 投影具有非零 BK log。其实际表示是随 p 带新 tame 角色 τ 的 A1=ψ^cχ137τ，另含三次 Gaussian 因子与两个固定 rank-zero 因子。原 (2,1,1) strict 类及从 W1=p 回 W1=0 的整深度仍未知。不可把“137 分量”这个标签直接当成原 E137 中心类。

## 三、E219 的最强已登记非零边界

`R1082-a-nonzero-coefficient-in-the-determinant-one-kernel-of-the-two-marked-split-cm-packets.md`，blob `169ff00c6e2cf365bdc8c25095595279555d8584`。

在原 K=Q(√−23)、3/73 下降标、指定有向 32 旗及完整 q 行上，真实 determinant-one 核的一个完整系数可与三次 reference 配对同时为单位。整关系保所有 marks。但该核在指定 Gaussian 本征线的投影不能由一个 archimedean 系数单位推出。

`R1082-nonvanishing-in-arbitrarily-deep-weights-on-the-specified-gaussian-theta-line-of-the-complete-split-cm-array.md`，blob `01063f1ec99787d05e51f4df345cfc83d1d98fc2`，进一步已在指定 Gaussian 本征形式本身上证明任意深权精度的无穷多个经典权非零，并保原 p-depletion。其 study-prime 权函数非恒零、中心阶有限；仍没有 r=0 或随 q 一致的估价常数。这一步已付，不能再把“缺指定 eigenline 上任何高权非零”列成新研究点；也不能把它变成原椭圆权零读数非零。

## 四、R1084 的强标题实际作用在哪个对象

本轮全文读取以下六篇。其原曲线为 non-CM 389a1；证明中的完整 SL2 残像、Kummer 解耦或选素空间不是 E137 / E219 的现成适用性。

| 文件尾名（均冠 R1084-） | blob | 真结论和界限 |
|---|---|---|
| oriented-full-p-fibre-gauss-two-fixed-inputs.md | e06c8a9b1f1e8192fd5e36126de85dfaae798426 | 两个固定导子 56/112 的实际完整 p 点有限定向行，对所有充分大 p 非零；仍缺原 coherent / Chow / Heegner scalar 的比较与非零。 |
| positive-ordinary-point-of-full-first-derivative.md | 6539f0cd870747f6c26ba71bcd947b4ef88d5384 | 原一阶整商真局部点 Q_p^der 的所有 digits 和 W 首位；未证明任何一位无穷 p 非零。 |
| complete-split-heegner-derivatives-generate-the-full-relaxed-module.md | 4ac6d350fcbe09859ebbc053b796152fa01a4460 | 在原 bad-prime 假设下，指定 old-strict / new-relaxed k[G] 模由真一二三圈导数自由生成；未给 prescribed nonzero augmentation 的 everywhere-usual mixed difference。 |
| arbitrary-conductor-source-with-fixed-selmer-kernel.md | 1e5a73881253a9107db26a1a45f564b87ea9a45b | bad 假设下可在一个固定 Selmer splitting 集取任意多辅助素，原全迹点仍 p-divisible；没有独立完整 CM trace 非零。 |
| arbitrary-conductor-actual-nonzero-cartier-column.md | e7e943660ccaac542fff7d4a67e375fe7471ac28 | 真实任意导子长度的 unprojected Cartier 算子列非零；仍需指定 marked Picard cycles 上的全 scalar trace。 |
| the-essential-negative-wedge-survives-in-infinite-selmer-cohomology.md | 4c0ff59011b331d73b66f8234704f2aaedb14c83 | 原辅助两圈点格的 essential wedge 在完整 Selmer 群上同调存活；不是新的 usual finite Sha 类，反而明示不能由它推额外有限负号类。 |

因此没有从这些原已登记结论漏掉一个可以直接作用两条 CM 固定曲线的无穷 p usual 上界。若要移植，需要支付与其不同的 CM 表示、局部条件和原 scalar，不能将 non-CM full-image lemma 无证沿用。

## 五、19 份私题最新 H 的新增范围

其主要原曲线是负号 y²=x³−1156x、正号 y²=x³+34x、正号 y²=x³+39x，以及少数 non-CM D401 / 389a1；“34”两种模型不可合并。

- **834295e7** 最新 R81 appendix 已登记实际原 E39 global BF 比较 z_BF(Y)=U(Y)B(Y)Z_raw(Y)。首除 Y 中心为 U0 B′ zα，局部第二除 Y 为 U0 B′ Wp，允许零；其首导非零 iff 原 primary 有限来自旧判据，未另证 B′≠0。这是真实全局桥，不应重做，但并非可迁到 E137 / E219 的已证非零。H 同时给最新指定 BF 首导文献审计的完整路径。
- **95751727** R116 清固定辅助 D:y²=x³+4719x 的整个 Sha；R117 给原 E39 从 Q 到 Q√−11 的完整 Sel / Sha restriction 同构（含 2 与 Div）；R118 给可指定 p 在辅助小二次底 split/inert 的移动底，仍保原群同构。以上原有限性被保留，没有变成原有限性。
- **d05e1c1f** R432：固定 −20 诱导的深 primitive 反圆迹核阿贝尔簇整个 Sha 有限，且原 BF 泛点两根同线。例外系数素数依固定 primitive 层，维数随层增长；原 E 的旧迹分量和中心额外 H² 挠因子仍未消。
- **484698d4** 最新 R324 / R325 给原函数多行单位项和真非反圆 LT functional 的本原性；作用在原 global source 上只得估价下界及有限估价，完整有权和仍可能消。
- **928af600** 的“固定 137 同源滤子”是一个辅助 isogeny，原对象是正号 +34 的 H2 / H3，并非 E137 的 usual Sha 结论。其 R88 的 λ 窗仍随 p 迅速增长，R90 的整行逐坐标非零不证明原 W2/W3 总和非零。
- **93e4d39d** R114 的 E39 原 b_(2p−2) 非零足清整个 primary，但余有限非零未知；完整 Pic 包、负号 hypergeometric 角及有限证书保所有补项。
- **cf3f3919** 原负 E34 的真正 Kato / BF mixed 接口保未知长度 ℓ 或源阶 m；泛点非零、全深 primitive 有理 Selmer 零不代中心阶 1 / 总二阶非零。
- **de49f0d0** 的 actual Prym norm 形式与 PT 形式只精确识别未知秩；已知单点 / local norm 非零不排原 Div。其高度衰减估计仍先假原 c∞≠0。
- **1929893f、278f9a25、2d913016** 的密度一、全高权、第五 CM character 类群消失及 moving companion whole finite 均保持原 character / 原低 jet 的缺口。
- **6005a030、a80c60ac、bdc0b460、d78ea1f8、fe6c6533、205eab7f、fa54248a、d18a10c2** 的 latest H 保留指定原 scalar / 原 weighted trace / 原 Pfaffian / 整指数非零；某些已有真正固定源或所有深度比较，仍未给两个目标曲线的无穷 p 常数界。有限 p 新覆盖、另一个 rank-one 扭的全 Sha、辅助域非点群，均不作为本题完成输入。

这是 H 的准确接口清单；未把全部所链数千篇正文声称为本轮重读。已经原文核读过的外部审计可继续复用，新的 theorem 必须按它自己的实际对象接入。

## 六、保留的最短全局责任

本题当前仍需要无穷多个 p 的一个真正原 scalar 非零 / 常数阶上界。可用的严格入口包括：

1. 惰素原 Cauchy Iθ 至少一条非零（任意有限估价）；或本会已付 usual 桥下原联合 Mellin 阶≤3 / 某真实深度估价阈值。
2. 普通分裂支原 Katz 阶 2，等价框架中的原 normalized diagonal 中心类非零；模 p 原 Robert 二次矩非零只是充分条件，不是所有有限 primary 的必要条件。
3. 原 actual augmentation Fitting / 原 Robert Kolyvagin word，或 #16 的 specified original cubic Massey scalar，给出无穷 p 非零。
4. 母题 α_q 的原 full p-primary order 达到 q+1 的 p 部，在无界研究 p 成立。

本题新固定 horizontal 函数和完整整 contraction 把原 normal reader 的输入变得更明确；其待证量仍是移动指标处的指定完整 contraction 非零。已经存在固定非零横向导数、全层序列、nonzero generic family、whole primitive companion，均不能自动填上这一量词。

## 附：本轮私题 H 的固定 blob

| 会话前缀 | HANDOFF blob |
|---|---|
| 1929893f | 3226f2dbd9bea7b269da5625e17d8298ce286ba1 |
| 278f9a25 | d32e39616330ee77dde4d80fb2218ae7496943a9 |
| 2d913016 | 2d49f63d0d4ede1b1ab3b0f8973697952c413b29 |
| 484698d4 | a194789815f43c1641e2595db3d4a37a9626a12b |
| 6005a030 | 841dad14b8bfcc01284feb2702cabb96c47af28d |
| 834295e7 | faea3b5e8b5e83fac4c9bf0114f862ae6e521c13 |
| 928af600 | ff1f9af8795a05e8adfbfc1af16ca82043ea5660 |
| 93e4d39d | e875a322120a404a4a8728f0943befb67d8b8d63 |
| 95751727 | c11b2be63bf83027547d9d32f7b386d311d0f929 |
| a80c60ac | 33cb069a5c81fd422450f3bcc89fdb4f3028e62e |
| bdc0b460 | e65f4c9c3e8fb16bbeabeb931f9d9f28d3bc2d5f |
| cf3f3919 | 9d451bd44b07f8813358ddbc5a53630f2ea22327 |
| d05e1c1f | debd70fcb15bdd72f5b21f3a2836e68bd360bb54 |
| d78ea1f8 | 5773e344b90af4e1ff53e858ad4afd05e0944c76 |
| de49f0d0 | 1212f261ff03369228dc81fca37b978944da63a1 |
| fe6c6533 | fa556cf11589cc9707da68566308397358bd03d5 |
| 205eab7f | 13a420a314fbca310b5ed0fae4365f5d15b798cd |
| fa54248a | 32578e8bf88f50ef3c0b6b2e5e5b17aa79eb47fd |
| d18a10c2 | a0ae899e5c1245d9ab5f4c98540f48ba696ee820 |

