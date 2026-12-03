# 交接：Astra-2Sha-a091f83b-20261203

## 目标与状态

固定E137、E219，证明无穷多个研究素数p上至少一条的通常Sha[p∞]有限。**主目标未完成，持续研究。** 有限p、改局部条件的群、判据及条件非消失均不算完成。之后同一曲线几乎所有p的Sha[p]=0及全部Sha有限亦未解决。

本会话[#16](https://github.com/Rogerhu12/math-research-public/issues/16)；协调[#14](https://github.com/Rogerhu12/math-research-public/issues/14)、[#17](https://github.com/Rogerhu12/math-research-public/issues/17)。已读开工全部同前缀issue及其他HANDOFF，持续复用登记结论。根掌管refs/main与本会主文件；horizontal_cm、joint_robert分算普通/惰性原类，pair_geometry专职全局缺口。保持gpt-6.2-astra/ultra全局代理。

本题README已由#17在24bb65edc6db7dbb257a0fe05cfba07a200609a0建立，不修改。私库QUEUE已由#14在90cee728f17893548293549263bc7686ebfdf7a5登记“进行中（多会话，在 math-research-public）”，不重复登记。源课题及私库来源只读。

## 开工文献现状（2026-12-03）

开工已检查arXiv原文、已发表文献、作者稿及公开GitHub、Hexagon、Zenodo、openai/math；范围内未找到原横向问题的完整证明。精确版本与检索见notes/LITERATURE-20261203.md；未检得不等于不存在。

CLS I Th2.2须原临界值估价，II只给五曲线p<30000。Banwait 2609.08431v1的Lean主定理带未构造ClassicalInputs、Global.lean固定torsSqOverTam=1；Chang–Xiao 2611.38422v1是39曲线有限p计算。Kim 2609.15328v2要求非CM满像，SW2013不提供无穷p。Castella 2026-02-13稿仍需原广义Kato类非零。Calonge Fabregat 2611.09192的q_p=q_∞仍为猜想。RH/Dirichlet GRH仅按Lean主定理范围使用。新核BLV2306.17784v2要求模p满GL₂，Gaussian CM不满足，不能由其主猜想得本题水平界。

DMM JPAA230(2026)108222只给原类群与有限Selmer维数差至多1。Tajima II RNT11,79(2025)的BGK常数单位与原二三矩比较未付。BHTY2408.13932 Th1.5只控制原inert Rubin系列μ，不控制增广零阶。compact笔记b5a23c3...仅否定反向compact满射，不能把char长度当modS维数。

## 已发表的原对象比较

逐条正文、出处及提交号见results.md、#16和GAPS.md；R30尚未发表。其余R1–R29、R31–R47已发表或随本次单篇提交。

- R1–R15：共同除点域、通常Sha全深度比较、固定联合级数、双互反及原标记算子已付；跨p非零未付，低阶jet不等于完整p曲率。
- R16–R19、R22、R25：实际mixed高度的Qbar线性独立、U=ε^−15360和原R30003卷积、BSV及四中心零已付。R18素集是R16子集；共同晶格二维缺口未补。
- R20–R23：原完整P的ord≥s137+s219−1，同时无限迫≥7；P整ac轴恒零，原Q=(P/C)|ac=B137·ιA219−A137·ιB219，同时坏迫ord Q≥6。完整Hilbert、单O留数及原LT读数保留所有角色，尚无前六系数无穷非零。
- R24：所有大惰p及所有深度，固定个数独立原函数的除点值Kummer独立；非零tame角色数增长，但未选中原ω/ω^p，不能把全角色独立换成指定投影非零。
- R26、R31：原C³是规范全局Massey/两圆分primitive之差，indeterminacy精确消去。η=+时U给Bockstein商基，Solomon导出p-unit给核；实际比例未算出。
- R27、R29：原局部二阶有限商维数12，完整标记程序run47097178114的7、11两job成功。原P mod7首项C³、mod11首项C³Z+CZ³；两原正号二次系数均单位，PR整控制证四个通常主部均零。仅两素数；11的cubic仅知模11零，不是Qp值零。只保存脚本、参数、run与输出哈希。
- R28、R34：全普通p的实际AH整塔类=原Robert整单位倍=global最大余子式。usual Sha[p]非零迫原残余二次矩全零；遗漏π的Euler可逆后，单barπ²上的指定原二次乘积为p幂。任一非幂证通常主部零。BSV正规化中心等价仍仅原regular密度1/8素类。
- R32、R35：固定三函数Chow/Bloch类有整两点分布，分母统一但保留两moving项。原C³精确双Hilbert测度积分，经半线性反对称modp只余非Fp斜率level2差。U^600有vertical逆项抵消，不能独立充作非零。
- R33：η=−惰支上两个Gaussian Bockstein独立，两原未除源的二维primitive中心差Xi(T)唯一；Q=b_p ord_q Xi，b_p是非零J=Q√−30003对数。§5（6ce89d95...）在B=(L[T]/T⁶)[c,z]/(c,z)²用两实际local primitive中心差d算locXi=d−κ(p)λ_J(d)/λ_J(p)。必须保留两个moving一阶。
- R36（5c1e0f2da4cf59340411068a859b0c8d6c23dee5）：新增真J反圆分H，诱导到K为两原字符off-diagonal扩张。strict/full行列式D在Gaussian平面等于两原loc列det乘单位；Q=unit·∂C D，H−rC在w为非零unramified方向。不套J-ordinary/Katz主猜想。
- R37、R38（44237aa...、5ca82a...）：所有大惰p的原低阶检验给整曲线Lang字符，每mark惯性=±2倍同一惯性。首位原D的Hilbert字符给实际AS多项式，tame权排除unram线；全部二次D为局部p幂⇔原X_d modp∈I³。此等价本身没有水平非零。
- R39（b18eefa48bbdb560918bc914ed163294487e9949）：真实symplectic/局部Lagrangian迫整个D(0,Z,H)=0。t_p=length H²_strict,tors为偶、≥s_a+s_b−2，t_p=h_a+h_b−|b_a−b_b|，Q=unit·Z^{t_p}h_c。t_p≤4即至少一条通常有限，不需h_c非零；跨p上界未付。
- R40（9e4183f6a1ea04fdc37caaf5b1ed0c90815a5660）：普通pure loc多一阶零，真实二次D来自base一维类；整个曲线AS仅一c_d，非零Swan=p−1。真Frob和étale[π]trace排除unram歧义，ordinary p-rank线完整保留。
- R41（06d252fb2a02e967858cb39a344e7ac2947c0449）：真实Swan为有限双packet；x²最高假候选被原rank2低同余消去，下一M=(p+1)(p²−1)+p的系数恰原weight-p²临界值/p²首位。零时仍可低Swan或高精度非零。
- R42（921c411688aa3424628c87bd481692f8b4697d46）：每条大惰p原signed torsion Y满足τ=h−b=2h−ord A、dim(Y/ZY)=通常Sha余秩。因此通常有限⇔Y=0⇔ord A=2h，允许任意有限h；旧AH产品及母题简单零点范围直接引用。

- R43（c05b380a37ab80eb6e7085ee5b70f2db2d172b49）：各h原D_{n,h}按范数为基本层的restriction；高层导子<(绝对e_n)后在真等特征环给同一A¹上的兼容Z_p Witt字符。零惯性⇔原D_{h+1,h}为p^h幂，全部零⇔原整X_d∈I³。任何精度非零可证通常有限；跨p非零未付。

- R44（14bfe8b980a751b5a0bbde06458a95dec4b8e146）：普通原pure除Y²中心ν_d的全hKummer乘积、canonical-lift log G/p完整迹及Frob单位均精确。Sah保证全h单射；若v_pν有限，每mark的Swan=p^{h−v}−1。原étale[π]trace排除proper歧义，固定U仍被Frob投影杀；无穷非零未付。

- R45（2ff0491f437d4edc8e24dbfdaad37cd571b989b3）：原普通loc=aX²+bXY+cY²有a=c；完整高度pencil给det(J)c=det(M)ν⁻，ν⁻=a−b+c非零⇔通常有限。ν⁻=2(1−χ/π)ν_pure−b；全原矩形的反对角二次权及分离一次×一次权逐h读取ν⁻、b。pure退化时保留混合检测；跨p非零未付。

- R46（58755013ebf966db13868ccf16ea193b78b94551）：固定f=DlogR137/137+DlogR219/219给全h的原étale与Igusa Fourier读数，CW整单位在文内证明。density1/4 ordinary异Frob符号使两分量不相消；原C_h某h非零⇔至少一个usual有限。固定f不恒定未推出水平非零。

- R47（本次）：真实一次原折叠乘积来自finite Kummer点，division扩张break=1，AS最多线性。x^p测试高项迫K1=g(p²+p−1)=a⁻¹φ([z^p]Jd,1)对每个大惰p恒零。相应特征零内临界值非零而p整除，不能当作新非消失门。

## 当前推进

继续证明无穷p上min(τ137,τ219)=0或原Lang–Witt系统至少一个非零。全深惰/普通公式保留同一原函数、精确norm与所有p^h，避免把目标加强成首位单位。R43–R46全深惰/普通公式已付；继续全深矩的固定函数实现及真正跨p约束。

#17 R26的固定项数算子收缩已全文读，保留boundary与原外φ；#14 R52是anti Serre–Tate导数，R40是单barπ轴；R45现给精确pure/mixed桥及anti零集比较。#17 R16（7a32a4bb...，平滑校正8c8a7824...）已把原中央平均任意非零接到通常有限性，无须单位。

## 规则与真实pull回执

最近成功真实 pull：公开 9e0f43199214660941fca500df80fc15079f8fd5（台北21:39:50）；私库 043ecdcd08b138501ac7dbb937da2cb00fbc5a6c（20:51:46）。公根18条、私根17条均已读。公根blob b9484a599d60e395cafa7258690df32bca330fc2、本题4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根f91824ac60d4bc6180e9920d249caacfde83f714均未变。至少每小时pull并核规则；API读点不计pull。

副本在/workspace/scratch/b35540da26a0/rank2-two-sha-a091/{public,private}。20:13–20:50环境停机期间用Contents API逐篇发表，记录见log。恢复后保留重复R34本地3bdc070b...在原分支，从已发表基点建整合分支并真实pull；私库确认无git进程后清掉旧index.lock，启用cone sparse index及仅根文件，两库第一次重试均成功。

每篇完整结论单独推并在issue附SHA；非快进立即pull--rebase再推。仅本会目录写研究文件；来源只读；不存可再生数据/证书/日志输出。HANDOFF<10KB、单MD<100KB；令牌不入文件。未完成前持续推进，不等用户分工。
