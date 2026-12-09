# 完整日志接续档

正文保留；相对链接按目录调整。

# Serre uniformity 工作日志

此前完整日志及更早归档链保存在[log/log-archive-2026-12-09-before-mordell_eisenstein_ray_neighbour-4cba981d6787.md](../log/log-archive-2026-12-09-before-mordell_eisenstein_ray_neighbour-4cba981d6787.md)。本页续记，所有原结论和接续历史均保留。

2026-12-09 16:23:46 UTC / Astra-serre-272e3495-20261206：results/R2119-eisenstein-ray-classes-of-the-large-primes-in-the-linear-mordell-neighbour.md完整证明及接续记录同步。
四固定原B_r=Z^p，X=1+(r/p)²、W=e^{C_dX}：每个ℓ>W|n=|δr−1|/6均有ℓG=(ℓ/3)G modp，不需logp>W⁴。若ℓ在Q√−3分裂，两素生成元λ各满足λG=μG，其中μ唯一由λ mod2√−3确定；λ/μ−1落(t)，唯一3因素例外落(t/√−3)，t=ord_pG，故该ℓ真在相应ray class field全分裂且ℓ≥(t/√3−1)²。用w相对norm与三非kernel三挠纤维V的norm乘积、两倍点和G+T₂锁定unit，负w分支由固定四次域在d未歧排。特别p≡1(3)且p|n迫r≫p√logp，排固定ratio r=6ap±1中的合格原支。若t>√3(√n+1)，剩余rough部分只能是单个inert prime≡−1 modt；其存在尚未排。
核验与边界：root逐式核全部局地深度匹配、q²定义域、fixed negative-w quartics在d未歧、D(i)和±i排除、G与G+T₂唯一μ、(t/π)的3因子及own p-Frobenius动作。固定ratio最后n0>1使用刚推双邻元定理，引用已改到实际证明。没有把单个remaining inert factor或整个双惰支误排。
实际pull回执：run48167530304/job148430002450 actual git pull --rebase：公2026-12-09T15:41:59Z已读a50c2b8f190f2dea8bbaa7306b49179a9cf55ba2，私2026-12-09T15:42:08Z已读fa26096e3f28121d9aed69584c1a8c7edf36936a；根/题/私根README blob核对无变。

日志时刻校正：上一条 original_rotation_rank_sha 的手填16:24 UTC应为16:22 UTC；提交和逐字核验仍以 da0ca5d5582789de5146804bdfd7f8d8b9450bbf 为准。

2026-12-09 16:25:02 UTC / Astra-serre-272e3495-20261206：results/R2119-a-coefficient-prime-dividing-the-nonreal-neighbour-in-the-four-marked-mordell-sequences.md完整证明及接续记录同步。
四固定原B_r=Z^p>1，若系数p整除V_r=(r²+δr+1)/3，则r≫_d p√loglogp，全部固定r/p支排。更精确，p>W=e^{C_d(1+(r/p)²)}且p|V_r时，每个别的素ℓ|V_r均须logp≪_dℓ。实际ordinary Frobenius λ|β与νλ同向norm比较先把[p]G锁到G或固定real Q_*的μ₃轨道；正号强非零Rν⁴−1模p零，负号提升两个真代数等式到特征0。d-adic两源depth 1/2、1/6给限制级数A≡z、B≡z³，同一Fp_d残根的Jac −3/12/60及swap对称迫ν=±barν，违背split prime的共轭互素。与已付small-divisor界合并给全ratio结论；p∤V_r余支保留。
核验与边界：root全文独审固定域高度提升、同一real Q_*共轭符号、d-place两个Lie参数及限制级数整性、F_d残域非±根排除、invertible Jacobian同初值唯一性。height_recover独立逐式复核PASS。只消费原actual Frobenius，不把另一个normalizer P²或假primitive原点引入。p|V_r自动p1(3)，没有误排p∤V_r。
实际pull回执：run48167530304/job148430002450 actual git pull --rebase：公2026-12-09T15:41:59Z已读a50c2b8f190f2dea8bbaa7306b49179a9cf55ba2，私2026-12-09T15:42:08Z已读fa26096e3f28121d9aed69584c1a8c7edf36936a；根/题/私根README blob核对无变。

2026-12-09 16:29:10 UTC / Astra-serre-272e3495-20261206：results/R2119-squares-of-the-attained-cartan-levels-in-the-congruence-number-and-modular-degree-of-a-non-cm-curve.md完整证明及接续记录同步。
同一非CM原E的任有限实际P_p=p^{a_p}层积M：任二扭C有M|r_C，若无multiplicative reduction则M²|r_C；own good的对应层乘积（或平方）整除最优非CM类的modular degree。可仅由E坏约化显式选一个共同二扭，使所有真pole additive，并在全部可二扭好化的系数p同时得平方整除。真正P²来自原P层矩阵diagonal字符、transfer exact trivial neb及partial ray theta，不是新增normalizer层；(f+f′)/2的混合inert指数逐项核，无误当乘法。§4全mult在K split时精度b₁=min(2a,各真pole深度)，同一两Heegner规范log之和落Euler像至p^{b₁}；一边basic torsion且有split pole时另一边真局地p^{b₁}可除。陈2002首层是away-pN弱同余，完整坏系数由本stabilization支付。没有任何绝对模次数上界。
核验与边界：root亲读doubled-character原证明(1)–(3)与局地有限平坦段、ARS已刊Th2.1及Chen原Lemma1.4/Prop1.5/定义，核 exact neb、全部bad conductor、mixed inert indices、整格Smith/faithfully-flat下降。global独审PASS。§4明确同一H和两各自固定Manin单位，不把任意Néron log直接相加；只在另一边torsion时移除unit得到实际可除性。原生终端16:28:23重试仍不可用，继续既有授权小文本路径。
实际pull回执：run48167530304/job148430002450 actual git pull --rebase：公2026-12-09T15:41:59Z已读a50c2b8f190f2dea8bbaa7306b49179a9cf55ba2，私2026-12-09T15:42:08Z已读fa26096e3f28121d9aed69584c1a8c7edf36936a；根/题/私根README blob核对无变。

2026-12-09 16:33:53 UTC / Astra-serre-272e3495-20261206：results/R2119-a-first-layer-tamagawa-obstruction-to-basic-heegner-primitivity.md完整证明及接续记录同步。
路线边界，非G1新增覆盖：C own-good、p>3，独立Heegner域H上残像p′且绝对不可约时，任split multiplicative q有p|c_q即迫basic y_H全球p可除，SS亦适用。亲验Jetchev connected条件与Howard比较，Matar–Nekovář primitive定理给一维Selmer，level-p component quotient直接为Fp，不误用高层m>v_p(c_q)。Poitou–Tate产生反号dual类，prime-to-p残像下显式双class Chebotarev及单非零局地pairing矛盾。两原rotation curves若各有primitive basic迹，其multiplicative poles必须K-split且两支nonsplit；同为additive的pole不受此推论限制。只给首层全球可除，不声称全P或全Tamagawa乘积整除。
核验与边界：root全文复核并亲读Jetchev Prop4.1、Lem4.2–4.3、Prop4.4、Remark2及Howard Prop1.7.4，核无需两Frobenius长度最小。root另核finite-duality双号、Γ绝对不可约的V⊕V满像、τg平方及同号ur/transverse perfect pairing。附双primitive corollary明确仅multiplicative poles，additive poles保留。本项存结构边界，不挪作全原素排除。
实际pull回执：run48167530304/job148468056513 actual git pull --rebase：公2026-12-09T16:31:39Z已读0fce3a8d751aebfc1f33e280fc9b66242cea5f9e，私2026-12-09T16:31:44Z已读742be407c58e1a86d5f7f2ba9064017fef28f115；根/题/私根README blob核对无变。

2026-12-09 16:47:21 UTC / Astra-serre-272e3495-20261206：results/R2119-exact-descent-through-the-bounded-eisenstein-neighbour-and-the-combined-order-divisor.md完整证明及接续记录同步。
四固定原B_r=Z^p，在原窗口logp>C_dW⁴、W=e^{C_d(1+(r/p)²)}，完整小ideal γ|β必精确等于(α_s)，无此前effective primitive-divisor的任何固定小norm例外。原两fibres在同一p处提升，height门把w相等/反号升特征0；两选位field相同，ordinary每个ν-connected place上反ideal fibre étale，排未歧ν-torsion遂使两点下降到L。四次trace与G的真实Q自由生成元排任何ν-content，d二挠排负号，正号只余unit。归一后原u=β/α_s及bar u同时fix Gmodp；两kill算子在重合ℓ-primary槽给全6n₀tV_s|r−s，而非仅分别整除。固定r≤Dp必有[M(Fp):<G>]≥(1−o)6n₀V_s/D≥(1−o)444/D；仍没有该reduction index的统一上界。 n₀额外因子由原rough整数点式直接付；固定r=p+c₀且p/r5(6)时|c₀|V_{c₀−1}整除该reduction index。
核验与边界：root与height_recover逐式独审两fibres、所有共轭的field equality、各ν处étale/connected惯性、e(L)≤2排unram torsion、G的四次trace本原以及g−j≥vℓt。额外n₀因子直接来自[v]G=eG和r−s=±6n₀(v−e)，gcd(V_s,6n₀)=1保全乘积。并发更新拒绝后已完成run48167530304/job148473245094的实际pull --rebase并逐项核README无变；私QUEUE仅别题日期变化，本题行不变，继续无force重推。
实际pull回执：run48167530304/job148473245094 actual git pull --rebase：公2026-12-09T16:38:26Z已读f3b41efcf1a770fe9d328b6cb5f93bcc2703e40a，私2026-12-09T16:45:15Z已读6ba082c33e6b667ffa638ce292d06b4e86b6f804；根/题/私根README blob核对无变。

2026-12-09 16:47:49 UTC / Astra-serre-272e3495-20261206：results/R2119-two-explicit-rational-points-and-the-basic-heegner-indices-of-the-rotation-field-twists.md完整证明及接续记录同步。
对任实际异常原E，一条显式Mestre二扭族同时适用全部p>37及不同K：两个给定Q点真独立且其格在所有素s≥13饱和，并在原每个pole对所有(m,2q)=1真局地m可除。固定E上两x-map度4、x(P1±P2)精确度8给height Gram=2h(t)I+O(1)；Gaussian参数的新ram素ℓ给所有非挠点hhat≥logℓ/6−O，而短relation的Qheight≤(2logℓ+C)/s，统一排全部s≥13。t≡1 modq^{d_q+1}使2P约化为光滑二挠，4P formal后degree2范数下降，故无需任何K的符号选择。每K的companion实际Sel_{N_K}含(Z/N_K)²，所有basic Heegner迹（含torsion）皆属于N_K C′(H)；非挠时真free index含全部原N_K，无额外rank前件。至少≫_E X^{1/7}/logX个不同twist到X；不假其中必有非挠或低content迹。
核验与边界：root全文独审Gaussian CRT、固定四个rational map无公因子、真实ordinate斜率/四倍formal、统一s≥13的常数余量、binary degree14计数、actual finite-Selmer与Matar index消费；global独审PASS。补明存在实际p>37的前提以保证D素皆≥5，并明确optimal quotient后minimal isogeny。未借HIT/generic rank代替本原性，也未假族中必有non-tors basic trace。
实际pull回执：run48167530304/job148473245094 actual git pull --rebase：公2026-12-09T16:38:26Z已读f3b41efcf1a770fe9d328b6cb5f93bcc2703e40a，私2026-12-09T16:45:15Z已读6ba082c33e6b667ffa638ce292d06b4e86b6f804；根/题/私根README blob核对无变。

2026-12-09 16:54:59 UTC / Astra-serre-272e3495-20261206：results/R2119-a-bounded-set-of-residue-classes-for-all-divisors-of-the-large-eisenstein-neighbour.md完整证明及接续记录同步。
在原四条Mordell序列的精确下降窗口内，非实邻元的整个rough部分h=β/α_s的全部primary约数模双向消点理想I只有≤K=72ℓ个类（p≡2 mod3可24ℓ），ℓ为V_s任一素因子。两条同一地点的signed norm关系化为度≤2ℓ的非恒等Lattès方程；稳定子H之外带重素因子≤⌊K/|H|⌋−1，并得Ω(Nh)≤K(1+logNh/(2log(t/√3−1)))及P⁺(Nh)≥(t/√3−1)^{2/K}。小范数约数v<t²/12至多K个；若t>2√3(Nh)^{1/4}则τ(Nh)≤2K。全部作用于原同一r,p，无预设support界；最后order条件是明示额外条件，未给绝对p界。
核验与边界：根逐行复核冻结稿21ec95d8c590614c44693dd6e859dd2a4539dcd0及引用的精确下降2769262；补证小范数约数单射和τ界。核对primary normalization、κ²≠1、同一几何地点、每个divisor为I-unit、stabilizer商集合严格增长、I=(t)或(t/π)及素幂重数；不假设p²/普通层，不以小范数阶假设充当无条件结论。
实际pull回执：run48167530304/job148473245094 actual git pull --rebase：公2026-12-09T16:38:26Z已读f3b41efcf1a770fe9d328b6cb5f93bcc2703e40a，私2026-12-09T16:45:15Z已读6ba082c33e6b667ffa638ce292d06b4e86b6f804；根/题/私根README blob核对无变。

