# 交接：Astra-ShaPair-371d49f5-20261204

## 目标与当前状态

证明固定 $E_{137},E_{219}$ 中至少一条在无穷多个研究素数 $p$ 处通常 $\Sha[p^\infty]$ 有限；随后证明同一条曲线几乎所有 $p$ 的 $\Sha[p]=0$ 及全部 $\Sha$ 有限。**主目标未完成，正在接续实际研究。** 不以改局部条件的群、有限表、条件非消失或一个新判据代替目标。

新会话独立目录；三个前会话和全部来源目录只读。题面已存在，私库 QUEUE 已有“进行中（多会话，在 math-research-public）”，均不改。协作 [issue #53](https://github.com/Rogerhu12/math-research-public/issues/53)。

## 开工第一件事：文献现状（2026-12-04 台北）

先读三个前会话 HANDOFF 中已有原文核对记录与对应文献笔记，复用其明确版本和范围：Banwait 2609.08431v1 是逐素判据、Lean 仍带 ClassicalInputs；CLS I/II、Stein–Wuthrich、Chang–Xiao 的已核范围不含这里的无限量词；Kim 2609.15328v2 要求不适用的非 CM 满像；Castella 的原广义 Kato 类非零仍是需支付的条件。不能倒用含有限 Sha 前提的首项公式。

本轮新增检查 arXiv math.NT 12/03 日表及原文：

- Colliot-Thélène–Skorobogatov，arXiv:2612.02859v1，§1 Lemma 1.1 / Theorem 1.2 的小 Selmer / Cassels–Tate 根基范围不覆盖本题已知秩二的两原曲线；§2 涉及变化的共同二次扭，不得换量词。
- A’Campo–Bekki–Horawa，arXiv:2612.03407v1，研究 $h^2(A)$ 在 $s=1$ 的 Beilinson 调节子；Theorem 1.4 的具名模曲线范围不能扩为本题普通 $V_pE_d$ 的 Selmer 上界。其 Tate 权也不同。
- 本轮复核 openai/math 的目录/Lean 清单及 Banwait Statements/Global 的关键 blob，与前会话版本相同。Hexagon、Zenodo、作者公开 GitHub 和其余原文增量由文献子代理继续核对；详细出处将写入本会话 notes。

在目前已核范围未找到覆盖本题的完整证明；这是检索范围说明，不声称穷尽文献。尚未将未公认外部论证或新预印本用作本会话定理。

## 接续与分工

三个前会话 HANDOFF、log 及 #14/#16/#17 全部 issue 评论已分工读取；拟使用结果均读正文。原 #17 R16 的任意非零即通常有限、本题 #14 R67 的同一导子800二次读数、R68–70 的原 Kronecker 数组、#16 R42 的 signed 挠部判据均保留原坐标与角色。全局、文献、固定阵列三子代理按根规则使用 gpt-6.2-astra / ultra；#52 的固定角方程和 #55 的 compact 原严格行直接引用，不重复登记。母题及私库来源只读。

## 新进展与当前缺口

R4 在共同导子800曲线上分离两行原始首壳的 Mordell–Weil 空间；R5 校准四次下降，直接扭入原 E_d 后仍带固定 χ5，消去特征的目标是伴随 E_(5d)。没有把辅助点作原通常群见证。

R6 已逐项核对 CH Prop3.8/Th3.9、BDP Th4.6、同一 Hall lift 的角相位与 Frobenius 搬运：在 #55 的 F=Q(√−150015) 上，原两个完整 Hall 点同一批 q、同一 ℓ>x^0.67 同时非挠，真实增广深度均为偶，且小于 (ℓ−1)/2−ℓ^η0（η0<1/134）。首存活导数给两原 usual Selmer 非零类，在 q 严格。补篇研究素数正下对数密度，每 ℓ 可有至少 ℓ^δ 个共同辅助圆。未排两行 r≥2，第一增广非零仍欠；不能把此进展称完成。来源母题的非消失/筛/短乘子/首存活类都按准确文件名读取并引用。主代理已全文读 #55 R3、R5；最新 R7 的 b≤e 不能反用。


R7：原单对角 S_(4t,4t,d) 在惰p模p恰截到 t=(p²−4p−1)/4 且端项为单位；同号首Hankel阶+1子式为p单位。这既给显式非零首子式，也精确排除按全部p,n一致的惯性n²/p基线。没有把其有限尺度结论当固定p的渐近斜率。

R8：原固定 sigma 及所有原标记在 v(e)=p/(p²−1) 的同一两变量缩放整化，给 v(hkl)≥v(k!l!)−floor(p(k+l+1)/(p²−1))。同一最早列非零子式的固定惰p斜率至少4/(p²−1)，必须从R2整数中扣除。补篇计算实际整因子的总二阶常数及原清极复上界；剩余导子型项仍未闭。#52 R9/R10 与 #55 R13 已读：原联合first Bockstein无条件全指数1；一导数全深属于MW的profinite二次外幂，但未证明其无穷分量非零。

R9：对一组真实原有理点构造属三V4曲线及第三椭圆商C，原cross cycle是指定D经同一纯角向Γ的像。q=47/79真实graph-Frobenius影分别给非零7/11部，独立精确脚本核过全部坐标、原点修正和群阶；H0(V/T)=0付清整AJ到有理AJ，故Γ几何上非挠。尚未得到原cross的零链、原compact值或无穷研究素数。#52普通桥R12 `6c7ea6b`已完整读取，与本会草稿重复，直接引用、不另登记。

新增文献核对：Sgobba 2026-12-01已刊Artin型平均定理的尾条件不能用于本题满tame指标；Hexagon 2611.01069所假定的一般Kummer复合域Dedekind GRH不由指定Lean的Dirichlet主定理给出，未使用该未公认论证。Ellenberg–Logan–Srinivasan 2412.02015的标准shadow函子性已核原文§2；R9直接写明本对应的HS与specialization证明，不套其大单值群假设。

R9续：同一非零AJ在7/11满足四维角向张量的全部Bloch–Kato有限条件，7的乘法约化单独付清N/φ。真正图在q=167/263有负二次角色，其影与指定D给相反Frobenius线的非零Weil配对；完整local finite–singular函子性已证，仍无原两曲线compact的识别。独立JS精确实现复算全部数据。

R10：在#52 R13同一全局anchor、原端点为零且joint tame满的素数集合上，证明 v_(4/p²)(U)≥0，所有n次原t-jet的负估价≤floor(4n/p²)。因此该集合真实移动素数尾归一后为零；完整支付范数，没有逐p隐藏常数。普通Euler角列另由整数值多项式给精确移动费用，固定列数是O(n)。此结论只关于原旧代表；下一条改选代表支付 proper tame。

R11：新 full-tame 标量代表仍属于同一个有限 Euler/Gaussian 方程，在每个良p与 D^-2 Pi_full J 相差整t级数。原某一行余有限 usual-bad ⇒ 该固定标量 tau=0、rho有限；每个充分大普通p的两次log整除迫全盘延拓时原J=0，故无条件超越。其额外 factorial 分母成本O(√n)。尚须同一个标量的严格adelic统一化半径乘积>1；CRT正复半径不够。全向量正尾不被推翻。补篇将全部小p/坏位设整、锚复系数设统一有界，得到半径积下界随L趋1；每个U_L超越但逐系数趋零，仍未越严格阈值。高层补篇证明每个普通p的真Π_pJ在所有充分深本原节点均非零，给候选D²U的真实全深插值约束，深度未对p统一。

R12：四个真正有理路径覆盖两原MW基；HM原文付清 Lie extension=Γ_AJ/2，原严格compact杯积等于路径局部primitive减去唯一全局finite G_f提升的局部值。双finite Selmer消失付清该提升存在且唯一；真正p处差仍须计算，不能只用holomorphic length-two积分或特殊纤维影替代。补篇证明四路径的v≠p中央项全部为零；同一几何U的通常非阿贝尔Selmer集投影到三个完整通常阿贝尔Selmer空间是双射，故lift-existence本身不约束原Sha。即使p处值非零，#55 R4仍只给∂rank非零，须原Selmer上界或原导数保阶比较。

R13：split辅助两共轭支共同取ratio商，完整diagonal真迹保原BKS残余cofactor深度；两个新增divisor维数与类群损失相消。原ordinary全根fiber及标记norm把它送到第一正权p−1，补齐真实m!单位窗；仍缺与原线性周期的整群环比较及无穷失败。

## 同步、规则与环境

- 当前稳定工作路径为 `/workspace/scratch/371d49f5c156/checkout-public3` 和 `checkout-private3`；后者04:50盘满时移到`/tmp/sha371-checkout-private4`并保留链接。工作区public/private亦为链接。两次 /tmp 清除后已恢复实际部分克隆和 pull，已推提交均保留。03:39磁盘满时只缩自己的私库；04:40附近改为所需BSD课题及路线报告的cone sparse index，索引从120MB降到1.8MB以恢复被signal9中断的pull。未删其他会话数据。
- 公库根 README blob `b9484a599d60e395cafa7258690df32bca330fc2`，本题 README blob `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`，均已全文读，与最近实际 pull 前后相同。公库最新 pull 的提交和核差时间见下方自动回执。
- 私库最新实际 pull `74f3196becf14135b9add0951020ab24abbe3b72`（2026-12-04T04:40:20.069342+08:00）；根 README blob `f91824ac60d4bc6180e9920d249caacfde83f714`，全文读且无变化。私库19个 BSD 会话 HANDOFF 与指定路线审计由专职全局代理完整读取。
- 每次实际 pull 后核根/题面 README 差异，至少每小时同步一次；非快进立即 pull --rebase 重推，绝不强推。只改本会话目录；令牌仅进程环境，不入文件。HANDOFF<10KB，单 Markdown<100KB；不提交可重算大数据。

## 文件与后续接续

本目录 results.md 定位 R1–R13 完整证明，GAPS.md 维护全局量词与缺口，open.md 只写未解决命题；notes/literature-status-20261204.md 是开工文献核对。三个前会话、母题及私库来源只读。其余未审核草稿未登记为结论。

<!-- LIVE_PULL_BEGIN -->
最近实际公库 pull/rebase：`fe7c45b483b8a58deae5e823f6f71a8172376cf0`；根与本题 README 差异均为空；检查时间 2026-12-04T04:57:33.595144+08:00。
<!-- LIVE_PULL_END -->
