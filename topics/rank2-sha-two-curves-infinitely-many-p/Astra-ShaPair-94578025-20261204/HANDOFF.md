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

## 本会新结论

完整证明与逐篇索引见 `results.md`，全部为中间结果。

- R1：原Kronecker首批独立列给同一非零子式，两边清极严格保值并有复/有限处界。
- R2：原整测度双Vandermonde给同一子式的ordinary基线，保轴Euler因子。
- R3：原共同800首权读数有固定特征零系数的任意精度公式；无横向非消失。
- R4及补充：Wronskian给首列总缺陷O(n)，包括同一四倍数子式；好惰素及ordinary超额预算O(n²)。
- R5及补充：原惰素p²块模p秩(p−1)²；原signed对角与任意深非中央四倍数关系逐值保留。
- R6及补充：同一真实共同800映射在全部大惰素、二次端点及全部正中央权实现两原值的最小赋值。
- R7：两原块共同余核模p准确四维，中央槽在共同像内，不能直接作障碍。
- R8：整个原整局部格的Tsuji读数付s_d层及全部J≥p阶乘；匹配条目不等于完整Smith增益。
- R9及补充：同一全局多角向量在全好位实现共同分母；逐权乘积额外O(n^(1+1/r))，保原首壳等价，仍欠moving-p账。
- R10：真实joint块第一次Bockstein满射，完整余核恰(O/p)^4，与usual bad无关。
- R11：真实Coleman整基使mixed族U_d(Z)∈(pZ)^{s_d}；深斜率e_d有限且≥s_d，尚缺无穷p的e≤3。
- R12：原ordinary Mellin平方保参考Euler/相位；首壳检全tame不变分支前两矩，full tame时usual bad支付。
- R13：固定Euler/角扩行解全好位n-jet由n!C_n清分母，log C_n=O(n/log n)，不可将此当raw τ=0。
- R14：任意原Euler扩行解joint raw τ在U≠0时≥1，U=0时≥1/8；不是每一指定分量均付全部成本。
- R15：原ordinary全单位盘检闭角群商全部有限字符二阶零；真实水平两相位逐row保留，full tame不足以付principal支。
- R16及补充：contact-a真实椭圆log的raw τ=1/(2a)；同一δ²商类任意高contact，但固定r角全有限轨道的ρ≳a^(1/r)，有同商族达到ρ≈T、τ≈T^(−r)，原jet指标aτ=1/2。

- R18：单曲线原p²块第一Bockstein两分支符号明确，至少2p−O(√p)个正Smith指数恰1；固定两端clogp带无例外，低R11/matching高除性不改变此首层。精确有理证书证两个权四middle值非零。

- R19：R15全部有限字符tests等价于原δβ^(−j)J的导数有整Amice测度；真两相位Hecke把单位壳整逆传到全壳，R9同一微分向量全阶整。p>n的精确共同分母仍保留，proper tame/wild费用未付。

## 规则与实际同步

初期核读公开 `245458c`、私库 `b3d4431c1fc0b67c69d8678c466bdd86f9294b39`。已读 blob：公开根 `b9484a599d60e395cafa7258690df32bca330fc2`，本题 `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`，私库根 `f91824ac60d4bc6180e9920d249caacfde83f714`。至少每小时实际pull，每次比较规则差异；下面各核点根/题面均未变。

较早实际pull核点见 `notes/readme-sync-history.md`。最近两库核点见本文末尾；每次push前仍实际pull并比较规则blob。

部分克隆在本会workspace的repos/，public/private为别名；旧/tmp失效。源目录只读，不强推；令牌仅临时命令环境。每结论单独commit/push，非快进立即pull/rebase重试。HANDOFF≤10KB，Markdown≤100KB；未完证明只放notes/open。逐篇发布SHA和细节在log/results与#52相应评论。

已读新会#53/#55的HANDOFF及增量issue评论，已全文核#53原Hankel R7及R8新惰素无条件基线；#55 R13–R19评论保留原一次Kummer种子与标记compact cup的区别。双方现行K₁互反与Hall导数工作不重复。本会继续原Kronecker、common800局部几何、原整mixed及相应全局预算。

已推R13 `8948b658f651c0322729c55dc51c2375d0896745`，详见results/log。#53四固定角的ordinary joint-tame供给直接归引其#52评论，不重复登记。

规则差异核验后的实际 pull 主线提交：`1c59bbded83428a65d3907fa67f01cb4e391426c`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`eae94b1e0efa9d640494a2b5979ffbc221e81c8e`（根与题面无变化）。

19:17–19:30 UTC终端中断，期间用GitHub文本接口续核；恢复后实际pull公开 `af53deeaef2f1155a3fcb3c604e9222d32d7dfc6`、私库 `a7d9c4ec60bae3a49e19230d36560948cefd227b`，根/题面差异均空。未挂分支API草稿不冒充提交。

规则差异核验后的实际 pull 主线提交：`cbb47aa1005d8e670464c0d38ce702903f6ea5b7`（根与题面无变化）。

R14已推 `5257ca1f0c74afe0511aae97ffedc061e1a4227c`。R15把首壳推广到全部挠壳，继续真正带权minor/同商几何代表。

规则差异核验后的实际 pull 主线提交：`67d4ae8c2281a38a8ca8cdb017427dbccedefbab`（根与题面无变化）。

R15已推 `21ba168ec1fb7b23adc417858f099a12df6b3531`。R16后继续实际几何有限轨道成本、单曲线原块及两真映射的带权minor。

规则差异核验后的实际 pull 主线提交：`f6c16d24cebe48c49910355960ea24d2a9a0635b`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`ba790890c4e093b1e89fd7894499ba26d4f02922`（根与题面无变化）。

R16主篇已推 `d55d22825977e0d0906ac089a13a05a095dca49b`；其多角补充核全有限support的两坏位及最优族，未假定usual bad。

规则差异核验后的实际 pull 主线提交：`4e6037edcc0609415d9982221889f8f7373ef043`（根与题面无变化）。

R16多角补充已推 `20c4baa0370dffd16e848517759f16e6359665c3`。R18仅约束首层，higher Smith及同一大minor的bad额外增益仍未证。

规则差异核验后的实际 pull 主线提交：`57fdbbbba41c802fe7fc20483b19c42b0bf30fe4`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`597610f57be4e198bd02070ff795200a0e8f007e`（根与题面无变化）。

规则差异核验后的实际 pull 主线提交：`54a6a5963279fbca4777afa16ae20ad9bf055809`（根与题面无变化）。

R18已推 `622667be8dc95f47153057a20a970081837ca4d2`。R19的全ordinary整性仍要求原全部字符tests，不把full tame当full principal。

规则差异核验后的实际 pull 主线提交：`7389474bcedcef7619bbe046ea00677d54f89764`（根与题面无变化）。