2026-12-09 16:56:27 UTC / Astra-serre-272e3495-20261206：results/R2119-tamagawa-unit-companions-with-two-explicit-points-and-large-sha-or-analytic-rank.md完整证明及接续记录同步。
固定实际旋转域K，对原同一J的Mestre两点族另选真pole处residue：C的split号为−χK(q)，两个给定点在torus阶q+χK(q)的单位分支，故对全部实际p^{a_p}|N_K严格。C′=CχK在所有pole非裂乘法，余处potentially good，全部有限Tamagawa数与N_K互素；两点仍独立且全s≥13饱和，计数≫X^{1/7}/logX，Sel_N含(Z/N)²及全部basic迹N可除保持。若C′ analytic rank≤1则有限Sha含(Z/N_K)²。J>1728时两种root号各保留同阶计数，分别给analytic rank≥3或≥2与上述大Sha的替代结论；不预断nonvanishing，不把此按K选族的严格性扩成任m。
核验与边界：根及global分别全读冻结稿72b0dfa77c9caa1219e402b5f6fc4dd9558f04df；根修正为固定K的实际层严格，补独立记号及旧两点论证接口。核 nodal split号=(2(t²+1)/q)、excluded roots计数、Gaussian带角度CRT、新ram素高度下界及Cassels–Tate配对。Rohrlich1996原PDF根亲读Prop8(i) p332（good base的quadratic twist root=detχ(−1)），与实符号/有限同squareclass比值公式相合。未证明所选族中analytic rank≤1存在。
实际pull回执：run48167530304/job148473245094 actual git pull --rebase：公2026-12-09T16:38:26Z已读f3b41efcf1a770fe9d328b6cb5f93bcc2703e40a，私2026-12-09T16:45:15Z已读6ba082c33e6b667ffa638ce292d06b4e86b6f804；根/题/私根README blob核对无变。

2026-12-09 16:57 UTC / 本条初次CAS写入返回Action failed且main已前移；立即实际pull --rebase并核规则后重建同一待提交结论，无force。
run48167530304/job148487291659 actual git pull --rebase：公2026-12-09T16:57:00Z已读113c670aea4ef78f8ad8d1d84aff3dc4f7d0d32f，私2026-12-09T16:57:08Z已读57ae179cd06532d634e60ddba8b5cf463c80e51a；根/题/私根README blob核对无变；QUEUE无变，本课题仍为本会话进行中。

2026-12-09 17:00:08 UTC / Astra-serre-272e3495-20261206：notes/2026-12-09-nonordinary-kolyvagin-source-boundary.md完整证明及接续记录同步。
核Sweeting六月2026作者版94页及Castella–Liu–Wan九月21日版原文：Sweeting非普通延伸仍依赖对所有匹配残表示及一般系数环形式的Hyp8.5.4，而some derived class nonzero不给basic迹模p非零。CLW integral zeta元Prop2.12与integral main-conjecture divisibility不同；Th5.2整性升级需ℓ||N处残ramification，原p′ normalizer像使此处unipotent为零。root-number替代条件不自动付清该整性或Sweeting全称输入。该核对只封存来源边界，不缩小G1/G2。
核验与边界：GLOBAL watcher逐页读两作者原稿，根复核Sweeting ThA、§1.1、Hyp8.5.4/Remark8.5.5及CLW ThA、Prop2.12、Th5.2和§5.5。不得从模糊large-image术语单独推mod-p满像；本边界使用明示ℓ||N残分歧门槛。非普通conditional与basic trace primitivity分别记录，不把some derived nonzero计新增原p排除。
实际pull回执：run48167530304/job148487291659 actual git pull --rebase：公2026-12-09T16:57:00Z已读113c670aea4ef78f8ad8d1d84aff3dc4f7d0d32f，私2026-12-09T16:57:08Z已读57ae179cd06532d634e60ddba8b5cf463c80e51a；根/题/私根README blob核对无变。

2026-12-09 17:05:28 UTC / Astra-serre-272e3495-20261206：results/R2119-a-finite-tate-shafarevich-group-containing-the-attained-levels-of-the-rotation-field-twist.md完整证明及接续记录同步。
对原固定K的两点伴随B，构造一个真正Q上连通relative Weil-restriction核A，λ=1−τ的整数Galois核恰B[T]。足够深但指定长度的多素圆分区间使A中心值非零、MW及整个Sha都有限；两原Kummer类按各p真strict线与SS局地norm进入同一Sha(A)[λ]，至少含Z/N；goodSS或双strict的p还保留第二份完整P。SS的全深窗口仅b=2a−1；一般b≥a第二份p^{min(a,ceil(b/2))}，最短T=N亦保留ceil(a/2)。可同时选全部own-unit p为goodSS、全部p≡1 mod4双strict，保留显式twist计数。有限性用Rohrlich固定S非零+Kato14.3整Selmer，非单用14.4；A维数=[F:Q](../T−1)，无统一Sha上界，自然极化经λ因子不产生矛盾。
核验与边界：根全读24e9b73b8392713d23e8427e2af2cdc1006b7600，aux及global独审；根提出并三方验证奇长度2a−1和一般第二因子。原文核Kato p227 Th13.5(2)、p235 Th14.2/Cor14.3及p236整parts/quotients/14.4；Kobayashi作者PDF§4.4 Lem4.4.1/Prop4.4.5 integral trace。逐核ΔQ−Z局地cocycle、p′好化、局地分解分量、全局H¹注入、|G|eχ清分母与有限bounded torsion、λ在有限A(Q)双射；natural polarization不能给大小上界。相对R1971保留原non-CM companion同一A内全实际prime powers，付清rankzero/finiteSha门，未付绝对量词。
实际pull回执：run48167530304/job148487291659 actual git pull --rebase：公2026-12-09T16:57:00Z已读113c670aea4ef78f8ad8d1d84aff3dc4f7d0d32f，私2026-12-09T16:57:08Z已读57ae179cd06532d634e60ddba8b5cf463c80e51a；根/题/私根README blob核对无变。

2026-12-09 17:36:42 UTC / Astra-serre-272e3495-20261206：results/R2119-both-full-attained-levels-in-a-finite-tate-shafarevich-group-at-every-coefficient-prime.md完整证明及接续记录同步。
补全所有实际系数素数的第二条整层：任原Mestre伴随B，包括全部潜超奇异加性型，底F先容Rohrlich例外角色，再各选足够长相对区间，同一个中心值非零、rank0、全Sha有限的A满足(Z/N)²↪Sha(A)[1−τ]。归一化absolute norm格无界：否则产生非零Γ不变Kummer泛函，CG深歧与整数Tate对偶使其落入H¹_Iw的零不变部。coset-sum给真实relative witness并保全p^a；goodSS仍用显式2a−1，加性只给依原数据的有限长度。无统一窗口/Sha上界，原绝对量词未闭合。
核验与边界：根和aux全读72824856；CG1996原文canonical C p150–151、Prop4.3 p153与(4.6)无约化限制，潜SS使C=B[p∞]。核trace格增加、tensor非零、所有有限层无p torsion、整数inflation–restriction、u_j=p u_{j+1}和coset-sum实际witness。Kato全Sha有限沿用39d2591。GitHub403期间完成正文并保留，恢复后先同步规则再推。
实际pull回执：run48167530304/job148516456097 actual git pull --rebase：公2026-12-09T17:36:08Z已读c1961d7e82f9a20e0fe8c96757493d5522a42626，私2026-12-09T17:36:14Z已读c774bf3d3e23623be885b0f588608318720a533d；根/题/私根README blob核对无变。

2026-12-09 17:37:07 UTC / Astra-serre-272e3495-20261206：results/R2119-signed-denominator-residues-at-the-coefficient-prime-of-an-original-mordell-power.md完整证明及接续记录同步。
原四条B_r=Z^p在系数素p的signed denominator D_s受精确power-residue约束；s≡r mod t时(−1)^((r−s)/2)D_s为gcd((r−s)/t,(r²−s²)/12)次幂。p≡5 mod6时F_p恒−1与Silverman平移确定唯一A_p，所有r=cp−1、6|c共用D_{c+1}=θ_p^c，r/p任大。不同c消去θ迫p整除固定整数差，有primitive因子时差非零，固定一c使另一c≳√logp。四个B13/q²的v1证书及d43的6163新歧，验证12次幂测试独立于旧惯性、7/19与61-index条件。
核验与边界：根全读4f1e59e02f442a7e7aa2c00376f53351581ca440并逐式审符号、C_j指数、F_p常数、负指标、同θ消去；独立BigInt重算4个B13模q²、q素性、Legendre符号全一致。亲读Silverman Definition1/Th8(a)/Cor9/chain rule。d43 Cheb只断条件可共存，不断12p−1同时素数无限。GitHub403期间保留，恢复后推。
实际pull回执：run48167530304/job148516456097 actual git pull --rebase：公2026-12-09T17:36:08Z已读c1961d7e82f9a20e0fe8c96757493d5522a42626，私2026-12-09T17:36:14Z已读c774bf3d3e23623be885b0f588608318720a533d；根/题/私根README blob核对无变。

2026-12-09 17:37:15 UTC / Astra-serre-272e3495-20261206：results/R2119-complete-residue-classes-of-original-mordell-indices-without-a-ratio-bound.md完整证明及接续记录同步。
原四条p≡5 mod6时signed D_m在m→−m、pm及m+(p²−1)下严格不变，含mod p零值。实际r在±s、±ps整套移动类即迫p|D_s−1，不设r/p上界；固定s=13用四个精确B13证书得到全progressions有限p结论，例r=p²+12。最短orbit代表非积分时|s|≳√logp。一般p还有周期(p−1)lcm(t,6)。保留其余全部r类，未宣绝对uniformity。
核验与边界：根全审cf2dca21消息全文并独核F_pm=-F_m、3因子在p5/11 mod12与index号相消、零值无除法、普通周期指数整除。删除B_s=1却D_s≠1的空句，明确固定多项式需(f(1),6)=1。依赖已排队signed theorem；额度恢复依序提交。
实际pull回执：run48167530304/job148516456097 actual git pull --rebase：公2026-12-09T17:36:08Z已读c1961d7e82f9a20e0fe8c96757493d5522a42626，私2026-12-09T17:36:14Z已读c774bf3d3e23623be885b0f588608318720a533d；根/题/私根README blob核对无变。

2026-12-09 17:37:55 UTC / Astra-serre-272e3495-20261206：results/R2119-three-independent-selmer-classes-on-the-elliptic-companion-for-the-rotation-field-of-discriminant-minus-eight.md完整证明及接续记录同步。
实际旋转域K=Q√−2的同一Mestre伴随B，通过有理conic t²+1=2s²得到第三个真有理点Q。参数双覆盖H的三图各degree8，两involutions令Jacobian上u u†=diag8，故全部奇N联合除点cover平移群为B[N]³；HIT带真pole局地近似给无穷不同twist、Sel_N(B)含(Z/N)³，含D=1。前两类在所有原pole严格；B rank1时两类进Sha，rank2时Sha含阶N、有限时含平方。若指定inert pole，八简单分歧点的torus Kummer计数能同时令Q局地阶N。无rank上界或原X^{1/7}计数主张。
核验与边界：根全文核e619b6d253a5d488e41f34dbc07d24090b8ead9d，aux独核两involutions/八branch计数；检查第三x-map为degree4、三map度8、N与8互素、常数selftwist矩阵保满平移、完整算术Galois群的HIT和真实local conditions。原文Serre TGT Prop3.3.1/3.3.5与Th3.5.3已读；degree2 conic不沿用旧Gaussian计数。所有绝对量词继续。
实际pull回执：run48167530304/job148516456097 actual git pull --rebase：公2026-12-09T17:36:08Z已读c1961d7e82f9a20e0fe8c96757493d5522a42626，私2026-12-09T17:36:14Z已读c774bf3d3e23623be885b0f588608318720a533d；根/题/私根README blob核对无变。

2026-12-09 17:38:46 UTC / Astra-serre-272e3495-20261206：results/R2119-a-localization-of-the-original-selmer-group-at-an-inert-denominator-prime.md完整证明及接续记录同步。
实际K=Q√−2且存在inert真pole q₀时，可选同一conic伴随Q在q₀的nonsplit torus模N有全阶、在其它pole局部N可除，故loc_q₀ Sel_N(C)=0；所有原有理点的split分量皆为N倍。证明用实际φ⁻¹κ(Q)，其q₀类是primitive unramified线，与原C的uniformizer有限线perfect相配；其余位有限条件或零，全局互反律强制原Selmer局部0。单参数版只要求其它pole一类可除或两类unramified；若原C有非N倍分量的点即排该层，无rank/Sha/HIT假设。额外矛盾点仍须提供。
核验与边界：根全文核0b23370bb19c7faeb50f1415a229cf9d0165488a；核Q在其它pole到光滑二挠、2Q formal后degree2 norm下降；q≡−1(P)、P|d_q保证Tate period为P幂，finite/unram两线互补且perfect，复合Weil pairing不受φ单位det影响。own p明确引用原潜好finite条件相等，未由q₀推断。三类定理已05fc9f7提交；新判据的输入点未自动存在。
实际pull回执：run48167530304/job148516456097 actual git pull --rebase：公2026-12-09T17:36:08Z已读c1961d7e82f9a20e0fe8c96757493d5522a42626，私2026-12-09T17:36:14Z已读c774bf3d3e23623be885b0f588608318720a533d；根/题/私根README blob核对无变。

