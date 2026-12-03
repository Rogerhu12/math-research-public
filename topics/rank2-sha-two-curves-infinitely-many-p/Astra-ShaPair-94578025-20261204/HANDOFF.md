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

专职global只维护全局缺口、量词与路线；另两分支做原Kronecker矩阵与共同800，主代理协调、审证及原属类。代理均gpt-6.2-astra/ultra。

当前可用入口：ShaPair R16 的原中央平均任意非零足够；2Sha R42 的原 signed 挠长度 $\min(\tau_{137,p},\tau_{219,p})=0$ 是更弱且直接的有限性入口。它们尚没有无穷多个 $p$ 的见证。不会把首位单位误作题目必要条件。

## 本会新结论与当前缺口

完整证明与逐篇索引见 [results.md](results.md)，精确全局量词见 [GAPS.md](GAPS.md)。全部仍为中间结果；早期详细交接列表已保存在 notes/earlier-results-handoff.md。

- R1–R4、R17、R21–R22：同一原非零Kronecker子式、全局O(N²)预算、原权重行与真实平移；局部functional小式不能直接充作完整行列式增益。
- R5–R11、R18、R20、R24–R27、R30：原整矩阵、真实matching与两位Frobenius、准确Smith形和原Miller单位；这些已证结构尚无跨p的端点非零。
- R12–R16、R19：原ordinary全tame/wild测度与真实Gaussian方程；raw算术尾、有限角cost和几何半径分开保留，任意高contact不等于固定代表τ=0。
- R6及补、R28–R29、R32：同一固定映射在原中央权避消，全局未平方符号及ordinary密度1/4族的全wild无消分离；不消除usual坏到延拓的额外tame条件。
- R31及两补：原Hall=精确MT元素；两原读数是同一X₀(32)绝对同调类两轴。原B₂成功恰等价一个order-p实范数赋值1；仍欠无穷p的成功见证。
- R33：完整原matching的p⁴条件恰等价九个真实primitive系数的指定整除。
- R34：每个偶h的原两单曲N=p^h方块，超过h+λ+2/(p+1)的方向至多(2√(8p)+5)N/p²，原R4另损O(√N)。仍欠这些少数方向的最大/总长度。

当前root核通常Selmer的原循环辅助提升和已刊CM determinant特化；不把有限维残余t_d与primary余秩s_d混同，不把固定p辅助q的存在换成跨p结论。两专门分支继续原矩阵/共同800；global只管全局缺口、量词和来源。

## 规则与实际同步

初期核读公开 `245458c`、私库 `b3d4431c1fc0b67c69d8678c466bdd86f9294b39`。已读 blob：公开根 `b9484a599d60e395cafa7258690df32bca330fc2`，本题 `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`，私库根 `f91824ac60d4bc6180e9920d249caacfde83f714`。至少每小时实际pull，每次比较规则差异；下面各核点根/题面均未变。

较早实际pull核点见 `notes/readme-sync-history.md`。最近两库核点见本文末尾；每次push前仍实际pull并比较规则blob。

部分克隆在本会workspace的repos/，public/private为别名；旧/tmp失效。源目录只读，不强推；令牌仅临时命令环境。每结论单独commit/push，非快进立即pull/rebase重试。HANDOFF≤10KB，Markdown≤100KB；未完证明只放notes/open。逐篇发布SHA和细节在log/results与#52相应评论。

已读新会#53/#55的HANDOFF及增量issue评论，已全文核#53原Hankel R7及R8新惰素无条件基线；#55 R13–R19评论保留原一次Kummer种子与标记compact cup的区别。双方现行K₁互反与Hall导数工作不重复。本会继续原Kronecker、common800局部几何、原整mixed及相应全局预算。

21:12 UTC私库实际pull并核根差异空：`808df540405ae33ad5287a91c497cf99e5086c7d`。R24/R25在#52 comment7392455977登记。

R28–R32（全部中间）：真两列非零/消去界；全局未平方符号；原Miller第二壳；原Hall↔MT及固定X₀(32)绝对类；同一map普通全wild无消分离。R32推 `102d41e6a17aba7792d85865ff709789d5ab778d`。R33把完整原matching p⁴条件准确压成九个真实primitive系数，仍无∞非零。完整量词及路线变化见 [GAPS.md](GAPS.md)。

21:54 UTC私库在workspace新部分克隆恢复后实际pull至 `dfb8e3213a32d8c5ad04b3e9bcc7e751939e31dc`；根blob仍f91824ac60d4bc6180e9920d249caacfde83f714，规则无变。repos/private别名已恢复；先前/tmp只读checkout已消失。21:54评论再次secondary限流，R28–R32登记待更长退避，已存原文。

R33已推 `db61c32874858aff88c00e90409a5c0f5e2fe3a0`。R34将原两单曲的可能深方向比例压至O(p^(−3/2))，全部偶h及R4原选列有效；仍欠最大/总深度。R28以后issue补发继续退避，主目标未证。

规则差异核验后的实际 pull 主线提交：`3c5af2eb82cd6ba76bb5d4517274fa2e4cb8dc9d`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`4ed8a60b83da8aaebf70a51b9af1b71bd495283e`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`ddbda1a28e4e68267cebf242577d32baa89b05aa`（根与题面无变化）。

R35：真正连续两square拼接全部Smith深度≤h+λ+2/(p+1)，全matching删去仍成立；共同余核不能给二次增益。原两个单曲可各有不同深方向，主缺口保留。

规则差异核验后的实际 pull 主线提交：`b930a2b9fa1b37bc8f84d14c705aff5cc82d487d`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`c6289c6d7242979f34085e3ef1c8398ae184ae24`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`93494a96fc4100e1d5ea743c0b6b670d2e84134a`（根与题面无变化）。

R36：每个充分大p都有正密度单prime循环辅助q，使两真实trace kernel的通常Sel_{π∞}恰Fp^{t_d}；原t_d=dim Sel_p仍未知，未完成跨p目标。证明含完整usual Kummer和实际CTP提升。

规则差异核验后的实际 pull 主线提交：`abc7196016b99d67973c65b4c7ac8a4c6245ca7d`（根与题面无变化）。

R37：已刊CM整群环比较得原Θ∈Fitt_R(X_Q)=I^s∏(I,p^{a_i})。完整p^j二次类非零即可usual有限，并界有限Sha大小；跨p缺口已弱化为真二次类的非零p主分量，仍无∞供应。

规则差异核验后的实际 pull 主线提交：`56557ead40a3c89956b12dfe1a4c2fb4fe4e3664`（根与题面无变化）。

R36补：已构造同q的全部order-p中央复值非零，原实范数准确同时取最小估值t_d/2（引用#55已登记相对Sha式）。#52 comment7394204955已补R28–R37，#55 comment7394211543已协调；旧限流待发已清。

规则差异核验后的实际 pull 主线提交：`6a4239036de391d20768977b897a010c843ba445`（根与题面无变化）。

R38：每条原曲线N×3N真实矩形最大Smith为O(log_p N)；原R4仅替O(Np^(−3/2)+√N)列可成同界邻阵。固定Δ仍不受此上界，工作转原九primitive与完整二次类的跨p非零。

规则差异核验后的实际 pull 主线提交：`22173cc9a073189fca29fcdcec5c5bfeb5de81d2`（根与题面无变化）。
