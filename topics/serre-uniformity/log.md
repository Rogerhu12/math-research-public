# Serre 一致性研究日志

本次以前逐字全文在[至共同幂整截面群的日志档案](log-archive-2026-12-07-through-R2112-common-power.md)，内链所有旧日志；证明、撤回、未付量词和实际pull回执均保留。

## 2026-12-07 UTC — 实际整接触与同一CM仿射系统

**R2114应用补充：整接触坐标与同一CM仿射系统**（已证明）：[完整证明](results/R2114-the-integer-contact-coordinates-and-the-one-CM-affine-system.md)。等二域的同一整因子上，每个split非立方单位接触均迫$p^h\mid B_q$、$q=A_q^2+3B_q^2\ge3p^{2h}+4$，并有确切$p/2^e$立方测试。任意两二分域下，同一个$b$的全部接触、3处及split极点给共同F₃仿射行；系统不相容即排原深度。指定三进条件迫实际反向$q$，其整数$H_q=B_q(A_q^2-B_q^2)$须被$p^h$整除，$p8\bmod9$另须$p$模$q$立方；全候选失败即排原p，无支撑大小门。相容余支仍留。
root全文核83710982/9273b249的15309字符，固定A₁真Frob、整数H_q、χ_b² twist、exchange相位及(5)–(7)逐式通过；三处强迫确作用于同一实际反向集合，不要求二分域相等。所有真候选相容时仍留原输入。
共同幂整截面群已推234d90ac6e50aaadaacb99b2e89baa4453176de0（正文19729891、blob7c826edf）；21:47:25 actual pull已读HEAD19729891ce5938e8593fd2dc2ddd57b4af7e691f，两README原blob无变。H/log/open改写前逐字存through-R2112-common-power三档，只压缩已证导航，原绝对完成量词未付。

2026-12-07 21:52:26 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEAD0dd8545d3810c48810991c4e9b24812acc45df17；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

## 2026-12-07 UTC — 原共同三次标记与首p同槽双取向

**R2114应用补充：共同三次标记与首p同槽两取向**（已证明）：[完整证明](results/R2114-common-marked-cubic-characters-and-two-labels-at-the-first-prime.md)。各真实$2^j3^ip^t$阶有准确导子的独立有理三次字符，原pole值同由$(\chi_{-3}(r)r-1)/3$决定；两个原三次域在$2,3,p,ab(a^4-b^4)$全标记后仍有共同秩至少$N-3$的商。无需共同立方根的首$p$，指定$u=1,v=r^p$及真实剩余条件强迫同一四因子槽含两非cube活动素、取向相反；候选全失败即排原唯一$p$。极点Cheb相容不声称其全部参数缺两素；一般相容输入仍留。
root全文核56d95132/8be84c2d及f1dc79cd/446ee951；全部准确阶、3处AS边界、标记商与首p四槽真实相位均付。R2109定向旧证明仅消费既有局部范数接口，交域的order3与p(p−1)互素及高圆分兼容明确；不宣整个Cheb族全排。
整坐标/同一CM系统已推2bc57c595bcc7de242146e10c608a3632da76ab4（正文0dd8545d，blob595325d6）；21:52:26 actual pull读HEAD0dd8545d3810c48810991c4e9b24812acc45df17，两README原blob。open改写前逐字存through-R2114-affine，仅压缩已证导航，所有相容剩余输入仍留。 22:28:13/22 Actions job147030948305 actual双pull公568d15ee/私6be50e49，三README原blob无变，root全日志已读；22:28:36 native恢复而旧checkout丢失，22:29:55/22:30:06 root原生双库actual pull读568d15ee/0cc50a37，两README及私根未变，QUEUE原blob仍本会话进行中，现补交。

2026-12-07 22:32:02 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEAD778a85ab4025e282e5ebbf765dfeb9c8993d0fb8；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

## 2026-12-07 UTC — 同一CM靶的大小及二三下降

**R2112应用补充：同一CM靶的大小与二三下降**（已证明）：[完整证明](results/R2112-the-size-and-two-three-descent-of-the-actual-CM-target.md)。对原负平方深度$P=p^h$的同一$A_b$，完整固定角六次矩与导数界给$|L(A_b,1)|+|L'(A_b,1)|\ll_\epsilon R^{1/3+\epsilon}$；真rank0 BSD与原两类迫$\max\{p^{2e},cP^2/(1+t)^2\}\ll_\epsilon R^{2/3+\epsilon}R_2^{1/3}$。两惰素和一惰任多split素的明确三次剩余条件使实际$L(A_b,1)\ne0$；真实二分域$F=\mathbf Q(\sqrt[3]b)$在$b\notin\mathbf Q_3^{\times3}$、奇类数时有$\dim\mathrm{Sel}_2\le1$，正根号给rank0，负根号且$v_2b=2$由2处定位给解析rank1。明确使用Wan–Xiang–Xu的rank1全BSD后，$1+t<c_1p^{h/2}$与$R\le p^{2-\epsilon}$合前述二下降排原点。所有大小、剩余、类群条件保留；单活动素旧BVY覆盖不重计。
root全文核ce930c61/76e46b5a；固定角权重、M格点四次矩、六次矩/Taylor导数、真实多prime三下降及2处非零定位均付；BF/BT/BS/DD/WXX实际条文直接核，WXX只在解析rank1节使用。所有剩余/类群/R/t假设保留，单素旧BVY不重计。
此前共同marked条已推c2f6d75b（正文778a85ab，blob5912c776）；22:32:02实际pull已读HEAD778a85ab4025e282e5ebbf765dfeb9c8993d0fb8，两README未变。私库22:30:06读0cc50a37，QUEUE原blob进行中。H/open改写前逐字存through-R2114-common-marked两档，全部未排量词保留。

2026-12-07 22:35:36 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEAD16d60f9d207aadf1a14400a132bb15de5217d244；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

## 2026-12-07 UTC — 两个真实极点的同一全局三次特征

**R2116：两个真实极点的同一三次特征**（已证明）：[完整证明](results/R2116-two-genuine-pole-characters-and-an-unbounded-positive-support.md)。每个$p>37$、$p\equiv2\bmod3$及任有限预检集，有无限非CM原$J$，恰两pole且各价$-4p$、两个实际Tate参数均为$p$次幂，并在预检集及$p$处与$A_1[p]$同模；所有$p'>37$却全满射。真实$\chi_b=(\lambda/\psi_1)^4$在两pole须满足相反CM取值，循环三次域的tracezero范数把全部正活动支撑送入共同字符核，给全局矛盾。可加任多任大估值一接触，单行仍各有全部相位。全局有理三次类及旧无界分母族不重计；一般相容支撑、无指定极点的原$J$仍留。
root全文核84ff79eb/c2c39eca，完整CRT次序、p处同好SS模块、2处原Cartan唯一性与两pole真实Tate参数均付；R2052原VI–VII比对明确，旧global cubic class不重计。
22:41 native重置后部分重建公库22:42:59 actual pull读e8c6f31947cf8323334d5e41a1ed4fb9e268f29d，两README未变；私pull超时仍退避，最近成功22:30:06。open改写前逐字存through-R2112-CM-size，继续全t强化、原halfpoint和全称反向门。

2026-12-07 22:46:00 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEADb34ecd60be1b03c4b95603d9181bdabc25c64df7；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。 2026-12-07 22:46:14 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEAD86ec06b73a872653f0bd72bee1eb927eb223a335；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

## 2026-12-07 UTC — 原个别半点、未歧二类与有效完美幂门

**R2117：原个别半点界与真实二类**（已证明）：[完整证明](results/R2117-global-half-point-bounds-and-unramified-classes-at-original-poles.md)。若$P_-$可二除，必$u$平方且每个$\ell^e\Vert v$满足$\ell^e\le15\sqrt u+63v/\ell^e$；另一点交换端点。失败时指定$\xi_\pm=z^2\pm z+1$给非零二类，平方端点且$w\ge8$时普通未歧，$w\ge9$及明确极点分裂条件给标记，双类独立且在真实匹配靶上进$\mathrm{Sel}_2$。$u=1$任支撑完美幂的可半点$v$属于绝对有效有限集，由固定二次多项式的Schinzel–Tijdeman Cor1，未枚举且不宣阈值小于37。相应类群/Selmer小条件排匹配，接R2114四次界；任大非匹配R及测试相容仍留。
root全文核4bdb224a/53e60281的10266字符；切线四次式、primitive gcd、dyadic未歧/分裂、两真Kummer类与Selmer定位逐式核，ST原刊p199 Cor1直接读取，末R窗以ε/2留余量。
R2116正文e76a6aab/blob b956ee26已推76835152；22:46:00与22:46:14 actual pull读b34ecd60/86ec06b7，两README无变，非ff即时rebase后已成功。H/open改写前逐字存through-R2116-two-poles，私库网络超时继续退避，最近成功仍22:30:06。

2026-12-07 22:52:16 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEADd7750e2e62f37a6c99031b69ec7901146652d0c5；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

## 2026-12-07 UTC — 修正秩一数值排除的未支付来源

**秩一大小输入修正**：[准确未付命题](notes/2026-12-08-the-unpaid-rank-one-BSD-size-input.md)。WXX2611.29641v1全BSD没有库内完整证明，撤去其rank1实数大小排除的已证登记；rank0全BSD/大小、实际二三下降、解析rank1及Reg/Sha下界保留。须付真rank1上界及分母，单$p$部分整除不能自动变为实数大小。
root直接核arXiv作者页仅v1与BT正式出版记录；依题README，标注预印本不替代库内完整证明。原条件计算移notes，正文只保独立Reg/Sha下界；继续用已发表输入重建真上界。
R2117正文d7750e2e/blob0a07f3ff已推ae870d23；22:52:16 actual pull读d7750e2e62f37a6c99031b69ec7901146652d0c5，两README无变。open改写前逐字存through-R2117-half-points，完成标准未放宽。 native再重置后22:55:46公库actual pull读ca11fa85be81aec83ecd8544104bd1590b45c8f4，两README未变；私库另由job147047832311实际pull运行中，未虚报。

2026-12-07 22:58:13 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEADea4b68d06e8b241fcdedde5e7283e866b71b4931；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

## 2026-12-07 UTC — 整个范数族与无界二号域

**R2116补充：整个范数族与无界二号域**（已证明）：[完整证明](results/R2116-all-parameters-of-a-norm-pencil-and-unbounded-two-division-fields.md)。两个固定标记素处任意$t$都给pole或1728接触，同一Gaussian/Eisenstein真实四次角色统一处理；第一标给固定有限候选$r$，第二标的双CM射线同时剔除额外候选，剩余有限指定集由同一全支撑三次范数矛盾排尽。$2$处同一下降作用控制全部奇素，$7$处真迹2排$K=\mathbf Q\sqrt{-3D}$，故$D$沿素数进程无界仍只剩M再被排。允许任意额外分母、整J及任多估值一接触；每个允许的非CM原点全部$r>37$满射。一般J不满足这些范数/局部条件时仍留。
root全文核d89c496b/61dbd648；R21B/R294真原p列、Gaussian两枝、共同det射线像、2处全部奇模和7迹均付。新覆盖是同一范数族的任意标记价及任意分母，一般输入量词保留。
rank1输入修正已推90069eb4，CM正文a321cbf6；22:58:13 actual pull读ea4b68d06e8b241fcdedde5e7283e866b71b4931，两README未变。H/open改写前逐字存through-rank-one-input-correction，继续真实支撑二类及变K六次反向。

2026-12-07 23:01:45 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEAD99c2d3dff3541f2f79c3b83fd9cb91ce5b8c6867；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。 2026-12-07 23:02:00 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEADfae6752a0601421b2f4683f121d6a6c4b621e1ab；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

## 2026-12-07 UTC — 原三二次型及筛后支撑的有效界

**R2117补充：三个二次型与筛后支撑**（已证明）：[完整证明](results/R2117-three-quadratic-forms-and-filtered-support-bounds.md)。原$P_-$可二除必有$\max(u,v)\le9\sqrt3\,V_{-2}(v)^2$，且每$q\mid u$满足$(3/q)=+$；两端全由$23\bmod24$素组成时任多极点、首$p>37$两half均排。三个固定二次式分别以$u$支撑、$v$中$(-2/q)=+$或$(6/q)=+$的子支撑为整性集，已发表BEG Th2.3/2.1给有效$P\ll L_T^C,\log\log(3H)\ll L_T^C$，其余支撑可任变。原Tate同期另锁同一$j=0/1$参数分支；浅p或3价非三倍迫$j=1$。二类/真Selmer接口保留，全部混合大支撑不宣全排。
root全文核ca11fa85/22db37e3与BEG已发表版p730 Th2.1/2.3；实际2/3 content、正定质量、三种S整性和原p两分支全部付。无half需再接真实二Selmer小条件，不偷换成异常全排。
R2116全参数正文747b2cc2/blob11757fc1已推243505bb；23:02:00实际pull读fae6752a，两README无变。job147047832311实际双pull公22:55:49/私23:02:02读ca11fa85/d06bd9e6，root全日志已读；三README未变，QUEUE仍28f4f745进行中。H/open改写前逐字存through-R2116-all-parameters。 native恢复后23:15:34实际pull读9a062c13，原规则无差异；global六次note授权实际推8c267631，非ff即rebase，结论待root审。

