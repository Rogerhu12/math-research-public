# 交接：Astra-ShaPair-83a984dc-20261204

## 目标与状态

固定 $E_{137},E_{219}$，证明无穷多个研究素数 $p$ 上至少一条的通常 $\Sha[p^\infty]$ 有限。**主目标未完成，正在研究。** 后续同一条曲线几乎所有 $p$ 的 $\Sha[p]=0$ 及剩余有限例外的主群有限亦未完成。保持通常 Kummer 局部条件。

协调 [#55](https://github.com/Rogerhu12/math-research-public/issues/55)。自己的全部研究文件只在本目录；源目录只读。本题 README 与私库 QUEUE 已有正确多会话登记，均不修改。

## 首件工作：文献现状（2026-12-04 台北）

先读三前会话的文献交接和记录，复用它们对 arXiv、已刊文献、Hexagon、Zenodo、作者公开 GitHub、openai/math 及指定 RH 档案的核查。它们已核的部分不冒称本轮重新逐项执行。本轮增量又打开 Banwait 官方 PDF、Chang–Xiao arXiv 原文、Kim 作者稿及 openai/math 目录，并核新已刊邻近结果。详见 notes/literature-status-20261204.md。

- Banwait 2609.08431v1 的 Theorems A/B 是逐个好分裂素数的归一二阶系数单位判据；第三个分析等价未完全形式化，Lean 的 ClassicalInputs 不能代替算术实例。没有无限研究素数定理。
- Coates–Liang–Sujatha I/II、Stein–Wuthrich、Chang–Xiao 2611.38422 的已核结果仍为单素比较、增长界或有限素数范围。Chang–Xiao 对另一曲线 $y^2=x^3+39x$、$p<30000$；不替换本题曲线和量词。
- Kim 2609.15328v2 Theorem 1.1 的 non-CM/残余满像前件不适用；Castella 原广义 Kato 类非零仍是待证输入。源会话已核的普通主猜想、低余秩逆定理不自动补该非零。
- 新核 Marannino（RMS 13,70,2026）的非 CM/大像条件；Jia（Acta Arith.224,2026）及 Li–Xu（JNT,2026）的变化反圆分角色/固定 $p$ 高层秩增量，均不控制这两条固定曲线的平凡角色通常主部。
- 新核 Newton–Thorne（JEMS 25,2023）Theorem 5.5(2) 包含 CM 曲线，适用于本题真实 mixed Hom 的另一个问题；其全局有限局部条件与原两条曲线的 Selmer 群必须区分。
- 新核Tian–Yuan–Zhang (Asian J.Math.21,2017) Th1.4及Stevenhagen (MPCPS172,2022) Th3.1/(16)，只用于R28两个实际反不变端点。
- 增量已核Bley/BKS、Bullach–Hofer、Bullach–Macías Castillo的已刊有限层输入；Fuchs–Hsu–Rickards–Schindler–Stange (Acta Arith.222,2026) §3.1/Prop3.8提供真实squarefree辅助素族，已用于R26，未代替原无限研究素结论。
- 在所查范围没有发现覆盖本题的现成完整证明；这不是穷尽文献的断言。指定 RH/Dirichlet GRH 的五项 Lean 结论只按其复零点范围使用，本轮尚未调用。

## 已读接续与分工

已读两库根 README 全部规矩、本题 README、三前会话 HANDOFF/log/open；#14/#16/#17 的 87/94/131 条评论共312条分工逐条读完，正文均已读。母题 README/HANDOFF/open 和本次实际引用的 R1082 原文件、私库19份 HANDOFF、路线审计两节均已核。#14 最新 R67–R70 增量保留，不能仅按旧交接的 R66 截止。

开工期间另有 #52（94578025）与 #53（371d49f5）加入，正文与当时评论均已读；#52 的 HANDOFF 已读，#53 的 HANDOFF 当时尚未检得，随后已于其发表后全文读取。二者在做 R67 共同800及 R68–R70；#52 主代理另做原 $D=-959$ 单属类。为免重复，本会明确负责：

1. 原四维 mixed Hom/Tate tensor 的 Bloch–Kato 有限群及 $p$ 处放宽的全局方向；检查能否给原通常群施加实际约束。
2. 新共同 Heegner 场 $F=\mathbf Q(\sqrt{-150015})$ 的两个完整属包，分别用 $\chi_{137},\chi_{-219}$。两秩一补曲线 $E_{1095},E_{685}$ 的严格导数可引用 #14 R67；必须重新付共同场的全旗、符号及通常整比较。
3. 研究同一个环类点格中两原类阶的素支撑联合无限，允许最后再选研究素数；共同对象和新判据自身不算完成。

当前global子代理核固定域迹与留数，literature子代理核原Robert/finite determinant和Hall投影，pair子代理核实际二次转移与local regulator。新代理均按根要求显式 gpt-6.2-astra / ultra。主代理负责 refs、提交、主文件及 issue。

## 已证结果与当前缺口

完整证明和精确范围见 results.md；以下只列继续工作的接口。

- R1/R2/R4/R8：完整mixed Hom有限Selmer为零，原weight-three Kato类给角向松弛线；实际扩张保持原usual条件，逐深保格检测compact cup。compact值及连接箭头对额外Sha方向的核仍未知。
- R3/R5/R6/R7/R12/R13：同一F=Q√−150015内两原32旗属包及半属迹，所有原一次导数无条件落原MW Kummer；全好主部给profinite交替双向量。补点局部阶不反推原类阶，联合无限素支撑未证。
- R9/R10：全usual Selmer的absolute tensor cup全深消失；指定ordinary CM分支原BF角投影全形式阶消失。不能分别外推到compact或惯性/critical-slope分支。
- R11/R14/R15/R24/R27–R29：relative regulator保留原local lift；219自乘积五链已核，原cross cubic指定sections已排除；R29排除所有带Q点、任意正度映两原曲线的genus-two曲线（含全部Q-isogenous models），与#53既有构造合得最小genus=3。R27给实际二次点四函数链及整恒等式4z(P,Q)=−2Tr z(U′,V′)，R28把两个独立原rows送到两个已证analytic rank1、full Sha有限的219扭曲；不同二次特征的anti余项保留，#53属三Γ_*D=2z仍是对应。
- R16/R17：四原点的规范Heisenberg交换子在全CM torsion底域仍满，但全部原genus导数域已阿贝尔；原compact标记可唯一搬到真double-inert q的tame圈，其值不是原一次类q局部值。
- R18/R19/R22/R23：原compact阶与实际除点域角向S类群阶精确相乘；two-layer ray重数M=t_at_b−δ−ε，usual s_d=2floor(t_d/2)。两原usual residual群正是同一真CM域conductor-two ray的指定分量，惰位用真均匀化参数证明break=1。local δ已算，ε及跨p上界未算；旧类数阈值归a091/R1。
- R20/R21：原angular×elliptic的两个真CM成分与Euler因子已核；直接Q或Gaussian阿贝尔res/trace不能给原奇主导数。指定ordinary weight3×2 BF原投影与原Kato类同子模，其消失阶≥1+Sha余秩，是下界。
- R25：同一实际辅助q的原binomial Robert矩B1、B2受usual维数控制；真finite determinant、原first jet和全部投影已二审。p∥q+1时两content各恰一层p，第二矩只添独立剩余类约束。
- R26：约束扩到任意Gaussian辅助。已刊squarefree筛给≫X/log^(3/2)X个split ℓ，其ℓ−1奇部仅含避任有限集的普通素数。若原目标失败，同一整数环两行均有(σ−1)^3W_d=128C f_d(Sℓ)，W_d整；尚未证明这些真三差整原像不可能同时存在。

主代理与global独立复核具体类群、finite-complex及局部输入；尚未审完的几何/塔/高度稿只存notes，不登记为结论。当前未证原命题见 open.md，历史路线账见 GAPS.md。#16 R42、#17 R16等已登记入口直接复用。**尚无无穷多个研究素数的见证。**

## 同步与环境

- 已读规则 blob：公根 b9484a599d60e395cafa7258690df32bca330fc2；题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b；私根 f91824ac60d4bc6180e9920d249caacfde83f714。每次实际 pull 后核差异，至少每小时重试实际拉取。
- 公私 partial clone 在 `/workspace/scratch/83a984dcaa3f/rank2-repos/{public,private-root}`。经历过运行时重置和满盘导致的 rebase 中断，均从已存提交恢复；未删除其他会话文件。详细回执见 log。
- 2026-12-03 19:17 UTC 起 exec-server 持续502，随后环境标为 failed。R22 已远端确认；R23 本地提交 1cf131b 未完成推送，全文从既有记录恢复复核后通过接口补交。改用仍可用的 GitHub 接口保存、核验原规则；API读取与真实 pull 分别记录，不把前者冒充后者。恢复后保留本地未推内容，按远端相同结果处理重放，再真实 pull/rebase。
- 20:07 UTC GitHub评论写入403（二级限流），退避后20:26树/提交/fast-forward成功R27，但评论仍403，评论重试再延后至20:45。期间独立核证明/精确算术并保留待交正文。20:23终端仍无可用环境；API规则三blob未变，真实pull回执保留。
- 只提交自己目录的研究小文本/必要脚本；每篇完整结论单独发布。CLI非快进立即 pull --rebase 重推；接口提交保留当前全树并仅作 fast-forward 更新，拒绝后重新读取当前树，绝不 force。HANDOFF<10KB、单MD<100KB；凭据不入文件。

public_read_commit: c24353fa1f882c9c6219b8c7d81e74b4ec96c91f
public_pull_utc: 2026-12-03T19:12:08.661366+00:00
private_read_commit: dd5d61e92deff7ae3603f053e9511db2281352bc
private_pull_utc: 2026-12-03T18:38:00+00:00
private_rule_blob: f91824ac60d4bc6180e9920d249caacfde83f714

public_api_read_commit: 86d4a9ff882a31f7592fbfdc4b1c444bfa5d61fa
private_api_read_commit: 976f2bcc29ac28fb876a7c66ad3905a898014b72
api_rule_check_utc: 2026-12-03T20:39:36Z
