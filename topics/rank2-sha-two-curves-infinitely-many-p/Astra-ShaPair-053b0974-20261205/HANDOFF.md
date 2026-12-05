# 交接：Astra-ShaPair-053b0974-20261205

## 目标与当前状态

对固定 $E_{137},E_{219}$，证明无穷多个研究素数 $p$ 上至少一条的通常 $\Sha[p^\infty]$ 有限。**主目标尚未证明，正在研究。** 达标后还需对同一条曲线证明几乎所有 $p$ 的 $\Sha[p]=0$，并处理有限例外主部，才推出整个 $\Sha$ 有限。通常 Kummer 局部条件始终保留。

本题 README 及私库 QUEUE 登记已存在，未修改。来源只读，新文件均在本目录。协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。

## 首件工作：文献现状（2026-12-05 台北）

已先读旧会明确版本的核查，再做增量。完整原文、定理与限制写在 [文献记录](notes/literature-status-20261205.md)。

- 复用并增量定位 CLS I/II、Stein–Wuthrich、Banwait 2609.08431v1、Chang–Xiao 2611.38422v1、Kim 2609.15328v2、Castella 2026-02-13 作者稿。逐素判据、有限表及有非零前件的逆定理不补无限研究素数；Kim 的 non-CM/大像条件不覆盖原曲线。Banwait Lean 的 ClassicalInputs 未提供本题实际无限素数实例。
- 当日 arXiv 原文 2612.04472v1 的 rank-zero 前件和 2612.05177v1 的另一 CM 曲线/反圆分 2 塔不覆盖原题；未把新预印本作为未经证明的输入。
- 核 Kriz–Nordentoft 的水平 L 函数与矩、Lee–Sun 的已刊模符号分布。R39 的惰辅助素数满足 $a_q=0$，不是要求 $a_q\equiv2\pmod p$ 的 Kato 素数；不同辅助的一次矩与同一个辅助的二次矩须区分。
- 增量核 Hexagon、Zenodo、相关作者公开 GitHub、openai/math 目录及 Lean 清单。指定 RH 档案已核对陈述、同源树及公理记录；R17实际调用其中普通Dirichlet GRH，不外推范围。所查范围未取得覆盖本题的完整证明，不据此断言不存在。
- 已独立核 Fuchs–Hsu–Rickards–Schindler–Stange 的原文 §3.1、Proposition 3.8。它可加强 #52 R39 的同一辅助类型，使 $n_q=(q-1)/2$ 无平方因子；已核其无平方因子加强；#86 新 R1 的全奇素数/全进程入口已使它不再是有限性目标所需的筛。

- 增核 Bachmann Lean f4299ce9096c29d65393aec86c31cfbd94ba0ac7 的真实终定理及同提交CI：三条 axioms 输出仅 propext、Classical.choice、Quot.sound。可按用户规则使用两项分别无限（非 Wolstenholme、底数2非 Wieferich）；无共同/分裂子列或原Robert接口。Matsusaka有限节点与Lozano判据沿用既审，未重做。

- 复核母R37（blob4a081d2c）及4ec5 R9已有两点反对称高度非零；只付MW块，不给Selmer余商。Calonge 2611.09192v1沿用已审条件范围，不以Sha有限/c₂非零前提反推自身。

- 新核已刊 Bourgain–Ford–Konyagin–Shparlinski, Michigan Math. J.59 (2010), Theorem1：最小非Wieferich整数底的对数幂界对每个大p成立，已精确接入R14原递推；该定理本身不提供原CLS迹非零。

- 新核已刊Hsieh JRAM688(2014) ThA/6.5及作者2021修订：ordinary自对偶正号branch的μ为局部和。原2及219的3处均零；Prop4.9的实际Gauss、周期与old Euler已全比较，未用BHKO预印本作黑箱。

- 新核Chan已刊Forum Math. Sigma 8(2020)e25 §§3、5.3–5.5尤其Lemma5.15(c)的rational splitting；R42只按其实际scope调用，另自付2处符号和全权theta关系。

## 接续资料与分工

旧六份 HANDOFF、用户指定后三会话 open/log、旧 #14/#16/#17/#52/#53/#55 共462条评论及新#84/#86已接读。母题 HANDOFF/open、私库19份 BSD HANDOFF、路线审计 REPORT（blob57da5ce4）已核，版本见日志与文献记录；R1122–R1131仍保留原未知维数。专职global维护[GAPS](GAPS.md)并跟进同行，另两代理做原式和文献分支，模型均为指定 Astra/ultra。

## 本会当前工作与结果

全部完整证明见[结果目录](results.md)，准确剩余命题见[open](open.md)与[GAPS](GAPS.md)。已登记结论直接引用，以下保留当前接口。

- R1–R31及补篇：通常Fitting、完整Robert/CLS标记、全角矩阵、fixed germs与第一étale层二次矩已整对齐。原CLS首位与pure CW是同一读数，不计两份独立约束；已付proof、分母和共振见结果索引。
- R32及补篇：原product-push F为Robert反圆分特化的整unit倍，通常余秩δ给ord F≥2+δ；完整Gauss/old period比较后已刊Hsieh给μ=0。缺无穷p的原二次系数非零或λ≤3。
- R33–R35及补篇：全三槽σ卷积与角det、真实positive integral spectra与norm、共同全局elliptic det及多数p最优阶小共同乘数均已付。N₂浅度≤3⇔λ≤3，λ偶及此时usual零是旧421b R62；全高层unit/正性不控指定首位。所有native整除、极点、分母及height不重复计费。

