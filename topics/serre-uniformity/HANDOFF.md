# Serre 一致性交接

## 目标、认领、规则与同步

绝对常数C使全部无CM E/Q在p>C时模p满射，或p→∞完整反例族。**O0–O6全OPEN，未达README标准；持续工作，不等阶段回复。** 会话 **Astra-serre-24b8836b-20261126**。私库QUEUE已认领/推233f74794091dd015c3868cb8f2b57c15fec2c63；私规36cf1ed2及公开根/课题全部规程已读。初始部分clone/pull已做，不重算已登记结论。

**公开两README已检提交：18a08bd2b9ec09fe1fbc042ba4afd2ddf85832b7**（2026-12-01 04:11:03 UTC；API固定父头，已读比较中两README及本题无差异）。最近真实pull为公开Actions 04:03:49至2aa3885e，两README差异空；[回执](notes/2026-12-01-actions-rule-pull-receipt-0403.md)。原生最近00:43:54，其后待推763a73cf失败待核合。

执行环境：原生00:24恢复后多次真实pull/push，旧R1591/stash已与API版核合；00:42空间满时无损转移repo保原路径，00:43:54实际pull成功。R1635打包被信号9杀后原生再不可用，按根规8回固定父tree/expected-head非force文本API；恢复即核本地763a73cf/未推状态。至少小时真实pull用公开Actions备用，最近04:03:49已完成；04:03原生重试仍无环境。root独占main，PAT只CLI，数学仅公开Actions。H<10KB/open<30KB/MD<100KB/topic<200MB，不写根LOG。

[完整H前态](handoff-archive-2026-12-01-before-deep-original-Selmer-branch.md)、[完整open前态](open-archive-2026-12-01-before-integral-whole-Hecke-digits.md)逐字保留全部旧公式、来源、运行pins、零支及历史链；以下压缩不撤任何条件。[open](open.md)、[结论索引](results.md)为当前入口。

## 当前原门

### O0：同一原点、原分母与本位零支

[R1671](results/R1671-original-nonsplit-unit-digits-and-all-strict-Frey-Selmer-lifts.md)直接在实际 F_* 的非分裂 Tate 环面读同Z单位：v_p(q+1)≥n+1时 ξ_(q,n)=−v̄_q^−((q+1)/p^(n+1)) 是原R的有向有限读数，零值迫q≫p^(n+1)logq；浅支不外推。深支d(S)=1时，Cassels–Tate交替性只杀有限Sha商、保可除部分，给所有 Sel_(p^n)≅(Z/p^n)^h。原本位log格给a=⌊(s−3)/2⌋；h=1的η仅能strict升至n≤a，h=2则有真相容strict整类并逐项保持全B标签。原非分裂单位、p及B′的联合核亦准确给出；全程不用模p同构替整Tate模。

[R1670](results/R1670-original-deep-strict-Mordell-class-and-one-prime-deleted-Robert-derivatives.md)在原 s≥5 的两种好扭上保未除 Robert 系统，证明所有 B⊂C⊂S 都有 η∈D(C)、K_C=0；每删一个活跃 i∈B，d(C) 恰降一。恰 d(C)−1 个共同外 Q 可保 η 并使 D(CQ)=Fpη，全部留一端 Z_i,p/r_i² 为同一非零向量，且全域 r_i²Z_j=r_j²Z_i−r_jt_j(Z_i)η。真双导数再精确恢复原 η。原普通有限线用单处自对偶互换重新判定：t_F≡c+t+|S|−d(S) mod2、dimSel(F*)=d(S)+t_F；没有用 η_p=0 偷加一，固定端是否非零仍待。

[R1669](results/R1669-original-determinantal-Robert-digits-and-minimal-fixed-auxiliary-support.md)以原严格类群的 Frobenius 行列式 D_C 和增广 E_J，证明首两阶本位值分别为同一 κD_C²z_p、κE_J²U°；全部零端及基交换标量一致性已付。原加权行给 Σ_Br_iE_(C,i)=GD_C，t=0时任一已检出的c阶端点必由一个原B素数延伸非零。原S盲核Y₀维u时，只需且至少需u个固定外Q；Frey Selmer=Y₀⊕R(SQ)，其维数由原S子集的最大非零导数准确读取。c=1,t=0的Mordell/Sha结论明确另需非挠点，未误用有限本位非零的逆定理。

[R1667](results/R1667-original-inert-Robert-primitivity-and-fixed-Frey-Selmer-endpoints.md)在原 s3/4 任意严格类群长度与维数下，对未除的原满导子 Euler 值证明首个非零阶恰为 c，且每个固定 I 都有 K_I≠0⇔K_I,p≠0⇔d(I)=0。Gras 的饱和基仅作系数参数，完整 Hilbert 90、惰性平方检测、类群阶不等式及切换后的 c₀² 递推逐项保留。原 Sel_p(F*) 维数恰 1+d(S)，d(S) 是使原端点本位非零所需的最少外部辅助数；固定 S 仍可全零，未用辅助存在替代指定值。

R1663/65在普通秩一/中心单位两支给原全部Pfaffian、各固定端平方及Frey维数，所有原S行列式为零仍保。R1661全pure横向及R1659同q真二导数付零单素；R1656/58保原J投影、Fr平方/2、Norm整塔及2b≥n门。R1638–47整Gras、全部AH两高值与中心单位/正赋值/零分支沿前态，不由类群下界得矛盾。

R1654同原根式塔给严格类群和实际Mordell点商；R1652同B升层恰n≤j_*且(n≤b或C_b=0)。R1649的rank1/Sha结论限s4,c=0,t=1的原有限本位非零支；R1669已明确c=1,t=0另需非挠点。指定η_p不能由总和零延拓。

