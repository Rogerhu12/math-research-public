# 结论索引

- **R2034：单CM嵌入与去根号的原变化立方窗口**：[R2034](results/R2034-one-cm-embedding-and-a-root-number-free-original-cubic-window.md)。原 $K=-3$、平方分母、$a$ 奇、$a\equiv\pm1\bmod9,v_3J=0$，若 $\operatorname{rad}_{\ge5,\ne p}(a)\le p^{1-\varepsilon}$，则全部大 $p$ 原点排除；不要求 $D=\operatorname{sf}(J-1728)$ 小或某个母根号正。真实 $K[C]$ 单嵌入幂等下降给一个实际CM因子足以消同向对数；由二处补单位得到全 $p$ 的本原提升及同一三次角 $m$，$a,a/m,am$ 三号积正，分别用旧3/9/27、首槽或新5/11/17排除。两小处及 $p\mid a$ 均付。

- **R2033：半阶缺失的有效算术筛与全素数零密度**：[R2033](results/R2033-effective-arithmetic-restrictions-and-zero-prime-density-for-missing-half-order.md)。任给有理 $B$，可计算 $p_0(B)$ 以上、$\sum_{r\mid p+1}1/r\le B$ 的所有原 $K,J$ 都实现半阶。缺失见证沿无界素数列迫 $\varphi(p+1)/(p+1)\to0$，且其素数投影自然密度零。证明用同点拉梅递推、非同心模圆唯一奇点、Fabry–Pólya 支撑密度及有限理想证书；算法只证终止，未扫描阈值。半阶存在并未排除原异常曲线。

- **R2032：三个真实偶槽与第二根号窗口**：[R2032](results/R2032-even-six-twelve-eighteen-neighbors-and-the-second-root-number-window.md)。原 $K=-3$、平方分母，$D=\operatorname{sf}(J-1728)$，$R=\operatorname{rad}_{\ge5,\ne p}(aD)\le p^{1-\varepsilon}$，实际偶母根号正则全部大 $p$ 排除。$6,12,18$ 同参数结式及两个堆栈盘真 deck 因子的整商单位已付。$p5\bmod12,a\equiv\pm1\bmod9$ 时 $D|_K=d$，原奇偶号相反，故不需根号假设且只付 $a$ 根基；允许 $p\mid a$。完整固定101代码和实跑输出在正文，不是原素数探针。

- **R2031：非平方分母的单素数窗口越过 $p$**：[R2031](results/R2031-a-nonsquare-denominator-prime-beyond-the-ring-class-length-barrier.md)。原 $K=-3$、有理立方 $J$，分母平方自由部分为素数 $q1\bmod4$ 且 $q\le p^{1+1/10000}$，则 $p$ 有绝对界；分子及分母其余偶赋值不设界。原条件已强迫 $q\ge3p-1$。模 $p$ 射线格上的真二次角、可见点 Möbius 大尾、薄行 Weil 界及 Heath–Brown 二元型 $r=4$ 界给长壳幂节省，原三个系数轨全部非零后用同一三槽排点。多素分母、大 $q$ 及负号未覆盖。

- **R2030：任意原商域和有理点的精确半阶与普通对数**：[R2030](results/R2030-all-original-half-order-rotations-and-the-ordinary-logarithm.md)。在同一全局 $C_{p+1}$ 上从真同源微分及 $E[p]$ 线性坐标标定全部邻线，普通对数第 $p$ 项为纯反频率并精确相消。所有原 $p\not\equiv11\bmod12$ 或剩余 $J=0,1728$ 都实现精确半阶；其余缺失半阶必同时实现 $N/3,N/4,N/6,N/(N,8)$。各非堆栈有理余盘跨所有 $K$ 至多一个缺半阶的原 $J$。同点秩与中央零是必要条件，不是统一异常界。

- **R2029：变化立方类、平方分母及全部局部型的原奇槽窗口**：[R2029](results/R2029-varying-cubic-twists-square-denominators-and-uniform-three-slot-exclusion.md)。原 $K=-3$、平方分母、$J=a u^3$，令 $R=\prod_{q\mid a,q\ge5,q\ne p}q$。实际二惯性定 $d\in\{\pm1,\pm2\}$，完整 $\alpha=d^3a^4$ 给 $W_{\rm odd}=-w_2(\alpha)w_3(-\alpha)\prod_{q\mid R}(-3/q)$。对固定 $\varepsilon>0$，$R\le p^{1-\varepsilon}$ 且此号正时全部原点的大 $p$ 排除；涵盖所有 $p2\bmod3$、$2,3,p\mid a$ 以及深堆栈盘。真导子长 $pR$ 与全部系数轨已付。$a=1$ 结合R2003给所有有理立方平方分母，不限分母大小。

- **R2028：固定81的三个 Wronskian 排尽全部剩余值**：[R2028](results/R2028-no-common-level-nine-neighbor-wronskian-and-all-original-half-order-packets.md)。原九/p同商、$p1\bmod12$、$H_2=S_3,k\ne K$ 时，精确 $(p+1)/2$ 的每个原包在固定81两个嵌入均非挠且中央正偶零。真实三次二同源对应与三整结式只余 $2,3,31,43,211$，后面三素均不符原进程。去重后真正新增的是**非整 $J,p\equiv1\bmod36$**；整支早由R1953排，其他非整进程已有R2018。没有推出各真因数的角色非零或异常素数有界。

- **R2027：原爱森斯坦整立方分支的绝对异常素数界**：[R2027](results/R2027-three-original-neighbor-coefficients-and-uniform-eisenstein-integral-cube-exclusion.md)：对所有非CM原 $E/\mathbf Q$，若原正规化子商是 $\mathbf Q(\sqrt{-3})$ 且 $j(E)\in\mathbf Z^3$，其异常素数有绝对上界。真实 $3,9,27$ 三槽分别由固定 CM 母形式的本原轨均值消失；canonical Frobenius 的 KS 导数给同一参数的拉梅方程，第三槽定 $X=12g^2$，第九/二十七槽的固定整数多项式互素，排全部剩余盘（含1728）。实际BigInt/101证书及高尾、积分截断都已保存；与R2003合并覆盖此原分支的全部p进程。其余原K、非立方及一般分母尚不由本条覆盖。

- **R2026：固定81的十二次域下降与同一Sha四次下界**：[R2026](results/R2026-low-degree-selmer-descent-and-tate-shafarevich-growth-for-level-81.md)：在原九/p同商、$p1\bmod12$、$H_2=S_3,k\ne K$ 的范围，每个已见纯 $\ell$ 幂非挠角色迫 $\ell\mid a_p$ 或原 $F=KH_2$ 上标准部 $\ell$-Selmer 维数至少四。低域标准部秩零时，同一个有限 $\Sha(A/F)[n]$ 被全部对应 $\ell^4$ 的乘积整除。固定 $a_p\equiv2\bmod3$ 与 $|a_p|\le2\sqrt p$ 给 radical 下界及低Selmer全零子族的 $O(X^{3/4})$ 素数投影；不把混合阶角色冒充纯素幂，不假设全Sha有限或低包正号非零。全局下降、三处不歧及固定7/13与Sturm证书已付。

- **R2025：原爱森斯坦旋转立方与整个第三邻点盘**：[R2025](results/R2025-original-eisenstein-cube-and-the-entire-third-neighbor-discs.md)：原 $K=\mathbf Q(\sqrt{-3})$、整 $J=t^3$、充分大 $p11\bmod12$ 时，真实 $\delta\lambda^3$ 的有限角只余固定 $d=\pm1$，每个精确阶 $(p+1)/3$ 分量由两个分别非零的本原 CM 系数轨消去。整个第三邻点 Tate 函数模均匀元为首系数单位的二次式；三个原六标记真正排 $p\mid J$。非堆栈每盘至多二值，1728盘至多一值且 $v_p(J-1728)\ge2$；充分大 $p$ 与原角度不变。剩余盘的跨素数排除随后由 R2027 完成。

- **R2024：固定81第二层与至多八个剩余值**：[R2024](results/R2024-fixed-wronskian-and-eight-supersingular-residues-for-level-81.md)：在R2021的九同商、二挠条件下，一个精确阶 $(p+1)/2$ 的原正包缺失，必使原 $\bar J$ 为同一个固定整多项式 $P\bmod p$ 的至少十二重根。固定属19曲线的三次典范Wronskian次数108，六尖零给 $\deg P\le102$，故每个 $p>37$ 至多八值；全部好特征非零及水平范数特殊化已证明。其余原J（包括整J）每个奇本原角色在固定81两嵌入给正偶中央零。$P$以准确函数域范数指定，未声称已展开系数或排尽余值。

- **R2023：同点第二Frey与固定非CM三曲线**：[R2023](results/R2023-second-original-frey-curve-and-fixed-non-cm-comparison-packets.md)：hK1同商立方支在固定 $L=\mathbf Q(\sqrt3,\sqrt d)$ 上给第二真Frey；两个三位一普通一超奇，故降层实际有限表全非CM且有CM原种子，不可宣称表空。同一分母给两固定Tate单位；原分子平方根给有效 $p\le c_d\operatorname{rad}(6w)^{A_d}$，不依分母或其指数。分子素的两极限为真 $j=1728$ 与第三固定非CM曲线；同一固定乘积大像给必要Frobenius条件，且 $q\mid w,q1\bmod4$ 迫 $q\ge dp^2/4$。固定层下降、真实二同源乘子均已付；没有从密度或有限表推出统一排除。

- **R2022：原二塔普通类群与八层素理想标记**：[R2022](results/R2022-ordinary-two-division-class-tower-and-marked-local-eight-depth.md)：$p11\bmod12$、真 $A=E_4^{(-p)}$ 的生成元二处深度 $t$，精确给 $\operatorname{Hom}_{G}(\operatorname{Cl}F_j,A[2^j])\simeq C_{2^{\min(j,t)}}$（$j\ge2$；添原 $D$ 后全 $j\ge1$）。负高零迫至多96次原八域有满 $(\mathbf Z/8)^2$ 等变商；原 $p$ 素类在 $j\ge v_2(p+1)$ 恰取非零二挠标签。高离散群模八恰 $(C_{2^{\min(t,3)}})^2$；共同六次域的二初部由旧 $\epsilon_p$ 精确判零/循环。所有类群均普通，真p有限线由原点与互反支付；不混成正Robert槽或三类条件的矛盾。

- **R2021：第一超奇惯性层与固定81满阶正偶中央零**：[R2021](results/R2021-first-supersingular-layer-and-all-primitive-level-81-positive-central-zeros.md)：原 $v_pJ\in3\mathbf Z,v_p(J-1728)\in2\mathbf Z$ 的超奇点（含堆栈纤维）具有真好二扭，真实惯性阶恰 $p+1$，六层每个满阶原旋转都有非挠点。另在原模九与 $p$ 同商、$p1\bmod12$、$H_2=S_3,k\ne K$ 时，每个精确阶 $p+1$ 的角色都在固定非CM水平81两嵌入给真实Std点和中央正偶阶零。此条完全不需分母及模九余类限制。KM正则局部环给 $v(Y)=1/(p+1)$，第一形式群商与RM整幂等排挠；不使用完整形式log的线性项支配，不把满阶换成任意低阶。

- **R2020：全部原曲线的六层CM扭与主系数一的高度二择**：[R2020](results/R2020-original-rational-level-six-cm-neighbors-and-uniform-height-alternative.md)：对任意原 $E,p>37$，有理扭 $Y^2=X^3-1728J^{2e}/(J-1728)^3$ 的真实原旋转支撑生成整个角色群；包括整 $J$。一个指定角色缺失即 $h(J)\le p(p-1)\log p+O(p\log p)$，有限位有 $\log\operatorname{den}J\le p(p-1)\log p$。全角色的实际MW分量均迫同一中央值零；$p1\bmod12$ 时分母扭为真 $E_{sB}$，整支只余固定 $E_{\pm1}$，但这些原角色全为负根号。固定六层下降、无挠、同一范数和稀疏微分均已付；没有假设存在一个缺失角色。

- **R2019：类数一原同商的一次三p标记与两种Weil乘子**：[R2019](results/R2019-one-original-three-p-marking-and-both-weil-multiplier-classes.md)：$p\equiv1\bmod4,J\in\mathbf Q^3$、原 $K=K_3$ 且类数一时，充分大 $p$ 的同一个有理二扭 $F$ 满足 $F[3p]\simeq A_d[3p]$，$d=7,19,43,67,163$。三处好超奇模型给乘子在原二挠号域于三惰时为正、裂时为负；再扭 $K$ 可令 $p$ 乘子为平方而保持三处号。六次角色、有限坏处、全三标记与整Dieudonné配对都保持原同点；不假设分母是立方，不声称九标记相合或解决Frey–Mazur。

- **R2018：固定八十一的原正号中央零与反向判别式界**：[R2018](results/R2018-fixed-level-81-positive-central-zeros-and-original-discriminant-height-alternative.md)：原非整 $J$、$p>37,p\equiv1\bmod12$、模九与模 $p$ 同商 $K$、$H_2=S_3,k\ne K$ 时，若 $p\not\equiv\pm1\bmod9$，每个阶除 $(p+1)/2$ 的非平凡原旋转均在固定非CM水平81的两个嵌入给实际点及正偶中央零；任意模九余类的真实支撑生成整个奇旋转群。一个指定角色缺失即 $\log\operatorname{den}J\le18p(p-1)\log p$，并给 $\log|\operatorname{disc}K|\le(12+\eta)p(p-1)\log p+C_\eta$。二尖首/次矩、BSV全部共轭消费者与固定有限域证书齐备，未假设存在非零中央值。

