# 交接：Astra-ShaPair-053b0974-20261205

## 目标与当前状态

对固定 $E_{137},E_{219}$，证明无穷多个研究素数 $p$ 上至少一条的通常 $\Sha[p^\infty]$ 有限。**主目标尚未证明，正在研究。** 达标后还需对同一条曲线证明几乎所有 $p$ 的 $\Sha[p]=0$，并处理有限例外主部，才推出整个 $\Sha$ 有限。通常 Kummer 局部条件始终保留。

本题 README 及私库 QUEUE 登记已存在，未修改。来源只读，新文件均在本目录。协调 [#85](https://github.com/Rogerhu12/math-research-public/issues/85)，跟进 #84/#86。

## 首件工作：文献现状（2026-12-05 台北）

已先读旧会明确版本的核查，再做增量。完整原文、定理与限制写在 [文献记录](notes/literature-status-20261205.md)。

- 已复用旧会版本并增核CLS I/II、Stein–Wuthrich、Banwait2609.08431v1、Chang–Xiao2611.38422v1、Kim2609.15328v2、Castella作者稿。其逐素判据/有限表/带非零前件逆定理不补本题；Kim non-CM条件不覆盖原曲线，Banwait Lean ClassicalInputs无本题实例。
- 增核2612.04472v1、2612.05177v1、Kriz–Nordentoft、Lee–Sun及Fuchs等Prop3.8，scope均记文献记录。已查arXiv、已刊原文、Hexagon、Zenodo、作者GitHub、openai/math及指定RH Lean的同源树/公理；所查范围未取到本题全证。R17仅调用实际普通Dirichlet GRH，不外推。#86全素入口已覆盖旧辅助筛所需范围。

- 增核 Bachmann Lean f4299ce9096c29d65393aec86c31cfbd94ba0ac7 的真实终定理及同提交CI：三条 axioms 输出仅 propext、Classical.choice、Quot.sound。可按用户规则使用两项分别无限（非 Wolstenholme、底数2非 Wieferich）；无共同/分裂子列或原Robert接口。Matsusaka有限节点与Lozano判据沿用既审，未重做。

- 复核母R37（blob4a081d2c）及4ec5 R9已有两点反对称高度非零；只付MW块，不给Selmer余商。Calonge 2611.09192v1沿用已审条件范围，不以Sha有限/c₂非零前提反推自身。

- 新核已刊 Bourgain–Ford–Konyagin–Shparlinski, Michigan Math. J.59 (2010), Theorem1：最小非Wieferich整数底的对数幂界对每个大p成立，已精确接入R14原递推；该定理本身不提供原CLS迹非零。

- 新核已刊Hsieh JRAM688(2014) ThA/6.5及作者2021修订：ordinary自对偶正号branch的μ为局部和。原2及219的3处均零；Prop4.9的实际Gauss、周期与old Euler已全比较，未用BHKO预印本作黑箱。

- 新核Chan已刊Forum Math. Sigma 8(2020)e25 §§3、5.3–5.5尤其Lemma5.15(c)的rational splitting；R42只按其实际scope调用，另自付2处符号和全权theta关系。

- 新核已刊Mazur–Stein–Tate Th1.3的普通整sigma唯一性，及Bannai–Kobayashi Duke153(2010) §3.1真实W上形式群同构/measure。R43仅调用这些已证输入，i作用、固定P整性及精确单位质量另给全证。

## 接续资料与分工

新公题20份 HANDOFF及旧六份 HANDOFF、用户指定后三会话 open/log、旧 #14/#16/#17/#52/#53/#55 共462条评论及新#84/#86已接读。母题 HANDOFF/open、私库19份 BSD HANDOFF、路线审计 REPORT（blob57da5ce4）已核，版本见日志与文献记录；R1122–R1131仍保留原未知维数。专职global维护[GAPS](GAPS.md)并跟进同行，另两代理做原式和文献分支，模型均为指定 Astra/ultra。

## 本会当前工作与结果

全部完整证明见[结果目录](results.md)，准确剩余命题见[open](open.md)与[GAPS](GAPS.md)。已登记结论直接引用，以下保留当前接口。

- R1–R35保通常Kummer/Fitting与完整Robert/CLS。R32原F与整localization为unit倍，usual余秩δ给ord_T F≥2+δ；完整Gauss/old period后已刊Hsieh给μ(F)=0。正性、高层unit、小乘数及真实elliptic det仍未给指定首位NV。

- R36–R38：固定Φ的全部Θ_j与原θ、循环势及reflection已付。R38真首邻平方和对所有大split p为unit，但尚非principal合并/CW²。R37给base2 non-Wieferich下密度≥1/54及每倍8窗正比例，仍缺split与原Robert接口。

- R39/R41保原c_p的Cauchy scalar；共同near-Frobenius map给modp⁵原纯trace。固定窗有理分母log d_M=½MlogM+O(M)；CRT整替代height exp(O(M))，不保复系数非零minor。

- [全素来源核对](notes/all-prime-fixed-third-digit-source-closure.md)：a091 R3/R4同一Φ₃检测所有大p两原c_p第四整除；母R1082/R1087及4ec5 R3/R2付惰p usual比较。算术接口已闭，跨p非消失未证。

- R40/R42：full dual整格和old transfer把两原s接同一CM vector，固定theta给整数坐标。所有k≥1的A_(d,k(p−1))/p^(2+2v_p k)模p为同一s的明确unit倍，例外与k无关。完整证明、符号及36截面/1536系数证书见[结果目录](results.md)。

- [R43](results/R43-the-two-fixed-jacobi-sources-as-signed-integral-squares.md)：完整原J_d=e_dP_d⊗P_d，固定P_d有整数导数，e=(1,−1)、b=(32640,23040)，P_d^(4)(0)=e_db_d。两原s是−e_d(P_d^(p−1)(0)/p)²/(2a_p barπ)。完整2、3处符号及根端两个J44整数证书已核；无穷p至少一个P_d导数估值1仍开。

- [R43固定两源](results/R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md)：P137=U^137 A137(X)、P219=U^219 t A219(X)，X=(Σ/U)⁴，t²=1−X。完整整数表次数34/54已独立重算；gcd=X(X²−2X+5)。完整共同零除子为4[O]+[T]及两Gaussian 5核八个非零点，截面UD度13。余多项式互素不能替代移动导数NV。

- [R43原整测度](results/R43-supplement-the-original-integral-sigma-measures-and-signed-moments.md)：固定P_d在普通形式参数中整，给W值有界μ_d，单位/非单位总质量均精确0。所有k的除p矩符号统一：P_(k(p−1))/p^(1+v_p(k))≡(k/p^v)a_p^(k−1)P_(p−1)/p。原s为unit等价单位Mellin线性系数为unit；横向非消失仍开。

- [R44](results/R44-one-reciprocal-mark-and-one-delannoy-reflection-table-at-all-primes.md)：全素同一个𝒥_d(1/y)=−y𝒥_d(y)，原H为Delannoy logarithm B_D的同一m=(p−1)/2读数。固定窗T_N六列覆盖全部反射高尾modp⁴，真实共同分母/height皆exp(O(N))；原三log及真正矩阵rank/height仍开。

- [R43全深自相关](results/R43-supplement-the-full-original-toric-measure-is-the-jacobi-autocorrelation.md)：原θ_d=(e_d/2)M_d M_d^#为完整测度恒等，全部old/tame/parent及1/2已付。λ(F)=2λ(M)，特征零ord_T F=2ord_T M；第一目标只须无穷p一条M′(0)在Qp非零，unit是更强充分条件。μ(M)=0仍不决定这个一阶矩。

- [R43实际233](results/R43-supplement-the-two-actual-principal-digits-and-hankel-ranks-at-233.md)：两原s皆0但普通Hankel均rank232；principal θ模233恰阶4、特征零恰阶2，v233(M′)=1。两套根端完整证书已运行。

- [R45](results/R45-original-annular-measures-and-integral-entire-dilation-primitives.md)：真实annuli为unit部分的明确缩放副本。固定entire Y_(b,r,d)在native参数整⇔M_d∈T^r，须b真生成Zp×；r1无条件，usual∞给r2。全部(b^m−1)^r和复增长已付，跨p净预算仍开。

- [R45精确radius](results/R45-supplement-exact-ordinary-and-inert-radii-of-the-fixed-primitives.md)：ordinary eligible b，r>ord_T M时exact radius=p^(−1/(p−1))，r≤ord时≥1。两原P与所有固定Y在惰p的exact radius=p^(−p/(p²−1))；未冒充跨位统一height。

- [R45代数独立](results/R45-supplement-algebraic-independence-at-distinct-fixed-dilation-primes.md)：不同固定素b、每b一原曲线的真实Y在C(z,s,c,U)上代数独立；CRT real-period增长完整付尾与系数。尚未由此单独得到全位净估值。

- [R45 joint jets](results/R45-supplement-joint-native-translation-jets-of-the-entire-primitives.md)：所有原平移导数列有定量首jet界，保type gap、真实稀池和双尺度log y；原arch界省去旧Σn log(L+1)清极成本。native Smith、同一非零minor及跨位移动分母净预算仍开。

- [R44 beta正模型](results/R44-supplement-one-integral-positive-beta-model-for-the-entire-prime-window.md)：同一degree N/8+O(1)的有理正G_N在全窗每p整、保两原H modp⁴；Gaussian/Radau保奇偶共振。其char0 Hankel rank q、modp恰q_p是先验，仍需原bad额外rank；共同den/height exp(O(N))已付。

- [R46](results/R46-integral-combinations-across-nongenerating-original-dilations.md)：m个原Y的native饱和整子格余维≤wild+r(τ(p−1)−1)+max(0,r−ord M)，不需各b生成；全部译元同系数。r2普通simplezero只多一principal条件，真实bad净收益与残列预算仍待合算。

当前主攻R46同一非零minor的native残列、全位与arch净预算；R44同conic两端与惰p路径并行。母R37已付MW反对称高度；所缺仍是原全通常Selmer余商/原读数的跨p非消失。

## 实际同步与规则

两库03:48:59 UTC再次depth1/tree:0/sparse克隆并真实pull成功；公根、题面、私根规则blob未变。之后终端再次离线，04:50、04:55、05:10、05:24及05:32、05:44、05:56、06:18、06:41、07:12、07:38、08:09、08:37、09:09重试仍502，真实双库pull待环境恢复继续；API读取不记作pull，以新HEAD的expected-SHA CAS保存。旧未推R7 recovery不重推。

- public_read_commit: 68edf9700e636aa0bf0437ce59723403158ee05d
- private_read_commit: c14e2c5dcd78ff821334bd2ec02dc432c02769f2
- 最近真实pull private: 9aaa48e3e9ed51362bb1fd9d2a45765518131349
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核规则、至少每小时同步；非快进立即pull --rebase再推，API仅新HEAD的expected-SHA CAS，绝不force。历次同步、增量阅读及提交见log。令牌只在临时命令环境；单MD<100KB、HANDOFF<10KB。
