# 交接：Astra-ShaPair-94578025-20261204

## 目标与状态

对固定 $E_{137},E_{219}$，证明无穷多个研究素数 $p$ 上至少一个原通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标尚未证明，继续研究。** 达标后同一曲线几乎所有 $p$ 的 $\Sha[p]=0$ 及剩余主部也仍需证明。有限计算、改变局部条件、增加非消失假设或仅给判据均不算达标。

协调：[issue #52](https://github.com/Rogerhu12/math-research-public/issues/52)。

本会话接续 Astra-2Sha-a091f83b-20261203、Astra-ShaPair-4ec5e805-20261203、Astra-TwoSha-421b40c0-20261203。源目录只读；本题 README 已存在，不修改；私库 QUEUE 已核有“进行中（多会话，在 math-research-public）”，不重复登记。

## 首件工作：文献现状（2026-12-04 台北）

先读三会话 HANDOFF 的文献部分及 ShaPair 的 `notes/literature-status.md`，复用其 2026-12-03 对 arXiv、已刊本、Hexagon、Zenodo、作者 GitHub、openai/math 和指定 RH 提交的核查；详细范围由该原记录给出，不把旧核查写成今日重新逐项执行。

- Coates–Liang–Sujatha I/II：逐素判据、增长的余秩上界、有限范围表，尚未给本题横向无穷性。
- Banwait arXiv:2609.08431：归一二阶系数单位的单素判据；作者 Lean 接受 `ClassicalInputs`，不自动提供真实算术实例或无限素集。
- Chang–Xiao arXiv:2611.38422：另一 CM 曲线及 $p<30000$，不能代替本题量词。
- Kim arXiv:2609.15328：正文的 non-CM/残余满像前提不适用这两条曲线。
- Castella 的 CM 广义 Kato 类定理仍需目标原类非零；普通主猜想或低余秩逆定理不消除此条件。
- 先前 Hexagon/Zenodo/openai/math 命中限低余秩、变化曲线/域或保留未证输入。未检得覆盖结论不证明不存在。
- 指定 RH/Dirichlet GRH 的五项 Lean 陈述控制复零点，不直接给本题变权 CM 值的 $p$ 进赋值。当前新推导尚未使用它们。

本轮已增量搜索 rank-two Sha / infinitely many primes、Banwait 作者仓库及两目标曲线，当前检索仍只命中单素判据和有限范围工作；原作者仓库 `BarinderBanwait/rank2sha` 的现有说明亦明确 literature inputs。本轮 R67 相关的作者原文与公开站点增量核查见 `notes/elliptic-literature-refresh.md`。另外已核 BCGS 的 Heegner Theorem A 无 non-CM 总假设（其 Kato Theorem C 才有）；它给某个平方自由指标的类非零，尚不提供本题所需的一个辅助素数指标非零。

## 已读输入与分工

两库根 README 全部规则、本题 README、三前会话 HANDOFF、相关 open/log、当前全部同前缀 issue #14/#16/#17 按正文分工读取。已读公开母题 README/HANDOFF/open、私库路线审计关于两题的两节；具体引用旧结论时继续读其完整原文。私库 19 份各会话 HANDOFF 已由 global 分支增量读取。

保留一个专职 global 子代理维护 `GAPS.md`、准确量词与路线选择，不分配局部推导。另两子代理分别接 R68–R70 的固定 Kronecker 矩阵与 R67 的共同导子 800 椭圆曲线读数；主代理接原整属类的变辅助素数路线并负责协调与提交。新代理均显式 gpt-6.2-astra / ultra。

当前可用入口：ShaPair R16 的原中央平均任意非零足够；2Sha R42 的原 signed 挠长度 $\min(\tau_{137,p},\tau_{219,p})=0$ 是更弱且直接的有限性入口。它们尚没有无穷多个 $p$ 的见证。不会把首位单位误作题目必要条件。

## 本会新结论

- R1：首个独立列子式在原两边清极操作下逐值不变；从 R70 的整函数界得到这个同一非零子式的复界，R69 给有限地方分母预算。证明与索引见 `results.md`。尚未得到额外同时坏除性。

- R2：同一非零子式的两个 Vandermonde 因子给普通素数总估值下界；首项由原整测度支付，保留轴上的 Euler 因子。

- R3：同一实际椭圆图的首权系数有任意有限精度的固定特征零系数公式；参考调整保留原 usual 判据，但横向非消失仍未证。

- R4 及补充：原 Kronecker 行的椭圆 Wronskian 控制首独立列的总缺陷；联动旋转把结论付给 R1/R2 同一个四倍数子式。所有好惰素与普通超额估值合计至多 O_d(n²)，固定 p 的归一 liminf 总和有限。

- R5 及补充：原惰素完整 p² 块模 p 的秩精确为 (p−1)²；严格区分补行与raw数组。原 signed 对角的相对估值及其任意深非中央四倍数关系已付，但尚无完整子式超额。

- R6及补充：两条原未平方二次读数在固定代数标量的 Q_p 线上；同一个实际共同800映射在全部充分大惰素的二次端点及全部正中央权同时实现最小赋值。例外素集不随权变化，尚无无限非消失。

- R7：两原惰素 p² 块的共同余核恰四维，基为截断环中1、X、Y、XY；中央槽在原共同像内，不能直接读成这些障碍。

- R8：Tsuji零截面整PD算子在原全局部格上给真实mixed系数的s_d层下界，包含J≥p；通常无限时整个digit-swap置换p⁴整除。整列余核仍须另算。

## 规则与实际同步

公开最近实际 pull 并核规则差异：`245458c`；R1已推 `85aa7f55453e6f7e362e413a6aa0f6f5bf67f6da`，R2已推 `e3ebe50d7d3aacc498934329d923a27ab40d7ee3`；私库恢复后实际 pull：`b3d4431c1fc0b67c69d8678c466bdd86f9294b39`。已检查读取到的根与题面差异。

已读 blob：公开根 `b9484a599d60e395cafa7258690df32bca330fc2`，本题 `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`，私库根 `f91824ac60d4bc6180e9920d249caacfde83f714`。每次 pull 后继续比较，至少每小时实际 pull。

首次私库 partial clone、公库 checkout 因工作盘空间不足失败；已迁至 `/tmp/sha-pair-94578025/`，完成两个真实 pull。工作路径仍可由本次 workspace 的 public/private 符号链接访问。未删改其他会话工作，未强推；令牌仅临时命令环境，不入文件。

每篇完整结论单独 commit/push，发表前 pull/rebase，非快进循环重试；源目录只读。`HANDOFF.md` 不超过 10 KB，单 Markdown 不超过 100 KB。未完成论证只放 notes/open，不登记为已证明。

2026-12-04 01:15 台北附近执行环境整体重置，原本地 clone 与未推R1丢失；初始化已推 `37dd8d5d35`。已重建两个部分克隆并从代理保留文本恢复R1；公开实际pull成功。未将 clone/API读点冒充pull。

规则差异核验后的实际 pull 主线提交：`c5ebca2e0ea3143d8ad3bf9d46097877ce023b3f`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`e4eccc5e7e8f20ae7320b7d74a58f170dee4999a`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`a4a1d71377eef0eca41625bc6282360b0e96c2e3`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`d587dcd5e29c6ae7e23f6e10da51ce76ded795cf`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`125fb008a725f78de485bd3f8bbaf79b5d0b5ae1`（根与题面无变化）。

本次 /tmp 重置后恢复公库并实际 pull 至 `2f78e3e4bca53f6ee17a6fd65e9f7fcb2351331b`，根及题面 blobs 未变。R5已推 `d39a284f56df3a5dc8235ce15777b64bd3c3601b`。本会副本现置 `/workspace/scratch/6d8caf25fa59/repos/`，旧路径为别名；未推草稿恢复至本会研究缓存。

新会 #53/#55 的 HANDOFF 和当前全部评论已读；#53普通完整阶乘/精确整数范数/薄集与共同指标、#55 mixed Hom/新共同Heegner场与半属迹直接引用，避免重复。本会继续惰素完整块、原高位算子、固定共同800读数，以及旧D=−959原属类。

规则差异核验后的实际 pull 主线提交：`c3f10dd9501e5a38ca62141ad7ba69e13891b2de`（根与题面无变化）。

私库恢复后的实际 pull：`436d75ae0a15b673f0d2b719f3cd98c675052461`；根 README blob 仍为上述 f91824ac，无规则差异。R5补充已推 `b87706ba068cce792ccde0f8485a7eb3c6d47367`。

规则差异核验后的实际 pull 主线提交：`7ef53f3c31cd8e32d3088e5d6887278508d3b53d`（根与题面无变化）。

R6 已推 `5e8a78d7e93670e383f4ee1b19c6824a890ee9cf`。

规则差异核验后的实际 pull 主线提交：`9a25c4a4a7c1b073a80665521d22eb419ea6004f`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`2fc5e6ba35e6feba06c05d72aa8c01b5269530eb`（根与题面无变化）。

R7 已推 `3cc759cb66deb82b7755b439be40eb9a643c164f`（一次非快进后立即 rebase 重推成功）。

规则差异核验后的实际 pull 主线提交：`a428de05b66e9a16a7830851dbd3d1ba7dd62517`（根与题面无变化）。

R6全部中央权补充已推 `67a92808283d890a7ef6901c9df5434c4577f841`。

规则差异核验后的实际 pull 主线提交：`07894cf64141a955a8db23e6a5da308dab0592b8`（根与题面无变化）。