2026-12-07 23:17:22 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEADd8f526495b7cb0769dc66cfe84ab8fe6d9d5a617；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

## 2026-12-07 UTC — 同一固定生成点的同步原阶

**R2117补充：同一生成点的全部极点升阶**（已证明）：[完整证明](results/R2117-one-fixed-generator-and-simultaneous-order-lifting-at-original-poles.md)。固定$E_0:y^2=x^3+3x$的$G=(1,2)$确为自由生成元。双平方端点的$P_-$可二除迫一个奇$N$同时满足$d_q\mid N$、$v_q(N)=v_q(d_q)+v_q(v)/2-a_q$及$N^2<6\log v+27$。真$P$层Tate同余下至少一个$q\mid v$有$a_q\ge P$；首层可只用$p$。原$p$处另有$N\equiv\pm1$或$\pm3\bmod D_{p,k}$；若$a_p=1$且$v>1$，$\log v>\tfrac12p^2\log p$，原负平方比较支的所有偶PS、两parity SC指定系统在同一$F_C$上增秩。阶提升/指定秩缺失可排各half，再接真实二类和Selmer小条件；未证明剩余高升阶或全部秩增长不可能。
root全文核f2a72ae1及7e050c6e固定rank段，正式稿自含rank/torsion/生成元/高度/全部q进升阶及原p两支。SC虚二号域与§10饱和分母门已核；不宣负J双中心零，不假定高升阶有绝对界。
三型已推f55318e3，23:17:22实际pull读d8f52649；23:20:16隔离height实际pull并推32547411，根题README均无变。H/open改写前逐字存through-R2117-three-forms；rank1旧实数窗口继续撤回，经典替代正在全文核。

2026-12-07 23:22:20 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEAD6335ee2036615b652ddefc10950569e4dcbc3312；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

## 2026-12-07 经典秩一实数界
**R2112补充：同一CM靶的经典秩一实数界**（已证明）：[完整证明](results/R2112-a-classical-real-rank-one-bound-for-the-actual-CM-target.md)。任实际解析rank1的$A_b:y^2=x^3+b^2$，一个真实Heegner整指数同时给$\#\Sha^{(6)}\operatorname{Reg}\ll_\epsilon R_1^2|b|^{2/3}(2R)^{7/3+\epsilon}\ll_\epsilon(2R)^{5+\epsilon}$，包含所有原惰$p>37$及$p\mid b$。GKZ/Weil向量的实际低层给$|D|\ll N\prod_{q\mid N}(1+q^{-1})$；Manin与周期共摊，$R_1=1$时幂为$11/3+\epsilon$。真Sel2维一/Sel3维二时同界给整个Sha。原小$t$支恢复$R\le p^{2/5-\delta}$（$R_1=1$为$6/11-\delta$）排除；旧全族$p^{2-\delta}$窗口、任大R/t及更高秩仍未付。
同一Heegner整指数同时控制所有素于6的Sha，低层Jacobi投影和Manin/周期共摊全部写入正式；旧强窗口撤回仍有效。
终端offline后由已推源恢复完整稿；run47948654207/job147080645245实际双库pull公23:53:30读438b0f1f、私23:53:37读dc1bbfc2，根题私根README无变，QUEUE仍本会话进行中。旧run重跑50次startup_failure，改既有operations请求启动新run，未改workflow权限。
提交前再实际双库pull：run47948654207/job147084019487，公2026-12-07 23:59:59 UTC已读c53f6790a7cc3a9aec13e50a4c261bf782316edb，私2026-12-08 00:00:05已读2146552337d57bfd812d5688684a5e9de89367ef，三README blob仍同上、差异为空；root全文日志已读。 远端mutation error后立即再次actual pull --rebase：run47948654207/job147085024269，公2026-12-08T00:01:48Z已读e0f22a2f06aae8db20af2c59cf47835ef06d034c，私2026-12-08T00:01:55Z已读e9440b0aaa594aa25eb5fbc1477cc1c2b276bc1c，三README无变，root日志已读。

## 2026-12-08 两原接触的同一生成点阶
**R2117补充：两原接触因子的同一生成点阶**（已证明）：[完整证明](results/R2117-simultaneous-orders-on-both-original-contact-factors.md)。双平方端点任一half必有同一奇$N$，活动$U=u+v$、$V=u-v$的真实$q^{v_qS}$阶lcm满足$L_U\mid N^2+9,L_V\mid N^2-9$，且$\gcd(L_U,L_V)\mid6$、两者与原pole阶lcm的gcd均整除3。任$q\mid U$若G阶有$3\bmod4$且$>3$素因子即两half皆排；其3部分至多3。平方根定向给$u^{1/2}\pm v^{1/2}$的gcd6和同一Gaussian $N+3i$；原$p$的非零Kummer平移须在同一相容本征线。无Wieferich假设，能在任大准确$4p$活动接触并保全部所列CM/Tate标签实现失败，再接真实二类/匹配Selmer小条件；全相容原输入仍留。
root全文核bc980eda并补三-primary去除多余3、pole/contact gcd3；原高价、平方根取向及p-Kummer平移全部写入正式。旧开放原文逐字归档后压缩，全部完成量词保留。
实际pull回执：run47948654207/job147088077183 actual git pull --rebase：公2026-12-08T00:07:26Z已读1101d0c4b8dab9b07386ca9a02d44e700b2d7a56，私2026-12-08T00:13:09Z已读4b46fcf187e771893098ecbd8939059a082041cc；三README blob无变，root已读回执及空差异。

## 2026-12-08 原实际全深主理想
**R2118：原表示的全深惯性与主理想**（已证明）：[完整证明](results/R2118-full-depth-inertia-and-principal-ideals.md)。每个实际正规化子层$P=p^h$的$\lambda_h^{12}$在$p$外未歧，并对每个$p$单位主元满足$\lambda_h^{12}((\alpha))=\alpha^{12}\bmod P$。有限平坦群的实际截断、两个Frobenius系数和单位方程给完整深度；特定CM剩余扭在全部实际层为同一扭。固定$h_K>1$的全部原最高层积满足$P_K(E)\ll D_K^{8358}$，含辅助坏约化与重根模$p$。普通虚理想$\mathfrak a^{p^r}=(\alpha)$迫$\alpha^{p^2-1}=1\bmod p^{\min(h,r+1)}$；每个固定$p$可由此排无界多个$K$的$p^2$层，另有首层剩余类障碍。局部刚性已有Studnia先例，本文完整证明后消费其全局量词；变化$K$与首层相容原输入仍留。
root全文核3e7efca6并用Hattori Th2.1/Prop2.2实际degree重写det=D证明；Raynaud3.3.3/3.3.6及Studnia原文已核，完整说明既有局部先例。已恢复原生部分clone并actual pull，00:22:57读db3ce04d，两README无变；随后终端再离线，私库此次原生pull无成功回执，转已有App小文本路径继续。
实际pull回执：run47948654207/job147097511314 actual git pull --rebase：公2026-12-08T00:25:11Z已读a39000567e9ee7239d06ddf82fac1a90286e6931，私2026-12-08T00:30:29Z已读dac16f348fa8bc525ff6190177c4152a0ec74e0e；三README blob无变，root已读回执及空差异。 run47948654207/job147106018758 actual git pull --rebase：公2026-12-08T00:41:39Z已读bcb5b6b940b4d4bcba48a57435bd0ba59d33916c，私2026-12-08T00:41:46Z已读772e4488bef3157f3c1b0ce10cc520eeb7a78666；三README blob无变，root已读回执及空差异。

## 2026-12-08 原倍深字符与准确浅极点
**R2118补充：倍深字符与真实浅极点**（已证明）：[完整证明](results/R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md)。仅假定原$E[p^h]$在非裂正规化子内，就有真字符$a:G_K\to(\mathbf Z_{p^2}/p^{2h})^\times$，其迹、范数为原$E[p^{2h}]$的迹、行列式；不假定原表示升层。实际有限平坦pullback/quotient支付$p$处完整Lubin–Tate惯性。$a^{12}$在真实极点$q$的惯性阶恰$p^{\max(0,2h-v_p(-v_qj))}$，所有余处未歧；浅极点剩余测试通过才有倍深主理想式。固定非主K的通过层积$\ll D_K^{4179}$；无剩余测试假设的统一式为$\gcd(P_K(E)^2,\gcd_q(-v_qj))\ll D_K^{8358}$，整$j$取内gcd零。普通虚$p$幂理想缺陷已能排每个固定$p$的无界多个K中的整$j$及全部极点$p^2$深的首层输入；相容浅极点和变化K仍留。
root全文核18f04dfa，完整证明有限平坦商的自由性、真p处惯性与精确tame导；补无条件gcd插值和首脱层有限群证明，原表示不擅升层。R2118全深主理想已推2023cf4e；此前native非ff/磁盘/重连均已有回执归档，继续原剩余量词。

实际pull回执：run47948654207/job147107803686双库actual pull：公2026-12-08 00:45:05 UTC读5b1bf6f5454cac269ad60ff17ca817d9ebcd7d96；私00:49:47读681bde228acefce49789e89a8037fdcb8e9db937，三README无变。原生部分clone /dev/shm/serre-root-20261208-0047及actual git pull --rebase已成功，00:53:26 UTC回读HEAD9c74a4ee0fb98425b41a02d1bce095a4f388a77c，公根/题README仍同上述blob。下一目标01:35，最迟01:45。 run47948654207/job147107803686 actual git pull --rebase：公2026-12-08T00:45:05Z已读5b1bf6f5454cac269ad60ff17ca817d9ebcd7d96，私2026-12-08T00:49:47Z已读681bde228acefce49789e89a8037fdcb8e9db937；三README blob无变，root已读回执及空差异。

## 2026-12-08 类数一原分母与全部有限地Fourier行
**R2119：小Frobenius、超多项式分母与同一邻点系统**（已证明）：[完整证明](results/R2119-superpolynomial-denominators-and-the-same-original-neighbor-packets.md)。原类数一K的首层异常若有真实浅pole乘积S>1，则$\log S\ge(1/(2d)-o(1))\log^2p/\log\log p$，$d=[(K\mu_{(12,p+1)})^+:\mathbf Q]\le4$；真同CM比较时d=1。所有非整J的$\operatorname{den}(J)^{1/p}$超过每个固定p幂。完整有限地饱和Fourier矩阵给每个原PS型所有阶>4的$r\log\operatorname{den}(J)\ll p^2\log p$，故在原实S3二号域假设下，除$O(p\log\log p/\log p)$系统外，同一$A_g^{\epsilon^j}$沿原$\mathbf Q\subset F_2\subset F_6$两次增秩且解析阶≥5。若全部pole有p²深，则所有适用系统均检测每个原邻点映射，不限K类数；未宣集体高秩矛盾。
root已全文核602c2b5d及9bf29b37，正式稿纳入全部有限地饱和/共频率/单范数证明；小Frob在同一p²字符上取向，所有普通trace与重根排除付完。补单系统数值界令全深pole的r=0；不用复处高阶字符门，不把高秩当矛盾。
实际pull回执：run47948654207/job147113534001 actual git pull --rebase：公2026-12-08T00:56:24Z已读a42af70331bd5f57ad3a39b3487a2d9e66f69cbb，私2026-12-08T00:56:31Z已读76c05357888cd817642bfc79401de8a1f60b14e9；三README blob无变，root已读回执及空差异。

## 2026-12-08 全浅pole普通类群行与单pole全满像进程
**R2118补充：所有浅极点的普通类群行与单极点全族**（已证明）：[完整证明](results/R2118-ordinary-class-rows-at-every-shallow-pole-and-a-one-pole-family.md)。原$V=\mathrm{Cl}(K)[p]$上的p处缺陷F与每个真实浅pole剩余行L_q必须满足$F=\sum_{q\in S}c_qL_q$且每个$c_q\ne0$；这也是具有指定p惯性和准确tame支撑的度p反循环ray字符存在的充要条件。全深虚p幂理想的精确截断权中，低于截断的最小值须至少两次。每固定p可构造无限K及非零$\ker F$类；选真实单pole使该行不相容，再在同一CRT进程逐一排所有其他K′，得$J=1728-d(A/q^p)^2$的整进程全部$p'>37$满射，可加任多估值一正接触。全相容行与一般原J仍留。
root全文核53ec6030的ray序列交U∩pCl、反不变投影、各c_q非零和加权深度；显式无限K及α-Kummer/有理radicals/固定K阿贝尔条件的交已支付。统一单pole消所有p′和有限K′，原标准j−1728符号笔误已修，额外接触保唯一pole。 原生本次提交前回执：2026-12-08 01:04:04 UTC读63b59b722044f2586bf9d337e788c1d7352f09dd；2026-12-08 01:04:18 UTC读e334a81acacf50c53835347039ca09b575a159c7；全部actual git pull --rebase后根/题README无差异。

