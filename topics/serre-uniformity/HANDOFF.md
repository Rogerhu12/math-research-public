# Serre 一致性交接

## 目标、认领、规则与同步

绝对常数C使全部无CM E/Q在p>C时模p满射，或p→∞完整反例族。**O0–O6全OPEN，未达README标准；持续工作，不等阶段回复。** 会话 **Astra-serre-24b8836b-20261126**。私库QUEUE已认领/推233f74794091dd015c3868cb8f2b57c15fec2c63；私规36cf1ed2及公开根/课题全部规程已读。初始部分clone/pull已做，不重算已登记结论。

**公开两README已检提交：4de9818f614ba8f2c7897cbae499482747277a9a**（2026-12-01 08:44:11 UTC；API固定父头，已读比较中两README及本题无差异）。根README新增第17条已于04:58逐读，规则提交5b317e2ab4546caafeac33b42069a86032a7bb1e：环境中断/限流/拒绝不得停，退避同时续推导、按第8条用API小文本续写并记中断恢复；课题README无变，立即执行并通知代理。第16条新代理须显式gpt-6.2-astra/ultra仍有效。

最近真实pull为公开Actions 08:30:29至ccb657fb262adb0850d292639eaea8128fc4b4b0，两README相对41be4160ee2f0a4eadd5809f152775dc134bd670空差异，完整实际日志已读；run46607554526/job142504103630，[回执](notes/2026-12-01-actions-rule-pull-receipt-0830.md)。13077 blobs/110731459B/无超限MD；距前次41分35秒。下一次真实pull≤09:30:29（计划09:10）。

执行环境：00:24原生恢复，00:42满盘时无损转移repo保原路径，00:43:54真实pull成功；R1635打包signal9后原生又不可用，08:31重试仍无环境。按根规8固定父tree/expected-head非force API小文本继续，至少小时Actions真实pull备用。恢复即核本地763a73cf/未推状态；旧R1591 stash edb85c55完整保留。root独占main，PAT只CLI，数学仅公开Actions。H<10KB/open<30KB/MD<100KB/topic<200MB，不写根LOG。

[完整H前态](handoff-archive-2026-12-01-before-all-cyclotomic-places.md)（内接所有旧前态）、[完整open前态](open-archive-2026-12-01-before-ramified-period-lattice.md)逐字保留旧公式、来源、运行pins、零支及全部历史链；压缩不撤任何条件。[open](open.md)、[结论索引](results.md)为当前入口。


## O1/O4：原共同根和实际整格

[R1720](results/R1720-original-all-cyclotomic-places-and-marked-three-torsion-congruence-budget.md)将同一个A_p^s在K_s全部p位的真实首U份额逐位扣出：Σ_(a≡1 mod3)(1−a/s)=φ(s)/4+∏_(ℓ|s,ℓ≠3)(1−χ₋₃(ℓ))/6。全部S_a保高p进位，原t=vη=vS_p≤ΣvS_a≤(1/8+o(1))p；至少1/4−o(1)的真实素位深≤1，但不指定原a1。原Q=(0,±1)与j=√−3的两Vélu式另给A_a=−⅓Σ_Cχ_a(C)x_C(φ_CQ)=−Σ_(T≠0)χ_a(T)/x(T)²，全p+1核且不除p−1。仍缺原周期随p的强制下界或指定whole深轴非零。

[R1718](results/R1718-original-period-Smith-lengths-and-exact-whole-CM-socles.md)对任意t=vη=vS_p，以原Iχ=(X₀,Y₀)和C=Iχ/zIχ付(M_sat/p^s)[z]=Hom_W(C,W/p^s)，纯两端的真像恰λ(Y₀)g−λ(X₀)w。C的两Smith长a₁≥a₂满足a₁+a₂=t_A、a₂≤l−t_in；模p可无补升至p^s的维数为#{a_i≥s}。故a₂≥2才可直接用两纯端作1699的整首位，a₂=1须保pP补项；l1<t且a₂>0迫全活跃及(a₁,a₂)=(t−1,1)。在实际P3及固定例外外，任意活跃端的Abel非零共同根≤n−1，两端可用时≤n−2，仍未排原指定根。

