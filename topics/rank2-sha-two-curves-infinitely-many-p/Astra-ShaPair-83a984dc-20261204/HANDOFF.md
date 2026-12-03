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
- 在所查范围没有发现覆盖本题的现成完整证明；这不是穷尽文献的断言。指定 RH/Dirichlet GRH 的五项 Lean 结论只按其复零点范围使用，本轮尚未调用。

## 已读接续与分工

已读两库根 README 全部规矩、本题 README、三前会话 HANDOFF/log/open；#14/#16/#17 的 87/94/131 条评论共312条分工逐条读完，正文均已读。母题 README/HANDOFF/open 和本次实际引用的 R1082 原文件、私库19份 HANDOFF、路线审计两节均已核。#14 最新 R67–R70 增量保留，不能仅按旧交接的 R66 截止。

开工期间另有 #52（94578025）与 #53（371d49f5）加入，正文与当时评论均已读；#52 的 HANDOFF 已读，#53 的 HANDOFF 当时尚未检得，随后已于其发表后全文读取。二者在做 R67 共同800及 R68–R70；#52 主代理另做原 $D=-959$ 单属类。为免重复，本会明确负责：

1. 原四维 mixed Hom/Tate tensor 的 Bloch–Kato 有限群及 $p$ 处放宽的全局方向；检查能否给原通常群施加实际约束。
2. 新共同 Heegner 场 $F=\mathbf Q(\sqrt{-150015})$ 的两个完整属包，分别用 $\chi_{137},\chi_{-219}$。两秩一补曲线 $E_{1095},E_{685}$ 的严格导数可引用 #14 R67；必须重新付共同场的全旗、符号及通常整比较。
3. 研究同一个环类点格中两原类阶的素支撑联合无限，允许最后再选研究素数；共同对象和新判据自身不算完成。

专职 global 子代理只维护 GAPS 和全局路线，另两代理分别做上述 mixed Selmer 与共同属包。新代理均按根要求显式 gpt-6.2-astra / ultra。主代理负责 refs、提交、主文件及 issue。

## 已证结果与当前缺口

已证完整文件和精确范围见 results.md；以下仅列接口。

- R1–R2：完整 mixed Hom 的有限 Selmer 为零；p 松弛有奇 Artin 与角向两线，重量三 Kato 类实际生成角向线。
- R3、R5：共同 F=Q√−150015 的原32旗给两完整属类；任何正p阶给原通常Sha指数界，且 α137=4(1+τ)U、α219=4(1−τ)U。
- R4、R8：角向扩张保持两原通常Kummer条件；得到真实连接箭头、逐p保格的全深整compact检测。单项非零尚不等于原Sha上界。
- R6–R7：两真实导数除点域在全CM torsion域上仍独立；补点约化阶e给原Sha指数界p^(e−b)，没有证明e>0⇒b>0。
- R9–R10：全通常Selmer的absolute tensor cup全深为零；指定普通CM分支的原BF角投影全部形式阶为零。前者不计算compact标记，后者无惯性或critical-slope外推。
- R25：同一实际辅助q的前两binomial Robert矩受原usual维数控制；Bley/BKS真finite complex与原first jet逐项已核，第二矩只添模p约束而非更深p幂。跨p非零仍缺。
- R24：全部rational三共分支genus-two gluing无Q点；四个规范式的指定二次交换经显式下降在2或3处有障碍。一般二次点及#53属三对应未排除。
- R23：两原full residual usual Selmer正是同一真CM除域中模数平方ray群的两个指定特征；ordinary及inert皆付原Kummer局部比较。inert用真除点uniformizer证break=1。旧类数阈值仍归a091/R1，未得跨p上界。
- R22：R19的损失精确分为可算local δ与global compact ε，M=t_at_b−δ−ε；普通δ由η及两原e相等与否决定，惰性δ由e不同决定。ε与跨p的t上界仍未知。
- R21：指定ordinary weight3×2 BF原成分在cyclotomic augmentation DVR与原Kato类生成同一子模；消失阶≥1+原Sha余秩，parallel中央germ全零。两个局部regulator无隐藏参数因子已二审；没有阶上界。
- R20：角向乘原曲线/补曲线的两个真CM成分、quartic符号与额外Euler因子已核；从Q或Q(i)阿贝尔场直接res/trace到原环类圈的奇主导数为零，不能据此否定其它几何构造。
- R19：显式两层ray域角向重数M满足t_at_b−2≤M≤t_at_b，原usual s_d=2floor(t_d/2)。M≤13可使至少一条整个p主部为零，但跨p上界完全待付；这不是Kato现有上界。
- R18：原strict点与原对面点的实际除点域，角向S类群等变Hom的大小乘compact阶精确等于p^k；HS、所有局部注入和原标记已二审。
- R17：保持全部旧局部标记，把未知compact值唯一移到一个真实double-inert q的环类tame圈，保精确阶；这不是原一次类的q局部值。
- R16：四原点在全CM torsion底域给规范Heisenberg交换子；所有真实原genus导数域在同一底域已阿贝尔，不能用交换子满性强迫其非零。
- R15：原cross cubic的64个标点均不在全几何section特化的饱和像；精确余群证书及实际奇异纤维已核，不能外推到其它fibration/multisection。
- R14：显式genus-two五链零化原E219两基点的self-product符号，几何与坐标已核；不同二次本征空间阻止它直接成为原cross关系。
- R11：cross rational equivalence若给定，真实relative regulator减去指定局部lift恰给原compact cup；原cross cycle未构造。
- R12–R13：深层测试完整有限Selmer群，消去统一p幂后，所有原一次导出类无条件都是原有理点Kummer；整导数在各好主部给唯一有理点剩余，汇成profinite交替双向量。尚未证明其非零分量有无穷多个，也没有把它与一个非零有理双向量比较。

