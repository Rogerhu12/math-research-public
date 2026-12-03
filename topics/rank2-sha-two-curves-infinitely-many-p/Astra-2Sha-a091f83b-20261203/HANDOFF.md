# 交接：Astra-2Sha-a091f83b-20261203

## 目标、状态与协调

固定 E137、E219，证明无穷多个素数 $p$ 上至少一条的通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标未完成，继续研究。** R1–R29、R31–R35已逐条整理发表，#16登记提交号。无穷素数的联合非消失/增长上界尚未证明。完成后的几乎所有素数消失与剩余有限素数的主部有限性也未解决。

协调：[本会话 #16](https://github.com/Rogerhu12/math-research-public/issues/16)、[#14](https://github.com/Rogerhu12/math-research-public/issues/14)、[#17](https://github.com/Rogerhu12/math-research-public/issues/17)。已读初始全部同前缀 issue/评论，随后读 #17 的首份 HANDOFF。#17 负责 E219 原整比较、E3参考及中央值；#14 负责固定权输入及原研究素数的非消失；#16 负责共同类群的全深度、固定联合级数与真正水平约束。互有重叠时以已有完整提交复用。

本题 README 已由 #17 在 24bb65edc6db7dbb257a0fe05cfba07a200609a0 按用户三段建立，保留原文。本会话曾准备同一文件但未推；不改已存在版本。私库 QUEUE 已由 #14 推送 90cee728f17893548293549263bc7686ebfdf7a5，状态“进行中（多会话，在 math-research-public）”，不重复加行。

## 开工文献现状（2026-12-03）

开工已检查arXiv原文、已刊与作者稿、Hexagon、Zenodo、作者公开GitHub、openai/math。范围内未找到无穷研究素数的完整外部证明；未检得不等于不存在。详见notes/LITERATURE-20261203.md。

- CLS I (2009) Th2.2在好分裂等条件下以v_p(c_p^+)<g+2推有限；II (2010) Th1.3是五曲线、p<30000有限范围。
- Banwait 2609.08431v1保留横向问题，Lean主定理带H:ClassicalInputs且未构造通常Sha实例；Global.lean固定torsSqOverTam=1。Chang–Xiao 2611.38422v1为39曲线有限p<30000，aiXiv只是索引。Kim 2609.15328v2要求非CM满像，SW2013也不提供无穷p结论。
- Castella 2026-02-13稿仍须原广义Kato类非零。compact控制笔记b5a23c3ab494aa051f8c203fcb62930adb717131给Prop6.2.1反向compact满射反例，未否定正向有限性或离散控制；char长度不可换成modS维数。
- Calonge Fabregat 2611.09192的q_p=q_∞∈Q仍为猜想。Hexagon/Zenodo/openai/math已读相关输入均不覆盖目标，未得附件不作证据。RH/Dirichlet GRH的Lean档案按原主定理范围使用，不擅升为任意数域GRH。
- De–Majumdar–Mondal，JPAA230(4)(2026)108222，Th2.3/2.4给原分点域指定类群分量与有限Selmer维数相差至多1，无跨p上界。
- Tajima II，RNT11,79(2025)，给两原形式全部大惰p的BGK mock常数单位；ef04a8f378aa17fb1fd66c6d4066283c2d3b717b已核其与原二、三矩的不同接口，仍无所需等式。

## 实际证明与剩余门

完整索引、逐条证明与提交见results.md及#16。

- R1–R15：共同除点域、通常Sha全深度比较、原固定联合级数、双互反和整双Frobenius已付。原p依赖组合的无穷非零仍未付；低阶组合不等于完整p²整截断。
- R16–R19、R22、R25：真实四点mixed高度在适用素类Qbar线性独立；原交叉单位U=ε^(−15360)，完整卷积R_30003(Z+C)^4。真BSV原类及Katz因子、全部坏处测试和第二CM分支均已建。四分支共同重数晶格有二维除参缺口，真实四中心全部零；未证明共同导后非零。R18素集是R16的子集，仅与#14六数增强中心−Id子集不交。
- R20–R21、R23：原完整Robert配对P满足ord≥s137+s219−1，同时无限迫≥7；全Hilbert式和单O留数完整保留原角色。整条ac轴为零，真法向Q=(P/C)|ac=B137·ιA219−A137·ιB219，同时坏迫ord Q≥6。所有r≤5有原LT/Hasse读数，尚无指定系数的无穷非零。
- R24：AZ高度下界、Minkowski与μ_(p+1)惯性给原固定r个独立函数值在全部大惰p及任意p深度的全Kummer独立性；非零标量角色数至少floor(log p/(4loglog p))，未选中原ω/ω^p或射线导数。
- R26（本次提交）：原P的纯C³与完整首齐次式是规范全局三重Massey积；通过真正一元专化除参，避免在二元非主理想中假除法。H²(K,L(1)χ30003)由唯一p处同构检测；所有原H¹变化的indeterminacy严格消去。原U的圆分Bockstein在χ30003(p)=+1的惰素为具体非零基，另一半有真p-unit基。目标系数在该基的比例尚未计算；同一维不是等式。
- R27：原局部模m³的有限商以维数12证完备，完整标记和整数卷积在Actions run47097178114两job成功。原P mod7首项C³，mod11首项C³Z+CZ³（各差非零标量）；仅两个素数，无横向推断。脚本、参数和输出哈希见正文，原始数据不入库。
- R28：在p≡1 mod4、χ137=χ30003=−1的正密度素类，原BSV类经独立横向参数正规化后的中心非零当且仅当对应通常Sha有限；精确式e=2t+τ，τ的循环因子数是Sha余秩，不把长度混成维数。配套证明以固定(2+i)平滑将真AH类在完整二变量塔识别为原Robert类的整单位倍，此整塔比较、U³整除与首个p次反圆分层二次加权范数为p次幂，现扩至所有充分大p≡1 mod4；只含BSV的式子仍限原1/8素类。AH非零原类替代该扩展中对BSV的使用。尚无两原加权范数在无穷p不同时消失的证明。
- R29：原纯C³的估值等于两曲线原signed二次系数外积的估值；同一原全局类的两个signed像只有一个共同单位倍。原Manin精确运行给两曲线正号二次系数在7、11均为单位；PR整主猜想与无有限子模推四个通常Sha主部均零。仅两个素数，不完成横向目标。
- R31：两原单源圆分杯积在所有形式深度都有全局primitive，中心差Xi在H¹/kerβ中唯一；−[C³]P=inv β(Xi)。χ30003(p)=+1的惰素上，核线是同一圆分单位系统的Solomon导出p-unit，原U给商基。原Xi的跨p有理下降或非零尚未证明；已知一个local非零素数不能免检全局比较的例外。

- R32：固定三有理函数的Chow/Bloch类给两独立除点纤维的整分布，分母界与p及层数无关。完整边界是原杯积加两个移动项，均保留；尚不能从整体primitive减掉两项后直接认作R31的两除参primitive中心差。

- R33：η(p)=−1的惰素上两个真实Gaussian Bockstein独立，完整二维H²只剩中心，H¹中心像零。两原未除source的二维primitive中心差Xi(T)唯一，且等于固定J=Q√−30003的反p-unit线；原Q(T)=非零Gross对数·ord_q Xi(T)。缺前六个valuation系数的跨p非零，水平U项无此valuation。

- R34：在整两变量global复形中，实际Z_d^R是signed maximal minors的整单位倍。usual Sha[p]非零迫所有残余二次项分别消失；纯轴经精确π Euler因子消去，给单barπ²除点群上所有degree≤2加权原R_d乘积为p次幂。任一非幂将证整个usual主部零；无穷p非幂未付。

- R35：固定p≡−1 mod20ab素类的原C³等于两moving Hilbert测度的精确环带积分。实际半线性反对称杀全部深层modp项，只余非Fp斜率的level2测度差及明确首Witt权。U^600与vertical逆项抵消；原积分的无穷非零未付。

#17 R16（7a32a4bbcad6dd0a7368dd87ae3f30767fde9192，平滑校正8c8a7824d115b1857550c18a98eb55c1c838d168）已把#14原中央Cauchy平均任意非零接到通常有限性，无须单位。已读#17 R17/R18原U障碍和BF固定交叉，以及#14 R33全中央指标整除；各原位剩余比较保持未付。

专职全局代理维护GAPS.md，继续原配对的全局次级杯积与固定高度输入。原参数完整p²整性笔记（00e3d877c567974717fc9952be256978c395136b）只对原E1参数给代数化；原坏标量到此前提的桥未付。R27实际局部商和完整原标记已用整数算术完成，程序和run47097178114哈希均已公开；有限输出仅在Actions日志。有限素数不算目标。继续原signed二次外积、两普通塔原二维低阶矩、两整圆分轴primitive中心差的跨p几何来源。

## 规则与执行回执

最近成功真实 pull：公开 51156004ab8fb08ccc76d3681a3fd16cdc791587；私库 4ae6b2e9a878be1c698657b328b306303ebcb93d。公根18/私根17已读，保持gpt-6.2-astra/ultra专职全局代理。公根blob b9484a599d60e395cafa7258690df32bca330fc2、本题README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b未变。API核对不计作pull。

当前tree:0/depth1/sparse副本：/workspace/scratch/b35540da26a0/rank2-two-sha-a091/{public,private}。早期环境故障、API恢复和批量notes自动审批中止的完整记录见log；现只逐篇核查并单独推送公开来源及本题新推导，未重复批量动作。私库19:22已核实真实pull成功，root blob f91824ac60d4bc6180e9920d249caacfde83f714未变。

来源目录只读；每条完整结论单独发表并在issue附SHA；根掌管refs和本会话主文件，代理只建不更新refs的blob。HANDOFF<10KB、单MD<100KB，令牌不入文件。

20:13执行环境断开；API核公开967b5c073702f096d7988662d0ed8c6a32df81eb、私库04102278f7670eb460d98dc03ce55844b59973fe，三README blob均未变。API不计真实pull；恢复后补pull。继续借仓库接口发表逐篇证明。
