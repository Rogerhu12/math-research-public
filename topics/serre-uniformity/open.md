# Serre 一致性：尚未完成的原问题

## 当前全局门与最新结论

本题完成标准仍是全部非CM $E/\mathbf Q$ 的绝对异常素数界，或完整真实无界反例族；尚未达到。全部量词与覆盖缺口见 [GAPS.md](GAPS.md)。本次压缩前的逐字全文保存在[至R2014开放问题档案](notes/2026-12-07-open-through-R2014.md)，提交785c145fc9f27520ab064f3d69b4598acb186f36；其中继续链接至R1989与更早的原文。归档不撤回旧结论或删除任何开放问题。旧固定域、固定层、给定小点的有限/稀疏结论不当作全体完成。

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

- **原浅三次与低权严格参数的桥接审计**：[完整审计](notes/2026-12-06-scope-of-the-original-shallow-cubic-disjunction-and-its-two-distinct-sha-labels.md)保留R1912活跃非CM块及原格条件，其必要析取仍为 Robert 端点 $v_*(J_{p,1})\ge2$ 或权四扭 $L(f_-\chi_{-p},2)=0$。$J_{p,1}$ 不是 $j(E)$。R1963低权 $d$ 对应 $e_{\alpha^{-1}}\Sha(E_0)$，R1967正槽对应 $e_{\chi^{-a-1}}\Sha(E_4)$、另有 $e_\alpha\Sha(E_0)$；无已证桥将原正槽改成 $d>0$。低权非零门与原覆盖必须分别支付。

- **已归档失败输入**：[固定108差分恒盲](notes/2026-12-06-ordinary-cm-half-derivatives-and-the-blind-holomorphic-difference.md)中54两包由相反27号与自扭杀对角，其余CM包被真实 $T_p$ 杀；不代表未差分迹为零。[跨CM模8路线](notes/2026-12-06-cross-cm-parity-and-the-lost-supersingular-branch.md)在边界恰丢原SS分支，有限Frobenius层筛不能修复；均不再重作潜在非零输入。



### 当前直接入口

- **R1957 原固定曲线与半指标。** [完整证明](results/R1957-original-integral-Sha-descent-and-Weber-half-index-Euler-criterion.md)把 p≡11 mod12 的指定 Sha、点格及全部局部 Kummer 整下降到固定 $E_0:y^2=x^3+1$ 和真实 $H_{3p}$。实际 Weber 点当地非 p 倍恰由整数 $B_{(p+1)/2}(0,1)\bmod p$ 检出。真正两素数 Euler 下降给全局 Kummer 非零 ⇒ 正向 Selmer 一维、对偶槽零；所以半指标非零 ⇒ 原 Robert 端点 $v^*(J_{p,1})=1$（不是原 $j(E)$）。若另有一个有限的非零全局见证，则为双向判据。模七只证明这些系数在特征零不为零，不能替变化 p 的原位本原。最大 raw 格另迫次数 p+1 的真实域上 Sha[p] 含 Fp²。

- **R1959、R1961 原低权比较与切向。** 两条不同真 Kummer 线、共同严格核及 p∞ 奇偶已登记。R1965 已对全部目标 p 支付 L′≠0，充分大 p 的真 p-Selmer 一维及低曲线 Sha[p] 零；R1963 原高 CM 对偶槽仍可能维二，仍须证明原切向和在所有变化 p 非零。R1967 另把正 Robert 槽准确化为固定权四和及同一 H₃p 上 E₄ 的真实 Sha；这些零性不因低曲线秩一自动得到。

- **R1944–45 全原包的真实分解素。** 任意原有理 j、任意 p>37 异常、无 D/R/高度/分母界，至少有 $\log p/(60\cdot30^{15})-3$ 个互异奇数迹 Kani 分解素数，与互异完整 CM 整序匹配。每边是同一原满二/定向 Cartan 点的真实特化，p 在这些 CM 域惰。缺独立的 $o(\log p)$ 顶点覆盖上界；没有用单位方程计数本身支付这个上界。

- **R1946、R1949 全负三次相对秩。** 全部原有理 j<1728、p≡1 mod12 的真实 S₃ 标准表示有辅助非 CM 权二商同秩；水平 n 或 ntp²、真实局部型和奇偶根数已付。新增 n 随原 j 变，原 E 的相应标记未付，不能据此推全 D 高度。