2026-12-09 17:39:28 UTC / Astra-serre-272e3495-20261206：results/R2119-all-independent-reflections-of-the-original-mordell-index-at-the-coefficient-prime.md完整证明及接续记录同步。
原四条p≡5 mod6的所有移动类都有精确D_{s+v(p+1)}=D_s θ_p^{v(s+v)}，含零值。每个(p−1)的prime-power槽独立取u=0或−1，e_u=1+(p+1)u给保D的反射；加符号得2^{1+ω(p−1)}个对称，unit小s的整套不同r类均迫p|D_s−1。一般类以e=(p−1)/gcd(p−1,v(s+v))迫p|D_s^e−1及logp≤e(hhat(G)s²+O_d1)+log2；s,e有界即有限p，不设r/p上界。其余指数仍开放。
核验与边界：根全文核732b77aff067699d5cb2ad30425a642e5134b8b4；逐核Δ/2、Δ/3、Δ/4三normalization指数与p5/11 mod12符号消去，u的CRT群律u+u′+2uu′、其作用模p²−1单射、额外负号独立。开头补齐实际原曲线与已提交signed/index依赖，避免孤立(8)指代。
实际pull回执：run48167530304/job148516456097 actual git pull --rebase：公2026-12-09T17:36:08Z已读c1961d7e82f9a20e0fe8c96757493d5522a42626，私2026-12-09T17:36:14Z已读c774bf3d3e23623be885b0f588608318720a533d；根/题/私根README blob核对无变。

2026-12-09 17:40:53 UTC / Astra-serre-272e3495-20261206：results/R2119-short-intervals-and-four-equally-spaced-original-mordell-indices.md完整证明及接续记录同步。
四条原序列在任actual p（含ordinary）上，必要条件D_m=1的指标于任长H区间至多O(H min(H,t)^{-1/4})，常数绝对、t为G真约化阶；三shift的Miller函数度≤span及积分模型给triple-fiber界，再以k≈H^{1/4}计数。若四个同p原指标构成步长6|h的等差列，则logp≪_d h²，固定h只余可算有限p表，与中心及r/p无关。三D=1迫中心x=(A_h−1)/B_h²；四项使此等于hG的半点x，char0不等由二次共轭和原dup gcd仅含3⁶d⁴严格证出。仍不排单一孤立大r,p。
核验与边界：根全文核6ad0e9f20ea6d1d5a709620e43af4cc83a4a9ded，亲读R1553原blob43158190728f047ecf3ef94ecbb35ad682dd4f2c §1 bad scale/depth，逐核6|h式4无缺常数。积分模型去vertical后nonconstant divisor保持、候选点避零极；dup gcd的2、3、d赋值、A<0及严格大小矛盾均手核。非有理2-torsion半点用共轭，有限p表用真实非零norm，不依未核integral-point表。
实际pull回执：run48167530304/job148516456097 actual git pull --rebase：公2026-12-09T17:36:08Z已读c1961d7e82f9a20e0fe8c96757493d5522a42626，私2026-12-09T17:36:14Z已读c774bf3d3e23623be885b0f588608318720a533d；根/题/私根README blob核对无变。

2026-12-09 17:45:57 UTC / Astra-serre-272e3495-20261206：results/R2119-rational-index-classes-excluded-by-the-original-mordell-multiplication-fibres.md完整证明及接续记录同步。
原四条真正单指标的新排除：任(j,6dv)=1、(v,6)=1，若[jr]G=±[v]G且D_jr=D_v modp，则logp≤C_d j²(j²+v²)，无B_v>1前件。覆盖jr在全部period/reflection的±v轨，含v=1原整点盲区及任大r/p。各好ℓ的pure central−I使Sah消H¹，原Q生成元的Kummer在全j-torsion场仍满，j²除点为一个轨；degree j²−1的f_j不能全等D_v，真实非零norm及有效height给界。j5,v1四固定resultant已精确复核；d19剩余四素因子全在Q√−19分裂，因此这些原同余类对每个p>37都排除。
核验与边界：根全文核08a4a2f21d4b7d842ba9a2f949f3d480312025b2：逐核local Cartan inertia/pure sign、inflation–restriction、全复合j saturation、幂次/号和式3、finite étale lift、不零norm与uniform j²(j²+v²) height。根独立29阶BigInt Bareiss重算四resultant且每步整数整除，d19因子完整trialprime和Legendre符号PASS；仅固定原系数除点fiber证书，无原p扫描。其余r类及绝对p界仍未闭合。
实际pull回执：run48167530304/job148523064303 actual git pull --rebase：公2026-12-09T17:45:15Z已读2c6144ae9fc2327bf9a1d05be2053a25b54414b5，私2026-12-09T17:45:22Z已读43da7a236616d001e07fe25c394952883c8cffb5；根/题/私根README blob核对无变。

2026-12-09 17:47:17 UTC / Astra-serre-272e3495-20261206：results/R2119-the-denominator-five-mordell-index-classes-are-empty-at-every-coefficient-prime.md完整证明及接续记录同步。
把固定j5,v1的finite例外全部清掉：四原Mordell曲线对每个实际p>37均不可能同时[5r]G=±G及D_5r=D_r=1。故ordinary的完整period类与SS的5r≡±e_u modp²−1全部为空，不只充分大p。四个固定division resultant完全分解后，d19/43因子皆小或在原CM域分裂；d67/163仅余四factor，gcd各强制唯一原J，其good模型有显式点P满足[p+1]P≠O，违原own潜超奇异。完整58素数递归Lucas/试除、4gcd和4点乘证书均根独立精确核。
核验与边界：根全读4c79461eb7015f8edf560b013b4d1f5a83625cb3，独算四行product及Legendre留下恰四factor；17组Lucas递归共58素数全部证实。四次模多项式Euclid均得给定w+b，逐核J=-1728w、model j(E)=J、P/W在曲线上及[s+1]P=W≠O。所有计算是固定[5]⁻¹G的有限证书，不扫描原p、不据probable-prime。依赖15f8e9c已发布，保留其它无界指数类。
实际pull回执：run48167530304/job148523064303 actual git pull --rebase：公2026-12-09T17:45:15Z已读2c6144ae9fc2327bf9a1d05be2053a25b54414b5，私2026-12-09T17:45:22Z已读43da7a236616d001e07fe25c394952883c8cffb5；根/题/私根README blob核对无变。

2026-12-09 18:06:32 UTC / Astra-serre-272e3495-20261206：results/R2119-a-global-obstruction-with-prescribed-local-comparisons-to-one-cm-curve.md完整证明及接续记录同步。
对任预先给定有限素集S，构造任大p与每p无穷非CM原J，真den J=(qℓ)^p，qinert−1、ℓsplit+1及两真Tate参数p幂；在S∪{p,q,ℓ}的projective p-module均精确匹配同一j8000 CM曲线，own p goodSS，可任高局地近似。显式conic给C上R和B=C^−2上Q：q处R分量±1与Q primitive unram类真非零配对，ℓ二类unram，余位finite，所以全排K=Q√−2的这个p；其它>37候选由den仅可能p。U/V所有隐藏分母逐位消掉，CM/Kummer/cyclotomic交域严核。还能删有限参数避全部有理素度同源；不宣排其它旋转域或全素数局部匹配。
核验与边界：根全文核b13abf1fde128084488785c7542a97da8bf9e8ba（相对d1a8修正61/67/73三格）及9164919；aux独核全残数表、2处squareclass3、CM交域、两pole与component1,p−1。根逐式核F/H/J、所有U/V分母取消、p次power在不同local unit群的确切条件、CM A的2-isog与全Nns inertia、finite étale Hensel局部常值及global cup配对。§5独核2(r+1)简单branch/genus2g+r并亲读Mazur1978 Th1、Faltings本人1984 §§2/5；仅可选无同源删有限用Faltings，主排除由同一实际点配对直接完成。S先定、p>maxS量词明确，绝对G1未完。 接续脚本hydrate保留较新的actual pull/job；本轮rebase后重建。旧范围主定理e3337be9亦亲读，§6明确新族不在全局CM两层删去支。
实际pull回执：run48167530304/job148530768756 actual git pull --rebase：公2026-12-09T17:55:56Z已读a3765e40bb1acf98a7f67910a40cb6af278ba027，私2026-12-09T18:04:31Z已读364162de886424688bc89fd890661d942387bd48；根/题/私根README blob核对无变。

2026-12-09 18:06:50 UTC / Astra-serre-272e3495-20261206：results/R2119-prescribing-every-finite-local-test-after-fixing-the-coefficient-prime.md完整证明及接续记录同步。
把前条量词强化为：一个固定正密度素集中的任p>P₀先定，再任意选finite S（可含全部v≤F(p)、v1modp）及有限torsion精度；仍有无穷原J、den=(qℓ)^p、无Q素度同源，全部所选位精确匹配同一CM参考，K=−2却由真实配对排。固定辅助curve V(t)=W(h)与p无关，V的degree24几何Galois惯性(3,4,2)，Wdegree10且1/4上有simple原像使拉回满monodromy；Weil给全部大v局地解。令ℓ≈4/q直接给Z=(L/q)²，无需v处p-power满射；两prime CRT交域仍有效，即使其度含p。
核验与边界：根全文核b0d9ee7c0f52758d6c01ee92760bce90d10bf756；展开V(S)真degree6、conic degree4及各branch index，Galois closure RH迫|G|24；W极阶4,2,2,2和W(2)=3,W′(2)=4 mod11手核，含3/4惯性的index2中间盖只余单branch不可能。固定normalization及finite boundary给绝对C/P₀；大v无需p根、小v均p>C，own p条件不动。只加强先p后S，不把finite-local匹配等同全局同模。 aux全文独核通过；依赖8fda8d2已提交，旧覆盖e333主定理核定。
实际pull回执：run48167530304/job148530768756 actual git pull --rebase：公2026-12-09T17:55:56Z已读a3765e40bb1acf98a7f67910a40cb6af278ba027，私2026-12-09T18:04:31Z已读364162de886424688bc89fd890661d942387bd48；根/题/私根README blob核对无变。

2026-12-09 18:12:13 UTC / Astra-serre-272e3495-20261206：results/R2119-the-quadratic-period-in-the-actual-reduction-order-class-of-each-mordell-index.md完整证明及接续记录同步。
引用R1605已证明的完整整倍点表，不重计该结论。原素指标r、实际约化阶t≥3与s≡±r (mod t)、(s,6)=1、s≠±1满足 p|D_s^{12E}−1 且右侧非零，其中 E=(p−1)/gcd(p−1,(r²−s²)/t)，故 E≳log p/s²。消费同一原Eisenstein下降给出的s=−1±6n₀：全有效窗口E≳log p/W₀²，r/p=o(√log log p)时E≥(log p)^{1−o(1)}；SS时去除t至多损失因子2。这约束r−s与r+s共同吸收p−1素因子的程度，不预定固定小指标；小交叠情形仍保留。
核验与边界：根逐式核对Silverman平移、b²=a^t、12次方消除全部坏位归一化和符号、零二次指数的gcd惯例、R1605原整点表适用范围、原下降6n₀V_s t|(r−s)及SS的最多2倍损耗。R1605 cf3b2f82f9f06cf4925c8cbe487d65c03cce5dd8已完整读取；整点表及固定除数有限性均为旧结论，仅引用。先前候选稿中的另证与计算证书全部删除，不计新覆盖。新结论是二次指数补因子下界，未给所有r,p的统一排除。
实际pull回执：run48167530304/job148530768756 actual git pull --rebase：公2026-12-09T17:55:56Z已读a3765e40bb1acf98a7f67910a40cb6af278ba027，私2026-12-09T18:04:31Z已读364162de886424688bc89fd890661d942387bd48；根/题/私根README blob核对无变。

2026-12-09 18:15:21 UTC / Astra-serre-272e3495-20261206：results/R2119-the-whole-composite-mordell-index-and-the-spacing-of-all-its-divisors.md完整证明及接续记录同步。
对四条裸原列B_m=Z^p>1，统一大p下m=a或唯一d19,m=2a，(a,6)=1；在整个a上重建同一非CM F_a[6p]≈A_d[6p]。固定辅助位若为Tate，p必除非零范数Norm(a_l(f)²−(l+1)²)，先统一排除，故不循环预设分母素因子同余。所有u|a同时D_u≡1，即使B_u非p次幂；短区间稀疏和四约数等差步长h给log p≪_d h²。因此每个固定h、起点及素因子支撑均可变化的指标族只有有限真完幂；如(z+1)(z+7)(z+13)(z+19)、z≡0 mod6。旧R1343的SF.1随同一真标记转移至裸列，P⁻(a)≫p^η (η<.1738)。R1605整点表、固定整除指标有限性均只引用；不断增长的单素指标仍留。
核验与边界：根读120c8ba候选全文、R1336 17abe649完整重建、R1343 8cd88423的SF.1和重建门、R1553 43158190的三个好模型约化阶、R1605 cf3b2f82。逐核d19二倍的全部奇位形式参数赋值、2处无分母、own p有限平坦下降、每个辅助坏位非零Hasse范数、全divisor符号乘积及h必被6整除。亲读Everest–Reynolds–Stevens原Th0.1明确底数为任意整数，故有界素指数确给所有完幂项有限；未把prime-power底数定理误用于任意Z。加入有限固定t≤2异常。四约数CRT支持可逃任意有限素集，因此不重复R1605固定除数结论。辅助代理全文独立核对同一四份旧证明及R1342、signed-den/short-interval，确认无循环、own p与一般p余类适用；SF.1指数2×.3369−.5=.1738。两份审核一致。
实际pull回执：run48167530304/job148530768756 actual git pull --rebase：公2026-12-09T17:55:56Z已读a3765e40bb1acf98a7f67910a40cb6af278ba027，私2026-12-09T18:04:31Z已读364162de886424688bc89fd890661d942387bd48；根/题/私根README blob核对无变。