- **R2017：一个次线性次数的普通类群层判原负零**：[R2017](results/R2017-one-sublinear-degree-ordinary-class-group-decides-the-original-central-value.md)：固定 $0<\varepsilon<1/16$，充分大原 $p$ 的高中央零恰在 $n=\lceil(15/16+\varepsilon)\log_7p\rceil$ 层有指定满阶普通类角色，该域次数严格小于 $12p^{15/16+\varepsilon}$。非零时完整高群长度恰 $v_7(A_p)+b$，$b$ 固定；Castella正根号主猜想与完整控制、两个原始Euler单位、固定周期比、交替配对和原亚凸界全部保留。这是有限零性判别，不断言全族判别结果或计算运行时间。

- **R2016：全七层普通类群恢复原高Selmer**：[R2016](results/R2016-all-depth-ordinary-class-groups-and-the-entire-original-seven-adic-selmer-group.md)：在与原 $p$ 无关的固定七进方向取 $J_n=J_pR_{n-1}$，其次数 $12\cdot7^{n-1}$。指定原高角色的普通类群同态群 $C_n$ 精确等于完整离散Selmer的七处严格核 $[7^n]$；令 $k_n=\dim_{\mathbf F_7}7^{n-1}C_n$，则完整群相应维数恰为 $2\lceil k_n/2\rceil$，恢复原高秩和全部有限基本因子。原负中央零当且仅当每层都有指定满阶角色；非零时第一失败层恰 $1+\log_7\exp H$。尚未证明全族存在统一失败层。

- **R2015：两真伴随的精确二下降及同时有限Sha**：[R2015](results/R2015-exact-two-descent-for-the-five-and-seven-companions-and-simultaneous-finite-sha.md)：原两低曲线的二Selmer维数分别为 $1+\eta_{5,p},1+\eta_{14,p}$，两符号来自固定正单位 $1-4\sqrt[3]5+2\sqrt[3]{25}$、$1+2\sqrt[3]{14}-\sqrt[3]{196}$。各自负号给实际解析秩零及全Sha有限。在每个11/23模24进程内，旧 $\epsilon_p=+$ 且两新号都负的相对密度准确1/8；若原负高中央零，两条不同曲线的有限Sha分别含 $(\mathbf Z/5)^2,(\mathbf Z/7)^2$。精确二处Kummer和三个S4域的交已付；没有声称两个Sha独立或必有一者消失。

- **R2014：原负权四的精确七进伴随与十二次普通类群**：[R2014](results/R2014-exact-ell-seven-companion-and-degree-twelve-ordinary-class-group.md)：全 $p>37,p11\bmod12$ 的原高模七有限Selmer恰为 $B_p:y^2=x^3+4\cdot7^5p^3$ 的七Selmer。六次互反的符号是 $-7$；真普通形式盘深5选出 $\omega^2$ 有限线，区别于E49的另一线。原负零迫低维至少二与49整除。令 $J_p=\mathbf Q(s,Z,Y)$，$s^2=-3,Z^3=7(1+3s),Y^2=-p(3+2s)$；其普通类上 $\gamma:(Z,Y)\mapsto(\omega^2Z,-Y)$、$\gamma=3$ 字符维数 $b$ 精确给低维 $2\lceil b/2\rceil$，$b=0$ 等价低七单位并排负零。固定底域次数六；实际指定块仍未全族消去。

- **R2013：原负权四的精确五进椭圆伴随与普通类块**：[R2013](results/R2013-exact-ell-five-companion-and-the-original-ordinary-class-group-block.md)：对每个 $p>37,p11\bmod12$，原高格的约化有限Selmer恰为 $E_{625}^{(-p)}$ 的完整五Selmer；五处深9的真有限线区别于另一同余实现 $E_{20}$ 的深21线。原负零迫低Selmer维至少二及实周期低中央数被25整除。真实点域 $D_p/\mathbf Q$ 次数24，在固定 $U=\mathbf Q(\sqrt[3]2,\sqrt5)$ 上循环四次；普通类群上指定 $a=2,H=1$ 块的维数 $b_p$ 精确给低Selmer维 $2\lceil b_p/2\rceil$，$b_p=0$ 等价低中央五单位并排原负零。坏素理想在真惯性块自动杀掉；尚未证明全族此块为零。

- **R2012：同一低点的四次分子证书及条件幂稀疏**：[R2012](results/R2012-original-quartic-numerator-certificate-and-power-sparse-strict-failures.md)：在原秩一低曲线的真三同源像内，非平凡 $p$ 分量点若约分后 $x$ 正分子 $X\le p^4/4$，即原 $d_{\rm str}=0$。原负零且 $p11\bmod24,3\nmid h_D$ 另迫同一生成元 $72\mid b$ 与 $pc^2+16y^3=27x^6$。对实际有点 $X\le Cp^{4+\eta}$ 的严格失败，$P<p\le2P$ 数目为 $O_{\eta,C,\epsilon}(P^{\eta/2+\epsilon})$；固定CM曲线高度比较和全代数域最小高度已付。不假定这种小点存在，不把条件稀疏或低严格槽改当正Robert项。

- **R2011：完整旋转阶的真迹矩及逐环类约束**：[R2011](results/R2011-original-integral-theta-moments-and-full-cartan-order-divisibility.md)：原好超奇异二扭、$H_2=S_3,k\ne K$ 的真二邻差上，全部原 $N\mid p+1,(N,6)=1$ 角色一起给首矩与平方矩被完整 $\ell^{v_\ell(N)}$ 整除。实际系数域交的共同子群模 $\ell$ 有 $h$ 个元素时，前 $h$ 次矩同样满幂整除；$N=\ell$ 且交域全为 $\mathbf Q$ 时逐类 $T_cw=0\bmod\ell$，在有原点的每个 $g$ 上更有 $T_c(g)=0$。Emerton、共同低迹特征零消失、Katz全部分量与有理点格搬运均付；要求真迹已整，尚未找到普遍违反整除的原系数。

- **R2010：原完整非零中央谱的精确有限层检验**：[R2010](results/R2010-finite-level-exact-tests-for-the-entire-original-nonvanishing-Hecke-packet.md)：在原两条奇权一 spin 与真实 $p$ 型 $(0,1,2)$ 上，给至多 $2^{|D|}$ 项的共同测试表。每个坏处只用两个明确平移，$p$ 处保 $h_2(p^2z)$，完整迹到层 $p$ 的 Hecke 张成恰为全部 $L(g\otimes V,1)\ne0$ 谱。最终素水平整饱和由 Emerton 得整个 $I_{\ne0}$，含辅助层有 $\ell$ 因子的情形；不得只从坏层单尖推整性。层数仍依真实导子，尚未证明此理想在每个原节点有单位。

- **R2009：全部原曲线的无分母支撑判别式幂界**：[R2009](results/R2009-effective-discriminant-power-bound-for-all-original-curves-with-nontrivial-cartan-class-group.md)：任意原 $p>37,E/\mathbf Q$，只须原 Cartan 商域 $h_K>1$，即有绝对有效 $p\ll|\operatorname{disc}K|^{(1393/2)\varphi(\gcd(12,p+1))}\le C|\operatorname{disc}K|^{2786}$。取一个小非主 split 素，在五序同纤另取不同素，两个同类素只用指数一主关系；潜乘在 $q<p/4$ 自动排除，真两个虚 Frobenius 域都不同于 $K$，合成仍不含 $K$。根单位提升后取非零实迹范数降幂。覆盖任意原分子、分母和类数大小；类数一未付，变化判别式仍无上界。

- **R2008：全部原曲线的二十七级迹与支撑幂界**：[R2008](results/R2008-original-level-twenty-seven-traces-and-support-discriminant-power-bound.md)：任意原 $p>37,J$，令 $U$ 为正 $j$ 赋值不被三除的素数积，$V$ 为负赋值不被二十七除的素数积，则 $p^2\le C(6D_2UV)^A$；$p\equiv1\bmod4$ 可改用原 $d$。真实三像为 $S_4/D_8$，异商用四循环，同商用迹正交补；未给真非零迹的固定 $X_{\rm ns}^+(27)$ 余支由 Faltings 支付，采用作者八个全 CM 点的完整计算则余支全空且常数有效。$p\equiv1\bmod3$ 时 $U=1$，二十七幂分母给变化 $d$ 幂下界。全部支撑仍属原曲线且可变化，不当绝对界。

- **R2007：原负权四的二十七次层及六次普通类数排除**：[R2007](results/R2007-original-negative-weight-four-twenty-seven-layer-and-sextic-class-number-exclusion.md)：$p\equiv11\bmod24$、$3\nmid h(D)$ 时原中央零迫第二真圆分层有指定 $t=-2$ 的满二十七商；$e_3\ne0$ 时两层完整普通 $S$-三群恰为 $(C_9,-2),(C_{27},-2)$，并进一步迫 $\mathrm{Cl}(\mathbf Q(\sqrt[3]2,\sqrt{-p}))_3=C_3$。故在这些前提下，六次普通类数被九整除即原负中央非零。$p\equiv23\bmod24,e_2=0$ 给另一实际分量的二十七商。保留原整三处零、二处五位消失、普通类与倒置类的差别；没有把自动镜像三类当最高位条件，原正 Robert 项仍待。

- **R2006：原模九迹、明确属二扭与九次幂类幂界**：[R2006](results/R2006-original-level-nine-traces-genus-two-twists-and-discriminant-power-bounds.md)：p1mod4的原同商支若不进Nns9，真实外矩阵的det₃正、trace₉非零给依原9分母缺口的有效小素界。进Nns9时固定K落明确d w²=7y⁶+12y⁵−36y⁴−10y³+84y²−72y+19的属二扭；固定t立方类另落属七曲线，故给变化d正幂下界。任意分母只要求新素指数被9整除的固定K族亦有限。原一般分母缺口仍在；精确两多项式恒等式源码已实跑。

- **R2005：有理立方与负三二挠域的全部异常排除**：[R2005](results/R2005-cubic-j-and-minus-three-two-division-field-full-exclusion.md)：任意原K下，J∈Q³且真实二挠符号域k=Q√−3的非CM曲线在每个p>37皆满。原Mordell式及已登记rank0只留j=−13824；同j二扭共用射影像，固定好模型的商域仅−1/−2/−3/−6，真a₅=−2、a₇=3排尽。于是原K−3/J立方余支的二挠群无例外为S₃且k≠K；仍保R1999其他条件。

- **R2004：任意有理立方的原商域判别式下界**：[R2004](results/R2004-original-Cartan-discriminant-bound-for-all-rational-cubes.md)：p1mod4、J=t³、原K=Q√−d与真实K₃=Q√−3(t²+12t+144)不同时，p²<44d。原分母律把两号支持限在3d；全虚四次域在3歧用普通Minkowski，不歧用范数2mod3的显式主元，得到q<11d并在同一Fq模型上比较两真迹。重合商只付|A−12C^p|=3w²。参数属于原p商域且可随曲线变化，未获绝对上界。

- **R2003：固定五处排除原 Eisenstein 立方的全部五模十二支**：[R2003](results/R2003-fixed-five-adic-trace-excludes-the-entire-original-Eisenstein-cubic-five-mod-twelve-branch.md)：真实K=Q√−3、J∈Q³、p>37时无条件p11mod12，覆盖j̄0及任意原分母。Lemos排真子群后原三线射影像恰D8，R1927把B=t²+12t+144的平方类迫为3，故真实模三Cartan商域为Q(i)。固定五处同一个好二扭的真整数迹被p整除而模三非零，与Hasse矛盾。合R2001，非零余类仍只许p23mod24；十一模十二的其余点、非立方J及变化K尚未排。

- **R2002：原负权四的两歧 Frobenius 与全 p 指定九类门**：[R2002](results/R2002-original-negative-weight-four-ramified-Frobenius-and-specified-nine-class-obstructions.md)：p23mod24且h(−p)三素时，六次普通三类循环及两指定歧素Frobenius精确判低点Q₃自由坐标三可除；给两个独立于标记比例的负中央非零条件。进一步对全部p11mod12，负中央零迫C·D·R或C·F·R去2、3类群剥除基域类后具有t倍率7的九商；两商都被三杀即原负值非零。真整局部挠、Flach有限商及常系数corestr均已核。应用仍限R1912原浅析取；不将自动三属类或通过九门当中央零。

- **R2001：全部原非零立方剩余只允许 p≡23 mod24**：[R2001](results/R2001-two-CM-mark-pairs-force-the-original-nonzero-cubic-prime-to-23-mod-24.md)：真实 K=Q(ζ₃)、J∈Q³、v_p(J)=0、p>37 时，无有限例外地 p≡23 mod24。Gaussian 真三标记12与66的完整p线零圈排5mod12；−8锚20及其真实二下行标记把11mod24压到120个固定二次数范数，九个候选素数上全部16个剩余j的实际迹非零，故全被原超奇性排除。允许任意原分母；仍留j̄0、23mod24、非立方J与变化K。