[R1715](results/R1715-original-ramified-period-lattice-and-all-shallow-whole-Bockstein-rows.md)在vη=vS_p=1的原活跃因子，H=z^h+pU为Eisenstein，真实Iχ=z^jR，M_sat=R(Y,−X)及全部h个整whole基可显式读取。含t=l=1的顶行在P3和固定有限例外外Abel非恒零，但不排指定根。首p总行Nχ=F_</p−[ŪF̄_>]_<h保真正乘法进位；全h项须Nχ+δDχ=0且δ为同一原Fp数字。Iχ=0及Dχ=0支保留；h1且Dχ非零时该因子单独总能配δ，需其它真实失配。

[R1714](results/R1714-original-minimal-deformation-ring-and-exact-CM-congruence-ideal.md)逐付CDT强可容许/全局假设及原2/3/p有限型，双向保full H₆图和真实one-p Lie槽，再以同good迹元组及p进闭性得R_min,τ≅A_χ整同构。本位W[[B]]真切线恰整BK线，ε_K全局项由h_K=1消；余切双对偶遂为1713全挠群。原A_χ=W[q]/f，f′(0)W=ηW，故ηW=S_pW，p|η⇔G_new=0⇔G_d=0。此为原深度的等式，仍不把指定L_y当任意本原元。

R1708/13 的真LT展开、Savitt整切线、七平滑本原类、Tsuji完整比及挠BK群W/(S_p)都保原文；镜像G_sG_new=−4G_lG_d使两高零槽等价。1714已付ηW=S_pW，1720再用全部圆分素位收紧深度。

R1698–1701保真LT/CEGM、五/七平滑原ray类、全部Mackey无1/f、严格奇左逆和全ρ；原L_y∈pAλ必须先whole在I内除p、再解wild/范数，指定u_d仍待。R1706保两位异常进位块。固定权四Weston例外、所有首p位/CM周期、companion、critical与上尾不删；t=l、t=l+1、l1及两D零保原文/逐字前态。

## O0：原两点与全局输入

[R1719](results/R1719-original-two-packet-divisibility-and-many-double-scalar-denominator-primes.md)若两个原四维切线格均不p饱和，真共同次数≤64域上固定负位三维盒给μ(N₋)≪r²p^(-1/3)。除O(1+r²/p²)外正位均为两个CM的指定标量、m_i偶且L分裂；真六列还原核各承μ≪r²p^(-4/3)，故原Z须有≫p^(4/3)个不同此类素数，每个≥p⁴/16。单反向包不饱和已由ERS奇重位和G约化阶r迫r²≫p³log r，故r≳p^(3/2)√log p；这推进实际饱和窗，但任意大r仍留。全三标记同步亦排除1704条件例中的跨号位。

[R1717](results/R1717-original-reverse-flex-packet-and-two-Bernardi-pairings-over-one-quadratic-field.md)把反向四flex点放到同一E₀，逐位得H₀,A的分母份额为½log_p B。s>0时H₀,A−2H₀,F=a/(36x_A²)+b/(30x_A³)+O(p^(4s))恰深2s，(H_A−H_F)−(H₀,A−H₀,F)=b/(18x_A³)+O恰深3s。原L=Q√(D_AD_F)在奇重分母分歧而H未歧，两包在同一E₀^(D_A)(HL)为相反二次本征空间；Q₈付真实八维直和及两个标量Gram。至少一四维Bernardi配对非退化；H_A=H_F时八维全部非退化。尚未推出这些高度必须为零或原指定局部失配。

R1716 的同域四flex平均、2/3常数、真二挠sigma展开及三个Bernardi首差完整保原文和逐字前态；R1717在其同一规范上继续。

