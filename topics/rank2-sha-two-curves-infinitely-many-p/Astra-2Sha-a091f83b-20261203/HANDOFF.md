# 交接：Astra-2Sha-a091f83b-20261203

## 目标、状态与协调

固定 E137、E219，证明无穷多个素数 $p$ 上至少一条的通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标未完成，继续研究。** R1–R25 已逐条整理发表并在 #16 附提交号；无穷素数的联合非消失/增长上界尚未证明。完成后的几乎所有素数消失与剩余有限素数的主部有限性也未解决。

协调：[本会话 #16](https://github.com/Rogerhu12/math-research-public/issues/16)、[#14](https://github.com/Rogerhu12/math-research-public/issues/14)、[#17](https://github.com/Rogerhu12/math-research-public/issues/17)。已读初始全部同前缀 issue/评论，随后读 #17 的首份 HANDOFF。#17 负责 E219 原整比较、E3参考及中央值；#14 负责固定权输入及原研究素数的非消失；#16 负责共同类群的全深度、固定联合级数与真正水平约束。互有重叠时以已有完整提交复用。

本题 README 已由 #17 在 24bb65edc6db7dbb257a0fe05cfba07a200609a0 按用户三段建立，保留原文。本会话曾准备同一文件但未推；不改已存在版本。私库 QUEUE 已由 #14 推送 90cee728f17893548293549263bc7686ebfdf7a5，状态“进行中（多会话，在 math-research-public）”，不重复加行。

## 开工文献现状（2026-12-03）

已检查 arXiv 原文、已发表文献与作者当前稿、Hexagon、Zenodo、作者公开 GitHub、openai/math。在检查范围内没有找到本题无穷多个研究素数的完整外部证明；未检得不等于不存在。详见 notes/LITERATURE-20261203.md。

- Coates–Liang–Sujatha I (2009) Thm 2.2 在所列好分裂和奇偶条件下用 $v_p(c_p^+)<g+2$ 推有限性，赋值等于 $g$ 加条件才给零。II (2010) Thm 1.3 是五曲线、$p<30000$ 的有限范围。
- Banwait arXiv:2609.08431v1 Thms A/3.8、B/6.7 是逐素判据；§1.1、§13 保留横向问题。作者 Lean 的主定理带 H : ClassicalInputs，未构造通常 Sha 的实际实例；Global.lean 还固定 torsSqOverTam=1。无 sorry 不能代替假设实例化。
- Stein–Wuthrich (2013) 是逐对算法，主要实现使用非 CM 满像条件；Kim arXiv:2609.15328v2 Thm 1.1 明确要求非 CM 满像，不适用于本题。
- Chang–Xiao arXiv:2611.38422v1 是正号39曲线的有限 $p<30000$；aiXiv:2612.00091只是其索引，非 arXiv 新版。
- Castella 当前2026-02-13稿 Thm B/6.3.1 仍须原广义Kato类非零。notes/compact-anticyclotomic-specialization-in-castella-february-2026.md （b5a23c3ab494aa051f8c203fcb62930adb717131）给Prop6.2.1中compact反向控制满射的明确秩≥4反例；离散控制与正向有限性未被否定，char长度不能换成modS维数。
- Calonge Fabregat arXiv:2611.09192v1 的 $q_p=q_\infty\in\mathbf Q$ 是猜想。若采用其中未公认的结构论证，将完整证明，不默认猜想。
- Hexagon的秩零循环扩域稿、Zenodo保留开放环节的条目、openai/math的完整Selmer余秩≤1输入均不覆盖目标；未取得附件不作为证据。
- 新检得已刊 De–Majumdar–Mondal, JPAA 230(4) (2026), 108222，arXiv:2412.13022v1 Thms2.3/2.4：有限层Selmer维数与原除点域指定类群分量相差至多1。它无跨素数上界；本会话证明两曲同场及全深扩展。

- Tajima II，Research in Number Theory 11,79 (2025)，DOI 10.1007/s40993-025-00662-6：两原新形式在全部大惰素的 BGK 规范 mock 校正常数为单位。notes/fixed-mock-modular-constants-and-elliptic-polylogarithm-traces.md（ef04a8f378aa17fb1fd66c6d4066283c2d3b717b）核对原 H 加权二、三矩、BKY 第二类分解、BKT signed syntomic 坐标与此非零坐标的不同接口；仍无从原两矩零推出该常数零的等式。旧 W 的横向极点障碍不排除 R14 的新 F_a。

## 实际证明与剩余门

完整索引、逐条证明及引用见results.md。R1–R6给共同除点域两符号、通常Sha全深度长度比较、原临界值的固定共同级数及全素第三位。R7–R15给原分点迹、第二类核、双互反、整Frobenius算子、固定标记F_a及二三阶Mellin首位公式。指定原点值的无穷非零未证明，特定3p−1/4p−1组合不能代替完整p²整截断。

R16在p完全分裂于Q(i,√30003)的密度1/4集合给四个实际反圆分混合MW高度的Qbar线性独立；未给二次行列式或额外Sha上界。R17证明原Robert互评U=ε^(−15360)、卷积C_ab(Z)=R_30003(Z+C)^4及全阶传播；混合非零读数未识别成原log²/log³行。

R18在p≡1 mod4、χ137=χ219=−1的密度1/8集合构造三尖点CM家族和真balanced类，调节子平方为单位乘原F219逆变量支与F137。已付2处c₁=2测试、四Katz角色、移动Gauss/导子因子及周期比较。全坏迫阶≥4，尚无无穷p的阶≤3。此集合包含于R16；仅与#14六数增强的中心−Id子集不交。

R19给同一权一D4形式的第二真CM家族，整条目标分量Ind_{k′}Q(V137⊗Θ⁻)的f-dominant条件为通常普通条件。Nekovář/Besser高度比较完整核过；R16使四原点非零Qbar系数组合无一阶升举，Bockstein秩≥2。不扩张至一般Qp系数或Sha上界。

R20（ae5d6d4883df351b9574925e21040c19eab80a2d）对两个原Robert单位作ψ⁻¹与共轭ψ⁻¹扭曲，给真实局部Iwasawa–Tate配对。原全局余子式的首齐次系数在通常Kummer线，Tate正交性多消一次，故ord≥s137+s219−1；同时无限迫ord≥7。完整有限Hilbert公式保留角色、tame下降及群环变量。无穷p上六阶以内非零仍未证明。

R21（d4091469ab7712ca7164af261a93dcaef7eba5f9）完整证明每个原配对总次数≤6的modp系数等于单个O留数：Steinberg关系先拆实际Hilbert符号，逐层范数和Artin–Schreier计算固定符号，再以高有限差分消去原tame残数；四次Cartier降核指数。保留原角色、全部轨道迹和下降因子，无移动除点残项。该留数无穷非零仍缺。

完整原群的全深度比较、固定共同级数与全素第三位见R2、R3、R4及GAPS；它们已有返回原Q通常群的接口，缺无穷非消失。#17 R16（7a32a4bbcad6dd0a7368dd87ae3f30767fde9192，平滑校正8c8a7824d115b1857550c18a98eb55c1c838d168）已将#14 R27原中央Cauchy平均的任意非零接到通常有限性，无需先证单位。

R22（b6800842c9800fbf6e9921e141d62fa64f583e02）用T5、T11及真实Up导数确定不规则权一h的四CM分支与去p Hecke像；二三阶各支可独立。两Gaussian分支的真实原f投影互为变量反演，阶均≥2，故一个明确非零的q级数切向量投影为零。已付最小导子、2/3处g(q24)测试、四Katz标签及Hsieh正文确实容许(2,1,1)的插值域。四支和四高度的p集相同；仍须真实Euler类比较。

R23（134ee2b9a0ed97a396e513f6a2c2f7a4da2e2dec）原P在整条反圆分轴恒零。真正首圆分法向Q=B137·ι(A219)−A137·ι(B219)，A为原signed Rubin坐标、B为原类反号横导数；同时无限迫ord_Z Q≥6。BKO已刊正交及符号、原两扭曲、严格LT参数的唯一主部均已核；[Z^r]Q(r≤5)有原Hasse单系数公式。实际这些系数的无穷非零仍缺。

R24（d54cfe5aa970a72353cc1c22bb62c524e5f814ef）用已刊Amoroso–Zannier高度下界、Minkowski小关系和固定μ_{p+1}惯性轨道，证明任意固定r个独立原函数在全部大惰p、任意p幂深度及prime-to-p辅助扭点处的值，在F^ab×/p^h对所有h均独立。包括两原R_d及i旋转。每个原R_d在标量tame群上至少floor(log p/(4loglog p))个角色非零；仍不选中原ω/ω^p或射线导数。

R25（本次提交）直接在Ohta全普通塔构造同一个几何对角类，并确定四CM枝上的重数晶格：常数为(x,y,x+y,x−y)。BSV原始几何图在最后h特征投影前已定义；用经典balanced点、实际f监管及AH已刊紧通常Selmer零定理，证明两原椭圆分量在四枝的中心类全部零。mM=sA⁴，而sM真包含其中，不能未经证明共同除s或把分支首导当非零。已亲读BSV(87)/(98)/(154)–(156)、Lemma7.2/Prop7.3与AH Th2.4.17。

专职全局代理维护GAPS.md，继续原配对的全局次级杯积与固定高度输入。原参数完整p²整性笔记（00e3d877c567974717fc9952be256978c395136b）只对原E1参数给代数化；原坏标量到此前提的桥未付。实际低阶配对另用小规模整数模计算寻找可证明的统一式，有限素结果不算目标。四枝真类已定位后，继续真实导后类的归一与非消失。

## 规则与执行回执

最近成功真实 pull：公开 83e5ec9244782a0efee76860771e5184668b6d5f；私库 983bb625fbfebd383f9d9f68d733ee6a9fee1524。公根18/私根17已读，保持gpt-6.2-astra/ultra专职全局代理。公根blob b9484a599d60e395cafa7258690df32bca330fc2、本题README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b未变。API核对不计作pull。

当前tree:0/depth1/sparse副本：/workspace/scratch/b35540da26a0/rank2-two-sha-a091/{public,private}。早期环境故障、API恢复和批量notes自动审批中止的完整记录见log；现只逐篇核查并单独推送公开来源及本题新推导，未重复批量动作。私库18:28前真实pull成功，root blob f91824ac60d4bc6180e9920d249caacfde83f714未变。

来源目录只读；每条完整结论单独发表并在issue附SHA；根掌管refs和本会话主文件，代理只建不更新refs的blob。HANDOFF<10KB、单MD<100KB，令牌不入文件。