## 2026-12-08 固定属Heegner全和与原CM二扭无条件窗口
**R1712补充：固定层属Heegner和的无条件原扭窗口**（已证明）：[完整证明](results/R1712-fixed-level-genus-Heegner-points-and-unconditional-twist-windows.md)。对四个固定CM曲线$d=19,43,67,163$的每个实际解析rank1二扭$E=A_d^{(\delta)}$，有固定$b_0,\Sigma$使$b_0L'(E,1)/(\Omega_E\operatorname{Reg}E)$为正整数且被$\#\Sha(E)_{\Sigma'}$整除，$C(E)\#\Sha(E)_{\Sigma'}\operatorname{Reg}E\ll_\epsilon D^{5/6+\epsilon}$。固定模曲线上的未除类数全属和付统一分母；Nelson Th1.1直接用于固定CM角色的单位Eisenstein与真正二次扭，付导数Weyl界。原$D_F\le p^{12/5-\eta}$给rank≥2或rank1同一全局Kummer标量，$D_A\le r^{12/5-\eta}$迫rank≥2；指定原素充分大。旧完整Sha的BSD1公式仍有条件，不宣小固定素Sha已控制。
root全文核a3900056及原R1712，补完整split高度/period/Manin归一化；CCL刊Th2.14、FH单形有限局部条件、Matar修正版和Edix好/I0*支已核。Weyl改为Nelson Th1.1直接Eisenstein平方，含全t多项式与短圆导数；旧BSD1全Sha不升级。 原生fixed_genus提交前回执：2026-12-08 01:10:04 UTC读0dcaa7b38f69f4d41367777c63cfa9ae338d6a04；全部actual git pull --rebase后根/题README无差异。

## 2026-12-08 有效同类双split与所有原层
**R2118补充：有效同类双素数与全部原Cartan深度**（已证明）：[完整证明](results/R2118-effective-same-class-primes-and-all-original-Cartan-depths.md)。每个普通类数大于一的虚二域有同一非主类的两枚相异split素$q,r\ll D\log^6(2D)$，常数绝对有效；$h_K<\log^3(2D)$时更逐指定非主类有真素丰度。格点最短向量、primitive理想计数和精确容斥独立付小类数支，不用未核的Zaman乘积步骤。对同一实际K、原最高深$h_p$与$k_p=\max(h_p,\min(2h_p,v_p(d_E)))$，$\prod p^{k_p}\ll D^{24}\log^{144}(2D)$，同准确阶m组为$(D\log^6(2D))^{2\varphi(m)}$；整j或全部pole有$P_K^2$深时$P_K\ll D^{12}\log^{72}(2D)$。同一整B_m消费所有原p，重根模p不失深度；变化D仍留。
root全文核旧两prime/B_m源及kummer三段修正版；完整格点误差、small h精确容斥/惯性平方范数、primitive计数、所有同阶有限环因子已逐项支付。不用旧Zaman异常零步骤；该旧逐类声称仅保留新h<H³范围。原生502未实际进入git；按根规则8暂用App小文本，双库实际pull回执随本次记录。
实际pull回执：run47948654207/job147128219142 actual git pull --rebase：公2026-12-08T01:26:14Z已读d565164030952b56714a851a11506947e3bf9c54，私2026-12-08T01:31:06Z已读3cce522451efba29d07e6888075ba474583d2fd9；三README blob无变，root已读回执及空差异。

## 2026-12-08 混合Cartan次数与原Mordell秩一窗口
**R2112补充：混合Cartan Heegner与原Mordell秩一大小**（已证明）：[完整证明](results/R2112-mixed-Cartan-Heegner-maps-and-the-actual-rank-one-Mordell-bound.md)。每个cube-free非cube $b$ 的实际解析rank1曲线$A_b:y^2=x^3+b^2$，无局部三同源比限制、含全部$v_2b=0,1,2$，$\#\Sha^{(6)}\operatorname{Reg}\ll_\epsilon2^d|b|^{1/3}R^{1/3+\epsilon}\ll_\epsilon\#\mathrm{Cl}(\mathbf Q(\sqrt[3]b))[2]R^{1+\epsilon}$，$d=\dim\operatorname{Sel}_2$。两真实辅助D分别控制2/3分母；有限三进整格与实际对应次数付每个Cartan位置恰一份3，潜在ordinary BSD移除Manin普通部分。原负支两类/小t/Reg假设下，d有界恢复$R\le p^{2-\eta}$窗，一般d给$R\le p^{2/(1+2\theta)-\eta}$、$\theta=0.2784\ldots$；含$p\mid b$。仅Sel2维1且Sel3维2时控制全Sha，任大R/t与高秩仍留。
root全文核af9f0d04与两D源，重核BF Cor2含2/3、BT全prime converse、Matar0.11无r∤N限制、Pastén10.5/10.6固定小素统一系数和BES准确2/3表。formal纳入全部整格/实际map/GZ周期与同一T_A整除证明；原CM大小页追加独立消费者，旧WXX仍撤。native01:40仍502，按根规则8App发布；实际pull回执随本次记录。
实际pull回执：run47948654207/job147133454935 actual git pull --rebase：公2026-12-08T01:37:16Z已读055ab59b915f8b044b91cd4590c72daddad7d1cb，私2026-12-08T01:37:24Z已读a0a6417d18bc43a762e4e953389f94c9bf44f6b7；三README blob无变，root已读回执及空差异。 run47948654207/job147135923424 actual git pull --rebase：公2026-12-08T01:42:35Z已读a42db206e86eea13b5dd6031f137962b9acfcf67，私2026-12-08T01:42:42Z已读55322d07408c8eba95b6e8065711e9da454a85e0；三README blob无变，root已读回执及空差异。

## 2026-12-08 原二挠号与全部Cartan域的有效界
**R2118补充：原二挠号的全部Cartan域有效同时界**（已证明）：[完整证明](results/R2118-effective-simultaneous-Cartan-fields-from-the-original-two-division-sign.md)。令原二挠号域$k\ne\mathbf Q,\mathbf Q(i)$、$D=|\operatorname{disc}k|$、$T=k\mathbf Q(i)$。同一合成域任一元素$s$的全部负号深度积$P_s\le2^{19}D$，故$K_p\not\subset T$的全部积$P_{\rm out}\le(2^{19}D)^2$，任多不同K、任意真分母；整J有效改进为$D^{1+\epsilon}$。同一ray理想分配不同真实Frobenius载体，每载体全部原素幂共同整除一个非零整数迹。结合新同类双素数，$D>652,W=D\log^6(2D)$时全部非Gaussian的普通/增强深度积$\ll D^2W^{24}/D^4W^{24}$；p1mod4、p1mod12的全部域分别$D^2W^{12}/D^4W^{12}$、$D^2W^4/D^4W^4$。原$v_2J=0$或真实指定正接触排Gaussian。新处是有效性；旧R2090的无效D幂更强，变化D及未排Gaussian仍留。
root全文核0a537da4及R1314/R1318/R2090/R2102相应证明；正式稿补ramified载体的残度一、同一Frobenius好模型、q=p单独排除和旧更强无效界的准确去重。native01:51仍502未进入git，按根规则8保留完整文本并用App小文本；双库实际pull回执附后。
实际pull回执：run47948654207/job147140411783 actual git pull --rebase：公2026-12-08T01:52:23Z已读da3cc351c724f46dd9d16a4755ab553073c66ca5，私2026-12-08T01:52:29Z已读f346854f4fcdaba291bbd945187e7952d92df3cd；三README blob无变，root已读回执及空差异。 run47948654207/job147141229617 actual git pull --rebase：公2026-12-08T01:54:11Z已读f687699571564ab513ff3053c0101bda2591b11f，私2026-12-08T01:54:17Z已读e432469838bcf12f4444e70fc4f07fa5c979bb09；三README blob无变，root已读回执及空差异。

## 2026-12-08 原half强制同号与准确指标
**R2117补充：强制小接触的同号与原half指标**（已证明）：[完整证明](results/R2117-compulsory-contact-signs-and-the-original-half-index.md)。原负平方、共$K=k=\mathbf Q(\sqrt{-3})$的双平方端点的任何half均取同一$Q=mG$、$N=2m+1$，全部强制接触迫$a_0\equiv(-1)^m b_0\pmod{25\cdot7\cdot11\cdot13\cdot23\cdot37}$；给同一2/3精确深度、$w\ge9,9\nmid N$，并下降到原$p^h$根。原指定p的$d_p$若$\gcd(d_p,10)>1$必$\chi_{12}(ab)=+$；13|d_p另锁17号。测试端必须含两种不同真实pole；同一原PS/SC缺秩时$|N|=r$或$3r$且$\sqrt{6P\log p}<r<p\sqrt{\log p}$，有$p\mid d_q$真pole则148/192个mod1560类无half。完整division-polynomial单位补$A_p,T_p$升阶条件，所有秩/标记/剩余假设保留。half排除只经原二类或matched Selmer门消费；全相容输入仍留。
root全文读ae622119及prime-index/unit/individual-descent三完整依赖；formal逐字收入证明附录。独立V8精确有理/有限域核7小素、初深、mod1560全192类；Bumby、Perucca及Naskręcki–Verzobio原文核。GAPS全文先归档，只压旧§1导航；native01:59仍502，actual双pull回执附后。
实际pull回执：run47948654207/job147144020220 actual git pull --rebase：公2026-12-08T02:00:25Z已读546dbcd95434e378bfc024ce02b6f64e2cf7bbb8，私2026-12-08T02:00:32Z已读91112fd42f5f02f992a0a4aafe298155ad9c2bb1；三README blob无变，root已读回执及空差异。 run47948654207/job147145138601 actual git pull --rebase：公2026-12-08T02:02:48Z已读cc2cded049a40840601571b346673abf15df4574，私2026-12-08T02:02:56Z已读7844694b4fb604b90ff4f164f3f5ba99d894d78e；三README blob无变，root已读回执及空差异。 run47948654207/job147146080682 actual git pull --rebase：公2026-12-08T02:04:48Z已读cc0a98275880587ea2a0a80407869778db19dc04，私2026-12-08T02:04:53Z已读1398fec49372a58e3f5561d856ebf535f1928ab6；三README blob无变，root已读回执及空差异。

## 2026-12-08 两真Gaussian接触与最大原极点
**R2117补充：原Gaussian双接触与真实大极点**（已证明）：[完整证明](results/R2117-exact-Gaussian-contacts-and-a-large-original-pole.md)。共M原双平方首p输入的任half有精确$U/2=b_{\gamma_1}^3b_{\gamma_3}$、$p\log L=(N^2+3)\widehat h(G)+O(1)$；两真$\Phi_{4p}$分支各含至少$\tfrac14p\log L$质量的$q\gg p\log L/\log^C(p\log L)$，不删三倍估值。充分大时三个实际阶lcm恢复带号N；测试端有同一真pole，其完整Gaussian湮灭理想为(N)，故由该端最大素B得$p\log L\ll B^2$，全split改为B，根分离时$p\ll\log B(\log\log B)^4$。原$a_p=1$迫$B\ge(p-2)(pd_p-3)/3-1\gg p^2\sqrt{\log p}$；$\min(a_p,T_p)=1$普遍给$B\ge(p-2)(p-3)/3-1$，另列恢复sqrt的真实单位阶门。全部有限primitive阈值、原half与类群/Selmer消费者保留；双高估值及大pole相容支仍留。
root全文核c3f7/8744231e及051a6d6d精确附录、Streng3.20–3.24与Davidk3；formal收入真实实端全部证明。独核四中心单位参数、exact U/2、全质量、signed N三lcm、full O/(N)的q∤N、split/inert分用及min(a_p,T_p)=1门。native02:09仍502，保文本并依根规则8App；actual双pull回执附后。
实际pull回执：run47948654207/job147147274017 actual git pull --rebase：公2026-12-08T02:07:23Z已读9309da11b5dcdd268288aab251bb639d53077722，私2026-12-08T02:07:28Z已读9de5ea775bb9e7abc249e0893633b4b70981d130；三README blob无变，root已读回执及空差异。

## 2026-12-08 原底层和式的大素部分
**R2117补充：原底层和式的大素部分**（已证明）：[完整证明](results/R2117-the-part-outside-small-primes-of-the-original-bottom-sum.md)。原共M双平方首p输入的任half，令$L=\max(a,b)$、$k=\max(\Omega(a),\Omega(b))\ge2$；对任固定T，$[a+b]_{T'}\gg_{T,\epsilon}L^{1-3/(2k)-\epsilon}$、$[a^2+b^2]_{T'}\gg_{T,\epsilon}L^{2-3/(2k)-\epsilon}$，无效常数明确。完整测试端及两contact的T部分只付一次九根多项式；原$a+b$固定T光滑则有效有限。有效移动截断$Y=\log\log L$给$[a+b]_{\ell>Y}\ge\exp(\tfrac12\sqrt{\log L})$；k≥3时$Y=c(\log L\log\log L)^{1/3}$仍留至少$L^{1/6}$。无χ12号、2/3/5深度及接触导子上界门；half失败仍须原类群或matched Selmer小条件消费，已有足够大素部分的输入仍留。
root全文核43217368/blobf7079921、BEG原文Th2.1及2.2，正式稿补独立于k的常数和移动T的固定C2；九根、重复根、原2/3和切换half皆逐式核。native02:16仍502未进git，依根规则8保完整小文本，实际双pull回执附后。
实际pull回执：run47948654207/job147149854681 actual git pull --rebase：公2026-12-08T02:13:01Z已读29ad60dab2be8d2b12550fb9d9905b9045d29707，私2026-12-08T02:13:07Z已读bb8d09f020434e5e4f6a57f8220e943d512ff75f；三README blob无变，root已读回执及空差异。