- **R2000：七个 CM 分裂禁令及原 1728 支次幂计数**：[R2000](results/R2000-seven-CM-exclusion-fields-and-subpower-count-for-original-1728-primes.md)：真实 K=Q(ζ₃)、J∈Q³、v_p(J)=0 时，固定可算非零 D₀ 之外的原 p 必同时惰于 d=2,7,11,19,43,67,163 的七个虚二次域；完整二同源标记范数及固定证明素数给 322 个因子非零。在 J̄=1728 支，对任意 ε>0，所有变化原 E 的素数投影数为 O_ε(X^ε)，由分歧 q 的同侧三标记碰撞、例外整数高度和二次大筛得到。仍未给有限性、绝对界或变化 K 的覆盖。

- **R1999：同一原Std的正根号中央零及整Hecke检验**：[R1999](results/R1999-original-standard-Artin-positive-central-zeros-and-integral-Hecke-packets.md)：原H₂=S₃、k≠K、j̄≠0、ℓ≥5|p+1时，每个指定原χ至少c√p/log²p个素水平g有真χ×Std秩且全正根号。k虚或E[2]/p未歧时中央偶数阶零；Mazur与真实域交换化排全部ℓ挠，完整整Hecke理想迫节点差模(1−χ)为零，给整packet拒绝条件及更强可算系统数。k实且二挠p歧的BSV共同水平边界仍保留；没有同一原变化域上的统一非零消费者。

- **R1998：原Eisenstein商域、有理立方1728支的两个完整排除**：[R1998](results/R1998-eisenstein-quotient-cubic-1728-and-two-forbidden-splittings.md)：真正K=Q√−3、J∈Q³、J̄1728且p>37的异常原点，必p23mod24且(−7/p)=−1。原三标记上实际KM/K次数二水平p线给R(t₀)^48=1；20的固定整数排全p11mod24，−15与255的同一CM域两阶排全split−7。任意其它分母允许；精确脚本独核全部因子及最后余式。未排剩余同时惰性或一般变化K/立方类。

- **R1997：原负权四的真三 Selmer、射线类群及低点交线**：[R1997](results/R1997-original-negative-weight-four-ternary-Selmer-ray-classes-and-low-local-points.md)：同一f₋χ−p的实际π有限群维数准确2k_p+2·1_{p23mod24}，k_p来自指定导子二/最大阶类群商。p11mod24且k_p=0迫负中央非零；中央零必有判别式−p或−4p且3全裂的三次域。高低模π³保留真三挠Bockstein交线，中央零进一步迫低曲线Sha[3]非零或生成元三处自由坐标三可除；p23的指定类群条件已支付前项。83精确例在ε=+仍非零，不推联合密度或全族单位。

- **R1996：全原点的固定满二 Jacobian 与原循环秩增长**：[R1996](results/R1996-all-original-points-fixed-full-two-Jacobian-and-cyclic-rank-growth.md)：在F=KQ(E[2])上用同一J₂(p)及原λ，三种超奇标记皆有两个不同锚。真好素Hecke消子U=P₆(Tᵣ)−1−r⁶消去循环挠H¹，直接检验UTₙγ给自由格独立；固定r⁶的短核/域外格点计数给k≫√p/log²p。高ℓ全层、二三固定惯性损后，同一原总域上rank增量≫√p/loglog p。不声称非p定位为零或Q单处WC，亦未获反向秩界。

- **R1995：原1728节点的三标记、有理单处WC及同域真秩**：[R1995](results/R1995-original-1728-cubic-marking-rational-WC-and-dihedral-ranks.md)：j=Jy³的真三标记在原1728处仍有两不同锚；先按δ=χKχ−3扭再Cor降Q，Mackey使类在原H=cut12λ本身分裂，非p地方全零。三次反部真3-local四阶型及形式群给高ℓ无挠、2挠≤2、3挠≤27；源i给k≍√p独立Hecke列，高ℓ满Selmer余核/每层重数及二三固定损后rank≫√p log²p/loglog p。三种原约化的必要条件已覆盖，仍无绝对排除。

- **R1994：原零超奇节点及完整平方根规模 Hecke 族**：[R1994](results/R1994-original-zero-supersingular-node-and-square-root-Hecke-family.md)：原j̄=0时p惯性index i|3、厚3圈仍本原，全MW满足e_S^(24i)=1；范数1三阶自同构迫所有n≤c√p短端落同一虚域，k≍√p。真Hecke新列各有共同因子3，除去后整单位三角；高ℓ有限Selmer余核及每层重数放大k倍，3初部再损两层，总原H真rank≫√p log²p/loglog p。与R1991合并覆盖全部j̄≠1728原点的必要条件；没有反向rank界，不称排空。

- **R1993：原 Hecke 节点重数、逐层真秩及同角色中央消失**：[R1993](results/R1993-original-Hecke-node-multiplicity-cyclic-ranks-and-same-character-central-zeros.md)：短端域外格点与真核唯一性给k≫√p/log²p枚整单位独立读数；全高ℓ有限Selmer余核满(Z/ℓ^a)^k，同一原H上的总真秩增量≫√p/loglog p。对每个指定高ℓ本原η，单向量Hecke循环格迫至少k个不同复新系统的同η槽有秩；Nekovář给对应中央值全零。准确根号由原二进数据决定，p1mod4实际全负号，不能把其强制中央零当新矛盾。二、三初部保固定损失；仍缺同域反向秩/非零输入。

- **R1992：原负权四标签的精确二 Selmer 半类与二处八可除**：[R1992](results/R1992-original-negative-weight-four-two-selmer-half-density-and-local-eight-divisibility.md)：令r_p³=2 mod p、ε_p=((r_p−1)/p)，同一原负形式的真实模二Selmer维数恰1+ε_p。ε_p=−1在p11、23mod24内各占一半并迫中央值非零；不与R1922密度相加。真实Flach有限商交替和高低模8整同构进一步给：中央零⇒有理有限群维2且原E₄^(−p)生成元在Q₂可被8整除。仅在原R1912准确浅支可加强其必要析取；辅助二处不是原p严格深度，正Robert槽及全曲线覆盖未付。

- **R1991：全部原非堆栈超奇点的整MW、有限Selmer节点与原二面体秩**：[R1991](results/R1991-original-full-Mordell-Weil-Selmer-node-and-dihedral-rank.md)：直接取d_*的原方类χ_Kχ_k，覆盖任意二进型、符号、分母及高度；完整p-line闭点域的Frob/Norm比较和整RR移动迫全A(Q)恒等节点e_S^24=1。真仅p局部WC给每ℓ≥5的有限Selmer定位余核满Z/ℓ^a；单主元同时给2、3部，实际阶≥(p+1)/24。同一原H=cut(12λ)上A⁻的真挠界及整圆分多项式迫全部高ℓ层、2/3固定损失后rank增长≫log²p/loglog p。未得相反Selmer类或秩上界；j̄0/1728仍另需处理。

- **R1990：准确环面扭商的一阶矩及原有理点零坏高度格**：[R1990](results/R1990-exact-toric-twist-first-moment-and-rational-qc-kernel.md)：对p1mod4的真实J₀(p)^(χp)，精确E₁导数式和Petersson给2log p主项及O(p^−1/2)误差；Lam大筛去谐权后秩一商维数a_tor≫εp^(1−ε)，秩等于维数。在同一因子中施加迹零和全部s_p=h(−4p)/2个真实可达标号的相等条件，给秩≥a_tor−s_p的原QC整数格。R59扭同源及R55模型本身不重计；未排共同根，不能把该因子搬到2处sign型的Y⁻节点门。

- **R1989：原三分歧旗的真实两属周期、盲域与固定域指数**：[R1989](results/R1989-original-three-flag-genus-periods-blind-fields-and-fixed-field-index.md)：M=−3R的真二定向/27旗给两个实际有理等源扭点，三处两个投影非零；ST半导数与自扭将两读数写成同一Fp数的固定倍数。p47,R5的非挠同伴使两读数同零；每固定p有无穷平方自由盲域，另有FH给的无穷非挠输入。固定R且同伴中央值非零时，完整类质量、p环面积分及3/8扭界给全局指数O_R(p^(15/16+ε))<p，指定读数零恰低权d>0。未证局部非零，也未将不同原Robert槽改成d。

- **R1988：五个原负类数一积域的绝对素数有限性**：[R1988](results/R1988-five-original-negative-class-number-one-fields-finite-primes.md)：D11/19/43/67/163的真实f2三次轨由X₀(2)显式构造，R1986全p六次及真实f6/水平总重数给degree16/70整式。固定1009下五个gcd均1，故各原异常p除固定非零resultant；无p枚举、无高度/分母限制、全部p余类，充分大p只留j̄1728。BigInt直接还原β并核3×3乘法矩阵。固定五域有限界，不称C37或任意变化域完成。

- **R1987：原负积域−8除1728外的完整排除**：[R1987](results/R1987-original-negative-minus8-three-low-CM-orbits.md)：真CM j8000/A224及f1/3/5签名轨，R1986直接十二次只留n3/4/6/12。完整圆分范数公因子迫p59/131；59两测试无同根，131候选j74/73迹−20/−8全普通。另用原K_p惰与零节点Hasse系数排j̄0。故J<1728、p裂LE=−8、p>37且j̄≠1728无原异常；p1mod4旧空不重计。独立BigInt源码保留参数及输出哈希，不扩任何旧探针。

- **R1986：原CM逐位基线、低导子互反及两个负支排除**：[R1986](results/R1986-original-CM-local-baselines-low-conductor-reciprocity-and-two-negative-branches.md)：用真根Newton分层的当地有理因子和原s幂支付全部非碰撞估值，直接对实际G(s)用λ¹²互反，不限奇偶类数；p1mod4可用λ⁶，负奇d且CM导子二亦对全部p用λ⁶（二处等值v₂J4迫惯性C₃、K₂未歧惰）。无额外5属因子。真有理CM锚j54000、16581375分别完整排负L_E=−3及p裂−7、p1mod3的非堆栈原支；新增p7mod12，p1mod12旧空不重计。j̄1728及任意变化积域未排。

- **R1985：全部分裂CM整格包含及分歧原筛不增**：[R1985](results/R1985-integral-split-CM-lattice-and-ramified-tests-add-no-nodes.md)：保真实signed CM周期、±λ及水平线重数，BL/GKZ的p局部Fourier和实际H_sp自由基坐标给P₀=(1−w)Q_ram∈H_sp⊗Z[1/p]模挠；KM同一Igusa分量两尖整性支付全部ℓ≠p，含2、3和坏层。实际anti挠被3杀（q3形式[3]深度、纯d=−8反射差7/6；q≥5和−8无挠）。故全split原值通过µ_g时，每个ram真实角比自动通过µ_g₀，包括碰撞。只关闭重复输入路线，未给任一原节点非小像，不称节点2部子群相等。

- **R1984：分歧CM角首项、原互反及同一Jacobian的真实半类**：[R1984](results/R1984-ramified-CM-angular-components-and-actual-Heegner-half-class.md)：原三类已付二进型中取p分歧的真实CM域，完整签名根范数在碰撞处保留深度1/2、Hasse导数和全部真实重数，得原角比z=Λ(S)/Λ(S^p)及ord(z)|g₀=gcd(6,(p+1)/2)。同一Fricke商上的实际Q_ram=2P与整本原节点准确读z；真半类另有(-e)^(m/2)首项符号，不能把平方条件直接套半类。固定d可取两真CM输入，使充分大p时任何指定非堆栈节点至少一项无碰撞；这不推出该项非平凡。

- **R1983：原Eisenstein正支的两CM锚点与剩余七模十二支排除**：[R1983](results/R1983-original-minus3-positive-branch-two-CM-anchors.md)：对任意原有理J>1728、L_E=Q√−3、p>37且p1mod3的非堆栈超奇支，用真实CM j=0、−12288000及a=72、6072，原K主元Y_a=(s−a)²/(−3)在二处自动偶值，原λ⁶互反给R_a¹²=1。因3∤p+1且R_a≠±1，只可S²=−a²，两锚迫p|2¹⁵3²5³，矛盾。新增全支为p7mod12；p1mod12已由旧原分母律排空，不重计。任意分母/高度均覆盖，j̄1728仍留；与原虚二号k不同。

- **R1982：全部允许CM域的同一Fricke商、原本原节点与反像无挠**：[R1982](results/R1982-all-CM-fields-on-one-Fricke-Jacobian-and-primitive-node.md)：固定原p,d_*，全部已付的p裂CM轨真水平两边经U_b=W_p w^{(1−b)/2}自由配对，给同一Jac(Y_b)(Q)的真实Q_{M,f}；两组件以B(s)=bs^p黏合，商节点s↔s^p的整字符本原，准确e_S(sp Q)=R_{M,f}(S)，无平方或2/3指数。全允许域条件等价同一有限生成CM子群的节点像含于µ_g，因而固定p,d只需有限个真实轨。若d_*在q≥5、q≠p分歧，则实际(1−w)A(Q)无挠；五已排正支的真节点见证给无限阶Heegner点。仍须证明每个尚存原节点的整像阶不整除g。

