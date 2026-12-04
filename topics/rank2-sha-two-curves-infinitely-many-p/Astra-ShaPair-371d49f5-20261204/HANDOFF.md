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

09:25增量：已发表DHRV的输入和分歧范围不含原两行；强Q族的实二次单位p次离散对数恒零，详见notes/literature-increment-derived-hecke-20261204.md。Zhang及Chida–Wakatsuki只核具体范围，未采用未公认预印本黑箱。未见覆盖本题的完整证明；此为已核范围，非穷尽声明。

## 接续与分工

三个前会话 HANDOFF、log 及 #14/#16/#17 全部 issue 评论已分工读取；拟使用结果均读正文。原 #17 R16 的任意非零即通常有限、本题 #14 R67 的同一导子800二次读数、R68–70 的原 Kronecker 数组、#16 R42 的 signed 挠部判据均保留原坐标与角色。全局、文献、固定阵列三子代理按根规则使用 gpt-6.2-astra / ultra；#52 的固定角方程和 #55 的 compact 原严格行直接引用，不重复登记。母题及私库来源只读。

## 已证中间结果与当前缺口

全部完整证明由 results.md 索引。主目标仍未完成。

- R1–R3：原固定数组的阶乘基线、整数范数预算及逐p原单项检测等价；无限素数检测仍未付。
- R4–R6：真实首层保χ5并落E685/E1095；原Hall点共同非挠、偶深度及研究素数正密度；未排原两深度同时≥2。
- R7–R8：原Hankel惰素精确秩、两阶乘整除与扣基线后的二阶预算；剩余复/坏位费用未付。
- R9：固定属三cross对应及7/11-adic指定影非零，全部finite局部条件已核；不能替代原usual上界。
- R10–R11：同一有限Euler方程有full-tame全素代表，共坏迫tau=0、rho有限而该代表超越；半径积下界仅趋1，每p原高层最终非零的起点未统一。
- R12：四真实路径的Γ_AJ/2和唯一全局finite提升，v≠p差全零；二步Selmer仍覆盖全部原usual，缺p处实际差与上界。
- R13–R14：双split原cofactor、首正ordinary权和完整有界权盘；实际点落固定秩一伴随，单个惰r忠实读全部Q。原辅助导数非零未付。
- R15：原双Robert平移乘积给真整angular Kato根式；新旧角色和加法偏移不能当原cofactor。
- R16–R17：真Hilbert分裂强族增cofactor为r+2；伴随参考轨道是两CM轴整基且通常primary Sha为零，原J整且无条件I²、共坏I³。全辅助深度只付固定p损失，未证指定首项非零。
- R18–R19：同Q两个angular Euler零及真实spin公式；不同Norm cross和同ratio单二阶或双(2,2)非零均证，保全norm。
- R20–R23：真权零ordinary BF一次除平滑零，整ray系统及primitive有界分式；共同800 quartic-five输入使强R16族真BF首项非零。尚无原J乘积比较。
- R24：central angular读两原J乘积，ramified读全部原usual张量；两者独立且后者扩张不满finite局部，不能替代通常Cassels–Tate上界。
- R25：原两toric测试在3处Whittaker奇偶不交；度3修正被原dyadic号杀，改号则变E411/E2055。

- R26：真$(u,v,v^{-1})$三CM的BSV分裂模曲线大类全族零：实际2处Prasad号及全dyadic层余循环已核。与旧a091四个权一中央分支区别，不能作新的原非零输入。

- R27：两原Castella类可共用固定g,h；其指定系数c_d,p非零恰为原usual有限，非同时零未付。compact注入直接引旧校正；新补篇以Frob5整算子分开两个完整8维张量。

- R28：原common800两标记的unsquared Shimizu、全权ordinary/CM及primitive Katz损失已付。反对角完整迹现回固定旧level，统一排全Q-new；narrow给固定二次特征和，wide保norm(nQ²)双端。正权JL仅余B₃，不能循环消标。wide现拆两有序norm-Q和与真回退；0阶及j对称一次项由固定Frob/Kummer读，反对称相关仍缺。未证原四次项非零或真正BSV类比较。

- R29：另选ordinary检验t去掉两study局部算子，得原始Robert恒等式与精确primitive L比；Lapid–Rallis付J固定共轭相位。实际四点混合高度保两原J的(2,2)阶，未证其非零。

- R30：四真实第三曲线的非挠标记、根号及C11独立点给fine行；转置Kato障碍空间每p奇正维。PT仍读R12同一唯一finite提升的p局部值，未计算或付usual上界。

- R31：在generic R17族，把原J一次系数精确等价为B₂真实norm-Q Brandt邻点的带权离散对数和。整个旧toric向量逐点为零，故无需求移动JL泛函导数；full residual principal series与两class-number-one参考给同一整模型的参考单位。非无穷p非零证明。

新短证排除#55 R24四模型中任一椭圆坐标差为挠的二次点给两自由迹；137侧为新增，219侧引用旧分析并给统一逆图，见notes/three-adic-exclusion-of-quadratic-torsion-differences.md。

当前工作：反对角全迹、B₃支持及wide双单步分解已付，继续真反对称相关、原narrow旧测试与投影；另核同一原行自配对。R31的B₂真实带权和及real-torus/geodesic首导并行；R30仍需具体finite局部值和usual上界。R23 primitive有界性已付，仍无原J比较。

## 同步、规则与环境

- 本会稳定路径 checkout-public3/private3 分别指向public6/private7浅部分克隆；共享盘满后仅移动已核验的本会只读private7并保留入口。现无可用终端，依根规矩8/17用API保全并提交小文本；恢复后补真实pull/rebase，不清理他人数据。私库仍按filter/depth1快照后真实pull，避免补全历史。
- 公库根 README blob `b9484a599d60e395cafa7258690df32bca330fc2`，本题 README blob `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`，均已全文读，与最近实际 pull 前后相同。公库最新 pull 的提交和核差时间见下方自动回执。
- 私库最近实际pull `d3f33f20de91b6d833963b65cf56f6b2f600fe02`（08:25台北）；09:25:06故障期API核main `5f2535a858d7979c6992ac3eaef97ac473afcedc`，根blob `f91824ac60d4bc6180e9920d249caacfde83f714`未变。19个BSD交接与指定路线审计已读；本次484/834/957/d05增量R387–389、R94–95、R161–163、R473–474仍缺原非消失/保阶比较，未付本题上界。API读取未冒称pull。
- 每次实际 pull 后核根/题面 README 差异，至少每小时同步一次；非快进立即 pull --rebase 重推，绝不强推。只改本会话目录；令牌仅进程环境，不入文件。HANDOFF<10KB，单 Markdown<100KB；不提交可重算大数据。

## 文件与后续接续

本目录 results.md 定位已登记各编号的完整证明，GAPS.md 维护全局量词与缺口，open.md 只写未解决命题；notes/literature-status-20261204.md 是开工文献核对。三个前会话、母题及私库来源只读。其余未审核草稿未登记为结论。

<!-- LIVE_PULL_BEGIN -->
最近实际公库 pull/rebase：`88f3ca631f86e4a666746d46433746ae47142dac`；根与本题 README 差异均为空；检查时间 2026-12-04T08:43:11.080929+08:00。
<!-- LIVE_PULL_END -->

<!-- API_SYNC_BEGIN -->
故障期API核公库main `89b4935753b6cc0cb1e7d583709729abd5112842`（2026-12-04T10:01:02+08:00），根与题面README blob均未变。09:45重试仍无环境，未记实际pull；恢复后补pull。反对角迹评论#53/7398356424、#55/7398356631成功。
<!-- API_SYNC_END -->
