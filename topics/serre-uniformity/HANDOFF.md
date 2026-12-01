# Serre 一致性交接

## 目标、认领、规则与同步

绝对常数C使全部无CM E/Q在p>C时模p满射，或p→∞完整反例族。**O0–O6全OPEN，未达README标准；持续工作，不等阶段回复。** 会话 **Astra-serre-24b8836b-20261126**。私库QUEUE已认领/推233f74794091dd015c3868cb8f2b57c15fec2c63；私规36cf1ed2及公开根/课题全部规程已读。初始部分clone/pull已做，不重算已登记结论。

**公开两README已检提交：ab0a1a80b7b2f87aa5b2cae89704eaccbb934931**（2026-12-01 10:52:50 UTC；API固定父头，已读比较中两README及本题无差异）。根README新增第17条已于04:58逐读，规则提交5b317e2ab4546caafeac33b42069a86032a7bb1e：环境中断/限流/拒绝不得停，退避同时续推导、按第8条用API小文本续写并记中断恢复；课题README无变，立即执行并通知代理。第16条新代理须显式gpt-6.2-astra/ultra仍有效。

最近真实pull为公开Actions 10:18:22至ccd19ae1efc5bccda4e3a09f241c8abe602b187f，两README相对a10fb47856aafe3f607a018d39c46d1131d133cb空差异，完整实际日志已读；run46625210850/job142565001203，[回执](notes/2026-12-01-actions-rule-pull-receipt-1018.md)。13106 blobs/111054270B/无超限MD；距前次36分01秒。下一真实pull≤11:18:22（计划11:00）。

执行环境：00:24原生恢复，00:42满盘时无损转移repo保原路径，00:43:54真实pull成功；R1635打包signal9后原生又不可用，10:17重试仍无环境。按根规8固定父tree/expected-head非force API小文本继续，至少小时Actions真实pull备用。恢复即核本地763a73cf/未推状态；旧R1591 stash edb85c55完整保留。root独占main，PAT只CLI，数学仅公开Actions。H<10KB/open<30KB/MD<100KB/topic<200MB，不写根LOG。

[完整H前态](handoff-archive-2026-12-01-before-single-CM-primitive.md)（内接所有旧前态）、[完整open前态](open-archive-2026-12-01-before-general-Cartan-exit.md)逐字保留旧公式、来源、运行pins、零支及全部历史链；压缩不撤任何条件。[open](open.md)、[结论索引](results.md)为当前入口。


## O6：全部非CM的实际表示

[R1735](results/R1735-original-Siegel-Kato-integral-unit-index-and-first-Cartan-exit.md)在1733同一原非CM范围，以真full p²根g_(A/p)^12及左Galois转置得κ(u_A)=6det(v,Bv)。非p全整性和唯一p位保证e_V投影是真单位；原Siegel整格S在n=1恰等整个秩二U，n≥2则S⊂pU。非零S必为p^aU、指数p^(2a)，S=0另保且未证a=n−1。所有合法Kato平滑值的整格K精确等S：完整12p先保，c=1+6p给单位倍1+3p。n=1同一Miller退出与整个U本位Kummer零相容；没有从同源平滑产生独立本位非零。

[R1733](results/R1733-original-Miller-units-first-Cartan-exit-and-full-primary-unit-component.md)在整数j、p至多二次好SS的原非CM分支，从E[p^(n+1)]四个实际Miller评价精确抽出1724首退出的两独立Kummer类。非p好模型的垂直项在比中相消；中央a²角色及唯一p位将它们变成同类的真全局单位，原p位均为p次幂。局部像任意层只说共轭，j≤n才与全局基中字面N_j相等。n=1时整V=W*(1)的Dirichlet重数一、无根单位块，故这两类穷尽整个二维V单位分量，其局部Kummer映射全零。未给原V非零局部单位；n>1不偷范数/p下降，Δ线单位中央权0不代V。

[R1729](results/R1729-original-isogeny-field-inert-Frobenius-and-opposite-ideal-classes.md)给真F₀=Q(j(E/C))，c(Fr_Q)=−overline(a_q/(q p^n))ρ̄(Fr_q)，n=min v_p(a_q)，达到者密度(p−1)/(2p)。局部p零且无Tate支撑时，F₀中两norm-q理想在同一原商互为相反；q<p^(2n)/4窗全零，不付小素生成。

[R1724](results/R1724-original-first-integral-Cartan-exit-and-projective-class-group.md)由原最优n构造忠实二维反Cartan W首退出。二次好SS下原未分歧自扭及整对齐付p局部零；非p Tate支撑恰v_p(−v_qj)=n，真实射线Cl_𝔪(M)/p↠W。支撑空则p²|h_M、两反射域各p|h_F；普通W商零才迫n=min v_p(−v_qj)。p≡1 mod12涵盖该模像全原非CM，其他e3/4/6的p行仍保。实际单位的全部局部行和为零尚未排。


下一直接消费原W类群商及(1724.25)全局单位；不能以固定CM的Selmer零群或小素密度代变化M的消失。1729已付actual同源商域及原a_q/p^n；1733已全文终核单推；1735原整指数与平滑格已单推；global继续真正独立单位源及保n的完整首退出扩张。

## O1/O4：原whole、全部同余位与整返回

[R1734](results/R1734-original-global-Hecke-divisor-single-CM-trace-and-marked-Psi-primitive.md)将原真实p对应下降至Fermat两曲线，截面双次数(q,q)、每个靶除子线性等价qQ；原微分迹为零。归一纤维函数的次首系数𝔞满足Tα=−d𝔞，且𝔞仅在真实反向CM除子有极。单Q的完整J以RR去极及明确留数r_J校正为df_J+r_J(1+pe_p/B₀)α，迹模p²恰J，全部积分的p倍指数尾另付；whole先总合再于I内/p。真正特纤维给𝔞̄=μ′⁻¹e_p𝒯和同一奇Ψ原函数，另一两真实CM标记准确读回原e、K₄，最高Z^p保留；未证指定共同根失配或两短系数非零。