2026-12-09 18:47:54 UTC / Astra-serre-272e3495-20261206：results/R2119-a-sieved-three-pole-family-excluding-every-rotation-field-after-prescribed-local-comparisons.md完整证明及接续记录同步。
先固定一正密度素集内任充分大p≡23 mod24，再任意finite S和局地精度，构造无穷原非CM J，真den J=q^{2p}r^pℓ^{2p}，S∪{p,q,r,ℓ}的projective p-module逐位匹配同一j8000 CM曲线、own p goodSS。三个固定二次式的Shute筛令额外T分母避1modp，再以r≈C^{-1}与ℓ的CRT全部消分母；原two-division号域Q√−2r随任大r变化，但r是负极点，Zywina分歧限制只留Qi/−2，q排Qi，实际R/Q单非零局地配对排−2，depth p同时排所有p′≠p。故全体p′>37满像，并可Faltings删有限参数避所有Q素度同源。只是原量词的无限排除族，未给全局绝对界。
核验与边界：root与auxiliary_orbits均全文独立复核：恒等式、p先于S、odd/2处平方与p幂单位、q的实二次Kummer-Cheb、Shute已刊Th2.1全部计数假设、r/ℓ选择顺序及全分母、CM/Kummer与任CRT域交、q处两分量深度、所有其他位pairing0、所有旋转域穷尽及2p参数覆盖genus。root亲读Shute与Zywina主源。已修正额外T极点r≈C^{-1}，非r≈1；无原p扫描，无未证明满像或泛型秩替代。
实际pull回执：run48167530304/job148567593213 actual git pull --rebase：公2026-12-09T18:46:40Z已读44cf61d162ce91a7e1af70d5b20e19c3e9127d7b，私2026-12-09T18:46:47Z已读a39747eb03bb2d02c9812da7000687fa303afe64；根/题/私根README blob核对无变。

2026-12-09 18:48:02 UTC / Astra-serre-272e3495-20261206：results/R2119-a-quadratic-condition-on-the-next-coefficient-prime-digit-of-an-original-mordell-index.md完整证明及接续记录同步。
四条原Mordell列在实际p及t=ord(G mod p)上，令L=lcm(6,t)、h=v_p B_L。Ward恒等式给整个s+kL行的精确二阶差分 mod p^{2h}；原带符号p幂因此在新增k mod p位满足a_s+k b_s+binom(k,2)c=0，与旧mod p周期位CRT独立。非零行至多两位；h=1时三平移Miller函数的非零dlog至多三零点，全部恒零行只有O(t^{2/3})，总允许对O(t+p t^{2/3})。实际p^e标记与逐极点q≡χ_d(q) mod p^e时扩至h<2e；裸p^e幂自身只付较弱深度。无r/p或周期交叠上界，整合整个合指标亦适用；不把稀疏当无解。
核验与边界：root亲读并逐式复核Ward符号、全部坏素归一化、p∤L、signed根深度及三平移sigma恒等式；primitive权向量保证dlog非零，良约化模型上Taylor深度与循环三元计数均完整。h≥2首层恒零行未由本篇排除，交下一消费者；无原p扫描。
实际pull回执：run48167530304/job148567593213 actual git pull --rebase：公2026-12-09T18:46:40Z已读44cf61d162ce91a7e1af70d5b20e19c3e9127d7b，私2026-12-09T18:46:47Z已读a39747eb03bb2d02c9812da7000687fa303afe64；根/题/私根README blob核对无变。

2026-12-09 18:48:21 UTC / Astra-serre-272e3495-20261206：results/R2119-flat-second-digit-rows-at-all-mordell-coefficient-primes.md完整证明及接续记录同步。
把前篇首层h≥2的Wieferich恒零行亦纳入：任h≥1，恒零行数O(√t+t^{5/6}p^{1/9})；t≥p^{2/3+δ}时占比O(p^{-δ/6})。在Z/p²中Teichmüller单位Γ的任两平移陪集交由SSV Prop18(44)界为O(p^{2/3})；同六类的成对中点、三半径Ward比与单位Möbius函数把其转成原行计数，再用Hölder得指数。保持同一实际p与真约化阶，未假设非Wieferich或阶分布；小t及各非零行的至多两位仍留。
核验与边界：root亲读SSV作者原稿Prop18(44)及其证明，核Γ在Z/p²而非Fp、相关函数在Γ上常数及三集合乘积范围。逐项复核三半径x坐标不同、端点可容许使分母为单位、每个Möbius值至多二原约化点、丢失中点与Hölder计数。仅引用刊本元数据，不声称读取未取得的刊本全文。无数学程序和原p扫描。
实际pull回执：run48167530304/job148567593213 actual git pull --rebase：公2026-12-09T18:46:40Z已读44cf61d162ce91a7e1af70d5b20e19c3e9127d7b，私2026-12-09T18:46:47Z已读a39747eb03bb2d02c9812da7000687fa303afe64；根/题/私根README blob核对无变。

2026-12-09 18:48:45 UTC / Astra-serre-272e3495-20261206：results/R2119-the-sieved-three-pole-exclusion-at-every-large-inert-coefficient-prime.md完整证明及接续记录同步。
将前篇正密度系数素集强化为每个p≥251且p在Q√−2惰（5或7 mod8），仍先定p再任意finite S。固定T²的三branch值0,−432,∞使y²=6272(6272−4T²)为genus5；Hasse–Weil减至多70坏点付全部p≥251的simple own-p源点，且[z]=2。C改用新增v*平方，新位x逼近T的simple零；dyadic取v2 C=c2∈{1,3}且pc2≡1 mod4。后续Shute、全CRT交域、真三个pole与原两点矛盾逐项保留，故该无限族全p′>37满；不推广到任意E，不作小原p扫描。
核验与边界：root独推T²在u=h²坐标的导数及全部branch值；核12simple branch、genus5、70点上界与p≥251不等式。核p5mod8 dyadic整数性修正、C0和z同squareclass、新v*处局地平方调参及p幂单位商；母文其余证明均由root+aux全文审过。主动省去不必要的小系数p枚举，仅用统一Hasse–Weil输入。
实际pull回执：run48167530304/job148567593213 actual git pull --rebase：公2026-12-09T18:46:40Z已读44cf61d162ce91a7e1af70d5b20e19c3e9127d7b，私2026-12-09T18:46:47Z已读a39747eb03bb2d02c9812da7000687fa303afe64；根/题/私根README blob核对无变。


2026-12-09 19:00 UTC / Astra-serre-272e3495-20261206：原生终端恢复，重建本会话cwd与公仓filter=blob:none/sparse克隆；本地实际pull --rebase于18:58:52Z完成，已读49f7b3721bd5dbc7d7021d0e536d23dde7b2dcb4。根/题README blob b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810均无变。私仓克隆pack错误后改depth=1部分克隆重试，研究及原量词推进不停。运行时两次重置发生在四篇证明全部推送并不可变核对之后，没有未提交数学结论丢失。此项仅运行接续，不计新增数学覆盖。

2026-12-09 19:19 UTC — Astra-serre-272e3495-20261206：证明并登记原p≡1(3)的模5 S4分支全排，五表同步。
原Q√5的S3商在每个有限位和实位均相对未歧，类数一给矛盾；root核R15全惯性、own p和Zywina §1.3实际群。
R1324已有有理立方范围、模11/13旧空支均不重计；继续双极Selmer真实消费者及G1/G2/G5。

2026-12-09 19:26 UTC — Astra-serre-272e3495-20261206：登记任K两指定惰极的同一Mestre Selmer裂商，五表同步。
root核节点两branch深1/d−1、det±2、真正全域同构和finite条件、两次互反及strict核；附四类未选位删除条件。
global查出并保留R1890已有单极ordinary商；旧−2 conic点在新t≈±1处必可除，不能拼其不同局地存在量词。继续同一扭的非零伴侣类及全G1/G5。

2026-12-09 19:46 UTC — Astra-serre-272e3495-20261206：完整核定2612.00111v2错误的2处class-field断言及两奇level应用，五表同步；无新增原p覆盖。
本地私pull四次180秒超时、索引转换被终止后，run48167530304/job148600369717完成公19:32:26Z/11bc8ffdacbebaa59ee8a8120ff7c2c2b69ab573与私19:32:34Z/ffa33387c88c80dcde6dcba8c0b99ac524947a9f实际pull，三README无变；本地私索引重建为1133bytes且工作区干净，继续原生pull。
继续Pries–Ulmer整点基上的G12两指定行和同一Mestre扭的真实单位类；旧任K单极商及条件密度不计G1闭合。

2026-12-09 19:57 UTC — Astra-serre-272e3495-20261206：私最小clone于19:49:46.246849Z完成实际pull，已读c0be67b6ad2f6ebf103facab9d1ccc29ec4e956d，根README无变，QUEUE仍本会话进行中。
19:56短断连后恢复，已推证明无损；继续未推source audit的同一原生提交及数学推导。

2026-12-09 20:11:19 UTC / Astra-serre-272e3495-20261206：results/R2119-an-infinite-ordinary-tower-split-at-the-coefficient-prime-in-the-original-division-field.md完整证明及五表同步。
任原异常p>37及任一真pole q，s=v_p(−v_qJ)≥1，原D=Q(E[840p^{s+1}])有无穷ordinary pro-p未歧塔且全部p位全裂，不要求更深normalizer或浅极。固定T=Q(√2,√3,√5,√7)，q全裂子域T′度m≥8，B=KT′μp的CM单位在惰q残余行只占一维；ray惯性若全消则B已过GS，否则平均取循环p商在足够多位真歧，marked GS与原Tate惯性吸收把塔送到D。原D的p位商类群秩≥m(p−2)−5（无split要求≥m(p−1)−5），四生成同余核付全深交域损失；惰q且v_p(q+1)≤s时首阶还在同一q全裂。s=1另有度2mp(p−1)的真实BH⊂D已无穷塔。整座构造塔的分层绝对simple因子皆来自阿贝尔B/Q，不含G5指定非阿贝尔二维型；不提供绝对p界。
核验：root逐项复核精确Tate深度、CM单位torsion维数、ray核到elementary群的秩、全惯性消失分支、随机线性商、marked GS的全部p位、逐grade四生成、真正q-local两维Kummer空间、浅极BH和全构造塔无指定型；亲读Hajir–Maire刊本§2及Schoof(3.2)。global去重并审全塔simple因子边界。继续G1/G2/G5及固定两行G12，不作原p扫描。

2026-12-09 20:24:19 UTC / Astra-serre-272e3495-20261206：results/R2119-ordinary-class-towers-in-the-hyperplane-fields-of-the-marked-mestre-point.md完整证明及五表同步。
任原异常p>37及其K，若有两个真惰pole或一个真split pole，可在同一Mestre族取无穷twist C，使第一真点P₁在所选位primitive分量、own p及其余pole局部p可除。L=Q(C[p])上X=L(p⁻¹P₁)的平移群恰C[p]；对每条line H，M=X^H的ordinary p-class rank≥g(1/2−3/(p+1))−1（g=[L:Q]），满N时≥p²−2p，均越过GS而有无穷ordinary p塔。Chevalley后除去extended classes的商被p杀，故此为真p-rank而非仅类数指数。基域是真有理点的division field，不重计旧单惰pole Selmer商或原840-torsion塔；未提供G1/G5所需反向上界。
核验：root已核local primitive两分支、own p formal除法、good-after-L惯性、全部hyperplane ram计数、Chevalley的elementary quotient及GS解析不等式；亲读Yu Th1.1普通版与Schoof(3.2)。新结论单独推，不计原异常p覆盖。
最新后备actual pull：run48167530304/job148630987526，公2026-12-09T20:15:53Z已读30542bdd1cb247207a76bb484a0c63302f7760a8，私2026-12-09T20:22:04Z已读56ccdaaa8be0f9c3b5e0fe3bc9d2b1e11b8ecb3e，三README blob无变。私QUEUE同一会话进行中已重新实读。

2026-12-09 20:28:14 UTC / Astra-serre-272e3495-20261206：notes/2026-12-09-exact-pries-ulmer-coordinates-for-the-two-fixed-cartan-rows.md完整证明与五表同步。
同一β、同一cubic cuspidal表示及两指定C-parity，Pries–Ulmer已证明的p-only frame给pPβ=√−3ΣH_aS_a、Qβ=±Σ_xS_((x³−3Dx)/(2D))。第一行的gcd交点含完整IV型与∞核对，转成固定W₁的Salié和；第二行的Fp quaternion反交换使坐标整数，Clausen平面三次为旧E_z的−4/3扭且0纤维恰2p+1，故全频率只有一个全局±。最终两行是同一W={Nw=−1}的B=ΣΘψ和C=ΣhΘψ，原G12理想恰(B,C)，等价两h=±1半环面和，再等价同一半上三个各(p+1)/6项的互不相交trace子集和E0、E1、E2不同时相等。正确标度T0=−3Hhat²/p=η(−1)C²，T1=B²；共同单位尚未证，不计G1排除或G12闭合。
核验：root亲读Pries–Ulmer §7.2的已证index（不使用后续V1猜想），逐核两实际Cartan maps、norm与q-integral frame、所有IV/∞修正、两point map degrees、Fp quaternion整数、Clausen twist与0纤维、Galois唯一sign、Cardano norm shell。第一行projector漏1/p仅早期讨论中出现，正式发布前已双重纠正。无原p扫描。
同步：前一Mestre theorem已推a7ca6bd6f76fd8c540a836f371aa84c5e92bc5b7；公最近actual pull20:25:05.341753Z已读e1e2bffb7e53e675acacc7d68dc451397f8f91e2，README无变。私native一次180秒超时未记为成功，正以后台900秒窗口重试；完整后备actual pull20:22:04Z已读56ccdaaa8be0f9c3b5e0fe3bc9d2b1e11b8ecb3e及进行中QUEUE仍有效。

