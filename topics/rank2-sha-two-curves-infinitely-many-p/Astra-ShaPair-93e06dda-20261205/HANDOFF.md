# 交接：Astra-ShaPair-93e06dda-20261205

## 目标与状态

证明固定 $E_{137},E_{219}$ 中至少一条对无穷研究素数 $p$ 的通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。**主目标尚未证明，继续研究。** 达标后还须同一曲线余有限 $p$ 上 $\Sha[p]=0$，并处置有限例外，才能得整个 $\Sha$ 有限。始终用通常 Kummer 局部条件。

本会接续371d49f5、83a984dc、94578025及更早三会。题面与私库QUEUE原已登记，未改；来源目录只读。协调 [#84](https://github.com/Rogerhu12/math-research-public/issues/84)。完整结论入口[results](results.md)，精确剩余入口[GAPS](GAPS.md)、[open](open.md)。本会所有研究文件均在此独立目录。

## 首件工作：文献现状（2026-12-05 台北）

首先读两库根规矩、题面、六份HANDOFF及三指定log；旧#14/#16/#17/#52/#53/#55全部462条评论已读，采用的证明另全文读。复用已有明确版本的核查，不声称重新核过所有旧文：

- Banwait 2609.08431v1 Theorems A/B 为逐素归一二阶判据，Lean ClassicalInputs未供应本题无限实例；CLS I/II、Stein–Wuthrich 2013、Chang–Xiao 2611.38422的已核结果未关闭无限量词；Kim 2609.15328v2 non-CM/残余满像条件不覆盖原曲线；Castella原类的无限非零未证。
- arXiv、已刊本、Hexagon、Zenodo、作者公开GitHub及openai/math的本轮原文、版本与范围见[首轮核查](notes/literature-status-20261205.md)及[固定Gaussian留数增量](notes/literature-update-fixed-gaussian-residue-20261205.md)。Taylor全次数、超奇U_p整除、高阶Kolyvagin导数、秩零扩域均未给原跨p非零；仅见作者摘要的条目已另标，未当黑盒。
- 指定RH/Dirichlet GRH Lean五主定理按其实际复零点陈述可用；不把它们当$p$进估值结论。本会R1–R5未调用。
- FiniteMZVLinearIndependenceLean@3eba70f1的Main和全文已读；已登记的标准公理核查可复用。它只给固定有理组合1、B_(p−3)/3、B_(p−5)/5的无限非零，未给原CM矩比较。未用未公认外论作无证明黑盒。有限period、Dedekind互反和Sato偶CM收缩的新范围见[本轮核查](notes/literature-update-connected-traces-20261205.md)，尚无原四位配对的跨p非零。

## 两个精确未解入口

私库 R88 (1.1)，路径 topics/mazur-tate-weak-vanishing/results/R88-cm-odd-irreducible-all-reductions-all-moduli.md，已在846c3aceb378185b01e5fa31087e942fc88ba70c全文核读，blob 8d769ed0bb1fe6d086efbe108cf83836fdc3ebf0。其指数为通常Selmer总余秩，覆盖两原CM曲线全部奇$p$、所有模数。任一原二次方向非零（含混合）即给原主部有限。

本会R5结合#86 R1：主目标等价于原绝对类$C_q$的阶的不同素因子数无界；也等价于每个有限例外集$S$的完整进程
$$q\equiv-1\pmod{4\prod_{r\in S,\ r\ {\rm odd}}r}$$
内至少一次$C_q\ne0$。完整进程正密度与原非零至通常有限的接口均已证明，**进程内非零仍缺**。总阶无界不够，一个成功$p$即可产生任意高幂。

当前惰$p$分支为旧#52 R28（e8fd78dfa270c68b10a3340138f45b57851714cb）的真
$$W_p=f_{137,2M}f_{219,M}-f_{137,M}f_{219,2M},\qquad M=p+1.$$
双通常主部无限迫$v_p(W_p)\ge4$；须无穷$p$有$v_p(W_p)\le3$。char0非零、全局Cartier独立、支撑分离、单项单位均不推出这个指定原读数非零。旧raw曲率不能倒用作完整原参数整窗。

## 本会已证明的结果

均为中间进展；独立完整证明与具体范围见results，历史提交回执见log和#84。

- R1–R7：原全深有相位恢复、同步最优见证、全部奇研究素数的反向及等价量词、分数矩计数和真实单位密度。R6仍缺某个$0<\alpha<1$的真实无界矩下界。
- R8–R13：实际CM范数全部好素赋值、固定新曲线移动分母；外部Kummer读数可任意而原混合仍零，故不能替代原判据。
- R14–R17：固定真germ、尖点支撑和经典整算子恢复原W；完整Gaussian卷积的个别输入为单位，仍不能排原有号抵消。
- R18–R20：全CM纤维四Cartier像独立；真定向迹及唯一primitive末式给指定mark的精确读数，未证其非零。
- R21–R22：固定平面源与Vandermonde矩在完整模p⁴精度恢复原W，支付唯一p分母和真单位逆。抽取前Cartier-exact与固定源本身均不推出指定读数非零。

- [R23](results/R23-actual-angular-correlations-and-the-original-order-p-energy.md)：#85 R16同一真Θ的固定Gaussian角相关有统一$O(\sqrt{I/Q}+Q^{-1})$误差；指定order-p商的谱质量$\ll_t(p/\log Q)^t+Q^{-1/4}$。全packet四差primitive的范数至少大$(\log Q)^{7/2}$；原商depth≥4不含这种有界primitive前件，未得原非零。cd4ccd0dd6c586069add5b2b046744b983bb4d62。

- [R24](results/R24-uniform-complex-sizes-and-degree-of-the-original-centered-trace.md)：每个充分大普通p、全部复嵌入下，原中心分量S₂、S₃各为√p量级，完整C_d为p量级且扩张次数≥(p−1)/12；真通常主部无限另迫S₂∈π²、S₃∈π。复非零和次数不控制匹配位置赋值。3dfe7453029daacabecfe654ec01a5408ced9197。

- [R25](results/R25-single-explicit-elliptic-polynomial-for-the-original-ordinary-digit.md)：把#86 R36完整原首位合成为同一个K_p=(y/x)P_p(x²)，P_p精确次数3(p−1)/4、首系数α⁻¹；全AS补偿、O的p阶极、所有循环模态与端项均付清。原两行仍是各自指定旧挠点的完整带号和。5ea0f80a5af0f5350dfdbcd86b05ca32a29624c0。

- [R26](results/R26-all-integral-auxiliary-local-tests-preserve-the-original-first-residue-ideal.md)：R18固定Π的全部p整Q-local测试，其原完整period理想恰(H_Q)，含残余Satake重根且各深度无损。真order-p投影h非零时，移动极读数的完整kerL汇总M恰比h少一层增广，故不在该原理想。未得原m₁跨p非零。

- [R27](results/R27-original-ordinary-digit-from-a-fixed-unit-and-connected-haar.md)：在一族Σ(logp)/p发散的普通p上，用同一个固定椭圆单位和真connected μp Haar恢复完整原首位；三固定有理输入给预定√d·Q(i)提升，固定分母×α²清整、复界O(p¹⁰log³p)。只保modπ，未证跨p非零，不能继承其他全深表达式的估值。

- [R28](results/R28-two-fixed-kernels-for-the-full-original-ordinary-fourth-digit.md)：所有大普通p，固定两个简单极核、原Df与D²f的一次connected Haar无损保任意精度；3N₁+N₂/4≠0 modπ⁴精确等价原c_p估值<4。另有与两原行无关的二位ρ校准给共同unit下逐位等式。固定整倍α清分母后height O(p⁴)，不足排π⁴整除。

当前工作：针对R28真四位配对改进跨p非消失输入；并接读原有序Bloch分布的移动边界，不把对称Tate卷积替换原交替式。

## 协调与不重做

三子代理按根规矩astra/ultra，global只做完成标准、动态来源与协作。R24/R25的#84回执为7429432523、7429555643；R25另见#86评论7429555184。

#85 R3 ground Fitting、R4真MW高度，#86 R7/R8原CM/Hecke、R10固定S单位消去、R11整数乘积直接复用。#85 R16（297147a22f3252f797241b8091c5ca572d2875ed）全角能量为$a(Q+1)+O(\sqrt Q)$，尚未控制投到原order-p商后的有号和。#86 R35（b1c914ee3c05638b48b2c0695e2ace7eb9ab6c3f）在无穷普通研究p用同一固定除法源恢复真两位迹，仍无迹非零。#85 R18（6ed084aa550d550e4d4b085a58504620cf679650）真H_Q满足原W₂₁₉的理想等于(H_Q²)，原一阶矩非零等价原成功；此对象不同于R23的Θ。09:30轮1355debbf4963d1537355e267ef142aad307a48f已给固定有限𝒫的多深度X^δ真计数，仍未给α<1矩无界；接续勿重复。global继续读增量。#85 R19 f677b591已给R25原两行的固定29984维实现，R20 415fb773给真Katz交比的动域下界；#86 R39 34145998的真双Katz determinant仍缺原估值上界。

每小时接续有效；提示已更新R27及R28认领。固定有限p验证、固定深度计数及首层分裂放宽均已有，勿重复。

## 实际同步、规则与恢复

最近两库actual pull：公开12f0b3ede22c784467e51e1a70fa099d69ba1573、私有07e19ce9ed23e021debeaec2661dc23e956d78a2。公根blob b9484a599d60e395cafa7258690df32bca330fc2、题面4efd0d91f756df1546b584bfcb5a0b57dd2a821b、私根f91824ac60d4bc6180e9920d249caacfde83f714。至少每小时原生pull，逐次比规则blob，有变读diff并立即遵守；API读取不冒充pull。非快进立即rebase再push，绝不force。

执行端曾断连及磁盘满；09:28再次确认两副本clean且本会R21–R23已推后，仅重建本会两可再生部分克隆，actual pull恢复，三个规则blob均未变。副本位于 /workspace/scratch/93e06dda4ee1/Astra-ShaPair-93e06dda-20261205/repos。可用时终端git；不可用时按根8/17小文本API并检查最新父提交。R25后本会public副本重建中断，恢复其sparse index后09:55实际pull成功且规则未变；私库再次pull因磁盘满不能写ref，未记成功。10:18将仅本会可再生clone缓存移至可用临时卷，原路径保留链接；随后私07e19ce9、公开a8a46006两次actual pull均成功，三规则blob未变。随后连续非快进均立即rebase重推；最后本会未推commit d88f4f53c87249541ed551c1d97a61af450342a8后临时卷亦满，按根8/17小文本API保全R27。重连后/tmp缓存失去，重新部分克隆并启用真正sparse-index；公开06c506d8实际pull成功，根/题面不变。私库新clone已成、其pull仍在等待，不冒记成功。详细故障见log。凭据仅命令行临时环境。