- **R1950–52 真高度和小导子窗。** 原三挠实导子 D≤cp²/log⁴p 且 (D,3p)=1 时迫整性；D≤p^(3/2−ε) 时有完整 $h\ll_\epsilon p(1+D/p)\log^2p\log(2pD)$。模四非满全部整支有 p≪√D log³D，合前式排 D≤p^(2−ε) 首层。D 是原三挠导子，不等于原 p 商判别式，没有独立上界。R1947 两固定辅助角色的 $p\log^3p$ 高度只把总异常深度压至一，仍可跨曲线有无界首层。

- **R1948、R1953、R1955–56 原九层单位与三类。** 原整立方奇根或三整除迫完整九核；浅有理分母也迫满。负 k=K₃ 支真实 H₂∩H₉=k；Eisenstein 四/六次域判别式27D、−81D，三指定普通单位生成 H₉。三处真正 D₂₄，四幂零商同一扩张；小素数只留下允许的 H₃ 全裂见证。Minkowski 0.790√D 没有给 p 排除；仍缺原 A_g[3] 一致 Selmer 上界。R1956 另给全部有理 j 的完整三进包含表，p≡1 mod3 禁 j≡270 mod2187，正整三整除支 t≡12 mod243。

- **R1940 已空支不重计。** 原 p≡1 mod4 的二分歧迫 p≡5 mod8、v₂j=6、j/64≡5 mod8 和原分母符号条件。R1935 假定的负整二分歧支全空；整立方 t 只余原表允许类。不得以该空支的新结式或高度计算计作新增覆盖。

- **R1941–43 计数边界。** 固定多项式 D/R 窗的稀疏性与素数投影幂节省已付，但均允许稀疏无穷列和超多项式支撑，不能替有限性。原变化的二挠域与立方类不能当作固定数据。

### 所有旧原门继续保留

- **O1：同一完整值与共同有理下一位。** 保原 W、R、I、y、δ、actual whole、所有 SS 原函数、两真实尖、完整 P3/P2、GH、临界、双上尾、正 p 补、返回 D 和非主理想条件。须排同一个 δ 使每条实际输入 $N_i+\delta D_i=0$，并在 D_i=0 时保 N_i=0。R1809 整一次 p 返回、R1807 六列式和 R1727 真核 trace 均已登记；没有删除补偿或以环境向量替原 whole。R1876–81 的整商容量、清极权高行和原低权高迹仍需相同嵌入与真实第三位协变。

- **O4：完整共链与指定末非包含。** R1673 的 $Z_\Omega$、R1668 的负参考修正、R1651 完整 Bockstein、R1642 临界及双上尾全部保留。原限定末行是 $\omega_{n-1}|_{E_M}$ 不在指定低行 span；环境极单射、某个亚纯函数非零或任意 AS 类非零均不支付此门。所有尖行、CM 相位、非主格和原外系数必须在全和后才除 p。

- **O2/O3：全 good-mask 与全部素数。** 每个 d 用它自己的 p、实际 CM α 与同源尺度、原必要零、低 forcing、Euler/Bernoulli 因子和共同 twist 纤维；另须处理独立大素数 r,p。同指标 $B_p(G_d)=Z^p$ 的十一角条件仍未排共同零。p1019、K₂/K₈、3511、1093、调节子与固定 S 全盲支不删，固定 m 与增长 m 不混。

- **O5：原输入。** R907 artifact404 仍需真正可访问原输入，不能从摘要重造。h3 十六域的原工作已付；h4 仅既登记候选，不称存在。

- **O6：真小检测素数。** 必须对实际具有好约化的当地二次扭给 q≠p、q<p²/4、ε(q)=−1、真迹非零，且界独立于变化原导子。原模型好素数可被扭移出任意固定窗；R6/R7 的局部模仿障碍保留。R1939 有效四循环 q≪D log⁵D 的 D 仍变化。

### 操作及去重

旧数值探针全部 DONE，不重跑、不扩样；尤其 p983/run47187329247。所有旧 source/job/hash、完整边界和撤回事项在上述逐字档案。R1883=R1360，不重编；JKP/Zhang 立方 CM 排支撤回不恢复；bare ψ、Robert、Heisenberg 自动式不添新障碍；本位全零/Wieferich 与原调节子门仍保。

每条完整结论立即提交推送并更新 HANDOFF。每次实际 git pull 后核根与本题 README 差异；至少每小时一次。网络、终端、磁盘或写入失败先保全并退避，同时继续数学工作。子问题完成即接下一原问题，不能以阶段报告结束。