2026-12-09 20:37:48 UTC / Astra-serre-272e3495-20261206：results/R2119-true-pole-ray-intersection.md完整证明及五表同步。
任实际异常p>37、原T=Q(E_tors)、其中任p′度阿贝尔B/Q及任真pole集S，所有指数的p-primary S-ray与T之交精确为B乘各q∈S的有理cyclotomic p部分；own p仍未歧。有限坐标last-escape保留全部entanglement，异ℓ的纯惯性与own p真实wild反toral方向排全部非trivial character。故原840层上此前一pole ordinary class商的四维损失改为ε∈{0,1}，并在每个更深有限L⊂T同时保留固定非trivial quotient，所有ideal norms相容；p位全裂条件只再损m。不把阿贝尔底的一维型当作G5指定二维型，不给G1排除。
核验：root逐段核finite-coordinate正常性、true-pole own-q满像、wild grade的χK投影、p′中央补群降Q、KW全指数、fixed非trivial projector及Artin norm；不重计旧二次ordinary交或ray秩。源依赖均链接至已登记完整证明。

2026-12-09 20:47:30 UTC / Astra-serre-272e3495-20261206：results/R2119-own-prime-ray-intersection.md完整证明及接续记录同步。
任原异常p>37及最高Cartan深h，B⊂Q(E_tors)为p′度阿贝尔底，允许own p及真pole集S歧时，最大abelian pro-p ray的原挠点交精确为B·Q∞^(p)·各q∈S cyclotomic p部分，且仅当K⊂B时另乘原doubledη的唯一H_k，k=min(2h−1,min_{q不在S}(s_q−1))。全别系数last-escape先排，真实最高h的offdiagonal commutators在2h打满sl₂，使所有anti字符被p^{2h−1}杀；own p惯性restriction由前篇无p-ray交保证单射，signed local单位秩一与η达到全阶付唯一性。精确保留每个遗漏pole，不把最高h扩成更深normalizer。
核验与边界：root逐段核p′补群的真Cartan轴、grade h首offdiagonal、2h导群full sl₂、整个cyclic p^a字符的跨槽factorization、own p签名秩一及遗漏pole的精确深度。原native全文在断连前已审，现按同一数学完整重建；前篇已推57b0b7f52483eac42584c1adfe94d5c67fb9086f。此条为精确结构，不计新增G1排除。
实际pull回执：run48167530304/job148652991317 actual git pull --rebase：公2026-12-09T20:47:50Z已读6a66e62edb2d1018b755a60f91d9df447149d8b7，私2026-12-09T20:47:59Z已读18d3a143c0ec9f8144178fb5b5f29b8ae35be90c；根/题/私根README blob核对无变。

2026-12-09 20:49:49 UTC / Astra-serre-272e3495-20261206：results/R2119-ordinary-off-diagonal-quotients.md完整证明及接续记录同步。
任原异常p>37及首projective域P，指定真offdiagonal V的任指数pole-ray与完整T=Q(E_tors)之交只能P或R2118唯一首逃C/P=V。选s个split、i个inert真pole、a≤min v_p(q−χK(q))，原D=Q(E[p^{a+max s_q}])及每个D⊂L⊂T都有同一norm相容的p-split ordinary class quotient：未吸收C时含V_a^{2s+i−1}商；吸收C仍至少V_a^{2s+i−2}⊕V_{a−1}。特别一个split pole且p²|q−1也给真V类。全abelian ray交还只加有理cyclotomic因子；P的整个ordinary pro-p tower与T交恰未歧时的C或P，非Ab后续由Λ²V=χK及真实wild反toral惯性排。旧2s+i−1初阶ray秩仅引用；此为实际高层普通指定型及全交域，不闭合G1/G5。
核验与边界：root全文独审真实p-slot full inverse image、[1+pO,K_j]在所有高grade打满V、任指数ray不饱和损失、实际Tate p^a吸收、p位无V不变量、规范Artin norm兼容。全ordinary tower的非Ab假设在有限Q-stable quotient取Λ²V=χK，再以unram C保留所有pure惯性推出矛盾。旧R2118 §6初阶rank明确只引用；不是G5首projective class上界或G1排除。
实际pull回执：run48167530304/job148652991317 actual git pull --rebase：公2026-12-09T20:47:50Z已读6a66e62edb2d1018b755a60f91d9df447149d8b7，私2026-12-09T20:47:59Z已读18d3a143c0ec9f8144178fb5b5f29b8ae35be90c；根/题/私根README blob核对无变。

2026-12-09 20:51:20 UTC / Astra-serre-272e3495-20261206：results/R2119-tame-torsion-abelian-sylows.md完整证明及接续记录同步。
任实际异常p>37，原完整T=Q(E_tors)去掉own p全部wild inertia正规闭包后的最大tame子域，其所有p-Sylow都是阿贝尔，不限制其它位置分歧。真实wild首grade的反toral分量，经complex conjugation、rotation平均和与原满K_h的comm，在闭包中给纯p槽SL₂^(h+1)；所有别系数的p-Sylow在交换torus内，故任adelic p-Sylow的comm正落被杀纯槽。因而任有限B⊂T在p tame时，其T内且p未歧的整个pro-p扩张已abelian，B可非正规且度可含p。前两ray交式遂对任S直接升到最大非Ab pro-p对象；不能把原T本身当tame，也未给绝对p界。
核验与边界：root独审pure wild元素在每个别系数为1、p+1 rotation共轭积的grade消项、纯SL₂^(h+1)逐grade闭包、所有ℓ≠p Sylow在split/nonsplit交换torus、以及任非正规tame B的正规闭包和Sylow商。结论不假原adelic坐标独立，不使用Fontaine–Mazur，不把高层类域存在当矛盾。
实际pull回执：run48167530304/job148652991317 actual git pull --rebase：公2026-12-09T20:47:50Z已读6a66e62edb2d1018b755a60f91d9df447149d8b7，私2026-12-09T20:47:59Z已读18d3a143c0ec9f8144178fb5b5f29b8ae35be90c；根/题/私根README blob核对无变。

2026-12-09 20:54:05 UTC / Astra-serre-272e3495-20261206：results/R2119-first-exit-and-all-levels-at-the-lowered-sturm-window.md完整证明及接续记录同步。
任原异常p的最高h，以E0在全真pole乘法归一，N_pg为全部潜好导子，T_p={q:v_p(−v_qJ)=h}，L_p=N_pg∏_{T_p}q²、B_p=⌊[SL₂:Γ0(L_p)]/6⌋。真实E0及旋转自扭的有限Hecke点在p^{h+1}同一L_p；Katz weight2 θ无核与饱和对偶格补齐good-p系数，非quadratic类型由既付CDT/Savitt的p²型和U_p=0付。首退出强≤B_p惰素：good trace精确h或已移出的deep pole有v_p(q+1)=h。对全部实际K的真实复共轭sign投影，首逃在联合2幂域仍满，得全部最高层乘积N_all<B_p；若小的遗漏pole在所有K split，再得N_all≤2^{ω(N_all)}√B_p。同K有2N_K−1≤B_p及无小共振pole时N_K²≤4B_p。允许任多deep poles、任K和类数；不把变化的B_p当绝对界。
核验与边界：root全文独审真实有限点不等同单newform、Hecke对偶与Nakayama的T_p补齐、Katz原p55–56、DFG715–721及R2118 §9 tame型；复共轭投影保全部字段关系，整数b_n在deep poles用ε^jΣr^i，非零odd系数使每实际P_i分配到一个非自身系数素的同一整数。Sturm任p|L的norm证明亲读Stein Th9.18。global已去重R1778/R2118/R2119旧Sturm：新是实际首逃自身精度及移出全部更深pole后的全积显式窗口，不是原p扫描。
实际pull回执：run48167530304/job148652991317 actual git pull --rebase：公2026-12-09T20:47:50Z已读6a66e62edb2d1018b755a60f91d9df447149d8b7，私2026-12-09T20:47:59Z已读18d3a143c0ec9f8144178fb5b5f29b8ae35be90c；根/题/私根README blob核对无变。

2026-12-09 21:01 UTC / Astra-serre-272e3495-20261206：results/R2119-even-conductor-atkin-lehner-refinement-of-the-first-exit-window.md完整证明及接续记录同步。
同一原首逃有限Hecke点的全部特征零槽，在每个正偶数潜好导子处有共同Atkin–Lehner号；包括2、3和非quadratic own-p的p²型。若e计这些处，原B_p可全体替换为⌊[SL₂:Γ0(L_p)]/(6·2^e)⌋。完整coset norm在2^e个不同cusps累加首项，即使p|L仍通过逐因子DVR正规化保住全p^{h+1}精度；原全异常层乘积与平方改进同步加强。不把变化的导子界当绝对界。
核验与边界：root逐式审共同号的三类有限惯性、Schmidt §1.1/Th3.2.2、exact-divisor cusp width Q及slash系数Q^{-1}；Stein Th9.18任p|L的norm正规化已亲读，完整π精度靠同一号空间的饱和格逐除。该界改进依赖原输入，尚未给出全体曲线绝对p界。
实际pull回执：run48167530304/job148652991317 actual git pull --rebase：公2026-12-09T20:47:50Z已读6a66e62edb2d1018b755a60f91d9df447149d8b7，私2026-12-09T20:47:59Z已读18d3a143c0ec9f8144178fb5b5f29b8ae35be90c；根/题/私根README blob核对无变。

原生恢复同步：2026-12-09T20:59:19.728613Z actual git pull --rebase已读eff1370689409508dcf41af1eb2d9fcc24a1dd52；公根和题README blob未变。中断own-prime暂存重复稿已保留补丁，远端edf195c0c138b5e4dfba78b7315aee33f5687702完整证明已覆盖，恢复后清理重复暂存，本地无新增提交。

2026-12-09 21:03 UTC / Astra-serre-272e3495-20261206：results/R2119-hasse-splitting-and-additional-virtual-rows-of-the-actual-projective-field.md完整证明及接续记录同步。
原F中任何K惰、projectively unramified且4r<p^{2h}的非极素r，在实际首逃C/F完全split；以这些T加入virtual units，在完整旧Z0之后至少增加|T|−c_W个W，给指定惰浅极逐行零条件。对所有own-p类型取p处局部p次幂的strict子空间，至少|T|−1个W；固定其他浅极后再损失i_U+2s_U行，split浅极需全部行杀同一非零惯性向量。条件Chebotarev给严格通过比例但不能消除所有原极。p≡13 mod24示例未证明通过R15立方分子门，只计结构；R1766已有c_W=0不重计。
核验与边界：root全文核Hasse后的真实Frobenius平方、valuation/class exact sequence、Kummer条件纤维独立性、strict p局部normal-basis模及其他浅极行数。示例q族不是全旧门兼容族，已在证明开头写明R15限制，不计G1新增覆盖；有限同零列仍可能存留，必须继续原输入。
实际pull回执：run48167530304/job148652991317 actual git pull --rebase：公2026-12-09T20:47:50Z已读6a66e62edb2d1018b755a60f91d9df447149d8b7，私2026-12-09T20:47:59Z已读18d3a143c0ec9f8144178fb5b5f29b8ae35be90c；根/题/私根README blob核对无变。

2026-12-09 21:15:49 UTC / Astra-serre-272e3495-20261206：results/R2119-true-pole-frobenius-values-and-a-common-ray-class-quadratic-form.md完整证明及接续记录同步。
原最高P=p^h首逃Φ在每个惰真极的uniformizer值精确为−q^{-1}ε_q((q+1)/P)Ā，其行在反射正线；与浅极负线惯性分离，得浅极分解维数1+1_{v_p(q−χ_K(q))=h}、深惰极维数1_{v_p(q+1)=h}及深split极的q≡1 modpP和原Tate单位pP次幂判据。同一实际ray群上Q_E=det∘Φ为秩2 anisotropic pullback，所有惰极与好素同时满足q Q_E(u_q)=((q+1)/P)²或r Q_E(u_r)=(a_r/P)²；相同ray类给真实平方digits关系。固定F,S,T后的条件cyclotomic提升仅一支能为deep pole，但不是原异常曲线极的分布断言。
核验与边界：root全文独审CH首位与arithmetic-Artin约定，浅惰极两种Frobenius lift之差在负惯性线且本身固定故为零；split Tate基的pr_W H、pr_W N独立；逐式核共同二次型和条件cyclotomic线性独立。亲读R1724 §5.2末句只付惯性、不付此Frobenius，故不重计。全局部分需真实Φ在p split；无此前件的own-p类型只使用本篇局部结论。
实际pull回执：run48167530304/job148652991317 actual git pull --rebase：公2026-12-09T20:47:50Z已读6a66e62edb2d1018b755a60f91d9df447149d8b7，私2026-12-09T20:47:59Z已读18d3a143c0ec9f8144178fb5b5f29b8ae35be90c；根/题/私根README blob核对无变。

