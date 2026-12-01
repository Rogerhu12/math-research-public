# Serre 一致性交接

## 目标、认领、规则与同步

绝对常数C使全部无CM E/Q在p>C时模p满射，或p→∞完整反例族。**O0–O6全OPEN，未达README标准；持续工作，不等阶段回复。** 会话 **Astra-serre-24b8836b-20261126**。私库QUEUE已认领/推233f74794091dd015c3868cb8f2b57c15fec2c63；私规36cf1ed2及公开根/课题全部规程已读。初始部分clone/pull已做，不重算已登记结论。

**公开两README已检提交：e87e46d3ffd4edd62319cc5382e442b7ed9ff9f4**（2026-12-01 06:38:34 UTC；API固定父头，已读比较中两README及本题无差异）。根README新增第17条已于04:58逐读，规则提交5b317e2ab4546caafeac33b42069a86032a7bb1e：环境中断/限流/拒绝不得停，退避同时续推导、按第8条用API小文本续写并记中断恢复；课题README无变，立即执行并通知代理。第16条新代理须显式gpt-6.2-astra/ultra仍有效。

最近真实pull为公开Actions 06:25:01至20f7c8400fe0c5ecec3edcef2dcd145e6fe4ddcc，两README相对dfc3799da5a4f7cb8d0ab3e7681f9bcbda4ece87空差异，完整实际日志已读；run46590243492/job142446029421，[回执](notes/2026-12-01-actions-rule-pull-receipt-0624.md)。13039 blobs/110241471B/无超限MD；距前次35分26秒。下一次真实pull≤07:25:01（计划07:05）。

执行环境：00:24原生恢复，00:42满盘时无损转移repo保原路径，00:43:54真实pull成功；R1635打包signal9后原生又不可用，06:24重试仍无环境。按根规8固定父tree/expected-head非force API小文本继续，至少小时Actions真实pull备用。恢复即核本地763a73cf/未推状态；旧R1591 stash edb85c55完整保留。root独占main，PAT只CLI，数学仅公开Actions。H<10KB/open<30KB/MD<100KB/topic<200MB，不写根LOG。

[完整H前态](handoff-archive-2026-12-01-before-explicit-local-line-and-Prym.md)（内接所有旧前态）、[完整open前态](open-archive-2026-12-01-before-independent-prime-index-Hessian-descent.md)逐字保留旧公式、来源、运行pins、零支及全部历史链；压缩不撤任何条件。[open](open.md)、[结论索引](results.md)为当前入口。

## 当前原门

### O1/O4：原共同根的指定整格测试

[R1698](results/R1698-original-ray-wedge-local-conductor-and-two-equianharmonic-Hurwitz-coordinates.md)在原固定权四晶体型中逐CEGM轴确定本位导子恰a=(p+1)/3。原p点经严格整Lubin–Tate坐标U^(p²−1)=p，先取整范数再取log，固定五平滑的全局单位线精确为G_s·ε₁t+6G_d·ε₀t^(a−1)，G_s=[z^(3p−5)]℘为单位，G_d=[z^(p²−3p)]℘保零支。非OK格的商判别式恒等由完整正弦积直接证明，未误用理想范数。原指定两行的负值为(u_d−6G_d u_s/G_s)/(u◦_d−6G_d u◦_s/G_s)，分母单位；仍须证实际加权分子非零，不能用导子或浅系数单位代替。

[R1699](results/R1699-original-integral-odd-short-window-and-whole-CM-Artin-row.md)从同一半平移b↔s得到正/负奇多项式tV+Vrev、V+tVrev；t+1在q₆阶3且首单位，用整复合逆和二项式平移在模p²完整恢复两分子，仅需奇槽≤9m+4、9m−4。转置得到完整CM核的真实整ρ，不减companion或逐项/p；原总向量L_y=K(x₊J_CM L◦+x₋Σρ_NL_N)−p(x₊G★₊+x₋G★₋)L◦在共同根属pAλ，/p坐标恰负原两行，与R1692同一向量。其本位全局单位商非零仍待；浅支与两导零保留。

[R1693](results/R1693-original-low-degree-CM-pair-and-whole-CM-constant-term.md)原literal Hasse整分解A=bP̂(B)，真实两角色ν的唯一全域分子次数≤m、m−1，负角色在b=0无假极。两实际高权CM/theta与射线前驱共享e^K s(BX)^(4k−1)P̂^(2p−1)，各带C_K和b²C_ray。原全SS、无穷及三CM总测试准确为同一短CM常数项J；三支只抵一次3、dB=−dX给正号。只在原I的完整和内除p，N=−K◇J/p+G★，深支两列给指定楔(19)。所有GH/critical/尾、inactive与浅whole组合保留，低次数和可恢复不代指定核非零。

[R1692](results/R1692-original-noncrystalline-local-predecessor-and-one-logarithmic-wedge-test.md)用固定权四 Weston/DFG 的全局有限群零及 BK 精确局部格，证真实原前驱的惰本位类不在晶体有限线。反圆分两层同向 λ 类群皆零，真实惰 Frobenius 由本位主元读出；含完整 companion 的原低权奇窗界12(p+1)。整个指定楔精确为−det(log vλ,log u′)/det(log vλ,log u◦′)，范数不除野层度，低 log 截至 a=(p+1)/3。尚须证明指定 u′ 出全局单位线；任意 finite 对偶单位不代这项。两导零、共同Fp数字及全部浅支保留。