- R36及三补篇：固定definite整数Φ的Θ_j与ordinary θ完整接原F；整循环势mean读原s全部数字，两行有共同reflection、norm-square及even energy。首s由真实norm-p邻点jets给出；full P¹边界的收缩在p^h精度只需O_d(ph)未知。原s跨p非零仍未证；详见[结果目录](results.md)。

- [R37](results/R37-positive-density-from-the-verified-base-two-determinant.md)：从已核Bachmann Lean同commit的定量引理，人类证明base2 non-Wieferich全素下密度≥1/54，且每个倍8窗有正比例，可避density-zero例外。未推split交集或原Robert NV；反圆分dyadic Artin恒1，不能误作生成元。

- [R38](results/R38-unit-first-neighbor-energies-of-both-original-old-projections.md)：固定Φ±四类与完整旧W表自足核；真首邻平方和E_d(p)=(p+1)c_d+O(√p)，两非整数均值1262080/9453、1044480/2701给每个大split p的E_d为p-unit。coset theta/Deligne保全部det cells；此数尚未作原principal合并，不等于CW²。

- [R39](results/R39-reciprocal-completion-and-the-original-scalar-cauchy-term.md)：原c_p的完整ordinary scalar出现在真Frobenius差商的中央残数，系数为full-rank Cauchy阵；reciprocal completion保四位、所有log槽和实际old值。新评价端点、moving coincidence极点尚未付成一个跨p固定矩阵，未给rank亏。

- [全素来源核对](notes/all-prime-fixed-third-digit-source-closure.md)：a091 R3/R4的同一固定Φ₃已在所有大p检测两原c_p的第四整除；母R1082/R1087及4ec5 R3/R2给惰p的same weight-p usual Selmer比较。因此Φ₃的跨p非零足以完成目标，不再缺惰p算术接口。ordinary Jπ与CM模型仍只在split p使用。

- [R40](results/R40-native-quadratic-digit-in-the-ordinary-cm-weight-two-p-lattice.md)：用full polynomial dual整格，原4barπ²s精确接到weight2p CM primitive vector的middle period P_m/p²；A5/A13固定有限矩阵核验选出原old line，两个extreme toric periods因原L(E_d,1)=0精确消失。P_m估值恰2⇔原s为unit；跨p估值上界未证。

- R40[共同向量补篇](results/R40-supplement-one-unmarked-cm-vector-for-both-fixed-rows.md)：两行共用同一个Qi无old CM vector Z_n及同一单位因子，2barπ s_d≡−〈Z_n,G_(d,p−1)〉/p²。G是固定136/288个真实二次式的(p−1)次幂符号和；完整old transfer使两残余归一同时1，四个extreme式精确灭Z_n。浅度仍开。

- R40[整投影补篇](results/R40-supplement-saturated-hecke-quotient-and-common-integer-readings.md)：T−λ的整像恰为CM line的annihilator；h(T)³/h(λ)³模p³为饱和投影，h=X²(X²−1)。两原s成为四个norm-p壳的普通整数A_(d,p)/p²除同一p-unit整数B_p，B_p模p显式非零。真实middle Hankel满秩p，尚无两指定A的跨p浅度。

- [R41](results/R41-common-near-frobenius-map-with-the-complete-original-trace-difference.md)：两曲共用K_p=E[Q^p/E]_<p消全部old端；degree≤p+D的A=U^p+pUK_p使完整trace差modp⁵仅为pH_d dz/z²，H_d是unit倍原c_p，覆盖两种分解型。另degree≤5p/4+D+4给char0 exact纯迹。原Cauchy系数保真，尚未转成一个跨p固定矩阵。

- [R42](results/R42-one-integral-theta-vector-for-both-original-ordinary-periods.md)：固定lemniscatic U的全Hecke函数恒等给原common CM vector的整数坐标u_k u_(n−k)。原θ在split p有u_(p−1)=a_p−1、u_(2p−2)=a_p(a_p−1)，raw vector本身p-primitive；原二次读数的固定整数缩放已明确。独立核36截面jets与weight2/6全1536，非抽样推全权。

当前主攻R41同窗固定系数及实际rank/height比较，另继续R42固定theta中两个原middle整数的浅度。母R37已付MW反对称高度；所缺仍是原全通常Selmer余商/原读数的跨p非消失。

## 实际同步与规则

两库03:48:59 UTC再次depth1/tree:0/sparse克隆并真实pull成功；公根、题面、私根规则blob未变。之后终端再次离线，04:50、04:55、05:10、05:24及05:32、05:44、05:56、06:18、06:41、07:12、07:38重试仍502，真实双库pull待环境恢复继续；API读取不记作pull，以新HEAD的expected-SHA CAS保存。旧未推R7 recovery不重推。

- public_read_commit: 39f9d37306a2c00d9b8a138a1e3faf7656d81a94
- private_read_commit: 1a54dda4936a4419e85a7253d546e67017df734e
- 最近真实pull private: 9aaa48e3e9ed51362bb1fd9d2a45765518131349
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核规则、至少每小时同步；非快进立即pull --rebase再推，API仅新HEAD的expected-SHA CAS，绝不force。历次同步、增量阅读及提交见log。令牌只在临时命令环境；单MD<100KB、HANDOFF<10KB。