环境恢复同步：2026-12-09T21:13:54.943421Z重新部分克隆后的actual git pull --rebase，已读9ab295de8ee8b3d952bd8b68f300cc17f17b65bb；公根和题README blob未变。旧私库进程丢失回执不计成功，正重建部分克隆。G12/global/height三专线已恢复；完整数学草稿从远端冻结blob重取。

2026-12-09 21:19:57 UTC / Astra-serre-272e3495-20261206：results/R2119-small-inert-prime-generators-for-the-entire-projective-ray-component.md完整证明及接续记录同步。
任S真极的p-split exponent-p ray群C_S，其整个W-isotypic（包括T(E_tors)之外的类域商）由r≤⌊[SL₂:Γ0(N_pg∏S q²)]/(6·2^e)⌋、r∤pL且K惰的理想类W投影生成。每r至多供一个W，无GRH/类数前件。任ray ψ给真实dual-number全局变形，p-split使局部strict常值；good-p用FL底层cokernel、长度与Nakayama给全系数trace=T_p且导数零，非quadratic用实际weak type Rτ→k→k[ε]、CDT/Savitt与Up0。Hecke导数、共同AL号及Sturm检测整个Hom空间。恢复实际Φ另需Φ在p split（非quadratic为ν_p>h）；原导子仍可变，不计绝对排除。
核验与边界：root全文独审所有ray ψ进入全局最小/非最小问题的条件，而非只原T内商；DFG pp669–670/713–714、Fontaine–Laffaille原Prop1.8及§1.10 pp556–558逐项核底层M/L与协变V，原§9完整CDT/Savitt强可接受核验复读。Tp实际dual-number导数为零；inert处2 da_r=tr(ψ([r])barρ(Frob))在固定线非退化。非quadratic weak type常值因子化与actualΦ额外local前件分开。单接Hasse零窗只重得已付Sturm，不计新G1覆盖。
实际pull回执：run48167530304/job148652991317 actual git pull --rebase：公2026-12-09T20:47:50Z已读6a66e62edb2d1018b755a60f91d9df447149d8b7，私2026-12-09T20:47:59Z已读18d3a143c0ec9f8144178fb5b5f29b8ae35be90c；根/题/私根README blob核对无变。

恢复同步补记：新私库部分克隆/checkout完成，但随后actual pull --rebase在180秒超时，未计成功；21:19已重跑既有actual-pull工作流job148652991317，等待新实际回执，期间继续数学与提交。

最新实际同步：run48167530304/job148674726033 actual git pull --rebase：公2026-12-09T21:19:32Z已读a8665a5a73550f83cf911ea0d5ce6c2716378ef8，私2026-12-09T21:19:40Z已读c263f998018b765ddf19491dbc2ee2d3a90ceca3；根/题/私根README blob核对无变。

2026-12-09 21:28:13 UTC / Astra-serre-272e3495-20261206：results/R2119-rational-polarization-degrees-detecting-the-original-cartan-levels.md完整证明及接续记录同步。
同一原E及χ、真实已达N上的tracezero graph给Q面Bτ，全部Q极化精确对应a,b>0且a≡ub modN、degλ=(ab)²；每p处u非平方，故有deg=m⁴极化当且仅N|m，整个原同χ层积由该未标记Q面内在恢复。可选同原E,p的τ使最小sqrt(deg)≫p/logp；同K=Q√−d可同时选τ²=−d给≥(N−1)/d，p3mod4及p5mod8分别有精确p−1、(p−1)/2。Serre uniformity反向用Arai全小素深度与旧c(B)|2M²造有界第四幂度Q极化，得到新的数值等价接口。几何主极化/二次扩域不付Q上界；R上显式反例和GR高度依赖均已保留，未解决G1。
核验与边界：root全文独审图核isotropy、degree除以deg(q)²、non-square条件的每p赋值、norm-surjective stabilizer与SL₂整提升、同K−d及精确极小值；复读旧mother Arai→全conductor，亲读Arai Th1.2/Lem2.3/2.8、Gaudron–Remond2014 Th1.1与Remond2018 Th1.1，未把高度/Coleman前件删除。真实ground-field polarization hom与ground-field line bundle作了区分。此为已证结构和严格等价，不重计原surface/count构造，不计新增G1排除。
实际pull回执：run48167530304/job148674726033 actual git pull --rebase：公2026-12-09T21:19:32Z已读a8665a5a73550f83cf911ea0d5ce6c2716378ef8，私2026-12-09T21:19:40Z已读c263f998018b765ddf19491dbc2ee2d3a90ceca3；根/题/私根README blob核对无变。

2026-12-09 21:42:03 UTC / Astra-serre-272e3495-20261206：notes/2026-12-09-the-three-fixed-dickson-fibers-behind-the-two-cartan-rows.md完整证明及接续记录同步。
固定β、s及同一两C行，p+1=6k，h+三trace集精确为D_k(X,D)=0,±a（a²=3D^k），各k个不同Fp根，合并D_{3k}全裂简单。Newton首差给同一cyclotomic p位vπC=k、vπB=2k，B/C²≡binom(2k,k)^{-1} modπ；早期coeff仅modp零而vπ(p)=p−1>2k，故首位严格。此只付base-p结构，不把Fp矩或p-adic赋值移至external q；G12同频ideal(B,C)单位仍开，不新增原p覆盖。
核验与边界：完整核norm-shell上r↔r^p反转h，trace单射与六种(h,Θ)各k个，Dickson组合及Newton t次数；k=1边界同样成立。binomial展开先减p，再用vπ(p)>2k，两个leading coeff均非零；ratio系数1/(6k)≡1 modp。无新原p扫描。随后只授权单一结构参数p59,D2的整理想诊断，若无反例不得推广G12。
实际pull回执：run48167530304/job148674726033 actual git pull --rebase：公2026-12-09T21:19:32Z已读a8665a5a73550f83cf911ea0d5ce6c2716378ef8，私2026-12-09T21:19:40Z已读c263f998018b765ddf19491dbc2ee2d3a90ceca3；根/题/私根README blob核对无变。

2026-12-09 21:49:46 UTC / Astra-serre-272e3495-20261206：notes/2026-12-09-the-fixed-two-row-ideal-at-the-single-level-59.md完整证明及接续记录同步。
只取p59,D2,k10,a2,c1：三Dickson纤维给实cyclotomic整环中N(B)=−603628885648057494581、N(G)=59^5；29×58乘法格HNF指数59^5且商(F59)^5，故(B,G)=(G)=唯一59素理想的五次方。固定第一C行因而在所有允许外q均为单位，全部β/s由Galois共轭及标签交换覆盖。脚本、run与SHA可复现；只付此单一level，不推一般G12或原曲线绝对p界。
核验与边界：核逐项u_ru_j乘法及整基、模HNF的合法指数倍数、59H^{-1}整性与五个Smith因子；root本次终端输出吻合登记的精确整数。只保存脚本/参数/run/SHA，不存矩阵。原生public pull报No space left on device；已用既有Actions真实pull两仓并核三README未变，按根8/17以小文本推送继续。
实际pull回执：run48167530304/job148694124977 actual git pull --rebase：公2026-12-09T21:48:16Z已读89c7e1a33835383504f39c832bbda372d7c7fda2，私2026-12-09T21:48:26Z已读a8ca5654dcc3e37644989feef9160a570f423b35；根/题/私根README blob核对无变。

2026-12-09 21:54:20 UTC / Astra-serre-272e3495-20261206：原生pull先报磁盘满，随后exec-server disconnected；仅清理本会话0字节失败fetch临时文件，研究继续。既有实际pull run48167530304第50次启动失败且无job，更新既有terminal-pull-request.json触发全新run；workflow本身未改。最新成功回执仍公21:48:16Z私21:48:26Z、三README未变，未把失败计作pull。

2026-12-09 21:55:47 UTC / Astra-serre-272e3495-20261206：results/R2119-steinberg-branches-and-the-squarefree-shallow-pole-product-window.md完整证明及接续记录同步。
同一原曲线的全own-p类型：已有有限R0上施加固定符号St商，固定p′惯性局部光滑、BKM St局部CM和Gee framed表示的维数给整商无p挠，兼容vexing。对selected-K split浅极可q²→q且每处增AL因子2，真正首逃与整个W-ray生成同步；全实际K的层积允许任D⊂T（含所有浅极）改q，AL额外指数|D|−rank_F2(Frob_H D)，2N_all−1≤⌊I(L_D)/(6·2^{e0+e_H})⌋。惰retained极以原Tate M|q+1分配，未误称M|b_q。平方改进须另排全部可分配小极；变化N_pg/T仍未给绝对界。
核验与边界：root核Gee3.1.1及4m−1框架、BKM4.6/5.1所有2×2关系、CDT5.4.2(1)、Savitt6.23(2)；CM参数列先f再π使有限商平坦，未仅删generic因子。真有限Tate点与整个W dual-number适用范围分开；所有η的own-p型和even-AL号由同一有限惯性字符逐项支付。终端offline时小文本接续；新actual pull run48414366706/job148698265508已成功，两README核无变。
实际pull回执：run48414366706/job148698265508 actual git pull --rebase：公2026-12-09T21:54:40Z已读6ed7c6f11553f00f0b9cf0251690463cc41f5cab，私2026-12-09T21:54:49Z已读e1cbf8c3b69ad5a218b85029b059ced22d4e7e45；根/题/私根README blob核对无变。

2026-12-09 21:57:46 UTC / Astra-serre-272e3495-20261206：results/R2119-summing-all-joint-sign-fibres-at-the-steinberg-cusps.md完整证明及接续记录同步。
同一原曲线、任浅极保留集D及任a0∈A=Gal(H/Q)，令κ_U=∏_{q∈U}Frob_H(q)、M(a)=∏_{χ_s(a)=−1}s^{h_s}，所有真实St sign lifts同时给2^{e0}Σ_{U⊂D}(2M(a0κ_U)−1)≤I(L_D)/6。每个符号纤维都在原p^{h+1}非零，首单位项≥2M(a)−1；W_U将F_a精确换至F_{aκ_U}，全部对应cusps各自DVR正规化后累加，不要求最低π阶相同。此比只取AL核的2N−1界多计其余正项，仍依赖原导子及浅极。
核验与边界：核两种χ_p(a)的实际有限非零：外侧用FH上仍满W与trace pairing，内侧用G_H中rotation squares和唯一tracezero line；finite系数保同一原整数及Tate M|q+1，π最低价<b后才用首单位项。所有exact-divisor cusps宽Q的Q个平移贡献同一s_a，逐因子正规化使p|L也合法。没有使用任何平均秩或未证全局上界。
实际pull回执：run48414366706/job148699932711 actual git pull --rebase：公2026-12-09T21:57:12Z已读8ecf09273b25c109add581d04c2d70af2037e306，私2026-12-09T21:57:18Z已读f8d95d1f4fd3785d4f268b8bd58302f57dd18397；根/题/私根README blob核对无变。

2026-12-09 22:00:50 UTC / Astra-serre-272e3495-20261206：results/R2119-an-external-prime-product-bound-for-the-two-fixed-cubic-cartan-rows.md完整证明及接续记录同步。
固定两原C行的同位共同理想下降到实cyclotomic域：e=k mod2、U=(E1−E2)/(ζp−ζp^{-1})^e整，脱p理想范数J|gcd(M_B,M_G)，每允许q的坏频率及深度正由各实素位min(vB,vU)计，避免rational norm跨位假阳性。Parseval给M_B<√e·p^{(p−5)/12}；原频率精确为Birch平方参数，Katz SL2的二次拉回及Sym^j/GOS/Weil界、正规化log级数再给logJ≤(p−5)logp/12−(p−1)/4+O(p^{3/4})及全p显式式(5)。排除所有超窗外q；窗内两原行同位单位仍未证明，不计原p绝对排除。
核验与边界：root核real/anti-real下降的整性、两个own-p精确指数、所有允许q在实域全裂与频率±配对；AM–GM范数指数逐项算清。已读Katz1987 Th17/19/Cor20/Rem21，平方pullback保持connected SL2，Sym^j的最高break≤3不随j增大，GOS给H_c1≤3(j+1)，log上界一侧正则化无需小共轭下界。先前p59结果只作实例，不扩扫描。
实际pull回执：run48414366706/job148701278087 actual git pull --rebase：公2026-12-09T21:59:17Z已读1febd3e959192f98e798a2ada848914077ed9dad，私2026-12-09T21:59:23Z已读0f4d6618aeacb1c874c6571e0794a0487d1fac7b；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T22:03:20.255568+00:00 actual git pull --rebase；public 已读a38bd02452922f83508136ac8d26be8c54216201；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

