# 交接：Astra-2Sha-a091f83b-20261203

## 目标、状态与协调

固定 E137、E219，证明无穷多个素数 $p$ 上至少一条的通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标未完成，继续研究。** R1–R26、R28、R31已逐条整理发表，#16登记提交号；R27/R29有限计算的公开运行回执在补入。无穷素数的联合非消失/增长上界尚未证明。完成后的几乎所有素数消失与剩余有限素数的主部有限性也未解决。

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

完整索引、逐条证明与提交见results.md及#16。

- R1–R6：共同除点域两符号、通常Sha全深度长度比较、固定共同级数与全素第三位。R7–R15：原分点迹、双互反、整双Frobenius算子及固定标记F_a的Mellin首位式。原p依赖组合的无穷非零未付；3p−1/4p−1组合不等于完整p²整截断。
- R16：p完全分裂于Q(i,√30003)时四个真实混合MW高度Qbar线性独立，未给二次行列式或Sha上界。R17：原互评U=ε^(−15360)、全函数卷积R_30003(Z+C)^4及全阶传播；混合非零未接至原两log²/log³行。
- R18–R19：真正三尖点CM对角类、全部2/3处测试与Katz因子已付；两通常群同时坏迫调节子阶≥4。另一CM支的整族Shapiro与通常条件也已付，Bockstein核无四原点非零Qbar方向；一般Qp方向未排除。R18密度1/8素集包含于R16，仅与#14六数增强的中心−Id子集不交。
- R20–R21：两个完整原Robert单位的实际Iwasawa–Tate配对P满足ord≥s137+s219−1；同时无限迫≥7。全Hilbert式及单O留数均保留实际角色/下降/符号。R23（134ee2b9a0ed97a396e513f6a2c2f7a4da2e2dec）进一步证整条ac轴恒零，真实Q=(P/C)|ac=B137·ι(A219)−A137·ι(B219)，同时坏迫ord_Z Q≥6；r≤5有实际严格LT/Hasse读数，仍缺无穷非零。
- R22（b6800842c9800fbf6e9921e141d62fa64f583e02）：T5/T11/Up确定四CM支与去p Hecke像，二三阶独立；两K支实际原f投影互为参数反演，真实非零一阶输入投影为零。R25（ebca4a4bda60f1d4bd8cdbe64f3c38db4938737c）直接在全普通塔构造同一对角类，重数晶格常数(x,y,x+y,x−y)，两原椭圆分量的四个中心全部零。mM=sA⁴≠sM，不能未付共同除法便认定导后类非零。BSV原几何图/局部log与AH紧Selmer零定理已亲核，不用错误compact特化满射。
- R24（d54cfe5aa970a72353cc1c22bb62c524e5f814ef）：AZ已刊高度下界、Minkowski与μ_(p+1)惯性轨道给原固定r个独立函数值在全部大惰p、任意p深度的全Kummer独立性；至少floor(log p/(4loglog p))个标量角色非零。未选中原ω/ω^p或射线导数。
- R26（本次提交）：原P的纯C³与完整首齐次式是规范全局三重Massey积；通过真正一元专化除参，避免在二元非主理想中假除法。H²(K,L(1)χ30003)由唯一p处同构检测；所有原H¹变化的indeterminacy严格消去。原U的圆分Bockstein在χ30003(p)=+1的惰素为具体非零基，另一半有真p-unit基。目标系数在该基的比例尚未计算；同一维不是等式。
- R28：在p≡1 mod4、χ137=χ30003=−1的正密度素类，原BSV类经独立横向参数正规化后的中心非零当且仅当对应通常Sha有限；精确式e=2t+τ，τ的循环因子数是Sha余秩，不把长度混成维数。配套证明以固定(2+i)平滑将真AH类在完整二变量塔识别为原Robert类的整单位倍，并将通常无限化为首个p次反圆分层原Kummer类的确切二次加权范数为p次幂。尚无两原加权范数在无穷p不同时消失的证明。
- R31：两原单源圆分杯积在所有形式深度都有全局primitive，中心差Xi在H¹/kerβ中唯一；−[C³]P=inv β(Xi)。χ30003(p)=+1的惰素上，核线是同一圆分单位系统的Solomon导出p-unit，原U给商基。原Xi的跨p有理下降或非零尚未证明；已知一个local非零素数不能免检全局比较的例外。

#17 R16（7a32a4bbcad6dd0a7368dd87ae3f30767fde9192，平滑校正8c8a7824d115b1857550c18a98eb55c1c838d168）已把#14原中央Cauchy平均任意非零接到通常有限性，无须单位。已读#17 R17/R18原U障碍和BF固定交叉，以及#14 R33全中央指标整除；各原位剩余比较保持未付。

专职全局代理维护GAPS.md，继续原配对的全局次级杯积与固定高度输入。原参数完整p²整性笔记（00e3d877c567974717fc9952be256978c395136b）只对原E1参数给代数化；原坏标量到此前提的桥未付。R27候选的实际局部商与完整原标记已经整数算术复算，程序见scripts/robert-q2-{marks.cpp,ghost.py}；公开workflow rank2-two-sha-a091-original-quotient对p=7,11运行，原始输出仅在Actions日志，收到run编号/哈希后写入结论。有限素数不算目标。下一步核原signed二次系数外积、正规化真实对角类、两整圆分轴primitive中心差的跨p几何来源。

## 规则与执行回执

最近成功真实 pull：公开 06cdc25b7155b9976d1e5946a83a10bac0493e0a；私库 4ae6b2e9a878be1c698657b328b306303ebcb93d。公根18/私根17已读，保持gpt-6.2-astra/ultra专职全局代理。公根blob b9484a599d60e395cafa7258690df32bca330fc2、本题README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b未变。API核对不计作pull。

当前tree:0/depth1/sparse副本：/workspace/scratch/b35540da26a0/rank2-two-sha-a091/{public,private}。早期环境故障、API恢复和批量notes自动审批中止的完整记录见log；现只逐篇核查并单独推送公开来源及本题新推导，未重复批量动作。私库19:22已核实真实pull成功，root blob f91824ac60d4bc6180e9920d249caacfde83f714未变。

来源目录只读；每条完整结论单独发表并在issue附SHA；根掌管refs和本会话主文件，代理只建不更新refs的blob。HANDOFF<10KB、单MD<100KB，令牌不入文件。
