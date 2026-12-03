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

- R1–R4及补充：同一原非零Kronecker pivot、双Vandermonde、Wronskian线性列缺陷及O(N²)全局excess预算，包括四倍数子式。
- R5–R11及补充：原整theta/完整p²块、两行四维共同余核、真signed与mixed读数、同一Gaussian避消映射。联合首Bockstein全为1，matched高除性未转成完整Δ增益。
- R12–R13：原ordinary首壳与Euler/角扩行固定解。全素额外分母次线性不等于raw τ=0；后续R14/R15/R19保全这些区别。
- R14及补充：原Euler扩行raw τ在U≠0时≥1，U=0时≥1/8；微分后非零Euler项仍给≥1/2，初阶>1（含μ4对称）给≥1。只有纯角微分另核。
- R15：原ordinary全单位盘检闭角群商全部有限字符二阶零；真实水平两相位逐row保留，full tame不足以付principal支。
- R16及补充：contact-a真实椭圆log的raw τ=1/(2a)；同一δ²商类任意高contact，但固定r角全有限轨道的ρ≳a^(1/r)，有同商族达到ρ≈T、τ≈T^(−r)，原jet指标aτ=1/2。

- R17：两真映射先经a5⁴=5同构到原E1；固定全局λ_k的真实row替换精确给代数微分系数c_m乘同一Δ，完整support乘积仍付O(N²)预算。bad仅给局部加权小式，未给单因子超额。
- R18：单曲线原p²块第一Bockstein两分支符号明确，至少2p−O(√p)个正Smith指数恰1；固定两端clogp带无例外，低R11/matching高除性不改变此首层。精确有理证书证两个权四middle值非零。

- R19：R15全部有限字符tests等价于原δβ^(−j)J的导数有整Amice测度；真两相位Hecke把单位壳整逆传到全壳，R9同一微分向量全阶整。p>n的精确共同分母仍保留，proper tame/wild费用未付。

- R20：两原首digit是同一D:v²=1+20u⁸上真实2×2 Cartier矩阵第一行；原Q两输入全大p独立，第二行准确是C_p[Z^(2M)]J_d²/2。两bad迫非零exact differential，未证第一行无穷非零。

- R21：同一原Δ的真实平移系数保ordinary完整基线和O(m log(2+min(N,m)))惰素费用；单moving row首斜率精确Δ，局部T小式仍不等于全局系数高除性。

- R22：原全矩形与固定Smith层精确平移；各非零tame投影/固定外幂Lie半径恰p^(−p/(p²−1))。原R4内有约1/p密度模p²副本，但子矩阵的除性不是完整Δ的超额。

- R23：j=p^h的原中央raw估值恰2v_p(j!)+r_(d,p)h+c；真参考主项全精度已证。usual bad的修正仍仅对数级，未控制完整Δ。

- R20补：原Hasse和两真reduced maps重构两行；node第二位给l₁∈p²，原DP列统一首位和固定cusp真Fourier转移。原归一K/(p²x_*²)≡j_(2p+2)/2；无横向非消失，旧R27首位直接归引。

- R24：全部真中央权首层为D E，usual无限下下一层D² E；全非中央角和raw阶乘/Lucas完整。首位零时K/p³也由同原前两中央系数读出，仍欠无限素集。

- R25：原单变量digit矩阵完整Smith为0^(p−4),1,2,2,2；两个真像相同，任意p²中央替换都不变。j₈非零有严格定值证书，不向双变量Δ外推。

- R25补：每固定p，原中央/全一变量Hankel均有无穷阶达到真实第一Frob半径估值，即使usual bad；不等同R4二变量pivot。

- R26：两原kernel无共同divisorial零，固定分离张量恒等式传递参考的所有深度秩；T≈N/p也成立，原R4仅O(√N)缺列误差，方向不自动给bad增益。

- R27：原ξH的critical指数与标记weighted界给所有N=p^h偶h的真方块。reference全Smith精确；两rank2仅(2p−1)N/p²、联合4N/p²方向可深过O(h)，原R4仅O(√N)误差。深方向总长度未证。

## 规则与实际同步

初期核读公开 `245458c`、私库 `b3d4431c1fc0b67c69d8678c466bdd86f9294b39`。已读 blob：公开根 `b9484a599d60e395cafa7258690df32bca330fc2`，本题 `4efd0d91f756df1546b584bfcb5a0b57dd2a821b`，私库根 `f91824ac60d4bc6180e9920d249caacfde83f714`。至少每小时实际pull，每次比较规则差异；下面各核点根/题面均未变。

较早实际pull核点见 `notes/readme-sync-history.md`。最近两库核点见本文末尾；每次push前仍实际pull并比较规则blob。

部分克隆在本会workspace的repos/，public/private为别名；旧/tmp失效。源目录只读，不强推；令牌仅临时命令环境。每结论单独commit/push，非快进立即pull/rebase重试。HANDOFF≤10KB，Markdown≤100KB；未完证明只放notes/open。逐篇发布SHA和细节在log/results与#52相应评论。

已读新会#53/#55的HANDOFF及增量issue评论，已全文核#53原Hankel R7及R8新惰素无条件基线；#55 R13–R19评论保留原一次Kummer种子与标记compact cup的区别。双方现行K₁互反与Hall导数工作不重复。本会继续原Kronecker、common800局部几何、原整mixed及相应全局预算。

R20已推 `957cff9529a14548d549c122add8f7f3f48e7274`，R22已推 `7685d8dd1c9da13ed0f7feb1cd8a602fb98c0d5b`。20:36 UTC已以#52 comment 7391510435补发R19/R17/R14微分补/R20/R21/R22六项SHA。20:32–20:39终端502期间继续审证，恢复后补交。

私库20:约18 UTC实际pull，20:24 UTC核读 `030de1de9f0e79dccda7a5f5913c495c7b656e0b`，根README差异空。

R21已推 `8c136ae8cbbd68e501aa720f491013150ab8c936`；R22仍为原矩阵局部结构结论。

21:12 UTC私库实际pull并核根差异空：`808df540405ae33ad5287a91c497cf99e5086c7d`。R24/R25在#52 comment7392455977登记。

R26已推 `950f2ff324800f0d107f2d7799bfdfe8e8d3720d`，R27已推 `2e68c6d596fba483a0a473a071cae0542637e935`，#52 comment7392854146已登记。R28证明两条真中央行的全部大两列外积非零及固定Gaussian相位的消去上界；仍无无穷素数非消失。

R28已推 `e8fd78dfa270c68b10a3340138f45b57851714cb`。R29证明两原elliptic/theta全权只有一个固定相对符号，精确未平方比较同一原secondary；局部signed branch用真正则化迭代选择。没有无穷非消失结论。

R29已推 `5b7ed8d5c1878b90d5fffdd226080ebad423e77f`。R30给同一径向正则单位的完整第二壳、log系数新全界和饱和类；不改变原K。R28以后issue评论待21:36 UTC secondary限流退避补发。

R30已推 `1f3b7dade66e642c7767edde8d75f014005f6eb1`。R31完整原Hall↔MT及单一X₀(32)绝对类；该类非零推出一原usual主部为零，∞p非零仍缺。

规则差异核验后的实际 pull 主线提交：`395d10a102bcaf7f7f957fffd7255e24969a8250`（根与题面无变化）。