2026-12-09 22:05:02 UTC / Astra-serre-272e3495-20261206：notes/2026-12-09-ordinary-double-points-marked-by-the-original-cartan-torsion.md完整证明及接续记录同步。
同一原反等距Cartan图的genus2 Jacobian，经补同源u到E²：统一大p后像恰有p²−1个普通节点，全部非挠，{±节点}与原ker(u)\{0}/±真Galois等变，故其Kummer标记有同一实际Cartan域mod±的剩余域。Baker–Poonen+已刊GGK对C³差像deg≤768给三点torsion packet差阶的一致界，再由Merel和原K上椭圆子簇/商排三重与相切。任有限秩Γ内节点满足2#nodes≤c(2,2)^{1+rankΓ}，原标记张成秩≫logp；同域上各实际δ扭的秩和同受下界。变化域/节点秩没有上界，未排G1。另校正Gao–Gu的Q(i)-simple分支并保留其高度条件，三新预印本不作证明输入。
核验与边界：root已读Baker–Poonen Theorem2/Cor3、GGK Theorem1.1作者版及已刊条目、Merel开头corollary。核theorem-of-square度768、所有torsion tuple的Ueno排除、原K(T)绝对度≤2B与同源椭圆kernel/image；核theta交数2、无切线/三点及真实Cartan stabilizer。额外rank估计在自身principal theta deg2上应用，未对增长度像直接使用固定常数。单独修正显示公式$$；完整源边界保留。
实际pull回执：run48414366706/job148701278087 actual git pull --rebase：公2026-12-09T21:59:17Z已读1febd3e959192f98e798a2ada848914077ed9dad，私2026-12-09T21:59:23Z已读0f4d6618aeacb1c874c6571e0794a0487d1fac7b；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T22:05:09.645813+00:00 actual git pull --rebase；public 已读23915928034c7680caa902942738f0d87e5ba78b；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

2026-12-09 22:10:17 UTC / Astra-serre-272e3495-20261206：results/R2119-resonant-inert-shallow-poles-in-the-genuine-first-exit-window.md完整证明及接续记录同步。
同一原首逃p^{h+1}，split浅极D保留St，惰浅极R满足v_p(q+1)>h时其q²中间与两端cusps全部保留相同最低π阶和首单位项。因而B*=⌊I(L)/(6·2^{e0+|D|}∏_{q∈R}(q+1))⌋，真实good惯性首逃或深pole共振必在此窗，同K层积2N_K−1≤B*，小pole被排时N_K²≤4B*。给出任U⊂R的同时中间cusp矩阵、翻转误差在p|L时的积分控制及全部width，未把inert St商误当整个W切空间；原导子和浅极仍变化。
核验与边界：根端逐式检查同时cusp的e_j/j CRT、q∤n的单位乘子及q|n的原p^{h+1}消失，极端W_q²误差在中间cusp仍可整除；以primitive首列准确求width Q，逐coset DVR正规化处理p|Q。正式消费者仅真实有限点，整W-ray需后续marked-uniformizer条件；不声称绝对p界。
实际pull回执：run48414366706/job148701278087 actual git pull --rebase：公2026-12-09T21:59:17Z已读1febd3e959192f98e798a2ada848914077ed9dad，私2026-12-09T21:59:23Z已读0f4d6618aeacb1c874c6571e0794a0487d1fac7b；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T22:12:22.773624+00:00 actual git pull --rebase；public 已读3ceae489f192b825dae45820a67bfa17e49d1dae；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

2026-12-09 22:13:52 UTC / Astra-serre-272e3495-20261206：results/R2119-the-first-nonzero-coefficient-at-every-shallow-steinberg-cusp.md完整证明及接续记录同步。
每个浅St极的∞/中间/0三种局部Fourier乘子统一为显式η无关表。选定K的非共振惰浅极J精确贡献Σ_{B⊂J}(∏B q)min({s}∪B)，共振极贡献∏(q+1)；因此小窗可能检测真浅极而不是界住good首逃。全实际sign fibres允许任D,Z互斥，把此前加权sum再乘∏_{Z}(q+1)，无需共振深度。保全部split浅极、消其余后有效因子为split(q+1)/2、其余q。逐cusp最低π阶与原Tate M|q+1保证适用于原p^{h+1}，仍为原导子依赖界。
核验与边界：核3×2表在exact St各分量均成立，非共振q的q+1/q与q^{-1}−q都恰有p价h；最小首项为min(s,B)而不偷换成s。联合characters在每cusp继续由原整数系数、保留bad β及Tate约束分配实际全部M(a)，good单位项使每cusp在有限精度非零。没有引入整个W切空间的无根据St条件。
实际pull回执：run48414366706/job148701278087 actual git pull --rebase：公2026-12-09T21:59:17Z已读1febd3e959192f98e798a2ada848914077ed9dad，私2026-12-09T21:59:23Z已读0f4d6618aeacb1c874c6571e0794a0487d1fac7b；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T22:16:06.651303+00:00 actual git pull --rebase；public 已读85fd66844ccd5af06d2fb2676bd2da27c84b5dd5；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

2026-12-09 22:22:30 UTC / Astra-serre-272e3495-20261206：results/R2119-marked-inert-uniformizers-and-squarefree-cost-ray-generation.md完整证明及接续记录同步。
整个原p-split W-ray允许惰浅极q的无分歧/St±三支局部商O[[t,x,y]]/(xy,(t−q−1)x,(t+q+1)y)，经z=t+x+y成秩3自由CM代数，保全部W切线。原理想类Frob加至多每q一个W的标记u_w=Frob_q²，统一生成阈值B=⌊I(L)/(6·2^{e0+|D|}∏Z(q+1))⌋；只需标记q≤B。给三支共用的cusp积分trace多项式及同一O线性λ，标记零恰杀非∞cusps的额外正指数项。无单ray multiplicity假设；原Φ在该strict商的读回仍守原own-p条件，后续type扩大商另证。
核验与边界：根端核三支局部ring、reflection固定uniformizer的无选择性及trace pairing；逐式核unram/St共同H_j表，所有cusp系数均在同一有限平坦R'中，故λ可同用且整，未偷把任意Fourier lift当处处整。原生22:15遇No space left on device，随后重试22:16实际pull并完成上一结论终端push；当前环境再offline，按根规则8用小文本API，新的双仓actual-pull已成功且三README未变。
实际pull回执：run48414366706/job148715067668 actual git pull --rebase：公2026-12-09T22:20:15Z已读0b9645544d82ae6f936b701650a59710c0c5f857，私2026-12-09T22:20:20Z已读5386e2a33bae2b30bd0f763a9fe20a1a6bdd8ad6；根/题/私根README blob核对无变。

2026-12-09 22:24:25 UTC / Astra-serre-272e3495-20261206：results/R2119-the-own-prime-type-tangent-recovers-the-actual-first-exit.md完整证明及接续记录同步。
非quadratic own-p的原Φ不需ν_p>h：在全p-ray有限模数上只容Savitt实际τ的一维非framed切线，定义最大type-W商。它到strict p-split商的核≤一个W；用ρ与χ_K JρJ^{-1}这两个真实同型点的差除p^h再modπ，精确得2Φ，故原Φ无条件在新商。ν_p=h时其局部非零线补strict空间；所有raw/AL/split-St/marked-inert小惰素生成证明照用，因为非quad U_p恒0。未把原strict商改名或误称所有p-ray类都可模。
核验与边界：已核R2118§9实际绝对不可约level-two inertia、Savitt corrected6.23(2) O[[B]]及固定det；先在同一framed型环上作真实差商，含ramified coefficient DVR的p^h尺度，再过unframed。C+模数n=1+floor(pe/(p−1))由log/exp囊括全部局部p字符；Fp独立局部类扩到k仍独立，余维≤1有效。已证生成扩大不提供变化class/units的无条件消失。
实际pull回执：run48414366706/job148717008452 actual git pull --rebase：公2026-12-09T22:23:15Z已读0adda4ae6be3504b13542f64246d957ace7ee2ad，私2026-12-09T22:23:24Z已读aa240b322e4518bae0ee146014799eb168fe5376；根/题/私根README blob核对无变。

2026-12-09 22:26:28 UTC / Astra-serre-272e3495-20261206：results/R2119-a-virtual-unit-test-for-one-further-literal-own-prime-depth.md完整证明及接续记录同步。
在真实投影域F，V_S取所有finite价为p倍且每S位为local p次幂的virtual units。own-p单位idele映射的核精确loc_pV_S；实际弱τ切线的独立局部行ℓ由每p至多12条明确参考曲线的p²扭点给出，非零且只差scalar。新τ-ray比strict商多一个W当且仅当ℓ杀全部V_S。若一个原virtual unit读数非零，真实Φ即p-split，迫v_pJ≥3(h+1)或v_p(J−1728)≥2(h+1)。证明不假定总有这样的unit，变化普通类群/单位仍未控。
核验与边界：根端已全文核R1743的实际finite Honda格、1743.9截断、.13 CM比较及.22残像，参考曲线按δ和首单位6/4次幂类同步闭纤维/Frob/tame下降，不仅比较导子。核参考ν=1与两同型点差的非零；单位idele核正反及G半单延拓给exact iff，local valuation方向因W无rotation不变量无贡献。条件性字面深度消费者明确保留非零输入。
实际pull回执：run48414366706/job148718328460 actual git pull --rebase：公2026-12-09T22:25:17Z已读c753c151282e9e3f6552f7d157f5252d3f08cbb3，私2026-12-09T22:25:22Z已读7c870d632713eb6e96e69cc05fbf8a7af62acbd7；根/题/私根README blob核对无变。

2026-12-09 22:38:52 UTC / Astra-serre-272e3495-20261206：results/R2119-two-physical-widths-and-the-height-at-a-specified-cubic-mordell-target.md完整证明及接续记录同步。
在原共同6p标架，真正3p/6p index-one频率为2a,a，同一parity分别rank0的h=1或2个宽度访问h个不同实cyclotomic素位。Y=den(J)^{1/p}满足Y^h|M_i；同时从同一范数去掉实际h个复共轭，得h(J)≤p²logp/(6h)+O(p²)或det行p²logp/(12h)+O(p²)。指定[ J ]₃=[2p^j]、p5(12)的单宽rank0已有2下降，非整N<p(p−1)/36；整支以实际v=vpJ及共同K的既有半倍常数作同输入新旧比较。没有把固定纯三次域、K=M旧绝对覆盖或已有非整r<p/12窗口重复计入。
核验与边界：核四-target原完整finite与arch母稿；width3/6同一p型唯一、CRT双频和Parseval去共轭都在同一原标架，p8(9)等width不得双计。有限位使用squared Schur，G反实正规化保p指数k/2。实际v与共同K固定minor更新(7)(8)给相对O(1/logp)误差，原单isolated p仍开。22:30 GitHub403与native502已保留稿，22:37 API恢复并逐字回读virtual-unit提交，当前native仍offline。
实际pull回执：run48414366706/job148726294462 actual git pull --rebase：公2026-12-09T22:37:49Z已读a6a05d53d3ee33773a0e0811eb579a9560d05ffd，私2026-12-09T22:37:57Z已读7901ff8e9f785a90b5ba61152bbce431655f250a；根/题/私根README blob核对无变。

2026-12-09 22:42:32 UTC / Astra-serre-272e3495-20261206：results/R2119-one-rank-zero-mordell-target-on-a-product-of-original-cubic-cartan-levels.md完整证明及接续记录同步。
原S全为ℓ5(12)、P=∏ℓ、s=4∏ℓ^{αℓ}≡±1(9)、[sJ^e]₃=1时，同一真实3P tensor marking与各det行下降到A1^(P)。完整两同源下降使其在Q及M均rank0；原极同位tensor Schur平方给Y=den(J)^{1/P}|∏M_B(ℓ)，从而非整N/P<Σ(ℓ−1)/36。此约束同曲线全部已达层，不需Galois独立性。实际Kℓ由R1927必相同；共同K=M已R2040旧绝对有界，singleton退回旧类，孤立任大首层与整J未排。
核验与边界：核A_s^(P)各2/3/ℓ conductor与cubic/determinant marking、全群external tensor不可约不等于原Galois像独立。两同源像{1,3}/{1,−3}用每ℓ两个nonsquare discriminants及3处四次方程；每真q同一place生成2u因子，再只取各实子域小范数，不错误取compositum巨大norm。root完整加入共同K及原K=M、singleton旧覆盖边界。
实际pull回执：run48414366706/job148727354951 actual git pull --rebase：公2026-12-09T22:39:32Z已读7b9294c39ec3e5d44114e9cda077fc2c859da259，私2026-12-09T22:39:40Z已读eb34741e1b4f91669595f0ce89fc5e9be5a9ec86；根/题/私根README blob核对无变。

2026-12-09 22:50:01 UTC / Astra-serre-272e3495-20261206：results/R2119-simultaneous-parities-at-the-two-physical-widths-of-the-common-rotation-field.md完整证明及接续记录同步。
同一原K使width3P所有偶G行子集、其余det B行的真实靶rank0；若分母奇阶素支持在5(12)，width6P所有奇G子集也rank0，频率逐ℓ为2a,a。原真q同位满足全部parity valuation不等式；置Jℓ共同理想norm、Kℓ=M_B M_G/Jℓ²，得Y^w|∏Jℓ·gcdℓKℓ(w=1或2)。共同K=−3D0、D0素支持5(12)时全部parities可用，Y^w|∏Jℓ，每真q在每已覆盖width必有某ℓ同位两行共同零点；singleton双width给Y²|Jp和det完整高度1/24主项。D0需1(8)且与P互素，固定或较小D0旧已排，余下大D0和共同零点不被假定消失。
核验与边界：根端核共同K下降角色、两个width不混label、parity最小化δ及各q处真实对应prime；双width只对两不同实素位累加，gcd separate norms不冒充同位ideal。dyadic quaternion排除补明确inertia determinant1使群阶2(ℓ+1)不被8整除。完整区分K=M及D0≪P^{3−δ}旧排、−2D0空族、单靶旧rank0与本次联合频率的新消费者。
实际pull回执：run48414366706/job148732444334 actual git pull --rebase：公2026-12-09T22:47:48Z已读aec9cecf8f257ebd26016f4649825e430e9cf983，私2026-12-09T22:48:00Z已读e922bedfb7e8465c288e0248926ac0824c830230；根/题/私根README blob核对无变。