- **R1981：原奇野层的精确末步范数缺长与指定槽的一次矩**：[R1981](results/R1981-original-odd-wild-norm-defect-and-first-moment.md)：对同一原E₄及其−p扭的每个奇野层，实际末步范数缺长 iₙ¹=Σ_{2≤j<n,j偶}φ(pʲ)、iₙδ=iₙ¹+1。完整形式范数的循环单项式、真不同与二次分次给精确长度；同一固定整测试向量的零层周期非零给λ₁=0，R1977的准确BSD比值遂给λδ=2d+1。原d=0恰导子p²的未重新本原化δ加权一次矩非零；首层全零则d≥(p−1)/2。未证明全p的一次矩非零。

- **R1979：五个类数一原正支的完整非堆栈排除**：[R1979](results/R1979-five-original-positive-class-number-one-branches.md)：对原J>1728且p裂L_E的非堆栈超奇异常支，L_E=Q√−D、D=7,19,43,67,163的五个完整支对所有p>37为空。真实高奇导子用属√q付二处，Hecke伴随矩阵在同一指定点把条件降到f=1,3,5的十二次；两奇模方程、24行完整整数范数公因子及同一Fp²根的迹独立复算，剩余全普通。−11仅作R1968交叉，不重计。j̄=0另迫p除显式固定非零整数B_D；j̄1728未覆盖。至多6r条真实高导子轨给该批指定节点的局部见证，未给任意d排除。

- **R1978：原三次标记固定八导子的精确范数一条件**：[R1978](results/R1978-original-fixed-eight-cubic-norm-exact-one.md)：在原J<1728、二挠S₃号域k、p≡7mod12且裂k惰K的全部实际支上，每个f=8n、n奇且p∤n的同步CM范数准确Z_f=1，改善R1976的Z²=1及每对H,K余点上界为2h_f。用ν=λχ_k逐奇处消原四阶惯性；O₈中每个奇分歧素类恰二阶付SS偶范数；CM二线11、45/4与原源上界6、9的严格>2间隔给真实平方单位。二处普通改用真范数Y³/Ny，3∤p+1恢复Z=1。p裂k还使j̄1728有实际好二扭，故该残类亦覆盖；未排全部原点。

- **R1977：原加性 CM 严格群的 µ 消失与有限原参数**：[R1977](results/R1977-original-additive-CM-strict-mu-zero-and-finite-parameter.md)：对全部充分大p≡11mod12，同一原E₄^(−p)的实际严格对偶Λ/I满足µ(I)=0，故原d有限，每个深奇层的完整Sha准确为(O₊/λᵈ)²。固定母π的同一整测试向量上分别保原驯δ和1，以加权等分布付两解析µ零；未稳定当地环面积分相同，原加性反不变Honda格与复周期的±φ(pⁿ)准确抵消，再用实际迹核最大整端环的CM BSD得到2(λδ−λ₁)=4(µφ(pⁿ)+ℓ)+2(iδ−i₁)。末步范数指数≤pⁿ⁻¹迫µ=0；仍未证原d=0或指定高槽零。

- **R1976：原非交换三次标记的真实 CM 范数、固定八导子及变化域筛**：[R1976](results/R1976-original-cubic-marked-CM-norm-and-fixed-conductor-eight.md)：对同一原非CM异常曲线的J<1728、原二挠S₃域H及虚二号域k、p裂k且惰于原Cartan域K的非特殊支，真同步CM范数在实际tw X(2)上度准确2h，特征p亦不退化。原二处基线、属K只需导子8及实际三次Artin判别式均付。全部p≡7mod12可取同一固定f=8并仍有Z²=1，每原H,K至多4h₈个余j；一般f=8m以三次主元与λ¹²给阶|gcd(36,p+1)。所有原三次域判别式≤X的并集为Oε(X^{3/2+ε})，无原分母/高度界；少根和有界阶仍未排全部原点。

- **R1975：原指定 CM 角色的整严格群特化与深野层准确长度**：[R1975](results/R1975-original-integral-strict-specializations-and-wild-Sha-length.md)：同一原W[[T]]整理想I同时给低点本地深度I(0)=(pᵘ)、指定高对偶槽I(ν(γ)−1)=(pᵗ)及残余原参数I mod p=(Tᵈ)。真实p∞严格控制、原高槽循环核像及未歧二次整下降均付。若µ为I的最小系数赋值、去µ后最低项为T^ℓ，则每个充分深奇野层的原完整Sha准确为(O₊/λ^{µφ(pⁿ)+ℓ})²；µ≤min(u,t)，指定槽零恰I为单位理想。只凭共轭对称仍容许d=1、2且t=u=1，不以形式模型冒充实际反例；尚未证I为单位。

- **R1974：原 CM 全导子共同根的 Brandt 模与有限判据**：[R1974](results/R1974-common-CM-conductor-roots-and-finite-Brandt-module-test.md)：固定R1970的实际M、f₀及原二进型，对全部f=f₀m、(m,2p)=1，原有符号CM检验的共同根准确等价同一个实际超奇标记点的整Hecke循环模被低导子值向量消去。唯一尖处规范值1付清函数范数常数；真上升链给首项系数1的全导子递推，坏导子素只需两个种子及2r阶整递推。真四元数同源格、保二标记的三个子格及W|C_g|上的Sturm界给可终止的有限判据，保留自同构2、3部；失败时回收一条真实违反导子。未证所有原点在某个M上的评价必非零。

- **R1973：原低曲线整座反圆分塔的普通 Selmer、单一严格参数及有限 Sha 双循环**：[R1973](results/R1973-original-elliptic-Selmer-tower-and-single-strict-parameter.md)：同一原E₄^(−p)在每个实际F_n的普通p-Selmer对真自伴U恰1+z个Jordan块；有限Sha商在z=0时全零，在非零时恰两个同构Zp[U]循环模。首层Sel维1恰原z=0，也恰原曲线在F₁仍秩一且p-Sha零。整塔有单一d∈N∪{∞}，strict维min(d,pⁿ)、relaxed维pⁿ+min(d,pⁿ)，普通残余塔对偶准确k[[T]]⊕k[[T]]/(T^d)；d=0恰指定原槽零。真当地控制、全塔Honda总范数趋零和有限CT商均付，未证所有原p的d=0。

- **R1972：原 Gaussian 四标记真轨、单椭圆投影及绝对主化判据**：[R1972](results/R1972-original-gaussian-four-marked-traces-and-principal-divisor-test.md)：在同一实际Δ与中央二扭c=Δ/c₆上，属五四标记曲线有三个E1728、两个E54000真商；固定挠消子24、同源核消子8，故原反轨类挠性等价192倍主化。匹配Gaussian完整CM轨的五投影准确缩成一个真椭圆点；可构造无限匹配导子使完整反轨已主化。但完整原A₄纤维函数在每条完整CM轨的范数严格为1，且这种抵消在全CM标记复合域后仍在。原2进型、实际四次域、非最大序最佳嵌入及准典范细参数均付；不将完整轨主化误作异常素数排除。

- **R1971：原指定 Sha、每个野层的真范数交与全层 Selmer 交替**：[R1971](results/R1971-original-Sha-and-exact-anticyclotomic-wild-layer-Selmer-alternation.md)：对原p≡11mod12充分大，固定低曲线E₄^(−p)及原strict核z∈{0,1}，实际反圆分pⁿ核Y_n的λ-Selmer在每个偶层恰1、每个奇层恰2z。真Q下降、同一整模型p′极化、分歧系数逆不同及可除Sha奇偶全付；首两层Honda范数另独算。全部惰p>3的原当地末步范数交准确偶层E(K_p)、奇层pE(K_p)。固定p深偶层秩一且p-Sha零，深奇层秩零且真Sha[λ]维2z；z=0则全部奇层中央值非零。未判定原z=0，不以无穷野层传播或µ=0替代指定首项。

- **R1970：原变化属域的低次数共同余值筛与全小判别式并集**：[R1970](results/R1970-original-varying-genus-fields-and-common-supersingular-residue-sieve.md)：对原L_E的奇判别式正负支及v₂(d_L)=3负支，固定p、d_L和实符号，真实反选属域给同一原Cartan主元互反和一条共同非零Fp多项式，非特殊原j余值至多g h/2−1。全有理算法只需类多项式整因式分解；ordinary canonical lift互异与2处偶估值均付。h≪√(|d|v)log(3|d|v)loglog(9v)，v≪p^{1/(4√e)+ε}，(d/p)=+时v≤65；全小d并集及几乎所有p统一小v亦给幂节省。少根未排全部原点；偶正支、v₂d=2负支、j≡1728及全域上界仍开放。

- **R1969：同一原环类域的四分之三真 Sha 零槽与平均整数长度**：[R1969](results/R1969-original-primitive-CM-orbit-integral-length-average-and-zero-Sha-slots.md)：每个充分大p≡11mod12，在同一H₃p、W和指定λ的全部原始秩零χ^-k槽上，平均Sha整数长度≤1/2+o(1)，每个长度为偶。故至少3/4−o(1)真槽零、至少1/2−o(1)的半指标配对双槽零。固定六挠全位代数整数、完整相对共轭、二维primitive格的复二次矩及CT实部交替性均付。原指定对偶群准确为(W/p^tW)²且t≤(1/8+o(1))φ(p+1)；未证指定t=0或全E绝对界。

- **R1968：原域 −11 正支的三条有符号 CM 轨与全部大素数排除**：[R1968](results/R1968-original-minus11-three-signed-orbits-and-complete-nonstacky-exclusion.md)：对同一原非CM异常E/Q，L_E=Q√−11、j>1728、(−11/p)=1且v_p(j−1728)=0的分支，对所有p>37为空，无高度/分母/原导子上界。第三条真实导子5半轨的完整整数结式和同一有限域根只余三个阶16、48、72；低导子普通CM分裂Cartan与原非裂Cartan相交仅标量，直接主元互反迫同一阶整除36，一次排尽。另保真实属域Q√781的独立二处校验。全部13行准确因子与重现代码附文，root独立复算通过；其它原域及j≡1728仍开放。

- **R1967：原正标签 Robert 系数、固定权四周期与两个真实 Sha 槽**：[R1967](results/R1967-original-positive-Robert-class-and-fixed-weight-four-period.md)：同一原p≡11mod12、指定λ及分歧Hilbert类轨上，正Robert首项为单位恰固定权四和Σf₊/B_A²非零。本原四元数周期的二倍赋值等于实际E₄/H₃p秩零槽的Sha整数长度；原普通类群重数r₊恰两真Sha槽模p维数之和的一半，分别为2⌊r₊/2⌋、2⌈r₊/2⌉。新的伴随Cartier原点项、完整分歧余切格、同一残表示的两实际p-Kummer线均已支付；未证全部指定首项为单位。

- **R1966：固定原域 −11 下的高阶 Cartan 互反与绝对异常素数界**：[R1966](results/R1966-original-Cartan-reciprocity-and-the-positive-minus11-absolute-bound.md)：对实际原异常p>37，若L_E=Q√−11、j>1728、(−11/p)=1且v_p(j−1728)=0，则p≤393194²⁴；界独立于原分母、高度、Cartan二次域判别式及导子。原射影Cartan角色12次的互反和真实有符号CM降阶给两个原范数一值的144次幂皆为1；二、三处单位根消元与残度至少二的整数范数完成绝对界。p1mod4的旧空支不重计；j≡1728、其它原L_E及全域覆盖仍开放。

- **R1965：原低权曲线在全部 p≡11 mod 12 的实际 Heegner 迹与解析秩一**：[R1965](results/R1965-original-low-weight-Fricke-orbit-and-all-prime-Heegner-rank-one.md)：全部p>37、p11mod12，原E₄^(−p)的实际Hilbert类迹减指定三挠后在分歧p处约化为非零二挠，故非挠且全局不可被二除。108级Fricke固定点是判别式−432的单一轨；严格Manin常数与L/Ω=1/3控制整轨的非零二挠像，惰二通过原C₃取向的奇纤维回接。由此全部目标p解析及有理秩一、整Sha有限且二初级零；充分大p的真p-Selmer一维、Sha[p]=0。原对偶槽维数只余0或2，变化p形式首项仍未付。

- **R1964：全部原异常素数上的同一虚二次范数与整 Brauer 类**：[R1964](results/R1964-original-imaginary-quadratic-norm-family-and-integral-Brauer-classes.md)：全部原异常p>37、任意有理j，同取原虚二次域L_E。每个ℓ>3、ℓ3mod4、ℓ≠p及p|f（按实分支取v₂f=0/1）的整环类值均为正的L_E范数；无(ℓ/p)或随j的CRT限制。真实二挠、属域、原Frobenius含3/p及Hilbert二处均付。整族对应同一光滑模曲线模型的有限二初级Brauer群，且无穷多个p上共同零集保留排除有理CM点的非空adelic开集；无限辅助族本身未排原非CM有理点。

- **R1963：原四元数周期的整数长度与变化加性 p 处的具体逆命题**：[R1963](results/R1963-original-quaternionic-period-length-and-additive-prime-converse.md)：同一p≡11mod12、同一H₃p与λ，原带标Hilbert类轨的本原四元数周期P满足2vλ(P)=length_W eα^-1Sha(E₀/H)[p∞]。实际CM切向=f/B_A，全广义Hecke局部化一次性给真值格配对单位；六挠Gauss和付伴随值，CST全部坏因子与√p测度准确相消。故对偶Sha零恰T_p≠0，直接推出E'_p:y²=x³−4p³解析秩一及Sha[p]=0；等价代数条件为p-Selmer一维且原p局部化非零。未证所有p周期为单位。