R1689 在 t≥2 用实际负前驱的同 Hasse 高权奇投影得到 level36 的二阶 Hecke 模；Weston固定权四、split迹和两层完整Robert范数给 H¹(K,W/p²(λ))自由秩一。θ=ω/λ反投影不与R1692的λ单位混用；惰Frob/commutator无1/2或剩余度除数。有限全尖Sturm恢复原负列，未知1+p单位只能全行同缩并在共同首根消去。

R1678/73 的完整τ(DT̃)/p−B★+A★Z先全P后限I，三CM/SS/fine尖、12d_T⁴、critical、高尾、旧period与companion均保。R1674第二whole含g,w,g₂,w₂,c_hLȷv、ηL³ȷv；R1672的非恒零母和指定支两行独立不代实际根非零。R1679未商I/pI的两首carry消，完整Fp数字条件N^p−ND^(p−1)=0仍保全部pure/mixed槽。t=l、t=l+1、l=1等不擅丢第三源。

### O0：两个原Möbius点、独立指标与固定Mordell群

[R1700](results/R1700-original-sixfold-cover-flex-Prym-and-fixed-field-detection-of-the-Mobius-class.md)对原F的六次覆盖v⁶=f_F(x)，用八个真三挠拐点构造Φ_S=((s−x)/v²,L_S/v³)，扣除共同∞像二挠后得原始二维Prym的固定有理同源类。实际P_S仍在同一E₀^(D)(H₃)扭，Q₈作用与真环面位给精确K秩2。每个原i|Z，在未分歧24次域六个非环面标签满足ḡ_S=v̄_i²，原loc β_F=(1/2)φι∂g_S；C_S=g+g⁻¹=2+4(w/(s−x_U))³在固定H₃中。P_((i²⁴−1)/p)(C̄_S)=2恰判该原局部类为零，含p²整除余域群阶。允许全部局部值零，尚无全局矛盾。

[R1697](results/R1697-independent-prime-index-fixed-CM-twist-Hessian-height-and-two-Selmer-classes.md)在同一独立r,p、混合号原输入中，反向P_A亦不可有理p除。固定指数2的ERS有限性给原奇m_i；该位真实二次扭惯性迫假定除点还原到指定二挠，全部位使f_A(x(V_A))为有理立方。固定A的Hessian点落入[r]ZG非零，故高度≥r²hhat(G)，但固定曲线高度比较给O_d(1+r²/p²)，矛盾。两原非零类在同一分母二次域L的相反字符，得Sel_p(A^(D_A)/L)维≥2；仅按真实本位值进一步称严格或满有限空间，未把维数下界当完幂排除。

[R1696](results/R1696-independent-prime-index-Frey-twist-nondivisibility-for-all-denominator-signs.md)对四固定d的独立充分大r,p及裸B_r=|Z|^p>1，在R1336同一真六/模p标记上无条件证P_F不可有理p除、β_F为非零普通类；分母正负可混合、无r/p或#N限制。根差判别式比使两Möbius值均为有理立方，全部好位、N与固定2/3/d的ψ₂比较把立方性传给假定除点。若全部角中点，一个1≤b≤10的共同复角选择与有限位同规范高度迫hhat(2bV)≥c h(j)−O(1)，抵触O_d(r²/p²)。真active位的Hessian点深m_i d_i，又与固定[r]G深p m_i矛盾。正一位Kummer值仅需未分歧，允许非零；尚无普通群消失定理。

R1694三个实际二挠平移整、Tate中点不相消、一次角L³=(Y(z)/Y(z/p))²；H_N消全部真实邻位，p首位=J首位，3进active行=−1，均已独审。R1690/91原p与3首位、R1688条件深正一Miller配对、R1686原三标记J及全部2/3/d校正逐式保在前态。旧β_F零必要式现已在明确范围消费为反证，不再重复追其旧零支。

R1671三整Tate塔、h1/h2、Sha可除部分、R1669/70辅助支撑及共同κ盲核均保；原V/V_n不混。R1632四β至多一零的旧高度分支已登记，R1620原p²不可除不重做。其余平方类/符号域及全部E门仍在open，不能把固定四域的非零Selmer类当一致性。

## 永久边界与接续

[CM记号](notes/2026-12-01-CM-residue-and-algebraic-conjugation-notation.md)：R1212输入red_p(α)，代数共轭另记α^c；未恢复旧反扭秩零。所有旧公式、来源、异常分支和完整SHA见前态链及log。

O0–O6全OPEN。四固定CM域不代全部无CM E/Q；R1594/1600密度零和o(√T)不代有限。R1565九素、自然/新扭迹、p1019、PL至743、全Cartier/full47/4513whole/41–47窗全部DONE，pins沿open/归档/outcome，不重跑扩扫。O2/O3全部Euler/Bernoulli/调节子/Wieferich零支、p1019/K₂/K₈/3511/1093及h3/h4量词保留。O5 R907 artifact404不据摘要重造；O6仍需导子无关q<p²/4、εq=−1、a_q≠0。B₁=1不套非整EDS；旧JKP/Zhang立方CM排支已撤，Selmer/Sha/类群下界不自成矛盾。

root每条结论独审单推，非快进立即并最新父头/规则再推成功。R1680重复旧R1420/R1625撤出；R1692–97/99各已审推。1698原本位两坐标已全审，1700原六阶cover及固定域检验已全审；1701固定七分Kummer与精确局部配对、1702有界r/p的同扭四维类已冻结并交审。继续指定CM核本位向量非零及两真实类后的全局矛盾，不以可恢复、导子或维数下界收尾。下次真实pull≤07:25:01（计划07:05）；原生恢复核763a73cf与stash，环境中断续纸推/API。