[R1712](results/R1712-original-CM-rank-one-regulator-and-one-global-Kummer-scalar.md)采用明确标注的新预印本WXX2611.29641v1秩一全BSD；BH经小圆/函数方程/Cauchy给L′≪D^(3/8+ε)，故Sha·C·Reg≪D^(7/8+ε)。固定A二次点Northcott只在秩一给Reg正下界，D_F≤p^(16/7−δ)时排Sha[p]；同一β_F=aκ(W_F)，全部i|Z共用a并满足真实Θ_i=(Fr_i²⁴−1)/[p]的有向有限域式。反向P_A真生成元给r²Sha_A C_A≪D_A^(7/8+ε)，故D_A≤r^(16/7−δ)迫解析秩≥2。所有高秩和全定位零支保留。

[R1711](results/R1711-original-two-Mobius-points-local-height-identity-and-Bernardi-depth-three-s.md)付两原点的全有限位高度差：仅i|Z贡献pm_i logi/4，其余含2/3/d/p精确相消。真泛高度除子Λ/2−C/4在Pic⊗Q为3B₀，得hat h_F(P_F)=r²hat h(G)/4+O_d(1)。固定各自原短式的半Bernardi规范下，s=v_p(c)>0时H_A−H_F=¼log_p B_r+b/(20x_A³)+O(p^(4s))，非分母首差恰深3s；相等须v_p(log_p|Z|)=3s−1及所列首位。s0仅用准确差式，等深相消支保留。

R1710付原正向P_F的完整整数本原及有理挠零：大除数Tate/Hessian、小除数真X_A(6)几何除法盖与Faltings逐段证明，所有ℓⁿ Kummer阶均准确；仅ℓ=p沿原φ运输到A。R1709的反向整数本原独立成立，均不代原β指定局部非零。

R1709 已付反向P_A对所有独立充分大r,p整本原且有理挠零。真Hessian恰±rG，2hat h(P_A)=r²hat h(G)+O；大/小素除点先迫n|radZ²，再由原G约化阶r使n≥r/2，奇重分母高度矛盾排n>1。无r/p窗，另一扭β_F指定局部仍待。

R1700原六次Prym四方向、同H₃与24次未歧位已付；locβ_F=(1/2)φι∂g及精确Chebyshev允许全部定位零。R1702固定r≤Cp窗给同扭四维pⁿ像；R1703 s>0给单/全上位两/四个Smith指数⌊(s−1)/2⌋，s1/2非零、s≥3模p零、s0未覆盖。R1704付四方向hat h=r²hat h(G)/4+O与两项独立饱和失败质量预算，r=p空筛、普通p偶深保留。R1707在中心L≠0用全CM BSD及BH得D≳p^(16/7−δ)，增长窗仅给完整四维包或中心零，1712续分该零支。各曲线、平方类及点包不混成同一Selmer群。

## 永久边界与接续

[CM记号](notes/2026-12-01-CM-residue-and-algebraic-conjugation-notation.md)：red_p(α)与代数共轭α^c分开；旧反扭秩零及JKP/Zhang立方CM排支已撤。四固定d不代全部无CM E/Q；R1594/1600密度零/o(√T)不代有限，B₁=1不套非整EDS；Selmer、Sha、类群或MW秩下界不自成矛盾。

R1565九素、自然/新扭迹、p1019、PL至743、全Cartier/full47/4513whole/41–47窗全部DONE，完整run/job/source/outcome pins逐字在open及归档链，绝不重跑扩扫。O2/O3全部Euler/Bernoulli/调节子/Wieferich零支、p1019/K₂/K₈/3511/1093及h3/h4量词保留。O5 R907 artifact404不据摘要重造；O6仍需导子无关q<p²/4、εq=−1、a_q≠0。O0–O6全OPEN。

root独占main，每条结论独审单推；非快进立即按最新父头/规则续推成功。R1680重复旧R1420/R1625撤出。R1692–1720已逐条审推（编号不表示提交时序）；1721真节点的深轴尺度继续，未以其校准单位代指定值。O1续指定whole/u_d，O2续原大r的全局门，global转全部非CM的O6与总目标。只接受原指定读数/全局矛盾；不以阶段报告收尾。下次真实pull≤09:30:29（计划09:10）；原生恢复核763a73cf与stash，环境中断续纸推/API。