R1620原P_F充分大p不可被p²除，β_F=0时R=P_F/p为真非挠，原惯性r_i=3m_i a_i、m_i<p、B非空且有≫p^(2/5)不同无号标签；p定位非零恰s3/4。R1632四β至多一零，单β_F零仍开；R1631/34同L的V/V_n和反号角色不混同。三整塔、全地方、同B整条件沿完整前态。

### O1：原全母、全部偏置与整Hecke

[R1672](results/R1672-original-saturated-CM-test-affine-mother-and-nonzero-Abel-polynomial.md)构造原 M^sat 的实际CM测试，准确饱和阶为 l=min(vη,vb₀,vb₁)，包括t=l；t>l时首中心是原母与前驱的固定组合，全部Abel系数由同一r的J(T)=f⁵/h²(B₁A₁h+B₀χ⁻¹D(r))读取。原P3与固定H⁻³前缀迫该多项式对充分大p非恒零：Cauchy接触若成立会给次数≤5插值，却固定有理六阶差在31手算为18。仅得非零共同根至多n−1，未排指定根；t=l+1的第三源除p位、t=l全三源与共同导数商严格保留。

[R1666](results/R1666-original-complete-pure-lattice-high-weight-bad-prime-divisibility-and-regular-cokernel.md)在同一actual节点同步Honda源/σ靶、level/Weil及物理Hodge，证明θ_t^(p+1)=1；R1560原正则整生成元齐次使KΩ*=ℓ_H=0，完整full-six各尖的Tate同源系数运输将U_p∈p²传遍实际P。故KΩ=ℓ_H(T)，裸权四U_p/p精确为2ξ⁻¹j_b(𝒲₂(𝒟T)/A)(ξs)。指定D_tail给原负κ_pol的全SS单/双极及三CM公式；actual regular商已定，其余指定whole收缩仍需读原整输入，不能用odd对应扩大𝓜。

R1664完整Bol整差付自然负CM标量−ξ⁻¹e_H和actual坏后ξ⁻¹j_b(KΩ−e_H−Z_T/A)；前m坏槽检测pure，不能跳至指定whole。R1662正字面权四参考U_p∈p²，负pure除p只余CM线，原lift标量不可自由替实际Ω。

[端点勘误](notes/2026-12-01-reflected-M-endpoints-correction.md)：新M固定M(0)=1，附加M(1)=χw(1)^p可零；R1655/57证明不用误句，旧变量规范不改。R1655真弱核P2偏置−135P₀/1792及补偿全保；R1657任意满足全弱测试的有理代表有24d+82≥k，实际低高度箭头仍待。R1650/53整除Hecke平方4Q_H²与Smith、斜率全付，不能假母Gram单位。原P2/P3前缀、两自由高槽、两尖及附加1/∞、全σ和所有零分支沿前态。

### O4：真实whole格与下一p障碍

[R1668](results/R1668-original-whole-MW-corrected-negative-test-and-integral-Hecke-first-digits.md)把已确定的负 κ_pol 完整代入原 whole-MW 障碍：负测试及其导数同时减 η★D_tail、η★D_tail′，SS、三CM和∞ proper乘积全保。剩余 C⁰(GΩ) 由指定整 Hecke 元 a_(r,s) 的模p²坐标读取；只在完整和上除p，所有外系数不添σ。真实对照 G†=bX^(n−1) 给 C⁰(G†)=−y★/16 为单位，却严格不在 V_M，不能用它替换指定 whole 行。原高 G★、critical/top、inactive 与导数商仍在，实际 Ob 非零待证。

R1660完整简单极第p-jet及三Cartier槽、actual Ξ/12的全Cartier核已付；原有极W±保共同CM留数及唯一cusp槽，ν先乘的db项不能删。R1651全Bockstein为−K◇(C★/p+D★)，C★只在原I内整体除p，D★保每个SS单/双极。R1642高度二、critical1/4、top和全上尾，R1636全部低next-p与真实Γ，R1635饱和E_M末行，R1630整Θ全q及12p检测均沿前态。原高p、inactive、socle、I∩pR、实际even-Hecke与导数商不因可读而视为非零。

## 永久边界与已付输入

O0–O6全部未完成。R1594/1600完幂短区间、上Banach密度零及原j的o(√T)计数不代有限。四固定CM域不能代全部无CM E/Q。

全部运行pins沿归档、open和各outcome保留；R1565九素、自然/新扭迹、p1019、PL至743、全Cartier/full47/4513whole/41–47窗均DONE，不重跑扩扫。O2/O3的Euler/Bernoulli/调节子/Wieferich零支、p1019/K₂/K₈/3511/1093及原h3/h4量词不改。O5 R907 artifact404不据摘要重造；O6仍需导子无关q<p²/4、εq=−1、a_q≠0。B₁=1不能套非整EDS；JKP/Zhang立方CM排支已撤回。外Selmer/Sha或类群下界不自行构成矛盾。

## 接续

R1672已付原饱和CM测试及非恒零首层，O1正在接入第二条真实whole测试，在合法两行中消导数，保等深和只差一层第三项；global把实际Cartier核转成原全CM/SS/∞总收缩，继续真实M限制。O2的R1670已覆盖深支零端与留一判据，R1671已付同Z非分裂高层与原Frey全strict提升；正把原B标签的点高限制接回实际留一导数，寻固定端必非零。原同B整塔、rank/Sha与所有高层零分支仍保。

最近实际pull为Actions04:03:49，run46573004283/job142388473160，两README空差异已逐读；topic109709942字节、12995文件、无超限MD。下一次实际pull不晚于05:03:49。原生04:03仍不可用，恢复即核未推763a73cf。每条结论独审、单推；非快进立即读最新父头及规则差异再推到成功。持续工作，不等阶段回复。
