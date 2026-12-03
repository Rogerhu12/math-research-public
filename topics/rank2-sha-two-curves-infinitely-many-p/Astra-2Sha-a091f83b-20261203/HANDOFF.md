# 交接：Astra-2Sha-a091f83b-20261203

## 目标、状态与协调

固定 E137、E219，证明无穷多个素数 $p$ 上至少一条的通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标未完成，继续研究。** R1–R29、R31–R38已逐条整理发表，#16登记提交号。无穷素数的联合非消失/增长上界尚未证明。完成后的几乎所有素数消失与剩余有限素数的主部有限性也未解决。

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
- R26：原C³及首齐次式是规范全局三重Massey积，H²由唯一p处同构检测；indeterminacy为零。η=+时U的Bockstein给具体非零商基，η=−时另有p-unit基。尚未计算实际Xi在该基的跨p比例。

- R27：原局部模m³的有限商以维数12证完备，完整标记和整数卷积在Actions run47097178114两job成功。原P mod7首项C³，mod11首项C³Z+CZ³（各差非零标量）；仅两个素数，无横向推断。脚本、参数和输出哈希见正文，原始数据不入库。
- R28：原BSV正规中心非零等价通常主部有限，仅限p≡1 mod4、χ137=χ30003=−1的1/8素类；e=2t+τ中τ长度不冒充因子数。实际AH整塔/固定(2+i)平滑与原Robert的整单位比较、坏时U³及单p层二次范数为p次幂则适用所有大普通p。未证明无穷p的原乘积非幂。

- R29：原纯C³的估值等于两曲线原signed二次系数外积的估值；同一原全局类的两个signed像只有一个共同单位倍。原Manin精确运行给两曲线正号二次系数在7、11均为单位；PR整主猜想与无有限子模推四个通常Sha主部均零。仅两个素数，不完成横向目标。
- R31：两原once-C-divided单源杯积全形式盘有global primitive；中心差Xi在H¹/kerβ唯一，−[C³]P=invβXi。η=+时核为原圆分单位的Solomon导出p-unit，U给商基，Xi比例未计算。

- R32：固定三有理函数的Chow/Bloch类给两独立除点纤维的整分布，分母界与p及层数无关。完整边界是原杯积加两个移动项，均保留；尚不能从整体primitive减掉两项后直接认作R31的两除参primitive中心差。

- R33：η=−的惰素上两个Gaussian Bockstein独立，二维global H²只剩中心、H¹中心像零。两原未除源的two-sided primitive差Xi(T)唯一，Q=b_p ord_q Xi，b_p非零。§5（6ce89d95dc32e17e298efc73ad187dc05b1abe45）给有限局部式：B=(L[T]/T⁶)[c,z]/(c,z)²上两实际primitive中心差d，locXi=d−κ(p)λ_J(d)/λ_J(p)；λ_J(p)≠0。只取中央primitive不够，前六阶无穷非零未付。

- R34：在整两变量global复形中，实际Z_d^R是signed maximal minors的整单位倍。usual Sha[p]非零迫所有残余二次项分别消失；纯轴经精确π Euler因子消去，给单barπ²除点群上所有degree≤2加权原R_d乘积为p次幂。任一非幂将证整个usual主部零；无穷p非幂未付。

- R35：固定p≡−1 mod20ab素类的原C³等于两moving Hilbert测度的精确环带积分。实际半线性反对称杀全部深层modp项，只余非Fp斜率的level2测度差及明确首Witt权。U^600与vertical逆项抵消；原积分的无穷非零未付。


- R36（5c1e0f2da4cf59340411068a859b0c8d6c23dee5）：F=Q(i,√D)上新增J反圆分H，诱导到K的真off-diagonal变形交换两原字符。strict-w/full-w′全局det D满足D(C,Z,0)=unit·det(locXa,locXb)，原Q=unit·∂C D(0,Z,0)，总阶也相同；H−rC在w为非零unramified方向。原CM类型仍supersingular；不套J-ordinary/Katz主猜想。

- R37（44237aa026b569df3ad56dbd3041969580203aee）：全部大惰p，原X_d∈I³使完整punctured E上的实际Z/p^h Lang字符平凡；每原mark惯性=±2乘同一惯性。正Frob^M Greenberg、真周期tame lifts、全部unramified闭点均保留。反向用p-rank0和原pair ord≥3消constant。

- R38（5ca82a238c70a2908a2731ee1d7f15166c23e9cc）：h=1,n=2移真实σ_u得到指定D=∏(σu⁻¹R_d(P₂))^{Nu·m(u)}，其Hilbert字符降至k[ϖ]/ϖ^e。惯性为AS方程Σ_{p∤l}c_l/[-1](x)^l，Swan是最大非零l；tame ω、ω^p排除unram ω^(p+1)，故惯性0⇔D局部p次幂。所有二次D为幂⇔原X_d modp∈I³。这是精确等价，未证明跨p非零。

#17 R16（7a32a4bbcad6dd0a7368dd87ae3f30767fde9192，平滑校正8c8a7824d115b1857550c18a98eb55c1c838d168）已把#14原中央Cauchy平均任意非零接到通常有限性，无须单位。已读#17 R17/R18原U障碍和BF固定交叉，以及#14 R33全中央指标整除；各原位剩余比较保持未付。

专职全局代理维护GAPS.md。当前推进：三变量严格复形的实际自对偶及torsion长度上界；原Lang/AS的Swan系数接#17 R26固定项数算子收缩；普通单轴乘积的unramified线须保留Frobenius descent及ordinary étale线。上述新推导未完成者不作已证。#17 R25指出7/11有限结果不可外推，11的原cubic只知模11零，不是p-adic零；已沿此精确范围引用。

## 规则与执行回执

最近成功真实 pull：公开 51156004ab8fb08ccc76d3681a3fd16cdc791587；私库 4ae6b2e9a878be1c698657b328b306303ebcb93d。公根18/私根17已读，保持gpt-6.2-astra/ultra专职全局代理。公根blob b9484a599d60e395cafa7258690df32bca330fc2、本题README blob 4efd0d91f756df1546b584bfcb5a0b57dd2a821b未变。API核对不计作pull。

当前tree:0/depth1/sparse副本：/workspace/scratch/b35540da26a0/rank2-two-sha-a091/{public,private}。早期环境故障、API恢复和批量notes自动审批中止的完整记录见log；现只逐篇核查并单独推送公开来源及本题新推导，未重复批量动作。私库19:22已核实真实pull成功，root blob f91824ac60d4bc6180e9920d249caacfde83f714未变。

来源目录只读；每条完整结论单独发表并在issue附SHA；根掌管refs和本会话主文件，代理只建不更新refs的blob。HANDOFF<10KB、单MD<100KB，令牌不入文件。

20:13执行环境断开。20:38重试仍明确 unavailable；用已授权的小文本API逐篇提交，未使用失败的update_ref孤立对象。最新API核公开3adbc89c700c871a05e642d8fab6d565e01e0b11、私库90807ea00bc1eb5ec5f178953c2f52b9d0a97e67，三README blob均未变。API不计真实pull；环境恢复后立即补pull并处理本地未推的R34重复提交，不能把API读点充作pull。