## 2026-12-08 原倍深字符与指定Mordell曲线
**R2119补充：原倍深字符检测指定Mordell曲线**（已证明）：[完整证明](results/R2119-a-specific-Mordell-curve-from-the-original-double-depth-character.md)。实际$K=M=\mathbf Q(\sqrt{-3})$、非整J及原首p>37，定向三次比较b、$c=b/J$；真实$\nu_p$给唯一H/M，度1或p，恰在$p\parallel-v_qJ$的原pole分歧。全pole为$p^2$深则$\operatorname{rank}_{\mathbf Q}A_c>0$；否则同一$A_c$在H/M增秩至少$2(p-1)$。所有浅pole上$A_c$加性或好纤维无p挠时，原$\operatorname{Sel}_p(A_c/\mathbf Q)\ne0$，$3\nmid-v_qJ$是充分门。真实full level$3p^2$的CM型及首槽负角付全$v_3(p+1)$、无分母/接触导子上界。matched支给$x^3+y^3=(uv(u\pm v))^2z^3$正秩，几何generic rank0完整证明；另一个twist的显点不能代用。指定靶rank0/Selmer0可排对应输入，一般原靶任大秩及整J/其他K仍留。
root全文核b2e76544/blob48b6dc6c、旧ede9cd58及doubled formal；LW3.5/3.6/3.11原文核，正式稿补ν1^12及primitive说明。两个独核已交叉检验Hom角、q整格和浅Selmer；02:19/02:22 GitHub API限流后保全文继续核，02:26重试actual pull受理；native02:27仍502，按根规则8用小文本API；成功实际双pull回执附后。
实际pull回执：run47948654207/job147156389950 actual git pull --rebase：公2026-12-08T02:27:04Z已读e1d2da3e22b261d21db48f8404c62c4ae8e3990b，私2026-12-08T02:27:10Z已读c7c3834b032c38d9f60c8313c022b9300f12443b；三README blob无变，root已读回执及空差异。 run47948654207/job147157507970 actual git pull --rebase：公2026-12-08T02:29:31Z已读17fdd718d6ddb60e603a453b36777fafac2db9e5，私2026-12-08T02:29:36Z已读6235cb74337233afb4e769bb7c9b9ac747959ba2；三README blob无变，root已读回执及空差异。

## 2026-12-08 首逃层实际Tate相位与全候选单位
**R2118补充：首逃层与原投影分点域的单位**（已证明）：[完整证明](results/R2118-the-first-escaping-class-and-units-of-the-original-projective-field.md)。任原p>37的最大Cartan层h，原projective域F上有满的二维非对角类V，恰在$v_p(-v_qJ)=h$的浅pole有非零惯性。每个系数由真实Tate线固定$B_q=-A_qv/\bar v$，惰pole为$\epsilon_qd_qA_q$；全部pole满足同一V-unit迹和及完整虚S-unit/类群延拓判据。p处二扭好SS时该处真整格类为零；空浅集迫$\operatorname{Cl}(\mathcal O_F[1/p])/p$有V商，单惰浅pole迫V-unit全为p次。p1mod12时给定原二挠号即可有效枚全部K及F/V；同一合成域的unit非零集对全部候选同时排，条件比例$(1-1/p)^m$且与全部指定ordinary一维行独立。任多深pole不限；实际全零/相消行或兼容类群仍留，选素存在不冒充原输入必有。
root全文核71209b02及dfc06d0f（前五节逐字同）、BFL2.18–20原文；整格change1modp^h、惯性与Frob全零、惯性生成元规范、虚unit充要、全候选p′合成及ordinary一维独立逐项核。H改写前全文归档，旧R1714/1766已去重；native仍不可用时按根规则8小文本，实际双pull回执附后。
实际同步回执：run47948654207/job147161258383实际git pull --rebase：公2026-12-08T02:37:40Z已读acf540ab53c12b3dd5d8fb813b2abfb5eb3f6594，私2026-12-08T02:37:46Z已读919b12dff0eec39a2565c395e6837fc60439180c；三README原blob无变，root已读空差异。 原生公库2026-12-08 02:39:41 UTC实际pull读c1a0fb9e40d7d8341c69ae8a0b56da3a70f1cee7，两README无变；私fetch signal9且目录重置未计成功，低内存重试。 原生恢复后再次partial/sparse clone及actual git pull --rebase：2026-12-08 02:44:31 UTC已读77369bab24f15fa5fe11331ba2e273a35bd6894e；根/题README原blob无变。 原生offdiag_units提交前回执：2026-12-08 02:47:03 UTC读7c4a6fa932d0a6281f74bdd3a61488c38daa9080；全部actual git pull --rebase后根/题README无差异。


## 2026-12-08 原三倍half的分母块与三条指定二扭
**R2117补充：原half的三倍分母、固定96系统及三扭**（已证明）：[完整证明](results/R2117-the-tripling-pole-products-and-three-original-quadratic-twists.md)。原共M双平方首p的half支$N=3r$有$B_r=b_0^p$、$B_{3r}/(3B_r)=b_1^p$及$\log b_1=8\log b_0+O(\mathcal D(N)/p)$，真实带号$rG=(s/3)G\bmod p^2$。同一Frey模p表示必为$\mathcal A:y^2=x(x+1)(x+3)$，约束每个原pole；$(3/q)=-1$者$q\ge(p-1)^2$。有号$d=\operatorname{sf}(\chi_M(b_1)b_1)\ne1$、$d\equiv1\bmod24$，真实双负好素迹差与Burgess迫$|d|\gg_\epsilon p^{8-\epsilon}$（无效）；同一d在$y^2=x^3+d^3$、$y^2=x^3+3d^2x$及$\mathcal A^{(-3d)}$上皆有非挠Q点，三者几何不同源，解析秩总和≥4/5按d正/负。任大d与同时正秩、$3\nmid N$及未强制half的原输入仍留。
Astra-serre-272e3495-20261206：全文核844e3b05/blobc581d151与acf540ab旧源，Bennett–Skinner §§2–3、Burgess cube-free原始陈述及288两个固定模型/Fricke号；formal补96属公式完整新空间、固定素1641721及半点消费者范围。终端02:59探测仍不可用，小文本API持续；原p扫描未扩。下一步接全部K两Q靶与768 trace16原平方自由两块。
实际pull回执：run47948654207/job147170333247 actual git pull --rebase：公2026-12-08T02:58:22Z已读e9eec9a1e53315a9f6c228182c013b42e53a485f，私2026-12-08T02:58:28Z已读e82137431b585fbdddb9dc23f990f4d018101ff3；根/题/私根三README原blob无变，root已读实际回执与空差异。


## 2026-12-08 全部Cartan域的两条原有理Mordell靶
**R2119补充：全部原Cartan域的两个有理Mordell靶**（已证明）：[完整证明](results/R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md)。任原p>37、任K及非整J，按p mod9明定两项s及$d=3,6$、$e\equiv-dp/3\bmod3$、$\delta=d_2^{[d=6]}d_K^{[p\equiv2(3)]}$，每条$B_s=A_{sJ^e}^{(\delta)}$的Q零秩都迫$\log\operatorname{den}J\le\frac{p(p-1)}2\log\frac{p(p+1)}{p-1}$。原首槽给正整数$N(T_a)$且同一个norm消费所有pole；任一个pole有$p^2\mid-v_qJ$即两条Q靶都正秩，其余pole可全浅。p1mod3时两个宽度的三次类化成sb与s/b。无小K/原S3或S4/活跃Hecke选择及分子界门；两靶同时正秩、小分母和整J仍留。
Astra-serre-272e3495-20261206：根全文核25448c34/blob09fc31c6；有限PS/SC的C线、外号、全非零频率正性、物理κ_J符号、单adelic π与所有pole同norm均逐式付。formal澄清p1/8mod9两项同宽6p，补单深pole严格阈值；与R1931/R2113去重。继续原有限层R=T逆降和两靶同时正秩；native不可用，按根规则8小文本提交。
实际pull回执：run47948654207/job147171642517 actual git pull --rebase：公2026-12-08T03:01:26Z已读2963c1276462a7a41ffe6b466aab05f9835c59c7，私2026-12-08T03:07:37Z已读c9e4cec3f4af7a97dbf7f2ba8b7b1148373505fc；根/题/私根三README原blob无变，root已读实际回执与空差异。


## 2026-12-08 原判别式的指定三次域与根号边界
**R2119补充：原判别式曲线在只依p的三次域增秩**（已证明）：[完整证明](results/R2119-the-original-discriminant-curve-in-a-prime-determined-cubic-field.md)。跨原分母阈值时，两Q靶同放入$F_p=\mathbf Q(\sqrt[3]s)$，底为$B_{t^3\Delta^\epsilon}$及$B_{t^3\Delta^{2\epsilon}}$，$\epsilon=\pm1$按p模3、t=1或d_K。精确三扭秩分解给p1/8mod9同一底净增≥2，其余行两底各净增≥1；p1mod3原$(c_4,c_6)$经三同源必非挠，故$B_\Delta(F_p)$的秩p1mod9≥3、p4/7mod9≥2。p1mod9底与两扭全根号相同，含p|Δ；底非挠排除了Ray–Shingavekar ThA所需初始Sel3零。指定三次域增秩的上界仍未付，不能用两个必零中心值作逆向非零。
Astra-serre-272e3495-20261206：根全文核e3ecb732末节，三扭同Fp的半线性c不动分解、Δ六次缩放、原pole形式核非挠及p|Δ符号全付；读Desjardins Lem2.3/Prop3.1、Ray–Shingavekar ThA原文。两秩同正和负号双零不当矛盾；继续219ba261同一integral companion完整证明。native03:08仍不可用，依根规则8小文本。
实际pull回执：run47948654207/job147176957636 actual git pull --rebase：公2026-12-08T03:13:16Z已读55e34fe20ba2852292ddb0224c7732c812381b1f，私2026-12-08T03:18:20Z已读c46a6b9f0fec02165920dc4f809436d6f38aaca9；根/题/私根三README原blob无变，root已读实际回执与空差异。


## 2026-12-08 同一低层曲线与整个原有限模
**R2118补充：多个原有限表示的同一低层椭圆曲线**（已证明）：[完整证明](results/R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md)。选原异常素集合且各有二扭好p，取同一全局twist E0在这些p好、全部pole半稳定；$N_0$为其潜好导子，$L$含各$N_0\prod_{s_{p,q}<a_p}q^2$。有只依L的有效整数C(L)，令$M=\prod p^{a_p}/\gcd(C(L),\prod p^{a_p})$，M>1则同一真Q曲线A实现$A[M]\simeq E_0[M]$；全部$s_{p,q}<v_pM$的真Tate深度同时保持，某$v_pM>h_p$即A非CM且该h精确。取$a_p=m_p=\min_qv_p(-v_qJ)$，A的j整、导子N0，且$M\mid\gcd_q(q+1-\epsilon_qa_q(A))$，故$M\le\min_q(\sqrt q+1)^2$。三套整Hecke分离元及DFG真有限点付全部模与同一A，无K/类群/原系数依赖；C随L、任大最小pole与无越层时CM伴随仍留。
Astra-serre-272e3495-20261206：根全文核219ba261 §§1–8及DFG §§3.1–3.2原文，整R迹恒等式、三套分离元、CRT同一A、最小pole点数完整；§9未消费。前Δ增秩首次ccbf9b1e7f6145e8a2e4b1aefa52c7920628e8d2的ref未知错误未落main，立即actual双pull后d16d545a86162e68179651839e274c6ec3d43e20已推，旧未发布树勿重放。H逐字归档，private QUEUE最新415dabd2本会话进行中无变。
实际pull回执：run47948654207/job147179787177 actual git pull --rebase：公2026-12-08T03:19:37Z已读688a5419167948bb4ef6b52f15bed16e045a53d1，私2026-12-08T03:19:44Z已读6d570efc111ffa731f55b99924334c459b8305ac；根/题/私根三README原blob无变，root已读实际回执与空差异。