- **R1962：原 Weber 对偶 Sha 的整数长度与固定椭圆函数判据**：[R1962](results/R1962-original-dual-Sha-integral-length-and-elliptic-function-unit-criterion.md)：同一H₃p、同一λ与原χ^-k槽，真实CM因子的余切格用Tr(x/(Nβ))完整计入相对不同理想；Betti整基给v_p(L/Ω₀)=k/(p+1)−1+length_W eχ^-kSha。全部原复中央值非零、挠与成分p部及p′Shapiro均付。对k1mod3且与p+1互素，真Selmer/Sha槽零恰等于已登记六挠核在m=(p−1)k的整系数为单位；半指标k=(p+3)/2无需预设低扭解析秩。核及最低系数不重登记；未证明全部半指标单位。

- **R1961：同一分歧素数的 Heegner 一点 Selmer 群与实际 CM 切向和**：[R1961](results/R1961-ramified-prime-Heegner-Selmer-line-and-original-CM-tangent.md)：对全部充分大p≡11mod12，E'_p:y²=x³−4p³的L′(1)非零即实际未除类数的Heegner迹生成整个p-Selmer，秩一且Sha[p]=0；同一判别素数p的点有限条件、两固定小水平与两次Euler互反均付。原带标CM轨道的一阶切向和T_p准确检测该真点当地非p倍；T_p≠0直接给解析秩一及R1959对偶槽零。固定母曲线中央值用严格尾级数正性证明。未证明全部T_p非零，主目标开放。

- **R1960：原分歧CM比较与同一实二次域的全部环类值**：[R1960](results/R1960-original-ramified-CM-collisions-and-one-real-splitting-field.md)：全部原异常p>37、任意有理j与全部导子f，取M=Q√−p及真实F=KM：A_f=b^hH_{d_M f²}(a/b)的奇估值奇素除子q≠p均在F裂。p3mod4或p1mod4且平方分母时全部奇素除子均裂；一般分母仅留q≡1mod4、(q/p)=(r/q)=−1的偶估值行。普通碰撞真Fq Frobenius在p分歧CM序多一位标量，迫4q≥|d_M|p²(f/q^v_qf)²。原二挠保留，三处补齐；纯CM偶估值与新增原限制分开。未强制同一F惰碰撞，主目标开放。

- **R1959：原对偶Selmer线与低权二次扭曲**：[R1959](results/R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md)：原p≡11mod12的对偶槽S_barα在同一素位等价于E'_p:y²=x³−4p³的实际剩余表示，但p处真Kummer线不同；两分歧跳跃相差p−1。若t为该曲线p-Selmer维、z为原p处严格核维，则dim_Fp² S_barα=2z+1−t，且槽零恰(t,z)=(1,0)。完整二下降与p∞奇偶给Sel₂维数准确为一；X≤p²的真非挠点给局部非p倍证书。未推出解析秩一、Sha有限或该点必存在。

- **R1958：原CM碰撞理想与不依赖素数的分子支撑判据**：[R1958](results/R1958-original-CM-collision-ideals-and-prime-uniform-numerator-tests.md)：对任意原有理j=a/b及p>37异常，p分裂的CM序碰撞整数A=b^hH(a/b)满足p∤A；A上每个分裂素的真实次数一Frobenius主化其理想，迫所有支撑在A的范数一比的w_M次幂为1。两Eisenstein范数的分裂素支撑在a即迫p|n，合rad(n)|a或两个互素参数排全部p≡1mod3；另给Gaussian、−7及齐次版本。任意分母与高度，无全局CM表示假设；未证所有原分子满足支撑条件。

- **R1957：原Sha整下降与Weber半指标的两素数判据**：[R1957](results/R1957-original-integral-Sha-descent-and-Weber-half-index-Euler-criterion.md)：原p≡11mod12的指定Sha与点格整下降到固定E₀及真实H₃p；实际Weber点当地非p倍恰由固定递推B_(p+1)/2(0,1) mod p检测。完整两辅助素数Euler下降证明全局Kummer非零即正向Selmer一维、共轭槽零，故半指标非零直接给原v*(J)=1；一个有限非零见证时为双向判据。模7证明全部半指标特征零非零，未证变化p的本原。原最大raw格另迫次数p+1实际域上Sha[p]含Fp²。

- **R1956：原有理j的完整三进表与三整除九层单位**：[R1956](results/R1956-original-three-adic-normalizer-table-and-nine-level-units.md)：全部有理j在3处的非裂正规化子包含给必要充分表：p≡1mod3时排j≡270mod2187，另完整识别p≡7mod12的C₄行；p≡2mod3的正估值均当地可行。原p≡1mod12、整立方3|t时，九核全V上的三指定普通单位生成H₉，三处投射群恒D₂₄，四条幂零三商局部相同；正整支还迫t≡12mod243。无模四、二次域重合或分母全局假设替换，未付A_g[3]一致Selmer界。

- **R1955：原九层Eisenstein域与指定单位Selmer场**：[R1955](results/R1955-original-nine-division-Eisenstein-fields-and-unit-Kummer-extensions.md)：原p≡1mod12、整立方j<1728且k=K₃的全部重合支，无模四限制：从同一H₉给全虚四次域F′与两个K₀=Q(ζ₃)三次域，准确判别式27D、−81D，D=|disc k|。实际三条独立普通单位给H₉，合ζ₃生成H₃的全单位模立方；原九线所需L恰为β单位与两T单位的乘积，三处同一LT三扩张、p处全裂。Minkowski见证界改善为0.790√D，但其素数在H₃全裂；没有一致Selmer上界或绝对p界。

- **R1954：全部惰性素数的原CM均值与指定Sha分量**：[R1954](results/R1954-all-inert-primitive-CM-moments-and-original-sha-component.md)：对全部充分大p≡5mod6，原最高阶角色包的负向中央均值趋π/√3、正向导数均值除log p亦趋π/√3，直接CRT补齐R726漏下的9|(p+1)。保持同一原六层点差、局部向量与有理商，给全包几何非挠及秩一。在p≡11mod12的指定λ位，实际Sha维数为d₊=2⌊r₊/2⌋、d₋=2⌈r₋/2⌉；原v*(J)=1等价于正向Sha槽零且饱和有理点格的原位定位模p非零。后两项仍须证明，复非零不替本原。

- **R1953：原二九分离、完整九核与小素数三类**：[R1953](results/R1953-original-two-nine-disjointness-and-small-prime-classes.md)：原 p≡1mod12 的全部整立方，t 奇或3|t即有完整九层首核，无模四限制或有限p例外；有理立方的分母非九次幂也强制完整首核。负侧k=K₃的原H₂∩H₉=k，两条指定三次角色在3分别未歧及导子9。整支的真实反不变三类消去所有r<p²/4且未在H₃完全分裂的素理想；Minkowski只留下H₃完全分裂的实际见证，未形成矛盾。非整重合支仍有K_p=k，潜乘法分母单独保留。

- **R1952：原四层秩一单位与三挠导子平方下界**：[R1952](results/R1952-original-four-level-unit-and-three-division-discriminant.md)：原四层非满 t=16w−4w⁴ 的全部整j原异常点，不限p模十二、K=K₃或九层像，原三挠实导子D满足p≪√D log³(2D)。四次域Q(ζ₃,√(w²+2ζ₃w+3ζ₃²))在2全歧、判别式≪D；同一个普通基本单位及其复共轭共用指数，Matveev迫此指数绝对有界。合R1950，有理且(D,3p)=1时D≫p²/log⁶p，故该支D≤p^{2−ε}的全部首层排除。D是三挠交换号，与R1837原p商判别式区分；无独立D上界，主目标未闭合。

- **R1951：原三层大阶尖类型与近线性完整高度**：[R1951](results/R1951-original-three-level-cuspidal-types-and-near-linear-full-height.md)：原有理立方、三挠实导子(D,3p)=1、D≤p^{3/2−ε}时，R1950先给整性，且完整h(j)≪ε p(1+D/p)log²p log(2pD)。原固定尖点的高阶非裂尖类型平均补齐主系列，真实总一二次矩给足量原有挠包，完整共轭补谱的短整Hecke对应缩短周期门；ℓ≡1mod3p的Linnik小素消圆分尖点挠。D≤p时为p log³p，所有q≥p异常最高深度和至多一；未排跨曲线无界单首层。

- **R1950：原三辅助层逐型整性**：[R1950](results/R1950-original-three-level-principal-moments-and-integrality.md)：全部实际非CM有理立方 j=t³、所有 p>37 的非裂异常，在原三挠实角色 η=χ_{t²+12t+144} 的 (D,3p)=1、D≤cp²/log⁴p 范围内，充分大 p 迫 j 为整数。固定每个非平凡偶主系列，准确三新一次矩逐型非零；三旧用完整负根数Mellin式真相消。原同一分母素、同一三层点及尖点整格同时排空全部必需型，与显式单位首槽矛盾。直接排所列非整首层，没有分母大小条件；整数点及其余导子范围仍开放。

- **R1949：全负原三次秩的逐指定主系列**：[R1949](results/R1949-all-negative-original-rank-with-prescribed-principal-types.md)：全部原有理 j<1728、p≡1mod12、p>676 的实际异常点，对每个指定非二次偶主系列 μ，均有准确 ntp²、W_{p²}=+ 的非CM g，使同一原三次表示中央值非零、原三次线域与Q同秩。固定底纤维至多十四个有向轴，四点Kummer的Weil界使每个指定型的Gram矩阵正定；大阶 μ 还迫系数域次数近线性于p。新增水平仍随原j变化，未支付原E的相应标记，不能据此给全D高度或排全部首层。

- **R1948：四九有限分支与原反不变三类**：[R1948](results/R1948-original-four-nine-finiteness-and-anti-invariant-cubic-class.md)：原模四不满且模九入非裂正规化子的全部有理 j 落在固定亏格五纤积，跨 p 投影有限；另一最大模九退化层为 t=u³+9u−6，与四层的纤积亏格一。因而原整立方，或 p≡1mod12 且 3|t 的原有理立方，模四不满时充分大 p 迫完整九核。负侧 k=K₃ 重合支的 LT 惯性进一步强制原混合四次数域 F 的反不变射线类群有三商；整数或九次幂分母给普通类群三商。原八维 U₃、同一循环三次扩张的精确相对秩、Selmer 条件及全高度接口均付；未证明变化数域的一致 Selmer 上界或排全部首层。

- **R1947：原同尖点的近线性高度**：[R1947](results/R1947-short-integral-hecke-operators-and-near-linear-original-height.md)：R1923 的真实两覆盖、准确奇偶根数与去 p 导子 D₀≤c p²/log⁴p 内，整性及 h(j)≪p log p·min{p,(1+D₀)log p log(2pD₀)}；两固定二挠符号得 p log³p。同一尖点的大阶主系列均方、完整共轭补谱的短整对应、真实一二次矩与 HR/HL 范数下界均已支付。D₀≤p^{1−η} 时全部 q≥p 异常深度至多一，未排跨曲线无界首层。

- **R1946：全负有理原三次表示的无D窗口相对秩**：[R1946](results/R1946-original-all-negative-discriminants-cubic-rank.md)：全部原有理j<1728、p≡1mod12真实异常的原S₃标准表示τ，都存在水平nt或ntp²的非CM权二g，使L(gτ,1)非零且A_g在原三次线域与Q同秩；不限制D、分母或高度。四元数在n的全部素因子处分歧使n|tr(M_iM_j)，合原p²同余得每个环类底纤维至多二；原三次权不消。新增Steinberg位的完整Euler及一般系数KLZ均付。辅助水平随j变化，原E的相应标记仍未付，不能据此宣布全D高度。

- **R1945：不同原分解素数与完整CM整序的匹配**：[R1945](results/R1945-original-splitting-primes-and-distinct-cm-orders.md)：不限制原有理j的导子、分母和高度，R1944的实际奇数迹分解素数可选至少log p/(60·30^15)−3个，并与同样多互异的完整CM整序判别式d一一匹配；−p²<d<0、d≡1mod8、p在该序域惰。每条边是同一原满二/定向Cartan点的真实特化相遇，q整除H_d(j)分子。每阶至多十二个有标记绝对Galois轨、全部局部交数及原域赋值秩给任意顶点覆盖的下界；尚缺独立小顶点覆盖上界，未闭合主目标。

- **R1944：无导子限制的原奇数迹分解素数**：[R1944](results/R1944-original-packet-unit-equations-and-odd-trace-splitting-primes.md)：全部原有理j、全部p>37真实非裂异常，不限制导子、判别式、分母或支撑：全原极化包的奇数迹Kani分解素数并集至少log p/(60·30^15)−O(1)。同一二挠标记的十个theta最低项使全部Tate分母相对赋值消去；四个边界单位的六项关系及固定闭集逃逸给全包比例结论。各见证在整个当地分解群上δε=1，Δα≡1mod8且p惰；正整p≡1mod4时q≡1mod4且K未歧。没有这些素数的独立统一上界，主目标仍开放。

