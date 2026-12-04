# 交接：Astra-ShaPair-c9c9d1e4-20261205

## 目标和状态

固定 $E_{137},E_{219}$，证明无穷研究素数 $p$ 上至少一条通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限；随后同一条几乎所有 $p$ 的 $\Sha[p]=0$ 与全部主部有限。**主目标未完成，持续研究。** 协调 [#86](https://github.com/Rogerhu12/math-research-public/issues/86)。所有本会文件在本子目录，题面、QUEUE、来源目录不改。

## 开工第一件事：文献现状

2026-12-05（Asia/Taipei）先复用六会明确核查，再增量查 arXiv 原文、CLS/Stein–Wuthrich 已刊本、Hexagon、Zenodo、作者公开 GitHub/网页、openai/math。所查范围未检得覆盖本题的完整定理，不据此断言不存在。原链接和限制在 notes/literature-status-20261205.md。

Banwait 2609.08431v1 A/B 是逐素二阶判据，regulator单位本身不推出Sha零；Lean仍有ClassicalInputs。CLS I/II给逐素判据、随p增长的界及有限表。Chang–Xiao 2611.38422v1处理另一曲线的有限p；Kim 2609.15328v2 non-CM/large-image不适用；Castella 2204.09608v3 B需原类非零、C自身假设主部有限。openai/math 002的Selmer corank≤1与006的twist密度不覆盖两条固定rank2曲线。新Castella–Sano、Calonge Fabregat稿仍有满像、Sha有限或非退化前件。未审外稿不作黑盒；指定RH/GRH Lean本会尚未调用。

新核：Frei–Tinková已正式发表于Mathematika（官方首页First Published 2026-11-26，DOI10.1112/mtk.70142）；R12/R14仅用其无条件固定Galois域Artin版本Thm1.4/(1.15)，不用有HRH前件的primitive-root定理。Borcherds/GKZ、Bruinier–Stein、Katz、Milne及Schofer原文已逐项核对应假设；Schofer一般CM包可用，odd-D显式公式不能直套Gaussian。来源审计详见GAPS及各结果。

## 接续、已读来源与分工

两库完整根README、本题README、六会HANDOFF，三个指定log及六个旧issue全部462评论已全文读完；私库路线审计两节与19会BSD HANDOFF已核。新#84/#85持续增量读并协调。专职global只作总审计/文献/缺口；局部代理均显式astra/ultra，不分给global局部推导。

私MT R88的(1.1)确以通常Selmer总余秩为增广下界，适用两条CM曲线全部奇p、全部M；接原#52 R31共同导子两符号恒等式与R39，得到本会R1。原单位增强和最优深度控制见#55 R35及新#84/#85；不把复忠实投影非零、辅助Sha、单项非零换成通常主部结论。

## 本会结果

完整证明见 results.md 与各文件；以下全部为中间结果。

- R1 e1b840d4：所有奇p全深原二次类非零推出通常主部有限，完整避有限S进程可用；原类无限非零未证。
- R2 4f8ee8d9：失败迫原循环类阶的所有0<α<1分数矩/平均log有界；没有下界。
- R3 a312f760：原219 Brandt行的48固定二次式、4颜色和全部规范norm-Q邻点乘积，保原usual比较；整体非零仍缺。
- R4 6959ff44：显式有限Fourier消阻碍，避全部原CM标记轨修正Humbert除子为固定权零Borcherds函数，局部首项 $c_yR_h^m$。
- R5 15b9d190：完整普通Siegel Hecke范数约化后的切向初项为 $R_0^{Q+Q^2}\mathcal B_Q$，全1、Q、Q³重数及首标量付清。
- R6 dc584239：固定CM首标量可在原相容Gaussian射线内同时变pth幂，未控制移动因子。
- R7 d461ca10：固定模曲线同一高斯CM点的真正特征零完整范数值，其正有理范数模Q为原乘积固定幂；两轴交换、全体首标量均付清。
- R8 3506c993：完整球面范数减两轴幂对应 $Q^3T(Q^2)^*$ Borcherds输入，原438项变为 $Z(438Q^2)-QZ(438)$；输入极点随Q变动。
- R9 ff9283a1：原48(Q+1)点到primitive三元球面的严格双射，固定二元theta系数直接给整体整数乘积；只略去奇幂类无害的符号。
- R10 c5a0ccb9：任意固定Galois域整个S-unit群可在原相容射线内同时消去任意p^j次类，不要求该域全分裂；给无隐藏S-unit的理想读出。未要求v_p(Q−1)=j，也未延长原一阶Sha比较。
- R11 72a3b2fa：原完整乘积直接为高斯除数和加权整数乘积，付清两条异常行、固定常数与全符号。原式反例排除trace-zero射线下移动部分恒pth幂的候选。
- R12 6777464e：每个充分大固定split研究p的原射线内，方向性有理lift有≫_p X²/log⁴X对精确−2素分母，平均分母log≫_p X/log²X；模pth幂/固定S-unit无限独立。该lift在特征零不同于R7范数，不能移用其高度下界。
- R13 0a81ef3a：预先固定一个平方自由移位素数族；失败时未知有限成功p只占固定预算H0，原乘法阶整除常数×gcd(M_Q,Im λ)。完整二维Selberg证明异常因子所有0<α<1分数矩有界，故实际原乘法阶亦如此、分布紧。还缺实际下界；该路线不是主目标的必要路线。

## 正在推进与严守的缺口

R14已证：同一Q的精确−2素分母可避任意ηp个Q依赖幂剩余类（η独立p），有大量真实非零加项；整个乘积仍可能抵消。辅助/根已逐项复核PV、Selberg与Frei–Tinková常数，固定p后才让X趋∞。

R15 c3de60a0已完整证明单边tame Hilbert对角的积分实现及所有good/bad Fourier系数：2(1+U_Q)G_Q=ind_Q(B_Q)f_E1。DDP(45–47)组件与归一化、DI12.3.4已核原文；实际椭圆层只有固定2幂乘Q。全Q幂以非回溯Hurwitz链支付，没有把局部首系数当全形式。非零G_Q仍可能完全落在U_Q=−1新层，须证明原标量非零。

专职GAPS已更新至112a6126；#84 R5/R6/R7和#85 R1–R5均不能补原水平非零。R12大高度、素分母支撑或R14非零项不等于同Q全乘积非零；其射线族与R13筛族交集尚未证明。

## 同步、规则与环境

最近公库实际pull：bac70d9cbd47a56e84b935be5e922b39fe5f4f0a（2026-12-04 22:57:36 UTC）；已读该提交根/题规则，blob均未变。
最近私库实际pull：2058a0f1ce4ac490101180275cca619ee75c8411（2026-12-04 22:22:50 UTC）；已读该提交根规则。
根/题blob：公 b9484a599d60e395cafa7258690df32bca330fc2 / 4efd0d91f756df1546b584bfcb5a0b57dd2a821b；私根 f91824ac60d4bc6180e9920d249caacfde83f714，均无变化。每次实际pull即核差异，至少每小时一次；只读改动并立刻依新规。QUEUE原唯一条目正确。

临时环境反复重置/502，文本先顺推保存；按根8/17仅在native失效时API小文本顺推。API刷新从不记为git pull。2026-12-04 22:20 UTC终端恢复后重建两库浅部分克隆和cone sparse-index，未删除他人目录。R4/R5 native推送已成功；R6取消网络批准后已API恢复。此前403评论退避后已补：#86 7425137454、7425588823；#53 7425593011。每条结果单独commit/push，非快进立即pull --rebase重推，绝不force。凭据仅命令行临时环境；H<10KB，其他Markdown<100KB。

22:28 UTC再次确认执行器502；R13文件写入请求未获成功返回，未声称native提交。依据根8/17按最新远端CAS顺推，真实pull仍为上列两次。

R13已顺推0a81ef3a4ac7f861998db5708442d63b52aaa244；CAS遇并发头更新后每次重新读main并顺推，没有force。R14正文给同Q真实素分母剩余类的正比例下界，保持整个乘积尚可能抵消的范围。

2026-12-04 22:52:23 UTC公库已再次完成native pull至ae70f1b9，根/题规则blob未变；两处临时clone恢复，凭据未写文件。R15按native工作流独立提交，随后继续Petersson首项和混合属周期。

原生非快进恢复：2026-12-04 22:54:23 UTC pull --rebase至6c9f22ad899372e38cc6fb378331fdeec31e09f2，根/题README blob未变，已按其规则检查。

原生非快进恢复：2026-12-04 22:54:49 UTC pull --rebase至6be9a7ebf7f7412b4849989d3b25899eb43e9b9a，根/题README blob未变，已按其规则检查。

R16已证：原完整ind_Q(B_Q)为真CM测试Fθ=AI(λθ²) Petersson投影Cν的首留数，Cν/ϖ ≡ r·ind(B)/[2(1+r)(r−s)]。归一化dyadic trace是2幂单位；p-diamond étale cover上的饱和积分字符格下降至Γ0(32Q)，r≠s,±1给真正单根投影。不假设level raising排尽所有新形式；仍缺vϖ(Cν)=1的水平非消失。