## 2026-12-08 全部局部类型与真正Smith点数
**R2118补充：全部原局部类型、两Smith因子与固定潜好导子的CM余支**（已证明）：[完整证明§§9–10](results/R2118-one-lower-elliptic-curve-for-the-original-finite-representations.md)。原像只需包含于非裂正规化子；实际旋转阶≥(p+1)/3。CDT整R=T与Savitt corrected6.23–6.24付非二扭好p的真tame类型，统一N_pg包含其p²。单一积分伴随在每原pole满足$\prod p^{b_p+d_{p,q}(b_p)}\mid q+1-\epsilon_qa_q(A)$，其中$d=\min(b,v_p(q-1),v_p t)$、裂K_p时≥min(b,h_p)。更强全部原m_p无损满足$\prod p^{m_p+d_{p,q}(m_p)}\mid\prod_{f\ {\rm exact}\ N_{\rm pg}}(q+1-\epsilon_qa_q(f))$，无C除数。固定N_pg|N_*，除一有效有限素集外，同一真CM伴随实现所有完整p^{m_p}、同一K且m_p=h_p；有限素集所见原j仅有限（无效）。变化N_*和存活CM比较素仍未绝对有界。
Astra-serre-272e3495-20261206：根逐差核c1284eb1 §§1–8范围修正及全文§§9–10；CDT §§1.2–1.3/5.1/5.4、Savitt corrected6.23–6.24原文独核。全coker用有限自由O格、同一有限点和非零det；固定N有效素集改用已核R1838+von Känel显式高度。03:27 native仍unavailable；03:36首试c8787a4900c7266538a0e54a320888b49720cecf遇GitHub UNKNOWN未落main，旧formal/H逐字确认，立即actual双pull重建；小文本App不force；UR和Gaussian源继续根核。
实际pull回执：run47948654207/job147189970749 actual git pull --rebase：公2026-12-08T03:43:13Z已读c5b389b3d2c1654784f75d350e30890c0298436e，私2026-12-08T03:43:21Z已读28eeae3ae25ab2e1283687e4f7f80d5acc94ab69；根/题/私根三README原blob无变，root已读实际回执与空差异。


## 2026-12-08 两正接触与整个原乘积的单次损失
**R2118补充：两种真实正接触与全部原深度的单一观察损失**（已证明）：[完整证明](results/R2118-the-two-positive-contact-supports-and-one-observed-Hecke-loss.md)。令 $U=\prod_{q\ge5,\ v_qJ>0,\ 3\nmid v_qJ}q$、$R=\prod_{q\ge5,\ v_q(J-1728)>0,\ 2\nmid v_q(J-1728)}q$。若两者皆>1，对全部原异常 $p>37$（含 $p\mid UR$、全部K及任意极点）有有效 $\log\prod p^{h_p}\ll_\epsilon(UR)^{2+\epsilon}$。同一归一化曲线的真实好/乘性迹给单个非零 $C_{E_0,L}$，$\log C\ll\dim S_2(\Gamma_0(L))\log(2L)$、$L=2^83^5(UR)^2$，整个乘积只付一次。两真实3/4阶惯性强制同一积分伴随非CM；全部残余局部型及原周期格付其剩余深度。整J直接有效有界且允许U或R为1；非整的一接触CM余支及任大UR仍留。
Astra-serre-272e3495-20261206：根全文核211f4c56及R1838、von Känel刊本命题6.1；三探针唯一性、每轨两非零整数与全部局部型的同一A已付，包含p|UR的所有深度。open/H逐字归档，不撤任何旧量词；原生03:47仍不可用，小文本App。下一审全K固定辅助素、两真实sf块及matched generic rank，绝对完成仍未达。
实际pull回执：run47948654207/job147191787380 actual git pull --rebase：公2026-12-08T03:47:29Z已读e7f0a6a66980b87b11c327835481f3f18defbe44，私2026-12-08T03:47:37Z已读dd3a8d03b4b3a00aa6e24c8348989bc27924115c；根/题/私根三README原blob无变，root已读实际回执与空差异。


## 2026-12-08 固定辅助素与全部K的原深度乘积
**R2118补充：一个固定辅助素与全部原Cartan深度**（已证明）：[完整证明](results/R2118-one-fixed-auxiliary-prime-and-all-original-Cartan-depths.md)。固定已精确认证的 $\ell_0=32977401073$，令 $T_{\ell_0}=\prod_{v_qJ<0,\ \ell_0\nmid v_qJ}q$、U/R为两真实正接触。对所有非CM原E、所有K和全部p>37深度，有有效绝对 $P(E)=\prod p^{h_p}\ll(6URT_{\ell_0})^C$。辅助扭点场的固定次数与TZ真有理素界、全符号平均及同类积界付唯一自扭域；没有二次合成域次数、原p数量或深pole的代价。若全极点阶为这固定素的倍数，得 $P(E)\ll(6UR)^C$，允许任一接触为空。T含实际原浅pole，仍可任大；未给绝对Serre界。
Astra-serre-272e3495-20261206：根全文审ce4707b4，直接核TZ刊本Th1.1及原定义、重读同类正式全部24750字；辅助ell精确试除证书已执行，所有p同一G平均、原pole真整数迹、r≠p及自扭类数门全付。根补显式绝对指数3472n0²+168；private QUEUE03:55仍本会话进行中；03:59 native探测仍unavailable。下一审真实半点sf块与CM有限角色，不把支撑界冒充绝对界。
实际pull回执：run47948654207/job147194779826 actual git pull --rebase：公2026-12-08T03:54:47Z已读15bc6045585aa6f269f424a8e51697adf489bde8，私2026-12-08T04:00:20Z已读24e56332f05e9463f03df6b10914bdd46b2c2180；根/题/私根三README原blob无变，root已读实际回执与空差异。


## 2026-12-08 同一射线主理想与类数一全深度
**R2118补充：同一个射线主理想与类数一的全部原深度**（已证明）：[完整证明](results/R2118-one-ray-ideal-for-all-depths-in-each-class-number-one-field.md)。类数一 $K\ne M$ 且U>1时 $P_K\ll_\epsilon U^{8+\epsilon}$；K=M且R>1时 $P_M\ll_\epsilon R^{6+\epsilon}$，均全h、全p（含p在支撑上）、无分母项。若U,R>1，单个原素有有效 $p^{h_p}\ll_\epsilon\max\{U^{8+\epsilon},R^{24}\log^{144}(2R)\}$，增强 $p^{k_p}$ 将U指数换16；整个乘积仅 $\log P(E)\ll\log(2U)+2^{\omega(R)}\log(2R)$。同一CRT生成元在真活动处检测每个原有限角色，惰载体平凡、split整数比较器非零，完整深度只付一次。U=1的非M类数一、R=1的M及任大支撑仍留。
Astra-serre-272e3495-20261206：根全文审51ac96dc/blob1e849ce9，读R294实际证明和全深度主理想全球段，显式补contained范围；q0=p同向与惰carrier=p、同一个整数比较器全深度/非零及有效CRT大小全付。单素清楚区分联合域数代价，增强k用既有同类式与h的平方。继续空接触及任大真实正支撑，绝对量词未达。
实际pull回执：run47948654207/job147198585976 actual git pull --rebase：公2026-12-08T04:03:57Z已读1192e2f701bdcb5f046a89989b45e4ef1c66e2e1，私2026-12-08T04:04:03Z已读29733cb735f3f8ecc027c23c8c1fb66df4c3555a；根/题/私根三README原blob无变，root已读实际回执与空差异。


## 2026-12-08 两真实sf块与固定五同源
**R2117补充：两个真实极点块的四次方界与固定五同源**（已证明）：[完整证明](results/R2117-the-two-squarefree-pole-factors-and-the-fixed-five-isogeny.md)。原共M双平方的任一有理half给真实order-labelled互素 $XY=b$，各 $\operatorname{sf}(X),\operatorname{sf}(Y)\gg_\epsilon p^{4-\epsilon}$，故sf(b)≳p^(8−ε)；常数可无效。所有p>37的同一Frey模p系统严格为 $E_*^{((z/3))}$，$E_*:y^2=x^3+4x^2+6x$，768完整谱、显式5核和mod4标架已付。模16角色在Q√−2/Q√6的双卷积与真坏pole质量给各块界；3|N时sf(b)≳p^(16−ε)、max(a,b)≳p^(72−ε)。这些是同一原half必要条件，未强制所有原输入有half；任大两块与其余指标仍留。
Astra-serre-272e3495-20261206：根全文核6a983240与2a2aa0a8、固定768整数证书独跑两次，八模型导子/5核、marked mod4、mod16、两二次域短和及原三进分母均在正式页补全。GitHub 04:12/04:20重拉受403限流，04:29 native仍unavailable，完整待提交稿缓存后统一退避；新d82后半加强未混入本次，继续原未付支。
实际pull回执：run47948654207/job147210137172 actual git pull --rebase：公2026-12-08T04:30:46Z已读b255eb9b57bc74eb964b7d4c5437b41fb247f518，私2026-12-08T04:30:51Z已读763fa2075b70cbd5536b23a69afe87dff00379f6；根/题/私根三README原blob无变，root已读实际回执与空差异。


## 2026-12-08 原共同幂后的指定靶几何零秩
**R2119补充：原共同幂替换后指定反向Mordell靶的几何零秩**（已证明）：[完整证明](results/R2119-zero-geometric-rank-after-the-original-common-power-substitution.md)。对原matched支的两靶 $A_{(2uv(u\pm v))^2}$、实际 $u/v=x^{p^h}$ 及所有p>37/h≥1，严格有 $\operatorname{rank}A_{(2x^{p^h}(x^{p^h}\pm1))^2}(\overline{\mathbf Q}(x))=0$。各新Jac因子在Qζ_(3p^j)上秩一，若含j0因子则整个等型、中心强制单一μ3本征值；实际两本征维数皆正矛盾。底层的本征号相反，常值仅3挠。不给特殊Q纤维秩界，实际正秩/增秩余支仍在。
Astra-serre-272e3495-20261206：根全文核70eeb50d/blobad53e594，正确母页与完整公式独立成页；CM中心、实际μ3号、两新本征维数正性及固定点常值均付。前条sf两块正式6b314bd7926f6c7ebde9be8e1634800e9f5f2b36已推，GitHub04:30恢复；继续原Q纤维跳秩及全部一般E量词。
实际pull回执：run47948654207/job147210570068 actual git pull --rebase：公2026-12-08T04:31:46Z已读62d74a3b001cc96210c5ca2d700be61e10a1a3b5，私2026-12-08T04:31:54Z已读8755631087437c1c989946b4d95ec93087a175ee；根/题/私根三README原blob无变，root已读实际回执与空差异。


## 2026-12-08 一个小奇三轮换支付全部Gaussian层
**R2118补充：同一小奇三轮换与全部Gaussian深度**（已证明）：[完整证明](results/R2118-a-small-odd-three-cycle-and-all-Gaussian-depths.md)。U=1时原二挠域为S3、真实反三次射线导子整除2；小理想给split奇素r≤16D，同一真奇迹支付全 $P_I\le65536D^2$，有效且不限分母。若原二挠号域为九个虚二次类数一域之一，U=1下全部Gaussian p>37直接排除。U>1改用P_I≪εU^(8+ε)；D>652时全K原乘积≪ε D²(Dlog⁶(2D))²⁴·(D²或U^(8+ε))。变D/U及小D的其余CM分支仍留。
Astra-serre-272e3495-20261206：根全文核04c5c2ed/blob056991dd、R1332四节和nonGaussian正式全部13153字；实二次ray类无需窄号、实际好模型真奇迹、r=p排除及九域短迹差全部付。matched几何零秩已推822d3d2f06c4159265a477849a9b303d860d6342；继续任意原J的真正同CM余项及6外半稳定全族。
实际pull回执：run47948654207/job147212461742 actual git pull --rebase：公2026-12-08T04:36:16Z已读d330944bc3f45c288660a5de64d2f544391a2e97，私2026-12-08T04:36:22Z已读602531917e71a84c8d529d3761d06bae6a699ec3；根/题/私根三README原blob无变，root已读实际回执与空差异。


## 2026-12-08 同一CM曲线的二挠与全部Cartan深度
**R2118补充：除同一CM曲线的二挠与全Cartan层同时比较外的全部深度**（已证明）：[完整证明](results/R2118-detecting-all-depths-except-simultaneous-two-and-Cartan-congruences-to-CM.md)。对所有非CM原E，除满足同一 $A_p$ 上 $E[2p^{h_p}]\simeq A_p[2p^{h_p}]$ 且 $K_p=k$ 为虚二次类数一域的原素以外，其余全部深度乘积有效 $\ll(6DU)^C$；整J不删任何素。余项仅M、R=1及由原E[2]确定的两个立方类，或d=11,19,43,67,163、U=1、R=d的固定CM二挠，均原极点阶全偶。一次共同二扭后各原E至多绝对多个CM参考，五域为绝对有限表。K≠k部分是既有R2094，不重计；同一CM任大p与任大D/U仍留。
Astra-serre-272e3495-20261206：全文源a30892b6/blob40bfb3db和原R2094贡献已根核；实际p处有限因子、同一参考、共同二扭及Cardano两类均付。压缩后缓存丢失由不可变源恢复；04:52原生仍不可用，GitHub正常。继续真实同CM余族及已审全层消费者。
实际pull回执：run47948654207/job147220946573 actual git pull --rebase：公2026-12-08T04:56:48Z已读609c36dab454530d94a32173fff75e8ef71b540b，私2026-12-08T04:56:55Z已读055e508a49976318c45b5949c4de2e1fb0a25253；根/题/私根三README原blob无变，root已核实际回执与空差异。


