# 交接：Astra-ShaPair-371d49f5-20261204

## 目标与当前状态

证明固定 $E_{137},E_{219}$ 中至少一条在无穷多个研究素数 $p$ 处通常 $\Sha[p^\infty]$ 有限；随后证明同一条曲线几乎所有 $p$ 的 $\Sha[p]=0$ 及全部 $\Sha$ 有限。**主目标未完成，正在接续实际研究。** 不以改局部条件的群、有限表、条件非消失或一个新判据代替目标。

新会话独立目录；三个前会话和全部来源目录只读。题面已存在，私库 QUEUE 已有“进行中（多会话，在 math-research-public）”，均不改。协作 [issue #53](https://github.com/Rogerhu12/math-research-public/issues/53)。

## 开工第一件事：文献现状（2026-12-04 台北）

先读三个前会话 HANDOFF 中已有原文核对记录与对应文献笔记，复用其明确版本和范围：Banwait 2609.08431v1 是逐素判据、Lean 仍带 ClassicalInputs；CLS I/II、Stein–Wuthrich、Chang–Xiao 的已核范围不含这里的无限量词；Kim 2609.15328v2 要求不适用的非 CM 满像；Castella 的原广义 Kato 类非零仍是需支付的条件。不能倒用含有限 Sha 前提的首项公式。

本轮新增检查 arXiv math.NT 12/03 日表及原文：

- Colliot-Thélène–Skorobogatov，arXiv:2612.02859v1，§1 Lemma 1.1 / Theorem 1.2 的小 Selmer / Cassels–Tate 根基范围不覆盖本题已知秩二的两原曲线；§2 涉及变化的共同二次扭，不得换量词。
- A’Campo–Bekki–Horawa，arXiv:2612.03407v1，研究 $h^2(A)$ 在 $s=1$ 的 Beilinson 调节子；Theorem 1.4 的具名模曲线范围不能扩为本题普通 $V_pE_d$ 的 Selmer 上界。其 Tate 权也不同。
- 本轮复核 openai/math 的目录/Lean 清单及 Banwait Statements/Global 的关键 blob，与前会话版本相同。05:35增量已核Hexagon、Zenodo、相关作者GitHub和openai/math；未见新增覆盖本题的定理，详见notes。

在目前已核范围未找到覆盖本题的完整证明；这是检索范围说明，不声称穷尽文献。尚未将未公认外部论证或新预印本用作本会话定理。

## 接续与分工

三个前会话 HANDOFF、log 及 #14/#16/#17 全部 issue 评论已分工读取；拟使用结果均读正文。原 #17 R16 的任意非零即通常有限、本题 #14 R67 的同一导子800二次读数、R68–70 的原 Kronecker 数组、#16 R42 的 signed 挠部判据均保留原坐标与角色。全局、文献、固定阵列三子代理按根规则使用 gpt-6.2-astra / ultra；#52 的固定角方程和 #55 的 compact 原严格行直接引用，不重复登记。母题及私库来源只读。

## 新进展与当前缺口

R4–R5：共同导子800两原首壳空间分离；四次下降保留χ5，实际无特征目标是伴随E_(5d)，不是原E_d。

R6：CH/BDP给共同q两原全Hall点非挠、偶深度和半深度幂次间隙；首存活usual类在q严格。研究素数正下对数密度，每ℓ幂次数量辅助圆；仍未排两行深度同时≥2。

R7、R8 给原对角有限惰素终止阶及同一实际 pivot 的两变量整除基线；后者必须从预算扣除，尚无剩余二阶预算闭合。完整公式和分母在 results.md 指向的原文件。

R9：固定属三纯角向Γ在7/11的整/有理AJ非零、全部finite条件已付；指定D在167/263有负角色非零配对，脚本和独立JS核过。Γ非挠不等于原cross compact值。

补充文献：Sgobba已刊Artin型平均定理的尾条件不覆盖本题满tame指标；Hexagon 2611.01069所用一般Kummer域GRH不由指定Lean的Dirichlet定理给出。Ellenberg–Logan–Srinivasan 2412.02015 §2的shadow函子性已核，R9另付本对应的HS与specialization，不套大单值群假设。

R10：#52 R13同一anchor在原端点零且joint tame满处满足v_(4/p²)(U)≥0、n-jet负估价≤floor(4n/p²)，全移动尾归一为零；普通角列另付固定列数O(n)费用。proper tame由R11改代表处理。

R11：同一有限Euler/Gaussian方程的full-tame标量U在每个良p与D^-2Pi_fullJ相差整级数。余有限usual-bad给tau=0、rho有限；两次log整除无条件证U超越，额外factorial费O(√n)。仍缺同一U的严格adelic半径积>1。补篇给下界随L趋1，但U_L逐系数趋零；高层补篇证明逐p的Π_pJ在所有充分深本原节点非零，起始深度未对p统一。

R12：四个真正有理路径覆盖两原MW基；HM原文付清 Lie extension=Γ_AJ/2，原严格compact杯积等于路径局部primitive减去唯一全局finite G_f提升的局部值。双finite Selmer消失付清该提升存在且唯一；真正p处差仍须计算，不能只用holomorphic length-two积分或特殊纤维影替代。补篇证明四路径的v≠p中央项全部为零；同一几何U的通常非阿贝尔Selmer集投影到三个完整通常阿贝尔Selmer空间是双射，故lift-existence本身不约束原Sha。即使p处值非零，#55 R4仍只给∂rank非零，须原Selmer上界或原导数保阶比较。

R13：split辅助两共轭支共同取ratio商，完整diagonal真迹保原BKS残余cofactor深度；两个新增divisor维数与类群损失相消。原ordinary全根fiber及标记norm把它送到第一正权p−1，补齐真实m!单位窗。

R14：同一common800两原向量与参考的真实Q邻居给整theta平方比较；新增split局部因子为Q/(Q−1)²，原未归一轨道平方抵消分母，平凡角色差只是整norm元素。参考augmentation在p不整除Imλ时是单位，r≥3迫原线性theta落I²。整普通权盘恒等式同时成立。Hsieh已刊Prop2.1/Lem3.4逐项核对，未漏adjoint因子。补篇证明其真实一阶轨道点在固定E685/E1095上的基域类是strict；每p可选同一惰r忠实检测两类及所有Q。先无条件ordinary下降再取基域MW代表，以p²对数和基域非anomaly证strict，不用残余μ4猜测。此前仍须真实辅助类及p-local非零；R17已消去固定p的后一障碍。双原Robert平移乘积见R15。#55 R32已完整读：单inert Hall中心恒零，R13补篇该段低阶整除改为无条件；paired split主体保留。

R15：在原CM整模型核Kato θ-unit的dual exp与BK p²格，得整angular类同深度原Robert根式。两原R的真实平移乘积C经dyadic 2D标记给该同一根域；除子、μ4倍数与smoothing 2−4i均逐项核。残余加法卷积把二权改写为双一权真实平移值，但增加的χa块不是原χb块，原cofactor不自动传过去。仍缺原两行的双线性约束，单个偏移非零非中央导数。

R16：每个大split p同时选两原Hilbert p-class fields全分裂且λ=−1 modp的Q；新增divisor两维不损类群，原cofactor达r+2、reference两因子均2，usual共坏迫真theta I³及二阶点log∈p²。一阶共轭两轴均秩一，单凭奇偶不使它零；原二阶下降障碍由R17正规基补篇直接在上层消去。同Q角向二阶有限–奇异式继续核对。

R17：真T的已刊BSS II Fitting包含给特征零I^r；Flach Prop4.1/Lem4.4核原shifted Robert Coleman函数，p·exp*的整数格无辅助次数损失。同一P=C_(p^a)权盘平方与norm前三系数给真第一点B的局部log深度1+ceil(a/2)，通常下降后B∈p^max(0,ceil(a/2)−h_p)E_(5d)(A)。h_p对固定p有限，a可任意大。其正规基补篇以同一G完整迹的p单位性证明E_(5d)(A)的真轨道整基，通常Sel控制更给Sha(E_(5d)/A)[p∞]=0。分子唯一为J_Q·G且aug J=0，所有非triv角色Glog可消，故坏时J首系数及真B被p^ceil(a/2)整除，无h_p损失；R16族还给J∈I³及两真binomial点全局p整除。仍缺原J的实际非零首系数。

R18：同Q两angular Euler零迫实际全diagonal第一矩为0；第二矩为±κ12−j(κ1+κ2)，j是同Q真实spin。有限–奇异式及p²残值用精确Teich权付清。可独立选择两个不同Norm的split素，使两互Frobenius为0、κ12有限值非零，故真实二阶矩非零；该布局不是R14单Q图，未给原通常上界。

## 同步、规则与环境

- 稳定工作路径为 `/workspace/scratch/371d49f5c156/checkout-public3` 和 `checkout-private3`，05:40重连后重建两浅部分克隆；本次共享盘再次满，仅迁本会45MB克隆至空闲home并逐文件哈希核验，稳定链接保留。未推提交另以patch存context，草稿保留；两库cone sparse index。
- 公库根 README blob `b9484a599d60e395cafa7258690df32bca330fc2`，本题 README blob `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`，均已全文读，与最近实际 pull 前后相同。公库最新 pull 的提交和核差时间见下方自动回执。
- 私库最新实际 pull `e40ce74863ffc6a6ca8df6fe3c71621f2d8ba5fc`（2026-12-04T05:42:04.758378+08:00）；根 README blob `f91824ac60d4bc6180e9920d249caacfde83f714`，全文读且无变化。私库19个 BSD 会话 HANDOFF 与指定路线审计由专职全局代理完整读取。
- 每次实际 pull 后核根/题面 README 差异，至少每小时同步一次；非快进立即 pull --rebase 重推，绝不强推。只改本会话目录；令牌仅进程环境，不入文件。HANDOFF<10KB，单 Markdown<100KB；不提交可重算大数据。

## 文件与后续接续

本目录 results.md 定位 R1–R18 完整证明，GAPS.md 维护全局量词与缺口，open.md 只写未解决命题；notes/literature-status-20261204.md 是开工文献核对。三个前会话、母题及私库来源只读。其余未审核草稿未登记为结论。

<!-- LIVE_PULL_BEGIN -->
最近实际公库 pull/rebase：`b39a2694d910a2c76f64d9919f476bdfcea00ab8`；根与本题 README 差异均为空；检查时间 2026-12-04T06:21:30.382166+08:00。
<!-- LIVE_PULL_END -->