专职global与主代理独立复核具体类群/transgression输入；尚未审完者仅存notes，不认领为结论。当前精确未证命题见 GAPS.md 与 open.md。已有 #16 R42 的 min τ=0 和 #17 R16 的原中央平均非零入口直接复用。#52/#53当前共同800输入的最新失败点也已纳入GAPS。**尚无无穷多个研究素数的见证。**

## 同步与环境

- 已读规则 blob：公根 b9484a599d60e395cafa7258690df32bca330fc2；题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b；私根 f91824ac60d4bc6180e9920d249caacfde83f714。每次实际 pull 后核差异，至少每小时重试实际拉取。
- 公私 partial clone 在 `/workspace/scratch/83a984dcaa3f/rank2-repos/{public,private-root}`。经历过运行时重置和满盘导致的 rebase 中断，均从已存提交恢复；未删除其他会话文件。详细回执见 log。
- 2026-12-03 19:17 UTC 起 exec-server 持续502，随后环境标为 failed。R22 已远端确认；R23 本地提交 1cf131b 未完成推送，全文从既有记录恢复复核后通过接口补交。改用仍可用的 GitHub 接口保存、核验原规则；API读取与真实 pull 分别记录，不把前者冒充后者。恢复后保留本地未推内容，按远端相同结果处理重放，再真实 pull/rebase。
- 只提交自己目录的研究小文本/必要脚本；每篇完整结论单独发布。CLI非快进立即 pull --rebase 重推；接口提交保留当前全树并仅作 fast-forward 更新，拒绝后重新读取当前树，绝不 force。HANDOFF<10KB、单MD<100KB；凭据不入文件。

public_read_commit: c24353fa1f882c9c6219b8c7d81e74b4ec96c91f
public_pull_utc: 2026-12-03T19:12:08.661366+00:00
private_read_commit: dd5d61e92deff7ae3603f053e9511db2281352bc
private_pull_utc: 2026-12-03T18:38:00+00:00
private_rule_blob: f91824ac60d4bc6180e9920d249caacfde83f714

public_api_read_commit: 71bedd730181b79434149057be69eba178da2234
private_api_read_commit: eb9f6cbb00413e549035ef1493cb592e5af2e225
api_rule_check_utc: 2026-12-03T19:53:48Z