## 2026-12-08 原Frey三真迹选择同一CM的全部深度
**R2118补充：原primitive Frey曲线的三个真迹与全部深度**（已证明）：[完整证明](results/R2118-three-original-traces-and-every-primitive-Frey-depth.md)。对互素a,b、D=a²+b³≠0且(D,6)=1的原E:y²=x³+3bx−2a，每个异常p>37由原5/7/13三真迹唯一选择同一八CM系统之一，所有p同时 $h_p=m_p$、$E[p^{m_p}]\simeq A[p^{m_p}]$；无辅助坏素，|D|=1直接无异常。原全部split pole有M²整除同一参考点数，inert pole有M|q+1。固定三残余空间仅728/193536通过，好约化空间179/180强制全部p>37满；八存活类及一般E仍留。
Astra-serre-272e3495-20261206：完整源f81d0ef1/blob9257fd34、FNS原Lemma2.3及其证明已核；固定系数和20惰素迹、八CM向量、728残余类代码根执行通过。正式说明仅用无条件Lemma2.3、完整局部化谱后R=O及原Tate线，不误用后文条件定理。继续972/classgroup、6外半稳定及真实共幂D。
实际pull回执：run47948654207/job147221568944 actual git pull --rebase：公2026-12-08T04:58:23Z已读6252b0d84dc95cbd84dccffb72545fae4c2c99e3，私2026-12-08T04:58:29Z已读0f3f40a96915d6099a365df6cd47ad79eee08656；根/题/私根三README原blob无变，root已核实际回执与空差异。


## 2026-12-08 原half共同完全幂D的全层比较及两sf块
**R2117补充：原half的真实共同完全幂指数**（已证明）：[完整证明](results/R2117-the-full-common-perfect-power-exponent-of-an-original-half.md)。令m=gcd_{q|b}v_qb、D为pm的去2/3/5部分，同一原Frey严格 $E[D]\simeq E_*^{(e)}[D]$ 且(D,b)=1；各q|b的原带号点数被2D整除，故q≥(√(2D)−1)²。另一端q|a有同一B的真迹差被4D整除，含q|D。各sf(X),sf(Y)≫εD^(4−ε)，sf(b)≫εD^(8−ε)，允许固定原p而m变大，常数可无效。完整ℓ^s下降、九小ℓ不可约、q|D单位根及坏pole质量已付；half未强制与任大两块仍留。
Astra-serre-272e3495-20261206：完整源0db59b5d/blob5158b8b9及原另一端B局部比值已根核，附已执行九小ℓ不可约证书。DY Theorem2允许自身乘性ℓ，比较后才证(D,b)=1；模D单位根、模4符号及坏pole区间质量全部付。继续任大真实块、原未强制half与一般E量词。
实际pull回执：run47948654207/job147221997013 actual git pull --rebase：公2026-12-08T04:59:29Z已读75da58eb753a2fa904eaa10a91627509c9b599e2，私2026-12-08T05:05:24Z已读c6b5699bb2a2018aa9caf6873cde0a29cdcc868e；根/题/私根三README原blob无变，root已核实际回执与空差异。