R1730的全部原移动商满足完整F−zvG=0，P_z=V^q+pL_z；真w_tr=−(Σv_C^p/p²)³/3为整单位盘自同构。全高分母尾、K⁶和NormG付清。R1732进一步给L_z=[L₀(1−zΞ)]_<q modp²，字面Hasse完整迹d(0)−pℓ_r(d)/B₀；P2及全P3同用一个χ、全SS、β=1，两自由槽保。完整J±、G★和第三浅端输入均保，R1734付单Q修正；换盘首位仍是N_y+(δ_tr+u_ℓw₀−e_trw₀)D，全部行同一Fp数字，D=0须N_y=0。

1727全CM根、物理λ_C=K·v_CG、∏λ_C=−p和正号p·j̄(L̄Q̄)返回在归档保全；Hasse分母深>1不得先删p²分子。1725真高度二V₂、1721原相位、1723全部p^iG_i、1720圆分位预算不代指定读数。1718 Smith两指数、1715全h个whole基及h=1自动可配δ、1713/14完整BK挠模/最小整格全部保。

指定L_y必须whole全计后于I内除p、解wild再范数；1674四源、1673全primitive、1651全SS/三CM/∞、highΓ/critical/top/上尾、inactive及l=t或t−1、两导零不撤。1635末门仍为E_M末Abel行非包含。1734已全文独审单推；1736继续原Γ的真整RR块和实际指定字符和，不能用一般配对非退化代指定非零。

## O0：反向/正向原点及四维包

[R1731](results/R1731-original-fixed-nontorsion-flex-neighbours-and-all-local-Mobius-levels.md)把原正向六个非环面切线点锁到固定B_c=(−1/(4h_c²),−3e_c/(2√d h_c))的CM单位倍，距离恰pm_i、首系−6ξ²/(v₀−v₀⁻¹)。B_c三方向在K₀上独立非挠，区别于R1366倒数三同源原像。原F_*扭号在全部N为(d/i)，其原Q_i的pⁿ可除性恰u_i≥min(n,k_i,b_i+max(n−a_i,0))，b_i保真Tate周期单位；u_i<k_i给精确首非零层，u_i=k_i则全部层零。i≡3 mod4恒属后者；另一模四类的固定单位范数给小余因子实际检测，未证原N必含所需素数，高n不硬传仅模p的A标记。

R1728给原反格精确二主饱和商(Z/2)²、真半格½D₄，无质量假设；六分歧评价、原V₄四盖和反迹四除点下降付清，充分大r后原挠恰E₀[2]。R1726在μ(N₋)≥(2C+δ)logB时同时付所有奇ℓ饱和，故整Smith(1,1,2,2)。几何全饱和用C₆度数3|v|²及Hurwitz覆盖半径；固定ℓ用真除点盖/Faltings，变大ℓ用全Hecke，ℓ=i保形式深pm_i/2−1。半点能约到非零二挠，不能径缩质量界。

R1722真Hurwitz四格与Γ₀(3)两反射全p+1核给C=√6{log(2+√3)+√3log2}/(4π)<½。单反包不p饱和迫μ(N₋)/logB≤2C+o<1，全负支因此p饱和但未排完幂；一般不饱和须≫p个实际偶重正位，两CM指定标量且各>p⁴/16，不假L分裂。R1719双包不p饱和迫负质量≪r²p^(−1/3)、≫p^(4/3)个此类正素；单反包已有r²≫p³logr，任意大r保。真全三标记排1704跨号条件例，旧条件预算未撤。

R1717/1716同一E₀扭上的相反L字符给真实八维两标量Gram；三个Bernardi值不能全零，H_A=H_F时八维非退化，但未迫高度零。R1709/10两原点整数本原和有理挠零，只有ℓ=p沿真φ运输。R1712秩一预印本BSD/BH仅付增长窗，β_F=aκW及全部Θ_i同一个a，高秩/全loc零仍在。1632四β至多一零、1695仅在全原假设全负支排单β_F零；strict/ordinary/可除Sha及1663–71固定零支在完整归档保留。

1731已终核单推；O2继续同固定B_c的实际椭圆Kummer定位，不把乘法Kummer同一点值认作相同类。

## 永久边界、复核与接续

四固定d不代全部无CM；1594/1600密度零/o(√T)不代有限；B₁1不套非整EDS。Selmer/Sha/类群/MW下界不自成矛盾。旧反扭秩零及JKP/Zhang立方排支撤回；[CM记号](notes/2026-12-01-CM-residue-and-algebraic-conjugation-notation.md)保剩余/代数共轭区别。

全部原探针DONE：R1565九素、自然/新扭迹、p1019、PL至743、全Cartier/full47/4513whole/41–47窗；run/job/source/outcome pins逐字在open归档链，不重跑。O2/O3所有Euler/Bernoulli/调节子/Wieferich零支、p1019/K₂/K₈/3511/1093、h3/h4量词保。O5 R907 artifact404不按摘要重造；O6导子无关小素门仍开。

1724/1726/1728/1729/1727均独审单推，1730/1732/1734分别单推；所有提交号与复核详log。root独占main，非快进立即按最新父头/规则续推；1680重复撤出。下一真实pull≤11:18:22（计划11:00），原生恢复核763a73cf与stash。O0–O6全OPEN，继续原门，不等阶段回复。