- **R1943：全商导子的实际异常素数投影**：[R1943](results/R1943-original-all-character-conductors-prime-projection.md)：任意固定A>0，存在κ_A>0，使p≤Y且至少有一个原非CM有理j满足R(j)≤p^A的异常素数，仅O_A(Y^(1−κ_A))个。涵盖全部p同余类与整、非整j，原二次商导子在24R内无额外上界。先用三维零密度分出可恢复实际j的坏表示；对每个余下商号选同一实际代表，两无极迹之差精确计其惰素，再用独立的一次零区限制商号数。只计素数投影，仍允许稀疏无穷列及超多项式支撑。

- **R1942：全有理j的伴随平滑数与实际异常对**：[R1942](results/R1942-original-all-rational-adjoint-smooth-exceptional-pairs.md)：全体原有理j、所有异常素数同余类：任意固定A>0、η>0、ε>0，在R(j)≤p^A且原商导子d_p≤p^(8√e−η)时，p≤Y的实际(j,p)对仅O_A,η,ε(Y^ε)。仅对两个三维伴随因子用KM零密度，一次二次因子保留Burgess界；原自卷积正系数和平滑数把检验长度从p²扩至p^(2u)，u<√e。坏伴随恢复至多八个j，再用R1837深度积控制每段素数重数。仍允许稀疏无穷列及超多项式支撑。

- **R1941：原整立方的稀疏二次域及实际异常对**：[R1941](results/R1941-original-integral-cubes-rare-fields-and-exceptional-pairs.md)：对原整j及全部p>37、p≡1mod12异常素数，固定j的共同真迹控制其乘积。每个D∈[X,2X]段除Oε(X^ε)个二次域外，该域所有实际j同时有异常素数乘积≤Cε(logX)^Bε；违例实际(j,p)对也仅Oε(X^ε)。有限像坏表示只恢复域，另以二同源秩界及固定S的定量整点定理逐域计j。故任意固定A下，p≤Y、D(j)≤p^A的实际异常对为O_A,ε(Y^ε)。允许稀疏无穷列，未给绝对p界。

- **R1940：原二处分类及R1935空分支更正**：[R1940](results/R1940-original-dyadic-Frobenius-and-empty-ramified-negative-branch.md)：对全部原有理j及p≡1mod4，二处真Frobenius小迹结合当地三挠分拆号，迫二分歧时p≡5mod8、v₂j=6、j/64≡5mod8及sgn(j−1728)·b≡1mod4。因此所有整j<1728的原商域在二未分歧，R1935原应用全空。原整立方偶参数只余t≡0或20mod32，分别负侧二惰、正侧二分歧；负侧三次角色二导子恰(2)，正侧f=1。无D/R窗口；剩余原点和主异常素数界仍开放。

- **R1939：原四八挠的有效四循环见证**：[R1939](results/R1939-original-four-eight-torsion-effective-four-cycle-witness.md)：原整j<1728、至少一个p≡1mod12异常时，原满四或非满四的指定八挠S₄域均有有效四循环素数q≤CD log⁵(3D)。奇分歧的完整Euler因子相消，Stark简单例外零窗与旋转特征标给L(1,ρ)≫1/logD；略负移线取得真实素数。原迹分别2 mod4、4 mod8，同商域实际深度积P满足P²≤q或4P²≤q。原D仍变化，不是统一异常素数上界。

- **R1938：原实三次有交周期、实际秩零与完整高度**：[R1938](results/R1938-original-real-cubic-intersecting-period-and-full-height.md)：原p≡1mod12、整j>1728的指定三次环类周期，在任意固定η>0下的大p、Δ≤p^(4−η)中整本原。整矩阵对轨数O(Δ^(1+ε)/p²)、近接弧长与模m环绕相位将所有交叠误差逐对支付，和Selberg谱隙矛盾；不需要基本单位或类数的单独上界。同一g真实中央非零接R1937的任意系数三次同秩及原标准旧型的完整h(j)≪p²logp。其中t≠3 mod9的整立方高度已在R1931，新处为原θ周期/秩；高度新增位置仅t≡3 mod9，详见[去重核对](notes/2026-12-06-real-cubic-height-overlap-audit.md)。Siegel阈值无效；超大Δ和首层异常仍开放。

- **R1937：同一实域双反射与原三次无导数秩桥**：[R1937](results/R1937-real-quadratic-two-reflections-and-original-rank-bridge.md)：对原非裂正规化子曲线及任意在p惰的实二次k，双反射与两组整CRT把整个负紧同调写为同一k、p处极大的真闭环面周期。于是每个同一g均有导子素于p的完全奇环类伴随非零；原偶三次L(gτ)非零单独即可经DR、BSV严格局部零及实际Galois轨道的解析子群定理给任意系数A_g在原三次域上同秩，无L′前提。指定原θ的非零存在仍须另付。

- **R1936：原八线三维投影、固定同伴与完整高度**：[R1936](results/R1936-original-eight-line-projectors-and-full-height.md)：原八线减四线在保留四正规化子标记的覆盖上有两个有理三维投影；长尖的固定首槽为(1±i)/2，真实四点差有挠即给全部有理h(j)≪p²logp及b|Mπ^(8p)。原p≡1mod12整模四非满支由R1934迫两块不可约，正块行列式固定χ₋₈；同一g的L(gχ₋₈)L(gW⁺)非零经R1933给所需挠性。这样与满四层组成整分支表示接口，双非零存在及绝对p界仍开放。

- **R1935适用性更正**：[R1935](results/R1935-hurwitz-original-cubic-period-and-height.md)：R1940已证明该文假定的原p≡1mod12、整j<1728、二在k=K分歧分支对全部D均为空。纯Hurwitz计数保留为抽象论证；原曲线秩/高度应用为空，不计新增覆盖。剩余二裂、二惰实际分支仍须处理。

- **R1934：模八整立方六CM与全部原深十六排除**：[R1934](results/R1934-integral-cubes-on-eight-Cartan-and-six-CM-values.md)：模八非裂正规化子上的整立方 j 恰为六个 CM 值；原 p≡1mod3 整异常点因此不能落在该支。作者校正后的模十六完整有理点表仅余两个非 CM 值，分母指数16与原 p>37 条件矛盾，故全部原异常点排除深十六支。立方纤维正规化为 Y²=X³+8，另给固定S整立方j集合有限；不扩大至变化S或其它二进像。

- **R1933：原八面体投影的任意系数秩零与模四强制零**：[R1933](results/R1933-original-octahedral-rank-bridge-and-forced-zero.md)：同一个原八面体投影的两中央值 $L(f\chi_{-4},1)L(f\otimes W,1)\ne0$，通过 BSV 严格 Selmer、单普通系数位及真实点的解析子群定理，给任意系数域的实际 Mordell–Weil 分量为挠；满模四时继而完整 $h(j)\ll p^2\log p$，允许 $j<1728$。另一方面 $p\equiv1\pmod4$ 的原模四非满支有 $B=C^4$、$\varepsilon_4=\delta_2=\varepsilon_p$，其一维偶扭迫上述第二值恒零。一般奇三维八面体表示的同型秩零引理亦已付；同一原点所需非零仍开放。

- **R1932：原四阶同源的正号三维表示与完整有理高度**：[R1932](results/R1932-original-four-isogeny-monomial-full-height.md)：对全部原 $p\equiv1\pmod{12}$、$j>1728$ 有理点，四阶六线减三线的实际不可约表示 $\sigma_E$ 有正中央号；一个 $p^2$ 新、$W_{p^2}=+$ 的 $L(g\otimes\sigma_E,1)\ne0$ 即给完整 $h(j)\ll p^2\log p$。原全实三次域的实际二次扭经 Zhang 得秩零，不需 $L^\prime(g,1)$；六次点域消挠与长尖 $1/2$ 首槽同时支付非整分母。尚未证明每个变化的原点都有所需非零项。

- **R1931：原三挠非分歧覆盖与小实导子下的完整高度**：[R1931](results/R1931-original-three-torsion-cover-and-full-height.md)：对原有理立方 j=t³，实际实角色 η=χ_(t²+12t+144) 的导子满足 (D,3p)=1、√D(1+log D)³log²p≤cp² 时，原9p²反型确有挠投影，完整 h(j)≪p²logp。非固定尖点的尖点差与次数O(p)的Hecke消子已付；共同负号、超大变化导子和非立方非整点继续保留。

