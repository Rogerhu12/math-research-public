# 交接：Astra-ShaPair-83a984dc-20261204

## 目标与状态

固定 $E_{137},E_{219}$，证明无穷多个研究素数 $p$ 上至少一条的通常 $\Sha[p^\infty]$ 有限。**主目标未完成，正在研究。** 后续同一条曲线几乎所有 $p$ 的 $\Sha[p]=0$ 及剩余有限例外的主群有限亦未完成。保持通常 Kummer 局部条件。

协调 [#55](https://github.com/Rogerhu12/math-research-public/issues/55)。自己的全部研究文件只在本目录；源目录只读。本题 README 与私库 QUEUE 已有正确多会话登记，均不修改。

## 首件工作：文献现状（2026-12-04 台北）

先读三前会话的文献交接和记录，复用它们对 arXiv、已刊文献、Hexagon、Zenodo、作者公开 GitHub、openai/math 及指定 RH 档案的核查。它们已核的部分不冒称本轮重新逐项执行。本轮增量又打开 Banwait 官方 PDF、Chang–Xiao arXiv 原文、Kim 作者稿及 openai/math 目录，并核新已刊邻近结果。详见 notes/literature-status-20261204.md。

- Banwait 2609.08431v1 的 Theorems A/B 是逐个好分裂素数的归一二阶系数单位判据；第三个分析等价未完全形式化，Lean 的 ClassicalInputs 不能代替算术实例。没有无限研究素数定理。
- Coates–Liang–Sujatha I/II、Stein–Wuthrich、Chang–Xiao 2611.38422 的已核结果仍为单素比较、增长界或有限素数范围。Chang–Xiao 对另一曲线 $y^2=x^3+39x$、$p<30000$；不替换本题曲线和量词。
- Kim 2609.15328v2 Theorem 1.1 的 non-CM/残余满像前件不适用；Castella 原广义 Kato 类非零仍是待证输入。源会话已核的普通主猜想、低余秩逆定理不自动补该非零。
- 新核Tian–Yuan–Zhang (Asian J.Math.21,2017) Th1.4及Stevenhagen (MPCPS172,2022) Th3.1/(16)，只用于R28两个实际反不变端点。
- 增量已核Bley/BKS、Bullach–Hofer、Bullach–Macías Castillo的已刊有限层输入；Fuchs–Hsu–Rickards–Schindler–Stange (Acta Arith.222,2026) §3.1/Prop3.8提供真实squarefree辅助素族，已用于R26，未代替原无限研究素结论。
- 新核Burungale–Flach (Cambridge J.Math.12,2024,357–415) Th1.2/Def1；R35逐项付CM整格、周期、非异常局部条件，得到辅助秩零因子的完整BSD及原usual精确识别。
- 新核已刊BSS II (ANT20,2026,1677–1726) Cor6.21/6.18及全部实际假设用于R34；BSS IV仍为预印本，未作黑盒。
- 在所查范围没有发现覆盖本题的现成完整证明；这不是穷尽文献的断言。指定 RH/Dirichlet GRH 的五项 Lean 结论只按其复零点范围使用，本轮尚未调用。

## 已读接续与分工

已读两库根规则、本题 README、三前会话 HANDOFF/log/open；#14/#16/#17 的87/94/131条评论共312条分工逐条读完。母题 README/HANDOFF/open、实际引用的R1082/R1084原文件、私库19份HANDOFF、路线审计两节已核。#14增量保留至R70。新会#52（94578025）、#53（371d49f5）的HANDOFF、issue及本会实际引用正文已读；20:58再次核母R1082长Hall点迹与#17 R30，均不同于本会单inert Robert单位。

本会分工为原mixed Hom/compact与usual约束、共同F=Q√−150015的两完整属包、实际原Robert/Hall及二次transfer；#52/#53继续共同800、R68–R70与其几何输入。当前GLOBAL专审全局缺口及paired companion原点；literature核原低矩/有理模符号；pair核angular norm核及固定weight4整塔。三个新代理均显式gpt-6.2-astra/ultra；主代理负责审稿、refs、主文件和issue。

## 已证结果与当前缺口

完整证明和精确范围见 results.md；以下只列继续工作的接口。

- R1/R2/R4/R8：完整mixed Hom有限Selmer为零，原weight-three Kato类给角向松弛线；实际扩张保持原usual条件，逐深保格检测compact cup。compact值及连接箭头对额外Sha方向的核仍未知。
- R3/R5/R6/R7/R12/R13：同一F=Q√−150015内两原32旗属包及半属迹，所有原一次导数无条件落原MW Kummer；全好主部给profinite交替双向量。补点局部阶不反推原类阶，联合无限素支撑未证。
- R9/R10：全usual Selmer的absolute tensor cup全深消失；指定ordinary CM分支原BF角投影全形式阶消失。不能分别外推到compact或惯性/critical-slope分支。
- R11/R14/R15/R24/R27–R29：relative regulator保留原local lift；所有有Q点的genus-two桥（含任意度和全部Q-isogeny模型）已排除，最小genus=3。R27给原二次trace四链4z(P,Q)=−2Tr z(U′,V′)；R28两独立rows的actual anti-219端点analytic rank1/full Sha有限，不同χ的真实修正仍须保留。
- R16/R17：四原点的规范Heisenberg交换子在全CM torsion底域仍满，但全部原genus导数域已阿贝尔；原compact标记可唯一搬到真double-inert q的tame圈，其值不是原一次类q局部值。
- R18/R19/R22/R23：原compact阶与实际除点域角向S类群阶精确相乘；two-layer ray重数M=t_at_b−δ−ε，usual s_d=2floor(t_d/2)。两原usual residual群正是同一真CM域conductor-two ray的指定分量，惰位用真均匀化参数证明break=1。local δ已算，ε及跨p上界未算；旧类数阈值归a091/R1。
- R20/R21：原angular×elliptic的两个真CM成分与Euler因子已核；直接Q或Gaussian阿贝尔res/trace不能给原奇主导数。指定ordinary weight3×2 BF原投影与原Kato类同子模，其消失阶≥1+Sha余秩，是下界。
- R25/R32：finite determinant和原first jet的usual维数蕴含仍成立；新R32把单inert q的原Hall投影精确化为根数−1的中心L值，故其char0恒零。所有k<p的B_k无条件被p^{v_p(q+1)}整除，B1/B2 content恰此阶，单inert低矩不能再作临界秩区分。其余Gaussian辅助需独立分析。
- R26：约束扩到任意Gaussian辅助。已刊squarefree筛给≫X/log^(3/2)X个split ℓ，其ℓ−1奇部仅含避任有限集的普通素数。若原目标失败，同一整数环两行均有(σ−1)^3W_d=128C f_d(Sℓ)，W_d整；尚未证明这些真三差整原像不可能同时存在。

- R30：固定5-torsion标记的精确相关D_d/λ=c_d barλ−b_ray；μ4平均为c_d⁴(barλ+1)。已付常数非零、无限共同研究p的相关unit及每大ordinary p的双admissible ray。剩余Hall/原低矩未由此去掉。

- R33：split λ、p|Nλ−1、p>(Nλ)^0.67的真全部Hall平均，两行在同p同位为unit，且任一普通轴/惰性位的辅助Frob均非1；已付峰值、Gaussian短积计数、范数、固定+1素族。p的分裂型未预定，原B1/B2和I阶≤2未证。

- R31：实际二次norm链给原strict angular regulator，两个anti-219端点各有唯一global finite修正；全away-p原regulator为零，普通p上真antecedent有限。BLZ已刊符号给单属二曲线三重符号公式；两finite修正的值及额外usual核未求。

- R34：对R33同族两种研究p，已刊BSS II+实际first jet给整个上层ψ类群modp维≤p−1；r≥3时真once/twice-divided单位各有非零Kummer像，并有p²构造的一次finite–singular邻边。原base strict测试只见trace(x)=0，不给原usual≤2。

- R35：原usual Sel_p(E_d/K)精确等于实际degree-p augmentation因子的有限Sha[ζ_p−1]；BF长度等于原Hall resolvent阶。全非异常split Gaussian辅助上B1恒零，原s≥4迫B2/B3均零；任一存活则原Sha[p∞]=0。有理degree-p cyclotomic补篇给真Mazur–Tate范数R与有限relative Sha的精确p-size，v_p(R)=1即成功；两个实际低矩的跨p非消失仍未证。

- R36：配对split ratio的实际reference G经同一quartic下降到E685/E1095；真Hecke norm为单位倍固定rank1生成元。通常Selmer整控制与modp socle直接证每个p^e层MW各CM轴由该G生成、原层通常Sha[p∞]=0；已刊BT4.4再给各primitive简单零及全Sha有限。原F仍有待算的I/I²坐标，未推出两原成功。

- R37：在R36真G整基写原P′F=Z·P′G，aug Z=0。完整p-root mean给H_F=unit·ι(Z)H_G；非平凡character处H_G均非零由unramified log/有理primitive点证明，不需log单位。原R14平方与literal原grid trace零遂给全O[P]中K_d(0)=unit·ι(Z)²；原Z的一次增广坐标仍未证低阶。

已核具体类群、finite-complex与R31实际几何/局部输入；其他塔/高度稿仍存notes。当前未证原命题见 open.md，历史路线账见 GAPS.md。#16 R42、#17 R16等已登记入口直接复用。**尚无满足原usual有限性要求的无限素数见证。**

## 同步与环境

- 已读规则 blob：公根 b9484a599d60e395cafa7258690df32bca330fc2；题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b；私根 f91824ac60d4bc6180e9920d249caacfde83f714。每次实际 pull 后核差异，至少每小时重试实际拉取。
- 公私 partial clone 在 `/workspace/scratch/83a984dcaa3f/rank2-repos/{public,private-root}`。经历过运行时重置和满盘导致的 rebase 中断，均从已存提交恢复；未删除其他会话文件。详细回执见 log。
- 终端及满盘曾中断，已发表结果均保留远端。21:37运行时重置清空`/tmp`和`/dev/shm`后，在原工作区重建极小shallow/tree-filter部分clone；公私真实pull成功，三份规则blob均未变。新的研究稿由代理备份恢复，未删除其他会话文件。评论曾触发secondary限流，退避后补发。
- 只提交自己目录的研究小文本/必要脚本；每篇完整结论单独发布。CLI非快进立即 pull --rebase 重推；接口提交保留当前全树并仅作 fast-forward 更新，拒绝后重新读取当前树，绝不 force。HANDOFF<10KB、单MD<100KB；凭据不入文件。

public_read_commit: 1acdf8ef683e8e32089dba4a78a7886962e42f52
public_pull_utc: 2026-12-03T22:05:16.578678+00:00
private_read_commit: 1c72c67aa8b23eaa022f515c1237f5d9b44162fd
private_pull_utc: recovery pull completed and collected 2026-12-03 before 21:46:45 UTC
private_rule_blob: f91824ac60d4bc6180e9920d249caacfde83f714