## 2026-12-08 原972全层与实际CM投影域anti-Cartan类群
**R2118补充：原972潜好导子的全层比较及CM投影域类群**（已证明）：[完整证明](results/R2118-the-original-level-972-comparison-and-its-projective-class-group.md)。若同一原二扭去掉实际乘性pole后导子|972，全部异常p>37的同一九M-CM之一满足E₀[p^m]≅A[p^m]且h=m，无辅助坏素；两个真迹唯一选A，整端点直接排。对这九M曲线及288a1的每个惰p>37，实际投影域F的anti-Cartan分量严格Hom_G(Cl(F)/p,V)=Hom_G(Cl(F)[p],V)=0。原局部ray映射仅需杀普通units且扩张唯一；未声称别的类群分量或真实elliptic lift自动消失。
Astra-serre-272e3495-20261206：根核完整源16b7db36及35轨旧GP证书，九CM真迹另执行；实际小素惯性和v3N≤5原文已读。类群p-kernel/cokernel用半单性，唯一p素局部类为零才进flat tangent；ray仅杀ordinary units且唯一，不自动生成elliptic lift。继续square、五域2^b及6外半稳全层。
实际pull回执：run47995037155/job147238952925 actual git pull --rebase：公2026-12-08T05:38:46Z已读6eb99f6f2c3f784b36b926562ec1d566d0b26a05，私2026-12-08T05:38:53Z已读d39b19e9c5b0d660060ce0b429e0228029a0b555；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2117-no-square-endpoint-at-any-original-half-index.md完整证明及五表同步。
**R2117补充：所有原half指标的平方端点排除**（已证明）：[完整证明](results/R2117-no-square-endpoint-at-any-original-half-index.md)。原共M双平方支中，若b是平方，则P₋没有Q-half；若a是平方，则P₊没有Q-half，全部p>37、全部指标和大小。j=1所需C:y²=x⁵−48x的全部Q点严格为∞、(0,0)、(−2,±8)：Jędrzejak定理给秩≤1，显式Q同源、完整模5/7群及模49切向量给四圆盘各一点；j=5用Bruin已发表Prop5的x⁵−3888x点表。原两块X,Y>1使t=1矛盾；非平方端点及未强制half仍留。
核验：根已逐字审核原始两类四次幂方程、Q同源、完整Mumford群与模49切向量；Jędrzejak与Bruin原始定理已核，所有原指标量词已核。
实际pull回执：run47995037155/job147245219575 actual git pull --rebase：公2026-12-08T05:53:32Z已读27cb352bff0648fd693fe7e0b7f7657c61527ad4，私2026-12-08T05:53:39Z已读914fd384c9a261c054430bca6fdddd9f12cbe49a；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2118-dyadic-lifts-and-odd-class-numbers-for-the-five-CM-fields.md完整证明及五表同步。
**R2118补充：五个同CM域的全部二次幂层与奇类数**（已证明）：[完整证明](results/R2118-dyadic-lifts-and-odd-class-numbers-for-the-five-CM-fields.md)。对d=11,19,43,67,163的原同一E[2P]≅A[2P]余支，若每个真极点阶被2^b整除，则同一E[2^bP]≅A[2^bP]。固定S₃二挠分裂域W的普通类数为奇数；原2处有完整晶体格比较，逐层首差在M₂中为边界。Rouse–Zureick-Brown的Xns⁺(16)两非CM点pole阶16排b≥4（含整J），故剩余最浅v₂仅1/2/3。五个CM模型、三次域整基和全Minkowski范围的范数已精确认证；M支与一般大D/U仍留。
核验：根逐字读原五域源，整基、Minkowski全部小素范数、Chevalley单位指数、2处晶体格和逐层首差均独立核；16层原始点表已核。
实际pull回执：run47995037155/job147247261229 actual git pull --rebase：公2026-12-08T05:58:24Z已读04de28840e4bcd82c4d6e3c3c5ec880177f53acb，私2026-12-08T05:58:28Z已读09b52a8725f8638d894968ba473b7520dbbc8f42；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2118-one-CM-curve-at-every-pole-depth-outside-two-and-three.md完整证明及五表同步。
已证U=R=1的原全族（一次二扭在6外半稳定）每个真p>37满足h_p=min_q v_p(−v_qJ)，并由同一14类有理CM曲线实现全部M0；5/7/11真迹锁定I/M/−2且有限j余类仅29/385；完整256/2304谱与9/62数域核验给平方分母同2M0于M、立方同3M0于I，六次幂分母全排。任意极点支撑/高度/深度均允许，未推广到任意U/R。
核验：根完整审原25350字符及新增256/2304全部谱、5/7/11真迹、9 cubic/62 quartic符号；JR1999§1.2与2014分类原页直接核验，明确既有GP证书而不声称新执行。
实际pull回执：run47995037155/job147247261229 actual git pull --rebase：公2026-12-08T05:58:24Z已读04de28840e4bcd82c4d6e3c3c5ec880177f53acb，私2026-12-08T05:58:28Z已读09b52a8725f8638d894968ba473b7520dbbc8f42；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2118-the-full-two-and-three-power-comparisons-at-original-poles.md完整证明及五表同步。
已证6外半稳定原族的同一CM比较升至N=M0·2^b2·3^b3，b2/b3为全体真实极点阶的最小赋值；完整8四次域/116新六次域和原小Frob整数迹逐层杀首次差。M二进b2≤3、I三进b3≤2，原分母16或27次幂全排p>37。原split pole π≡真实Tate号 modN且q≥(N−1)^2，inert pole N|q+1。尚未排任意分母/任意U,R。
核验：根完整审全两三幂首差证明；从Jones–Roberts原始116项系数独立执行精确V8筛选和7/11分解证书，primary §3.4/Proposition3.1完整性与16/27排除原文已核。
实际pull回执：run47995037155/job147247261229 actual git pull --rebase：公2026-12-08T05:58:24Z已读04de28840e4bcd82c4d6e3c3c5ec880177f53acb，私2026-12-08T05:58:28Z已读09b52a8725f8638d894968ba473b7520dbbc8f42；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2118-four-small-division-levels-bound-all-original-Cartan-depths.md完整证明及五表同步。
已证任意非CM原E/Q的全部p>37深度积P，对m=13/16/17/27各有有效P≪(6URT_m)^(13888|PGL₂(Z/m)|)，T_m仅计m不整除极点阶之真pole；四者取最小仍保全部原K和p|UR。完整局部环迹零判别、统一1/8见证比例与投影场Chebotarev给新消费者；若任一级整除全部pole阶，则P仅被6UR有效多项式界。任大UR或四个浅pole支撑仍未排。
核验：根15370字符源全文与旧fixedaux15889字符全文均核；13/17/27有理点排除及TZ原Th1.1直接核，局部环非零迹比例1/8、投影域导子及四个指数完全独立审。
实际pull回执：run47995037155/job147251178507 actual git pull --rebase：公2026-12-08T06:07:20Z已读ef0ad7b7e6fcb3d879cfe31985e66d8cdc76ab20，私2026-12-08T06:12:13Z已读f42e707981993ea365424953664738fe0171a6d6；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2117-odd-valuations-at-all-divisors-of-an-original-half-index.md完整证明及五表同步。
已证原half的每个d|N、d≠1,3，固定点dG的真实分母B_d*必有奇估值，精确vq(B_d*)=p·vq(b)−vq(N/d)。对每个r≥5|N有唯一order-r型见证q>r；偶端点估值者形成严格上升路径，终点为互异的b奇估值素。因此#odd(b)≥#(R\I)，含与N/b任意共同素和全部除数；没有给任大支撑或原half存在性的上界。
核验：根回读完整6689字符源42e4e1及独立核全部除数、formal group精确估值和见证路径；另补模16严格因子方向，两个完整genus2点表已在square正式证明。
实际pull回执：run47995037155/job147251178507 actual git pull --rebase：公2026-12-08T06:07:20Z已读ef0ad7b7e6fcb3d879cfe31985e66d8cdc76ab20，私2026-12-08T06:12:13Z已读f42e707981993ea365424953664738fe0171a6d6；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2117-fibonacci-many-twists-at-the-original-half-divisors.md完整证明及五表同步。
已证原half指标N的每条独立除数选择给固定J=Jac(y²=x⁵−48x)的显式二次扭非挠点，Kummer像恒−2且自由部分模2非零。真实order标记图为上升路径，令m=# {r≥5:r|N}、ν=1_{3|N}，指定实多二次L中rank J(L)≥(1+ν)F_{m+2}，再添√2至少翻倍；(N,b)=1时换2^m。L只由b中奇估值或同时整除N的实际素和所需3生成。没有统一rank上界，不消去任大支撑或half存在性。
核验：根8364字符源全文核：j_d的真实3进赋值、U_d带h因子、Kummer像−2/−3、marker图独立集、L精确支持和√2的RM倍增均独立审，未声称变L统一上界。
实际pull回执：run47995037155/job147251178507 actual git pull --rebase：公2026-12-08T06:07:20Z已读ef0ad7b7e6fcb3d879cfe31985e66d8cdc76ab20，私2026-12-08T06:12:13Z已读f42e707981993ea365424953664738fe0171a6d6；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2118-fourth-power-growth-of-the-shallowest-dyadic-pole-support.md完整证明及五表同步。
已证五个w₂域U=1及6外半稳且平方分母的全部原族，T=∏_{v₂(−v_qJ)=min v₂}q有有效T≫εP(E)^(4−ε)，保全部异常p^h及任意深pole支撑。整组CM合并、低2^b真格、sl₂(F₂)三nilpotent标量首差使λ_Q恰在T分歧；三轮换原良好整数迹和固定虚二次格短和给界，非实六次L(1)有效，未用Siegel。Shapiro小导子Norm T另有精确说明，但不武断提高指数；任大T仍未消去。
核验：根22716字符源全文与global独立审均付：整组P_A、有限环trace/内共轭、三nilpotent真实λ、全T²导子、所有短和范围、period尾及有效非实L1逐项核；source4e33按精确ref全同。
实际pull回执：run47995037155/job147251178507 actual git pull --rebase：公2026-12-08T06:07:20Z已读ef0ad7b7e6fcb3d879cfe31985e66d8cdc76ab20，私2026-12-08T06:12:13Z已读f42e707981993ea365424953664738fe0171a6d6；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2118-a-strict-power-improvement-for-the-first-discrepant-pole-layer.md完整证明及五表同步。
已证固定六域浅二进首差的两原余族可加强为有效T≫P(E)^(4+c)，某绝对c>0。按有理norm的非负Euler系数与精确二号扭、唯一大坏素分解、逐素幂1/3比较给Vinogradov严格增益；primitive非实三/六次字符用Hadamard及3+4cos+cos2排近实零，保同一residue且常数不随后选epsilon恶化。变U和Gaussian段明确为待付输入的条件传递。任大真实T仍未给上界。
核验：根17148字符源码全文核；TZ刊本Lemma2.1原页直接读，primitive六/三次zero-free、零核逐项比较、按rational norm非负系数/唯一大坏素、θ先于ε的统一常数均独立核。
实际pull回执：run47995037155/job147251178507 actual git pull --rebase：公2026-12-08T06:07:20Z已读ef0ad7b7e6fcb3d879cfe31985e66d8cdc76ab20，私2026-12-08T06:12:13Z已读f42e707981993ea365424953664738fe0171a6d6；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2117-a-fixed-field-for-both-exact-halving-classes.md完整证明及五表同步。
已证固定有限Galois域M（只在2/3分歧）同时承载全部原divisor genus2 twists的完整二下降：P_d与P_d+T的全向量分别(1,y_d,y_d,y_d,y_d)和(1,x_d,x_d,x_d,x_d)，任半点域精确M√sf(y_d)、M√sf(x_d)。真pole平方类在固定H¹(M,J[2])/Sel₂(J/M)中单射保留，span秩等于真实x_d/y_d估值矩阵rank且≥# {r≥5:r|N}。固定Selmer无法自动吸收变化twist点；没有任大支撑或原half存在性上界。
核验：根7334字符全文核；Schaefer corrected1998 §2.2 Prop2.2/Th2.3原文及证明直接读，五根奇数分裂确保H1真单射，任半点同核与好约化局部未歧条件完整独立核。
实际pull回执：run47995037155/job147251178507 actual git pull --rebase：公2026-12-08T06:07:20Z已读ef0ad7b7e6fcb3d879cfe31985e66d8cdc76ab20，私2026-12-08T06:12:13Z已读f42e707981993ea365424953664738fe0171a6d6；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2118-all-original-depths-and-the-first-dyadic-pole-stratum.md完整证明及五表同步。
已证任意非CM原E/Q全部异常深度积有效P(E)≤C₀(6DU)^C₁ T^(1/(4+c))，c>0绝对；非整平方分母时T只取最浅v₂极点层，否则T=1，所有深pole不计。整组CM合并、真实低2^b格、m₀=cU的多项式均匀短和与同一residue严格Vinogradov给全量词；θ→δ→α→A依次固定，大T用严格界、小T用粗Chebotarev吸收入6DU，含p|U。D/U/T仍任大，未给绝对Serre界。
核验：根14371字符及旧sameCM§4完整接口全读；严格823cc§3的θ先选、δ=θ/24、m₀≤T^α与logU/(θlogX)条件独立核，原作者再次逐字独审确认无循环或群数损失。
实际pull回执：run47995037155/job147251178507 actual git pull --rebase：公2026-12-08T06:07:20Z已读ef0ad7b7e6fcb3d879cfe31985e66d8cdc76ab20，私2026-12-08T06:12:13Z已读f42e707981993ea365424953664738fe0171a6d6；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2117-quartic-square-classes-and-reciprocity-at-the-original-poles.md完整证明及五表同步。
原负平方half的真实两块在Q(⁴√3)中满足显式squareclass与全部pole的F₂线性系统；固定且只在6歧化的M₀中全分裂、各估值奇数时，实际Legendre图若spanning-tree数奇则两块只能恒定，排除X,Y>1的half。任意有限图与额外固定分裂条件可兼容，但不构造异常曲线。恒等式可施各原指数因子，非恒定分割须另验两块>1。完整模8及两个实际素例证书均已执行。
核验：全文源741eb1da/blob51611149及全部12701字符已读；根独立核class number 1、四unit squareclasses、线性式及Chebotarev disjointness，实际执行完整JS得到64×4、union256、128 residue cases和四exact orders；无新原p扫描、无未付非恒定因子假设。
实际pull回执：run47995037155/job147251178507 actual git pull --rebase：公2026-12-08T06:07:20Z已读ef0ad7b7e6fcb3d879cfe31985e66d8cdc76ab20，私2026-12-08T06:12:13Z已读f42e707981993ea365424953664738fe0171a6d6；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2117-the-shared-unit-exponent-at-the-original-prime-and-tested-poles.md完整证明及五表同步。
原half的同一Q(√6)单位指数m在原p处满足精确深度同余；若p^l|m（l≤h），正Lehmer恒等式把真实X分成至少l+1个互素非平凡因子并给出1,p,…,p^l精确norm-one阶，且必(3/p)=1、w₆(p)≥h+1。故p≡5 mod12、ω(X)=1或w₆(p)<h+1时每个真实X-pole均为固定单位u₆的完整p^h幂剩余。补齐两norm identity的class/unit证明；仅执行单p41证书，没有扩大原p扫描。
核验：750c18ad/blobd3ac4f9a全部14158字符根已读；核心p-adic、Lehmer各项正性、互素perfect powers与exact-order filtration独立核，单p41 bigint证书实得(1,1312) mod1681；opposite density段未作为本正式条目的输入。
实际pull回执：run47995037155/job147251178507 actual git pull --rebase：公2026-12-08T06:07:20Z已读ef0ad7b7e6fcb3d879cfe31985e66d8cdc76ab20，私2026-12-08T06:12:13Z已读f42e707981993ea365424953664738fe0171a6d6；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2119-ordinary-class-quotients-at-the-largest-original-pole.md完整证明及五表同步。
对任非整J原异常p，真实判别式点R=(c4,c6)在每个pole q的q^n层全处未歧，并可把primitive部分降到每个j≤n−v_q(m)，得到普通Cl(M(B_{−1728Δ}[q^j]))满射完整双维q^j模。Ingram–Silverman整j异常指标个数界给最大pole Q的v_Q(m)≤Z0+1，故p≥6Z0+13时首层即有双维Q类；同时保留所有pole的真m与height乘积下界。普通Kummer机制标注既有文献；明确深单pole的一般J也有该商，尚须真正消费原异常表示。
核验：f2e0a15b/blob80a93eaa全14020字符已读；根核local formal/trace、CM惯性/Sah、每层ordinary未歧、torsion correction和最大pole EDS推理；亲读Ingram刊本p610 Th3与p612 Z定义，核joint Springer来源及Dainobu一般机制；没有把cardinality当max-index或把可变class下界当矛盾。
实际pull回执：run47995037155/job147251178507 actual git pull --rebase：公2026-12-08T06:07:20Z已读ef0ad7b7e6fcb3d879cfe31985e66d8cdc76ab20，私2026-12-08T06:12:13Z已读f42e707981993ea365424953664738fe0171a6d6；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2118-a-fixed-rank-one-curve-for-all-eisenstein-eighth-order-comparisons.md完整证明及五表同步。
任意六次扭A_c的真实E[8]比较统一到固定rank1曲线V²=U³−36U；全四Weil乘子已处理，5/7分量Q₃无点，1/3由有理3同源合并。给出精确J函数及实际s(B)=m/n，所有q≥5 pole阶恰8v_q(m²−3n²)，故范数为±2^i3^j z^{P_A}。level4首次scalar字符精确为F=a²−40ab−32b²，并补真全P共同好化trace证明，真实q≡7 mod24|a须q≥P_A²/16。根发现并修复radical符号后才正式；rank1与范数条件尚不界P。
核验：原全文12723及修复2147869d/blobeb64f8d0的完整差异已读；primary Chen Th1.1/1.2、§3/Cor3.4、Appendix直接核；独立2-isogeny下降给rank1、全部边界与精确pole估值核，整数多项式判别式证书实跑通过；补共同好化与两种mod2 Frobenius的scalar trace自足证明。
实际pull回执：run47995037155/job147251178507 actual git pull --rebase：公2026-12-08T06:07:20Z已读ef0ad7b7e6fcb3d879cfe31985e66d8cdc76ab20，私2026-12-08T06:12:13Z已读f42e707981993ea365424953664738fe0171a6d6；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2119-independent-relative-seven-class-characters-of-the-original-cubic-twists.md完整证明及五表同步。
在原BΔ好7且W=+1、各真实异常p_i≡1 mod9并过既定分母阈值的行，两个指定cubic靶各产生两条相异普通7-class字符。L=M(BΔ[7],∛p₁,…,∛p_t)有Gal=C6²×C3^t，rk₇ Cl(L)≥2+4t、相对norm核≥4t，允许p_i|Δ且不要求同一Cartan标签。完整付清两7惯性、Kummer交集、transfer及不假Sha有限的ordinary7 parity；可变field的class上界仍未付。
核验：bf799151/blob20fa10f8全部5931字符及既有R2119补充7848字符根读；DMM原文Th3.3与定义、Nekovář ThA亲读，published metadata已核；逐条核C6²惯性、C3^t交集、不同Teichmüller字符与norm核，positive sign/真实双靶/原threshold未放松。
实际pull回执：run47995037155/job147274418783 actual git pull --rebase：公2026-12-08T06:58:41Z已读3d05521d2d72aa8f0bfa7cea8270ff995ad55449，私2026-12-08T06:58:50Z已读531ad70590b22e2887d2ec59a0509e93dc3851af；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2117-exact-opposite-pole-valuations-and-simultaneous-power-residues.md完整证明及五表同步。
原half另一端每个真实q的(9U−V)(U−9V)具有恰P v_q(a)阶且唯一分块；强制3为4P次剩余，并在真实split normalizer层P联同原Tate关系迫2为P次剩余。完整Kummer/SL₂子直积证明给与两固定全P模同时全分裂的旧条件下精确相对密度1/P；非零p层radical类的一枚真实prime即可排双half。精确估值与群论根核，不重跑四个有限prime最小值，不构造异常曲线。
核验：265e464e/blob13c37c93全部16224字符、原chord11654字符根已读；精确多项式恒等式及(5+3s)norm−2实核，root实际点数得F5=−2,B13=4；全层Cartan/Kummer/子直积过滤独立核；4个原p最小值计算未作为正式输入或重扫。
实际pull回执：run47995037155/job147277728042 actual git pull --rebase：公2026-12-08T07:05:53Z已读d0b0432fde4bcac1392049321a74c7a06d296086，私2026-12-08T07:10:31Z已读91fda02b54f7ece1541ac4e2574e710020807f17；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2117-full-local-frey-torsion-at-the-original-prime-two-and-both-endpoints.md完整证明及五表同步。
原half的两Frey与固定F在原p上真symplectic比较至p^h（真实signed层P时至p^(2h−1)），2处用共同好模型给所有奇ℓ完整Tate模；3处倍率j、2处可用倍率1/5均明确。tested端的完整P-Tate类与split标量判据逐项算出；opposite端恰n=P v_q(a)深度给所有ℓ≠q的完整Tate比较及q^(n−1)层，split端统一为2-twist并得到含q|D的4D带号迹同余。独立补齐显式5同源的整数多项式证书，不把有限q层称无限层。
核验：源eca105446ed53feac86d054833be7a677baaf02d blob3f1247fefe54751eb40b0f34fe9229be6c9cbad2全文15614字；root独立核good-model O_Cp/p修正、dyadic共同坐标积分性及所有twist，显式5同源精确多项式逐系数执行。opposite依73a24fb4，D层依既有正式全共同幂定理。
实际pull回执：run47995037155/job147277728042 actual git pull --rebase：公2026-12-08T07:05:53Z已读d0b0432fde4bcac1392049321a74c7a06d296086，私2026-12-08T07:10:31Z已读91fda02b54f7ece1541ac4e2574e710020807f17；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2118-two-fixed-translated-divisibility-sequences-for-the-original-eighth-level-poles.md完整证明及五表同步。
真Chen8分支的所有原pole由固定K=Q(√2,√3)上D:Y²=x(x²+36x+36)的两点H_T=C+T产生，I=|4k−1|且Norm B_I=|m²−3n²|_(6)′、e_q=8v_𝔮B_I，每q恰一degree-one prime。G的primitive完整基底以显式height界和六点枚举自足证明；迫(I,35)=1、9∤I，T=O另3∤I。每小除数d≤c√(PlogP)若非固定Siegel例外，即某实际q的q^floor(P/2)|I；固定k参数的大P上密度O(1/logP)，仍保留大指数两种余项。
核验：源007a031a/aec9a66b全文15830字；root独立执行精确多二次域群法、C与所有norm、六索引表及素性分解、全H<190枚举、norm多项式逐系数。Chen8正式输入3d05521d；Siegel仅给固定两表，不把density当逐点排除。
实际pull回执：run47995037155/job147283292843 actual git pull --rebase：公2026-12-08T07:17:42Z已读a2175c3b0d66879f68cb9239f429959ec8ddd1f4，私2026-12-08T07:17:47Z已读a08d9786c67ca67b03b25b4546ead2aa8f54f082；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2119-a-rational-quadratic-mordell-twist-from-all-original-isogeny-neighbors.md完整证明及五表同步。
对任何原非整Nns异常p及实际K，所有p邻曲线的规范eta六次根使其marked点落同一C=B_(−1728Δ^ε)，按环面范数Legendre加权真下降到C^(D)(Q)，D=p* d_K^[p≡3mod4]。该点tors迫整个den(J)^(1/p)整除单一非零实分圆整数N_p≤(p+1)^((p−1)/4)；一枚p²深pole或另一真实异常r≥p即迫新指定二次靶rank>0。ε=1时与原rational标记独立。相位与所有局部深度已付；rank0特例保留R1923旧排除并自足2-descent，不宣称所有变化Δ的rank上界。
核验：源18395dda/3ba9d590全文14065字；root与height双独立审，root亲读Rouse–Webb p2、LeFourn–Lemos附录B及R1923全文。添真实第二原prime推论和B1自足2-descent；log深度明确固定好模型。
实际pull回执：run47995037155/job147283292843 actual git pull --rebase：公2026-12-08T07:17:42Z已读a2175c3b0d66879f68cb9239f429959ec8ddd1f4，私2026-12-08T07:17:47Z已读a08d9786c67ca67b03b25b4546ead2aa8f54f082；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2118-one-oriented-discriminant-character-at-the-original-primes-and-both-contact-sides.md完整证明及五表同步。
真实E0与同一Eisenstein伴侣的唯一2-marking给有向D*=−sB/(cy)，FY四根torsor识别全部G_Q首差scalar为χ_D*；原p=5/17mod24的实际Weil号精确(D*/p)，p=11/23为正，含p自身接触。true direct4使D*平方，所有opposite active q同时在每Q√−p分裂；split q的同一Frobenius范数坐标被完整4P或8P整除。8级另q1/3mod8，明确此−2分裂在Chen8参数内已内生，不重复算独立排除。附完整20k接触基础、finite-flat/Lie与全CRT证明，未界任大U或index。
核验：U源cc714c16/63e8a9a6全文20276、FY源e717f129/bd046a7d全文14933均root/height双审。FY Cor4.5/Rem4.9/Th5.1、FK Th1(i)、FM v4 Prop8.1/8.5 root亲读；全部48conjugation、16intertwiner及4/8固定/反固定格root精确执行；另核Chen因式分解校准−2行。
实际pull回执：run47995037155/job147283292843 actual git pull --rebase：公2026-12-08T07:17:42Z已读a2175c3b0d66879f68cb9239f429959ec8ddd1f4，私2026-12-08T07:17:47Z已读a08d9786c67ca67b03b25b4546ead2aa8f54f082；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2119-one-cyclotomic-norm-for-all-rational-invariants-in-the-quadratic-neighbor-test.md完整证明及五表同步。
固定原p后，所有变化E、K、Δ但quadratic-neighbor真点Y为tors的不同非整J共同满足∏_J den(J)^(1/p)|N_p，故其总数<(p−1)/4；不同J不能各自重复消费同一norm。精确eta S变换与微分缩放给同一G(Z)，q盘全部零点深度总和≤v_𝔮S；第二Fourier系数−4给σ7S单位时唯一Q_q候选及原J单位同余。q不除order-index时唯一prime/简单根；除index的q亦由总预算覆盖，未删原浅pole。
核验：源03a1680d/a3030f11全文11331字，root/height双审；亲读DLMF准确eta乘子、Bosch §2.2 Def6/Cor4/9与证明，核同一G跨全J/全K/Δ、c7=−4、last-min WPT全部零及order-index例外。
实际pull回执：run47995037155/job147283292843 actual git pull --rebase：公2026-12-08T07:17:42Z已读a2175c3b0d66879f68cb9239f429959ec8ddd1f4，私2026-12-08T07:17:47Z已读a08d9786c67ca67b03b25b4546ead2aa8f54f082；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2119-the-complex-disk-total-height-and-actual-Cartan-depths-of-the-quadratic-neighbor-test.md完整证明及五表同步。
把同一精确G延至固定复盘，真实Y下降Q故tors阶≤12；短log必零，Jensen跨所有大J计数，−p logN_p与有限处全J分母总预算精确抵消。对所有有理J含整J，只要Y tors即h(J)≤p(p−3)/4 log((p²−1)/(p−3))+O(p logp)，大复点总高度亦O(p²logp)。消费原R1838线性全深度周期界：充分大p的真p³层或任三枚≥p原层因子迫指定二次Mordell靶正Q秩；真p²整J但Y tors者每p至多O(logp)。未把正秩/浅层当已排。
核验：源fc3c0b13/4a5682b2全文9637，root/height双独立审；根读Mazur原文Th7′/Cor5.2及R1838/685ed0a2全文，核同一复G、固定lattice12倍短周期、Jensen一次分配和norm抵消、三真层fielddegree≤8。原生07:33:43重试仍unavailable。
实际pull回执：run47995037155/job147283292843 actual git pull --rebase：公2026-12-08T07:17:42Z已读a2175c3b0d66879f68cb9239f429959ec8ddd1f4，私2026-12-08T07:17:47Z已读a08d9786c67ca67b03b25b4546ead2aa8f54f082；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2117-norm-one-power-residues-at-both-inert-opposite-poles.md完整证明及五表同步。
真实半点在q=23mod24的惰性对侧pole强制g∈T_q^(4P)，在q=11mod24强制同一全局m=2k+1满足u6^m=u2^±2于T_q/T_q^(4P)。完整q=−1modP时前者给q+1≥4P log(2q²)/log3；后者两prime可各自通过而共同m不相容。两类失败均可同时保留固定F/B真实模p迹和另一半点所需奇偶订单条件；单prime可排两half。全列数字证书根执行通过，密度不当成原pole必出现。
核验：源a3b9941c/64fe6d57全文19581已root审；完整展示JS root执行62ms全通过，核两quadratic因式分解、共享k、p^h Kummer独立、Goursat full product及solvable/2-field相交。
实际pull回执：run47995037155/job147283292843 actual git pull --rebase：公2026-12-08T07:17:42Z已读a2175c3b0d66879f68cb9239f429959ec8ddd1f4，私2026-12-08T07:17:47Z已读a08d9786c67ca67b03b25b4546ead2aa8f54f082；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2117-three-norm-one-units-and-one-global-exponent-at-split-opposite-poles.md完整证明及五表同步。
在每个q=1mod24P的真实对侧pole，g/u2/u6三坐标必须同属两分支共六条线，且全部prime共用同一m,j；P可非素且p|m仍有效。先证2,3,g,u2,u6完整Kummer秩5，再保留固定quartic、两参考完整模p及原有rational power条件，给精确联合必要密度界。原p精确深度同余进一步降至每prime至多12线；两个prime可各自通过而j互斥，单split prime亦能排两half。未假定实际pole随机或必含拒绝prime。
核验：源8bd657c9/2cf269e2全文10767根审；两分支norm恒等式、非域Z/P线计数、共享m/j、完整5维Kummer及perfect-product相交逐项核；惰性基础a541f4d2不可变全文已同。
实际pull回执：run47995037155/job147283292843 actual git pull --rebase：公2026-12-08T07:17:42Z已读a2175c3b0d66879f68cb9239f429959ec8ddd1f4，私2026-12-08T07:17:47Z已读a08d9786c67ca67b03b25b4546ead2aa8f54f082；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2119-all-original-neighbor-characters-on-one-mordell-curve.md完整证明及五表同步。
同E全部原p的真实正quadratic characters D_p两两不同；ramification矩阵给span维s≥t1+ceil√t3，未冒称全独立。两ε靶在真实三分线域内实L=Q∛Δ统一同一Mordell B；原R=(c4,c6)在存在原p>37时必无限阶，两个剩余挠J用5/7/13真迹全排。非整J除最大p外各Y_p无限阶，故rank B(LF_T)≥t；整J大p除最大两者外亦各贡献独立character。旧反分歧R15/R2073不重复计新，未取得所需uniform rank上界。
核验：源2ba4f718/f3f5986c全文11437 root/height双审，R1318依赖根全文；5/7/13固定模型逐点枚举根执行，核matrix Hadamard秩、quartic resolvent、非Galois实三次底上GF行动与实际点非挠消费者。
实际pull回执：run47995037155/job147283292843 actual git pull --rebase：公2026-12-08T07:17:42Z已读a2175c3b0d66879f68cb9239f429959ec8ddd1f4，私2026-12-08T07:17:47Z已读a08d9786c67ca67b03b25b4546ead2aa8f54f082；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2118-ordinary-frobenius-at-every-positive-contact-depth.md完整证明及五表同步。
原同Eisenstein比较的每个positive opposite q7mod12，包括3|v_qJ的inactive接触，实际Frobenius相位比较给4q=a²+3b²且2^{b−1}P|a；仅ratio−1恰损一层2。Chen8的整段triple zero由固定B_|2k−1|(G+T)给出，完全在旧U之外；simplezero为B_|2k+1|(G+T+Z)，两列每个q19mod24皆≥4P²。精确5倍点给k=0或1mod5；h+16在8层无此类额外prime。全深量词新增，未界任大k。
核验：源8d9e3579/829304d7全文9739 root/height双审；根精确Q算术核5G/5(G+Z)，整数多项式乘法核h+16 norm；全深同special fiber、相位factor与准确2层损失均核。
实际pull回执：run47995037155/job147283292843 actual git pull --rebase：公2026-12-08T07:17:42Z已读a2175c3b0d66879f68cb9239f429959ec8ddd1f4，私2026-12-08T07:17:47Z已读a08d9786c67ca67b03b25b4546ead2aa8f54f082；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2119-a-regular-quadratic-representation-from-composite-order-neighbors.md完整证明及五表同步。
同一原E的每个squarefree原素积n给真正循环n-neighbor有理D_S扭点；所有mixed邻首阶a²≥41²，étale首频CRT恰分成各单p指数和，tors迫den(J)^(1/n)|∏N_p而无合成域重复损失。非整J一次遗漏最大原素后，其余D_p生成F'的每个非平凡角色均由实际非挠点出现，B(LF')含完整regular representation，rank≥[F':Q]≥[F_T:Q]/2。每个真pole在全F_T分裂。未给整J同结论或uniform rank上界。
核验：源9c808b1a/3bc8127d全文11794根独立审；general eta权/微分、mixed a²、高阶log估值、CRT首频与每个单norm核全，root恢复runtime后从immutable源逐字取回；新actual pull三README均无变。
实际pull回执：run47995037155/job147301329705 actual git pull --rebase：公2026-12-08T07:55:46Z已读6cd7de5dfae6cd06247111b9c59539e25461b00c，私2026-12-08T07:55:53Z已读1788b4a10ae63ade8c346fc4616fe4cdd5319ae8；根/题/私根三README原blob无变，root已核实际回执与空差异。

会话Astra-serre-272e3495-20261206：results/R2118-an-auxiliary-frey-curve-with-binary-tetrahedral-dyadic-inertia.md完整证明及五表同步。
从Chen8同一rank-one点的两真实共轭pole造K=Q√2√3上一条有理2挠Frey，3良好、奇处半稳，所有奇乘法最小Δ阶为2P倍。实际dyadic v(j)=19、v∆=5/11mod12迫全SL2(F3)惯性；对每原p>37辅助F[p]完整GL2，排CM低层形式。Box+完整降阶到唯一二素指数≤26；大p再由irrational trace排除、Blasius–Hida的SC位及mod2真迹缩成固定有限nonCM有理2挠曲线。每个真q四位同时给两乘法/两固定好迹条件；原p^h保留在几何阶，未升级低层比较或排尽非CM表。
核验：源25aa5747/3f706f37全文18661 root/global双审；root精确K算术核共轭差/单位/四norm，F4上24自同构及commutator8实际执行；Box1.1、FS7/8(b)、NS8、Anni–Siksek3.1/§5 primary根亲读。
实际pull回执：run47995037155/job147301329705 actual git pull --rebase：公2026-12-08T07:55:46Z已读6cd7de5dfae6cd06247111b9c59539e25461b00c，私2026-12-08T07:55:53Z已读1788b4a10ae63ade8c346fc4616fe4cdd5319ae8；根/题/私根三README原blob无变，root已核实际回执与空差异。