- **R1930：原第二交叉系数的最低权 CM 端点与准确第二位**：[R1930](results/R1930-original-lowest-weight-CM-endpoint-and-second-digit.md)：同一原六分点及指定素位上，权 $p-1$ 的真实非中央值 $J_{p,1}$ 满足 $b_{h',2}\ne0\iff v_p(J_{p,1})=1$；前三个端点同读第二位，其余移动权同读首位。整 zeta 加法与完整两次返回消去进位补偿。原指定第二位非零和全部 E 覆盖仍未证明。

- **R1929：全部有理中间纤维与唯一实二次同源根域**：[R1929](results/R1929-complete-middle-fibres-and-real-quadratic-isogeny-fields.md)：在 $X_1(p^2)$ 的中间 $j$ 映射上，每个异常值恰有一个 $p(p^2-1)/2$ 次闭点；满像的整纤维为一个 $p^2(p^2-1)/2$ 次点。同源根域异常时恰有一个实二次子域，$p\equiv1\pmod4$ 时为 $\mathbf Q(\sqrt p)$；在全部实二次域的合成上准确两半分解。跨层空性仍与主目标等价，尚未证明。

- **R1928：同一挠投影下原有理 j 的完整高度**：[R1928](results/R1928-one-torsion-projection-full-j-height.md)：一个准确反型有理简单商投影为挠时，原 $h(j)\ll p^2\log p$，覆盖全部分母及无穷位。型域整迹将分母界降至二次；整数对应、低次挠消子和同一全 Jacobian 整周期给实界。两个固定二挠符号另得无条件整高度界。其余原点仍缺挠投影，未限制全部异常素数。

- **R1927：原分母平方类律与整点二次纠缠**：[R1927](results/R1927-original-denominator-squareclass-law-and-integral-entanglement.md)：p≡1mod4的全部原异常，j=A/B^p、r为B平方自由核、s=−sgn(j−1728)时，实际χ=δ₂ε=χ_sr且|A−1728B^p|=du²。共同根号仅由r模4决定；整j落两个固定负号扭，q≡1mod4的商域分歧素必q=a²+4p²n²。 r≡3mod4的非整支由R1923迫r≫p²/log⁴p；整点与其余分母仍未排。

- **R1926：原CM接触全重数的整范数界**：[R1926](results/R1926-original-CM-contact-integral-norm-and-full-multiplicity-bound.md)：同一原反型商有挠投影时，Gaussian真接触素的完整重数之和为O(p²logp)。Q有理Hecke迹、全尖整性、Z[j]范数首项及原形式积分给逐素幂界；互补层扩到所有p的奇正赋值，并对δ₂=1/χ₋₄给一个无条件Gaussian主型筛。 未控制全部j高度或一般扭的挠投影存在性。

- **R1925：原单系数与严格类、中央零的准确等价**：[R1925](results/R1925-original-first-crossed-coefficient-and-exact-central-vanishing.md)：原正标签b_h,1对全大p恒零；负标签r₋>0⇔b_h,2=0⇔真实L(f₋χ₋p,2)=0，且b_h′,1随之自动零。真整数首位同余、同一端点、Wald同平方类的偶赋值及亚凸界支付系数等价；Burungale–Tian任意p的CM逆定理加原Selmer夹含支付类群反向。 正标签仅剩b_h′,2待控；原两择一仍未排。

- **R1924：原CM端点与Robert真格的两层整消元**：[R1924](results/R1924-original-CM-endpoint-and-Robert-two-layer-integral-elimination.md)：同一原非中央I₂精确等于原六p挠点纵坐标惯性槽乘单位，指定p位赋值相同；与同一Robert真单位p²整格联立，单位行列式给rε≥2⇒B_h∈p²、B_{h+e}∈p、B_{h+2e}整。正标签另有35B_h/p²+84B_{h+e}/p+40B_{h+2e}=0(modp)。 保同一原根和单个系数嵌入，未证系数不能同零。

- **R1923：原偶导与p分歧扩展、两个固定符号的非整排除**：[R1923](results/R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md)：原实际χ=δ₂ε及互补δ₂覆盖，分别在准确共同正根数支上，非整异常都迫去p导子D₀>c p²/log⁴p，允许偶导和p分歧。取消到Steinberg时恢复全部p系数；互补偶主系列亦逐型支付。故δ₂=1或χ₋₄的全部原异常在大p时必j整，不限立方类或原分子支撑。

- **R1922：两条素数进程中的原负标签正密度消失**：[R1922](results/R1922-original-fixed-weight-four-prime-twist-density-and-negative-class-exclusion.md)：对固定级108权四f₋，在p≡11、23(mod24)中分别存在正自然密度Frobenius集，真实L(f₋χ₋p,2)非零，故充分大时原r₋=0。固定良种子、逐处Wald模型、保角色半权筛和完整整Hecke迹保证同一原对象；正标签和全部异常点仍未排。

- **R1921：小虚二次导子区间的原非整排除**：[R1921](results/R1921-original-nonintegral-exclusion-small-imaginary-conductor-all-principal-types.md)：原χ=二挠符号·Cartan商号若为奇导虚二次且p∤D，则大p的原非整异常必D>c p²/log⁴p。逐奇主系列的准确一次矩给每型一个真秩零商；同一原q、同一尖点上的整轨道格迫uψe全零，与显式两点单位矩阵元矛盾。

- **R1920：双负新空间一次矩与原分母界**：[R1920](results/R1920-actual-double-negative-newspace-central-moment-and-denominator-bound.md)：对每个奇导虚二次χ且p∤D，D≤c p⁴/log⁴p时，准确4p²-new、W₄=Wp²=−空间中有真实中央非零形式。2-sign投影、奇项Gauss完成及1/(p+1)旧空间扣除给主项4π/3；若χ来自原非整异常，则R1919分母整除实际适用。

- **R1919：原全非整分母的有限型整除**：[R1919](results/R1919-original-nonintegral-denominator-divisibility-and-all-anti-packet-ranks.md)：对每个原非整j异常点，任一4p²双负新型的原差点投影为零，就迫真实分母b整除仅依赖p及有限型的Dπ^(2p)，并有log b<2p⁴log(2p³)。超界则全部反型商都有真非挠像和中央零；未排全部商共同零。

- **R1918：原 CM 奇偶与整 Coleman 第三位**：[R1918](results/R1918-original-CM-parity-integral-Coleman-depth-and-third-digit.md)：Johansson–Newton真实中央Selmer奇偶使同一Coleman整矩阵增加一位；原Kato两整坐标在(p,X)^(r+δ)，非中央真非零I₂的指定p位赋值≥r+δ。最大raw格的正标签分支因而迫第三位及明确真整数模p²条件；未证该和非零。

- **R1917：原全部非整 j 的符号 Prym 与非 CM 新商**：[R1917](results/R1917-original-nonintegral-sign-twist-Prym-and-non-CM-newquotients.md)：对每个原非整j异常点，以实际χ=二挠符号·Cartan商号的二次扭，构造真实非挠反型Prym点；准确新水平4p²、W₄=Wp²=−的全部因子均非CM，至少一因子的标准二扭L中央值为零。p∤condχ时共同根数逐地已算；未证这些实际扭统一秩零，整支不在本条。

- **R1916：原严格 CM 类与固定权四中央消失**：[R1916](results/R1916-original-strict-CM-classes-and-fixed-weight-four-central-vanishing.md)：原指定严格类，经固定权四CM形式的真实Iwasawa余子式及局部整regulator，迫真实二次−p扭中央零；亚凸小于p²与奇偶额外位完成全大p蕴含。负标签根号正，正标签中央自动零；另给同一原类的非中央非零代数整数在指定p位至少r次可除。未得统一非零或全部E覆盖。

- **R1915：原最大 MW 格与两个独立 CM 类方向**：[R1915](results/R1915-original-maximal-MW-lattice-and-two-CM-class-directions.md)：原浅三次最大raw MW格，经真实fι前向整嵌入，与完整Tate的循环上同调格矛盾；迫负号指定普通类群非零，或正号至少两个独立剩余方向。后一支原Robert单位分量为真单位整格的p²倍；循环最小格与原覆盖缺口保留。

- **R1914：原单惰分母的相邻域与单位剩余二分**：[R1914](results/R1914-original-denominator-neighbor-fields-and-unit-residue-dichotomy.md)：同一原单惰分母上，纯p邻域单位剩余余维d=1时，原定向N是唯一二阶射线分支；d≥2时由原余循环改p方向给全部分支的真实O/p²射线商。自由辅助q的d=1正密度另证，未将其代作原分母，尚无实际数据的统一排除。

- **R1913：原六 p Robert 单位与两条交叉系数**：[R1913](results/R1913-original-six-p-crossed-Robert-coefficients.md)：同一六 $p$ Robert 单位的指定普通类群角色非零，恰等价于两条固定有理函数系数的交叉同时零。自反射、局部 $p$ 次幂核全部高层及两个系数嵌入均已付清；Euler 形式保完整整窗，尚未排原交叉共同零。

- **R1912：原浅三次的严格 CM 类与指定六 p 射线类群**：[R1912](results/R1912-original-shallow-cubic-strict-CM-class-group-gate.md)：原浅三次的实际 MW 三维与真正 CM Selmer 奇偶性，经完整七阶 Tate 滤过及两种真扭，迫两个由 $p$ 指定的六 $p$ 射线角色之一有非零普通类群；同一显式 Robert 单位的该角色分量因此为全局 $p$ 次幂。未证这两个指定分量必非零，未扩大至全部异常曲线。

- **R1910：原七核单位、同范数 CM 整数与第三短窗**：[R1910](results/R1910-original-norm-seven-unit-and-oriented-CM-collision-relation.md)：原七核给真全局单位；由同一个原 Hilbert 配对及二倍比较，得到两个 CM 域的同范数整数与两条 Lucas 同余。双碰撞还须满足同分母的第三短窗目标，所有 Wieferich/Lucas 零支保留；尚未证明全部原同余不能同时成立。

- **R1911：原定向域的分母惯性、上层单位与精确本征类群**：[R1911](results/R1911-original-oriented-denominator-inertia-and-upper-unit-residue-test.md)：原完整双深余循环在真实分母处的退出惯性已精确；浅单惰分母迫整个定向上层的指定单位剩余为p次幂。下层该型类群为零且p∥q+1时，上层普通类群恰O/p、射线类群恰O/p²，保实际G作用；尚未证明原数据必违反这些值。

- **R1909：原完整 Tate 格与真实 CM 点的全局 Kummer 截断**：[R1909](results/R1909-original-nonsemisimple-Tate-lattice-and-global-CM-Kummer-truncation.md)：真实完整Tate格在W[q]/qH(q²)上自由秩二；one-p映射的泛Tate尺度已付。原全部raw MW除法迫Kummer在conductor商中全局为零，得到指定最优θ-Heegner点的p/p²可除表；s=2最大格无条件迫p²可除。未证该原点统一非可除。

- **R1908：原 CM 特征商与两个真实局部点读数**：[R1908](results/R1908-original-CM-character-quotient-and-two-actual-local-point-reads.md)：原整个m部的最大CM特征商已精确分支；s=2原点经本原BT商和真实负前驱的两CM局部读数恰张成pW/p²，指定非CM点类仍为p²阶。最小格对齐由原负前驱的指定数字判定，未给全局CM指数上界。

- **R1907：原四 CM 的短系数窗与完整 beta 尾项**：[R1907](results/R1907-original-four-CM-short-window-and-complete-beta-tail.md)：原四CM的同一K_p给无除p的约p/6短窗；固定k₀的绝对常数保留。完整beta有理式与原多项式之间的全部3k−1个尾极已明确，原二挠平移不保持尾零集，不能由完整beta值直接排原双碰撞。

- **R1906：原全型双深反圆分角色与精确分母筛**：[R1906](results/R1906-original-full-type-anticyclotomic-character-and-denominator-support-test.md)：所有原p本位类型及全局指数1/3都给双深反圆分p主角色；p导子恰p^(2h)，实际Tate位惯性恰p^(2h−t_q)，有限虚单位系统精确判环类角色可解。给任意固定有限分母支撑造无限不合格K；但h=1时一个可自由选的辅助q总能修复抽象系统，甚至保任意固定分点层全裂。原实际分母仍是必需输入。

- **R1905：原浅三次整个 Hecke 局部商的精确 CM 指数**：[R1905](results/R1905-original-shallow-cubic-Hecke-localization-and-exact-CM-index.md)：原浅三次剩余 Hecke 极大理想的全部系数共轭均被 Savitt 真惯性类型锁回 V_m；全部泛特征回到原较小 deck，得 W⊗Â_m=Bχ。该极大理想上仅一个全歧三次 p 本位，原无权 CM 商的整个 m 部恰为 R1904 表；s=2 时指定点类的阶准确 p²。其余极大理想及全局指数仍未控制。

- **R1904：原无权 CM 迹的 Hecke 序与未整闭包真商**：[R1904](results/R1904-original-unweighted-CM-Hecke-order-and-unsaturated-Mordell-Weil-quotients.md)：全部原最小无权 CM 迹在指定本位恰生成原 Hecke 序 Bψ；证明用真实算术 Lie 格及较小 deck 的自由秩一性。浅三次未整闭包商有精确两种窗口：s=1 迫原无权商 p 秩至少二，s=2 迫指定点类阶被 p² 整除；极大黏合指定坐标也有精确格。仍无全局指数上界。

- **R1903：原双深余循环、不投降与 Stark 根的真单位范数**：[R1903](results/R1903-original-double-depth-cocycle-capitulation-and-Stark-root-unit-norm.md)：原双深环类指定因子 N 上有全局真实 O/p^(2h) 余循环及普通类群满商；理想延拓准确读出 p^(2h−1)κ，故 κ 检出的原类在该层不投降。忠实单位范数指数等于该投降核，迫原 Stark 单位的 p 根属于上层真单位范数格。条件仅针对指定 N；没有全素数失败定理。

- **R1902：原四 CM 碰撞的真实 Hecke 载体与有权 Cartier 边界**：[R1902](results/R1902-original-four-CM-collision-Hecke-carrier-and-weighted-Cartier-boundary.md)：原四 CM 列的两个碰撞坐标是指定 Γ₁(36) 尖形式的真 T_p 首槽；清极后准确需 Hasse³，商落在四个固定权二十形式中。三级 eta 字典锁住源半点，完整 T_d 在下降 CM 邻点引入新极；双碰撞的有权 Cartier 迹为 −dlog v，但该权尚未由原允许输入支付。未证两坐标全素数同时零不可能。

- **R1901：原双深环类分裂与实际理想幂筛**：[R1901](results/R1901-original-double-depth-ring-class-splitting-and-ideal-power-test.md)：原整 j、p≡1 mod12 的射影矩阵 Cartan 坐标模 p^(2h) 是真角色，迫导子 p^(2h) 的整个环类正合列分裂。理想 p^r 次幂须满足准确反变单位同余；若反圆分本位指数 a>0，普通 p 类群须有阶 p^(a+2h−1) 循环商。每个 p 可显式造无限多个不合格二次域，仍未排该 p 的全部域。

- **R1900：原非 CM 闭点迹的阶 p 轨道筛**：[R1900](results/R1900-original-nonCM-closed-point-trace-and-unipotent-orbits.md)：原非 CM 闭点在其 j 域的射影模 p 像若含阶 p 元，则完整最小有理迹在指定活跃非 CM 简单商无挠像中消失；等价于相对点次数被 p 整除。证明保原全配对分支、真实 cuspidal projector 与 B_im，再由一次重数回原 C；不排 degree-one 有理点。

- **R1899：全部原 CM 迹整性与真实 CM 指数**：[R1899](results/R1899-all-original-CM-traces-integrality-and-actual-CM-index.md)：全部原 CM 最小无权有理迹在原非 CM 简单商均为 β 的各 p 位整倍数；异 CM 域迹精确为零，同域 p 正导子迹挠。完整 toric 重数一、原坏处 1/4 单位及好处轨道次数给真实有理 p 整对应，故实际 [H_im:H_CM] 也满足 R1897 的负系数行列式下界，浅三次 vπz=4 迫 p² 整除。仍无原非 CM 有理像的统一指数上界。

- **R1898：原全除法塔与最小反圆分底**：[R1898](results/R1898-original-projective-division-tower-and-minimal-anticyclotomic-base.md)：整 j、p≡1 mod12 的原全部射影 pⁿ 除法域，在 p 位与导子 pⁿ 环类域精确相同；于是得到处处未分歧、p 全分裂的三维开 pro-p 商，有限层次数 p^(3n+O(1)) 且导出长度无界。所需底可缩至原 P₁K⁻∞，是 H∞ 内含 P₁ 并吸收全本位塔的唯一最小底；仍无排除此商的统一定理。

- **R1897：原有理盘点的 MW 系数与真实原像指数**：[R1897](results/R1897-original-rational-disc-Mordell-Weil-coefficients-and-required-index.md)：在真正 X₁(Q) 原盘点上，原简单商的 MW 系数属于同一 F₀；全原有理点的归一化对数整性给系数格下界，实际点达到。浅三次 vπz=3、4 分别迫真实原像指数被 p^f、p^(2f) 整除，允许非极大 order；只有本位整闭包有精确指数等式。尚无原像指数的统一上界。

- **R1896：四 CM 原有向碰撞的二次整除与固定级数坐标**：[R1896](results/R1896-original-four-CM-oriented-collision-and-fixed-series-criterion.md)：原 D_Q 的真实符号由二挠互反显式固定，D_Q=0 恰为指定二次式整除首一 L_p。原不变微分递推、Jacobi 加法与 Lagrange 给固定幂级数的两个余式坐标；末端 h_n/p 有完整有限域求和，保原三个必要零。尚无两坐标共同非零定理。

- **R1895：真正 whole 上全部高关系的准确起始位**：[R1895](results/R1895-original-high-relations-on-actual-whole-inputs-exact-depth.md)：原 J_h 在实际整 whole 上经任一原行提升所取值的理想恰 p^(2+⌈d/3⌉)W；以同一个 LT 关系乘原惰性 Frobenius 迹及显式整 whole 达到。d≥5 的第三位全自动零，最早第五位；不能把商类 W₂ 的第三位差当作合法输入矛盾。

- **R1894：原深分歧完整总行消去高位周期**：[R1894](results/R1894-original-deep-period-elimination-and-three-complete-coordinates.md)：在 d≥5 的真实浅三次分支，以原 H 的唯一近根 μ²=M 代 A，误差乘 U₋ 已在 p²O；完整原 N+δD 等价于三个明确坐标。选根由原第一周期符号确定，全部 GH、正 p 返回和同一 δ 均保留；未证明三式必不合。

- **R1893：整支实际商域上 lawful good 与两个全局测试的边界**：[R1893](results/R1893-integral-lawful-good-twists-abstract-Selmer-multiplicities-and-height-gate.md)：整 j 的原 E 在 K 及全部扩域/二扭根数均正；明确局部交换像和 Q 上无条件 p 奇偶性。深层抽象 Selmer 偶重数已由首层、配对及非规范分裂决定；非整分母迫 h_F/p→∞，使同源高度估计渐近自动满足，未给绝对 p 界。

- **R1892：非零原 Brauer 求值的有理参数曲线必须付 p 可除类与二次亏格**：[R1892](results/R1892-rational-Kummer-curves-with-nonzero-evaluation-need-p-divisible-class.md)：原乘积 Kummer 的十九条零求值有理曲线在度≤12域张满 p-unimodular NS；交点 corestriction 迫非零常数类的像曲线为 p 倍类。零平方纤维不可约性排掉边界，故算术亏格至少 p²+1；不排高奇异有理曲线或一般有理点。

- **R1891：原图商 Kummer 的准确 Brauer 降层与全局拉回消失**：[R1891](results/R1891-original-graph-Kummer-Brauer-depth-drop-and-global-pullback-cancellation.md)：实际整超越格给图商的几何不变量及算术 Br/Br0 的 p 主部分均恰循环 p^(h−1)，乘积为p^h；明确自杯积代表付算术下降，度≤12的 NS 劈裂排代数 p 挠。原阶p乘积类在全图商上拉回零，h=1时无替代类；图商超越格也排一切几何乘积 Kummer 同构。

- **R1890：原扭曲 Kummer 的精确 Brauer 深度与实际 toric Selmer 差**：[R1890](results/R1890-original-twist-Kummer-Brauer-depth-and-actual-toric-Selmer-difference.md)：唯一二扭 ε 的算术超越 p 主部分循环，阶为原 Cartan 深度 p^n；归一类势好位求值零、每个分母位满射。R301 的整性运输延至原 p^n 层；非整时独立二扭上的实际点检出全部分母局部差，单一 q≡−1 时实际生成 Selmer 循环商 p^n。没有跨 E 的矛盾。

- **R1889：全部原普通双切接触差非挠及完整轨道秩下界**：[R1889](results/R1889-all-ordinary-bitangent-contacts-nontorsion-and-orbit-rank.md)：在三次域合成的全部二次扩张合成中排奇挠；标量四层像下的八层反证把假想接触挠压到四阶，原正规 C3 与二挠 theta 关系排之。全部27条非有理双切的指定差非挠，每个完整共轭轨道秩至少二；尚无原 p 连接非零或 p 饱和界。

- **R1888：原图 Kummer 的有理水平笔与共同有理二扭匹配点**：[R1888](results/R1888-original-rational-Kummer-pencil-and-matched-quadratic-twists.md)：范数零平方类经有理 nef 化给横截异常曲线的亏格一笔；反射惯性正规生成整图覆盖，Faltings 产生 Q 上两指定二扭的匹配非零 Kummer 类。角色可相继独立并同时满足任意有限地方的 p^a 可除性；原 E 两点在双二次域独立且联合分点域仅 p²。没有统一禁止该匹配的定理。

- **R1887：全部三次域合成的确切挠群与原27条普通双切**：[R1887](results/R1887-original-cubic-compositum-torsion-and-bitangent-hyperflex-exclusion.md)：原异常 E 在 Q(3∞) 上恰有 E[2]；原三fold/Jacobian 恰有 J[2]。完整二进估值排 DLNS 四挠参数族，群论及唯一七挠参数排奇挠。全28双切至多一条超拐且只能为唯一有理线，未据此替代绝对 p 界。

- **R1886：实际MW联合分点域与全p>37四次域判据**：[R1886](results/R1886-actual-Mordell-Weil-Kummer-fields-quartic-test-and-Cartan-field-recovery.md)：真实图同源拉回由Abel同调证几何连通，HIT产生两独立原E点，联合p分点域仅p²。已刊全GL₂/N/指数三分类给满像当且仅当所有quartic两点联合满p⁴，缺额quartic域交恰原K；同一Q quartic也给三/四次域上的真两扭点。原双切非重合接触无限阶，指定连接类仍未非零。

- **R1885：共同Q三fold的类数多重极化与唯一Q双切**：[R1885](results/R1885-common-rational-threefold-class-number-quartics-and-unique-bitangent.md)：从原Θ图及必要时2图构造同一X/Q；负属/偶型给h(−4p)/4、h(−p)/2、h(−8p)/4−O(1)个几何不同主极化。真实椭圆度与短方向平面证明不可分解及区分类；真模2正规C₃排超椭圆并固定唯一奇theta，给Q平面quartic、唯一Q双切与次数≤12共同双切域。二次Torelli扭可变，无绝对p界。

- **R1884：共同图曲面的全部Q形式类型与原始极化**：[R1884](results/R1884-rational-forms-of-common-graph-surface-and-dihedral-polarizations.md)：真Hom(E,A)=Z²给有限整τ，分类为两共轭二扭的乘积或End_Q^0=Q的简单二面体型。控制原符号域K的类域构造实现Gaussian/Eisenstein型，分别恰p≡3 mod4、p≡2 mod3；原始有理极化类型(1,p²)、(1,3p²)。小几何RM判别式不能经换Q形式变成Q上实乘法。

- **R1883：R1360三固定基析取的水平重证（非新增条件）**：[R1883](results/R1883-original-even-units-and-fixed-three-base-Wieferich-alternative.md)：完整水平驯符号与真实三同源差复得 [R1360](results/R1360-original-equal-index-three-fixed-Wieferich-alternatives.md) (TW.1)。两个基恰为旧θ₋₁的逆及ω²θ₂的逆；已注明准确换算与去重，后续不得重做该析取。

- **R1882：完整水平驯符号、真整数变差与三个有向零条件**：[R1882](results/R1882-original-horizontal-tame-symbols-and-oriented-Fermat-quotients.md)：以Lichtenbaum真实Brauer评价及Vostokov完整临界窗给 $\operatorname{Im}\sum_S K_p(S)\delta(u_S)$；挠提升到原整数的全部移动零/固定极变差精确补回。原三次Cartan差及真正负参考分别强迫 $\Delta K\operatorname{Im}\delta(a+\omega^2)=0$、$\operatorname{Im}(D_Q\delta U_1)=\operatorname{Im}(D_Q\delta U_c)=0$，保四半点有向和、同一p和原c；没有以非根性排Wieferich。

- **R1881：全部真实坏p槽为零、四位Hecke商及非零谱长**：[R1881](results/R1881-true-cleared-weight-bad-p-vanishing-and-four-digit-spectral-length.md)：同一Tate尖原KS常数1/m与literal Hasse幂精确相消，full-p真实幺群在特征零杀pN槽，无损除p。清极 $K_r=2p^r+2$ 给 $T_r/(T_p)\twoheadrightarrow A_l/p^{r+1}$（r=2,3）；K₃所有a_p零点由实际剩余惯性角排除，得谱长≥4(2h+1)，浅三次≥28。权2p一次返回的精确误差及完整Ny仍保。

- **R1880：真实清极权2p²+2的全纯三位Hecke实现**：[R1880](results/R1880-physical-cleared-weight-three-digit-global-Hecke-realization.md)：原bounded核给 $J_h=R_h^{p+1}\bmod p^3$；全部原SS节点、三CM及cusp整性已付，最大二阶p数字极由真实N=0 pure normal消去。得到真正 $R_K^{gl}\to T_{K,\chi}\twoheadrightarrow A_l/p^3$，并定原CM截面仅精确相合三位。权2p与K的实际第三位差保同cyclotomic类两素槽及literal Hasse卷积；不能把K型理想当作权2p型。

- **R1879：原对称Miller核、两轴有限Fourier与共同插值**：[R1879](results/R1879-symmetric-Miller-function-and-true-single-high-Fourier-duality.md)：构造双有理 $\mathscr M(P,w)$，全域混合对数导数−B，给两原轴F/G所有p槽的Fourier互反。唯一 $Z_R\in L(p[-R])$ 同时插值原四行，精确满足 $DZ_R+x(R+r)=B(x(r)-x(R))/M_R$；保原Kronecker双盘两个p−1端点及所有乘子卷积。局部互反本身不排完整cross。

- **R1878：真实含幺whole商、原行三位门与指定迹差**：[R1878](results/R1878-true-unital-whole-deformation-quotient-and-third-trace-digit.md)：由正则低权格得 $S_{\rm act}=S/\operatorname{Ann}(q)$，运输真实乘法而不冒用O乘法，保原低权全局表示；与权2p高环基变恰模p²。原完整两位行可过此商的三位提升恰d≥7，严格强于d≥5容量；每个提升在真W₂上读同一高迹关系为 $p^2\bar u_g(0)F_3\ne0$。缺原第三位高权协变，非Ny排除。

- **R1877：原指定非挠点的两臂比超越与满活跃奇商有限**：[R1877](results/R1877-true-period-ratio-transcendence-and-finite-Hecke-whole-quotient.md)：逐箭头核原Serre tensor/image、固定系数槽和实际good Hecke，得到同一Q简单因子的代数Lie满射。指定点版p-adic analytic subgroup theorem给投影不落任一代数线；以实际odd算子将 $q/\sqrt M$ 代数化，消除原生成元共同标度，得 $x_\psi z_\psi\ne0$、$x_\psi/(z_\psi\sqrt{M_\psi})\notin\overline{\mathbf Q}$。故真实满活跃商 $I/((Mz^2-x^2)I^{-1})$ 有限，浅三次d有限但无统一上界。

- **R1876：实际whole的最大完整Hecke商及素域四槽**：[R1876](results/R1876-maximal-full-Hecke-whole-quotient-and-third-digit-capacity.md)：在原负纯格 $\Lambda$ 上，$\Lambda/(\mathcal M+q\mathcal M)\simeq\mathcal O/(M-A^2)\pi^2\mathcal O$。若 $d=v_\pi(M-A^2)$，保 $p^2\ne0$ 恰 $d\ge5$，而whole模 $p^s$ 保q恰 $d\ge3s-2$。三位容量的四槽全在 $\mathbf F_p$，尤其要求 $(-c/p)=+1$；真实两位完整Abel行通过此商恰要求 $d\ge4$。CM自由增广另保，未添加未证的第三位迹协变。

- **R1875：真whole输入的中权四次返回与完整补偿**：[R1875](results/R1875-actual-middle-fourfold-return-and-whole-compensation.md)：由真实Rankin–Cohen整同构运输 $A=(T_p^{mid})^2$ 和 $P=(T_p^h/p)^2$，在同一三维负链读 $C=(A-P)/p$ 的行列式首差。指定整whole $\Omega_w$ 给 $f(A^2\Omega_w/p)=-F_3\overline{G_m(0)/p}$，并独立于同剩余运输的选择。若中权深度一则返回确不属whole；补回原 $P^2$ 后该单位精确抵消。

- **R1874：非自对偶两轨道、真实单高交叉与全几何Hasse单位**：[R1874](results/R1874-original-single-high-cross-and-geometric-Hasse-residues.md)：所有实际原标记/参考对满足 $Hf_If_{I^*}=Af_Jf_{J^*}$；整个 $p\times p$ Kronecker矩形给其单高形式。规范化真实Miller函数满足 $M_Q(T)=c^2$，并给两阶全局Cartier恒等。$J=-BK/H$ 满足 $DJ+x=B/H^2$，所有几何Hasse点均有 $KU=1,U^2\in\mathbf F_p^\times$。四个单高系数保同一 $Q+T$ 与各自 $-Bc/2$ 端点，外点校正仍须保O处新主部。

- **R1873：任意随动有界次数闭集的一致全包逃逸**：[R1873](results/R1873-uniform-escape-from-moving-bounded-degree-Siegel-subvarieties.md)：用度B方程的自证有限参数化、Hardt有限分片和固定环境中的同伦得到有限个整单值群共轭类。proper单值部分落有限个固定Humbert面；full部分可统一选择真正Hecke素数，其自交降维且次数统一有界。对维数0、1、2归纳，得 $\sup_{E,C,Z:\deg Z\le d}|\mathcal P(E,p)\cap Z|/|\mathcal P(E,p)|\to0$。覆盖任意复非CM E，说明单靠有界次数几何仍不足排实际有理异常。

- 此前已登记结论的完整历史索引及其分卷入口见[至R1872索引档案](results-index-archive-2026-12-04-through-R1872.md)。各条完整证明仍在 results/ 的原文件中。

