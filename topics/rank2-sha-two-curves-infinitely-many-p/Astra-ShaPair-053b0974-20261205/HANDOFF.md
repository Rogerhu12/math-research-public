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

## 接续资料与分工

旧六份 HANDOFF、用户指定后三会话 open/log、旧 #14/#16/#17/#52/#53/#55 共462条评论及新#84/#86已接读。母题 HANDOFF/open、私库19份 BSD HANDOFF、路线审计 REPORT（blob57da5ce4）已核，版本见日志与文献记录；R1122–R1131仍保留原未知维数。专职global维护[GAPS](GAPS.md)并跟进同行，另两代理做原式和文献分支，模型均为指定 Astra/ultra。

## 本会当前工作与结果

全部完整证明见[结果目录](results.md)，准确剩余命题见[open](open.md)与[GAPS](GAPS.md)。已登记结论直接引用，以下保留当前接口。

- R1–R23：原usual Fitting、完整Robert/CLS标记、两行固定旧向量及full angular输入已对齐；原读数跨p浅度仍缺。R24原Sczech functional的其他cusp单位不能替代原两端全和；R25/R26已付真同minor的Fuchs/HP分母。
- R27/R29及补篇：原两negative moments完整三槽及fixed germs精确到modπ⁴，保唯一共振、B_n分母及完整composition；三槽不分别继承总和深度。R28及补篇：所有split辅助raw(W)=Fitt⁰(Y_A)，通常余秩及有限Fitting因子保留，aux商只有regular时消失。
- R30/R31及补篇：原pure首二次读数降第一étale层，固定f,G₁,G₂、全p加法carry与无frame全迹准确；CW(a)=(p−1)∫ℓ²dμ_f/2整等式，CLS首位是同一读数，higher moments不丢。
- R32及环类谱补篇：实际二维ρ_g的product push F精确读原ν⁻；primitive Mellin值保完整Gauss、H_j、central L/Ω。已刊Lapid–Rallis给central谱非负，孤立wild phase的最小分母另已算，不能丢phase或推完整式无相消。
- R32[全阶整桥与已刊μ](results/R32-supplement-integral-anticyclotomic-regulator-and-published-mu-zero.md)：F=unit×原Robert反圆分特化；通常余秩δ给ord_T F≥2+δ，有限时恰2。Hsieh已刊ThA经全部local epsilon/Gauss/old period比较给μ(F)=0；无跨p λ≤3供给。
- R33：全三槽σ卷积、完整Fay积分端点及两个primitive族全角det已证。固定Taylor阵含原Hankel阶乘；母题正Gram虽含真CLS h_p，尚无失败p迫同一全矩阵Smith亏量的桥。
- R34及三补篇：原F autocorrelation有真整正循环阵，指定T⁴读CW²；去Laplacian后的primitive central traces给正整数t_j及特定α处完整级数。原real-cyclotomic整范数N_j去p部≡1 modp^(j−1)，高层估值λ；N₂浅度≤3等价λ≤3。旧421b R62已付λ偶和此时usual整个p主部零，不重做；一般正谱/高层unit仍不付首二次NV。
- R35及[小池补篇](results/R35-supplement-a-small-common-multiple-on-most-prime-windows.md)：同窗一个固定非零rational det，full/partial angular minors及邻jets都保真native；多数p可同用近等长labels，log L=O(log P loglog P)且共同除子阶最优。Vande/Schur有限分母与O端二次高度均付，原p⁴不重复算；所有max-population/factorial条件保留。
- [R36](results/R36-fixed-definite-form-and-integer-potentials-for-the-original-series.md)：同一个固定definite整数Φ产生每层Θ_j，ordinary θ与原F有fixed rational square的完整autocorrelation等式。真整数循环势Y_j的child energy就是t_j/b_d²，其mean modp^(j−1)读原s=[T²]θ的全部数字。未证跨p s非零。

- R36[共同反射与首邻jets补篇](results/R36-supplement-common-reflection-and-native-first-neighbor-jets.md)：两行Θ_j有同一整群环reflection，原central整范数为真平方、child energy为偶整数。原s modp仅用固定old states的norm-p首邻插值P_c的一二阶导数；primary adjoint对给实际backtracking零点和完整角权。非零仍待证，λ偶沿用旧R62。

- R36[全精度首邻递推](results/R36-supplement-all-digits-from-norm-p-neighbors.md)：在完整P¹边界取真ordinary整数测度，同一p+1个norm-p generators与有限old states给所有球矩；第r列属p^r，故任精度p^h只解O_d(ph)个未知的I−K≡I整系统。准确读原4s，无指数深层枚举；尚无跨p有效非零精度。

- [R37](results/R37-positive-density-from-the-verified-base-two-determinant.md)：从已核Bachmann Lean同commit的定量引理，人类证明base2 non-Wieferich全素下密度≥1/54，且每个倍8窗有正比例，可避density-zero例外。未推split交集或原Robert NV；反圆分dyadic Artin恒1，不能误作生成元。

- [R38](results/R38-unit-first-neighbor-energies-of-both-original-old-projections.md)：固定Φ±四类与完整旧W表自足核；真首邻平方和E_d(p)=(p+1)c_d+O(√p)，两非整数均值1262080/9453、1044480/2701给每个大split p的E_d为p-unit。coset theta/Deligne保全部det cells；此数尚未作原principal合并，不等于CW²。

当前主攻同一全局整矩阵的新增行格指数及固定旧Φ的真加权角和。母R37已付MW反对称高度；所缺仍是原全通常Selmer余商/原读数的跨p非消失。

## 实际同步与规则

两库03:48:59 UTC再次depth1/tree:0/sparse克隆并真实pull成功；公根、题面、私根规则blob未变。之后终端再次离线，04:50、04:55、05:10、05:24及05:32、05:44、05:56、06:18、06:41重试仍502，真实双库pull待环境恢复继续；API读取不记作pull，以新HEAD的expected-SHA CAS保存。旧未推R7 recovery不重推。

- public_read_commit: de9835e304b541554d8b51a51a0aca0935e3c899
- private_read_commit: 58ac777cd0779a46e3685ede9930ac7f312de322
- 最近真实pull private: 9aaa48e3e9ed51362bb1fd9d2a45765518131349
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核规则、至少每小时同步；非快进立即pull --rebase再推，API仅新HEAD的expected-SHA CAS，绝不force。历次同步、增量阅读及提交见log。令牌只在临时命令环境；单MD<100KB、HANDOFF<10KB。