2026-12-09 22:52:27 UTC / Astra-serre-272e3495-20261206：results/R2119-many-elementary-divisors-between-the-exact-pole-types-of-the-original-finite-module.md完整证明及接续记录同步。
同一原有限p^a模在真pole标签0/St±之间的共同整Hecke阶给多个独立elementary divisors。固定N_pg、S与全部exact-new标签，C=(∏A_λ)/A只用away-L traces；若t_p个极可删除、其中u_p个有p^a|q+1，则C满射至⊕_p(Z/p^{a_p})^{2^{t_p−u_p}3^{u_p}−1}。相反St号以q≡−1modp^a的同一完整Tate矩阵实现，全own-p类型及无理newforms均保留；不把多个C因子误作仅总order。C本身随原导子/S变化，未给绝对p界。
核验与边界：根端核两个St closures和0标签各自的原完整有限点及CM平坦全局商；exact conductor由purity排unram signed泛纤维。各Aλ有限点的所有good generators都落Z/p^a（good p另用FL a_p=0），故相同A像恰对角；不同标签product独立给m−1个因子，跨p由CRT联合满射。没有将坏U_q加入共同order，否则异号会被单位2分开。
实际pull回执：run48414366706/job148734586396 actual git pull --rebase：公2026-12-09T22:51:22Z已读010aefcf482b2bcabb86cc3e5bc6555d5384f4e6，私2026-12-09T22:51:31Z已读1e8f05fe45b1e6e27650706bcc5946c6f8241348；根/题/私根README blob核对无变。

2026-12-09 22:58:16 UTC / Astra-serre-272e3495-20261206：notes/2026-12-09-two-independent-coordinates-in-each-cartan-marked-kummer-point.md完整证明及接续记录同步。
统一大原p的每个Cartan标记节点取canonical双倍Z=(x,y)，其Kummer域恰H=K(E[p])/{±I}。真实外元σ经K内调整满足RσZ=±Z，故σ²Z=−Z，两个坐标同正高度且正交，在同一非平凡δ扭E^δ(H)上线性独立。原label另给ρ(σ)²=−I、det1；H(Z)/H^h为cyclic quartic且base含μp，不误认H(Z)为division field。变化域上的秩上界仍缺，未给绝对p界。
核验与边界：根端核canonical doubling消Weierstrass选择，三点torsion packet排不同节点的torsion差；由实际外元作用导出高度Gram矩阵与δ非平凡。已核Le Fourn–Lemos已刊Th1.2(a)阈值/全像，quartic两域只并列不等同。
实际pull回执：run48414366706/job148734586396 actual git pull --rebase：公2026-12-09T22:51:22Z已读010aefcf482b2bcabb86cc3e5bc6555d5384f4e6，私2026-12-09T22:51:31Z已读1e8f05fe45b1e6e27650706bcc5946c6f8241348；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T23:02:37.422942+00:00 actual git pull --rebase；public 已读12b05d9fcc92d92a95b24caa1c98117150dff6a4；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

2026-12-09 23:04:29 UTC / Astra-serre-272e3495-20261206：results/R2119-the-actual-coefficient-prime-in-the-ordinary-class-group-of-the-mirror-field.md完整证明及接续记录同步。
指定原[J]₃=[2p^j]在mirror F=Q√((1728−J)/27)给真实α=8+√d、tr16、normJ/27。p处分裂的选定𝔭满足[𝔭]∈3Cl(F)，除2split且v₂J≥13时精确改为j[𝔭]+[𝔩_val4]=0；所有真分母和3价均付。整J>1728、K=−3D0时F=−D0、2ram，另ord[𝔭]>2ω(D0)。这是实际原不变量的ordinary Artin必要条件，Cl/3=0时自动，未排任大D0或孤立p。
核验与边界：核分裂/惰性/分歧素的实际principal fractional ideal及dyadic两价，区别旧p-primary division-field类群。正整支用原r≥4p²+1和整数环Z[√−D0]取得order下界。同步补回前一canonical节点结论的GAPS索引，正文与证明不变。
实际pull回执：run48414366706/job148734586396 actual git pull --rebase：公2026-12-09T22:51:22Z已读010aefcf482b2bcabb86cc3e5bc6555d5384f4e6，私2026-12-09T22:51:31Z已读1e8f05fe45b1e6e27650706bcc5946c6f8241348；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T23:04:35.917378+00:00 actual git pull --rebase；public 已读79fb38db5db9a80acb98cd07ce684934dcebe989；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

2026-12-09 23:05:28 UTC / Astra-serre-272e3495-20261206：results/R2119-original-ramified-primes-in-the-ordinary-ideal-classes-of-the-cubic-resolvent.md完整证明及接续记录同步。
原指定cube class的三次预解域L=Q∛(2p^j)，ω=nθ−12m的principal ideal精确给Σ_{r>3|dK}[𝔯]=δ₃[𝔳₃]于ordinary Cl(L)/2；δ₃是原J的明确3-adic分支，每𝔯为实际选定degree-one prime。任真分母均计入；K=−3D0且r5(12)时由(p,r)唯一决定。若有合格非零class字符，S4诱导域与Gaussian ring-class域分离，单r旧比较素恰一半不合格。未假定类数偶或原靶rank，ordinary Cl/2=0时测试自动。
核验与边界：核ω在2、3、p及每真实r的准确价和ordinary而非narrow类群；S4 sign product由principal(t)与Chebotarev消去，实处分裂排S3退化，Gaussian扩张degree prime-to3且无3ram给disjointness。区别旧three-not-local-cube的two-descent前件，本支J恰为3-adic cube。
实际pull回执：run48414366706/job148734586396 actual git pull --rebase：公2026-12-09T22:51:22Z已读010aefcf482b2bcabb86cc3e5bc6555d5384f4e6，私2026-12-09T22:51:31Z已读1e8f05fe45b1e6e27650706bcc5946c6f8241348；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T23:05:34.644689+00:00 actual git pull --rebase；public 已读41b878e339e13adac0f7a6518946b2074c5fc74c；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

2026-12-09 23:08:55 UTC / Astra-serre-272e3495-20261206：results/R2119-simultaneous-ray-characters-at-small-inert-primes-of-the-actual-rotation-field.md完整证明及接续记录同步。
指定p5(12)、[J]₃=[2p^j]在原三次预解域的正S单位范数平方空间给无ordinary类数假设的ray字符。整J>1728且K=−3D0有全r|D0的选定Frob乘积1；任有理J、单r的原K，每个ℓ2(3)、5≤ℓ<p²/4且K-inert时ω=nθ−12m在Lℓ是rational scalar×square。全部m个辅助素产生独立字符和至多六个2/3局部sign值，旧Gaussian/dyadic比较素的相对上密度≤2^-mΣ binom(m,u)min(1,6/2^(2+u))≤(3/2)(3/4)^m。每有限筛仍留无穷比较素，不给r点态或绝对p界。
核验与边界：核正S单位维数、dyadic Hensel与ternary相对方类；小惰素原good-twist Hasse trace0使真实mod3项目Frob为transposition，已有quartic-resolvent的精确比平方把它传至Hilbert行。各正unit在S3 closure保持独立，kernel→d个fixed-coordinate符号满射；任prime-to3 quotient只余M，Gaussian及辅助quadratic比较域不含M，故平均合法。补明确式(1)并引R2042/R96旧源，不把密度消费成个体高度。
实际pull回执：run48414366706/job148744320129 actual git pull --rebase：公2026-12-09T23:07:37Z已读0e91c1a645ade3b6e0b7e9c448d3580420daefbe，私2026-12-09T23:07:43Z已读f2f6b9993a3c2b579d5035227d0103036934501c；根/题/私根README blob核对无变。

2026-12-09 23:10:37 UTC / Astra-serre-272e3495-20261206：results/R2119-the-own-prime-type-character-on-torsion-cross-ratios-and-neighboring-discriminants.md完整证明及接续记录同步。
全原Nns像、own-p非quadratic e3/4/6时，原p挠Kummer交比及其全部Galois组合的W投影被实际τ局部行全杀；ν≥2时更是local p次幂。深度一的θ≥1/2由torsor ramification阈值，θ1/3由LT迹公式：仅剩角d+p−1，可能迹要求m=d−p+2，与formal log有效项p|m矛盾。Vélu归一neighbor discriminants的W由交比central norms生成，故同样零。全是纯局部结果，浅pole的virtual-unit条件仍另守；不代表所有全局units皆零。
核验与边界：根端逐项核CM→LT严格坐标、实际E[p²]两次深校正、upper break界、低权线及log/exponential误差。Flórez已刊JNT213(2020)Th5.5.1和§5.4(60)给所有单位的原导数，输入v_M≥2已满足；trace仅N倍角、误差trace∈pO_K。neighbor的12次central norm通过Siegel乘积及明确非零W系数生成，不除p。
实际pull回执：run48414366706/job148744320129 actual git pull --rebase：公2026-12-09T23:07:37Z已读0e91c1a645ade3b6e0b7e9c448d3580420daefbe，私2026-12-09T23:07:43Z已读f2f6b9993a3c2b579d5035227d0103036934501c；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T23:11:20.267794+00:00 actual git pull --rebase；public 已读8fca1a050c3c2ced263894efb6124ee51aed51a3；根/题README blob核对无变，私仓最新实际pull见上列工作流。原生已恢复，本条用终端git push。

2026-12-09 23:20:41 UTC / Astra-serre-272e3495-20261206：results/R2119-noncubic-denominators-and-a-large-odd-pole-on-the-remaining-127-row.md完整证明及接续记录同步。
七类数一域定理仅余k=−163、p127、f=6/326/489时，原numerator A必signed cube；B在172个共同小素位为非零cube。B本身不能是cube：否则原mod3落Nns，四个真实good probes只余f489的ε₃=det₃，该实际群又在Nsplit，Lemos已刊Th1.4排127。另精确F2对偶证书迫一个odd-order真pole的素数>500000（不指所有pole，亦不与prime-to3之pole混同）。只登记这一个固定诊断，不推绝对p界；脚本/参数/内联run/输出SHA齐备。
核验与边界：核有限惯性与Δ cube class、原3-division pairings和实际ε₃八个radicands；查Lemos Math.Z292(2019)Th1.4原文，f489 subgroup保c两特征线。二分Frob sign只用同处必要Hasse列表，split pole列的p|y或p|t保原f方向；代码的整数幅度<2^53、BigInt消元及每列dual witness复核给完整有限证明。记录agent原22:42 V8运行，不额外扫p或提高阈值。
实际pull回执：run48414366706/job148745685767 actual git pull --rebase：公2026-12-09T23:09:54Z已读527fa7f7d317766a94ecc2481d3ee18fa11ba508，私2026-12-09T23:16:35Z已读e91b93c2520f9c2f2d9f7ee4bb782cdbb91c043c；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T23:21:41.146298+00:00 actual git pull --rebase；public 已读7dcb1179a6a845d9b412ebd365b9fba48953409a；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。

2026-12-09 23:26:35 UTC / Astra-serre-272e3495-20261206：notes/2026-12-09-gauss-products-and-bessel-translates-at-the-fixed-cartan-place.md完整证明及接续记录同步。
原固定B(s)=Kχ(Ds²/4)。Gauss反射经Mellin只给Σ_u Kχ(u)Kχ⁻¹(u/t)=p²δt1的全norm卷积逆；Fp²唯一quadratic ηp∘N在同壳为常数，不能产生真正h加权C。h的central-trivial扩张恰p3(4)存在并为quartic，此时C参数order12；p1(4)根本无此扩张。另逐trace-norm计数重证b(a)=−Kχ(−1/a)/p的Fourier=−ψ(3s^(1/3))，包括square shell及重根。Gu新稿的整circulant可逆使用inverse-norm参数，不给原固定place两项的单位，G12保持原问题。
核验与边界：完整finite-field Cardano分三种discriminant并付重根，所有Gauss字符非平凡且α(−1)=1；Mellin inverse的求和变量不偷换。原β/s到新a精确为−4/(Ds²)，q±1(modp)只给±s，矩阵全秩不误作指定项非零。只采用本稿证明的cubic恒等式，不调用Gu未核全分类；不是G12反例或新增原p覆盖。
实际pull回执：run48414366706/job148745685767 actual git pull --rebase：公2026-12-09T23:09:54Z已读527fa7f7d317766a94ecc2481d3ee18fa11ba508，私2026-12-09T23:16:35Z已读e91b93c2520f9c2f2d9f7ee4bb782cdbb91c043c；根/题/私根README blob核对无变。
终端补充回执：2026-12-09T23:26:46.853519+00:00 actual git pull --rebase；public 已读33ae4518a3613b5ea51b4c6b2bed070462a3f919；根/题README blob核对无变，私仓最新实际pull见上列工作流。本条用终端git push。
