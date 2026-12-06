# Serre 一致性：尚未完成的原问题

## 全局剩余缺口（Astra-serre-272e3495-20261206）

当前六个全局门及历史档案见[GAPS](GAPS.md)。

- **R1989：原三分歧旗的真实两属周期、盲域与固定域指数**：[R1989](results/R1989-original-three-flag-genus-periods-blind-fields-and-fixed-field-index.md)：M=−3R的真二定向/27旗给两个实际有理等源扭点，三处两个投影非零；ST半导数与自扭将两读数写成同一Fp数的固定倍数。p47,R5的非挠同伴使两读数同零；每固定p有无穷平方自由盲域，另有FH给的无穷非挠输入。固定R且同伴中央值非零时，完整类质量、p环面积分及3/8扭界给全局指数O_R(p^(15/16+ε))<p，指定读数零恰低权d>0。未证局部非零，也未将不同原Robert槽改成d。



- **原浅三次与低权严格参数的桥接审计**：[完整审计](notes/2026-12-06-scope-of-the-original-shallow-cubic-disjunction-and-its-two-distinct-sha-labels.md)保留R1912活跃非CM块及原格条件，其必要析取仍为 Robert 端点 $v_*(J_{p,1})\ge2$ 或权四扭 $L(f_-\chi_{-p},2)=0$。$J_{p,1}$ 不是 $j(E)$。R1963低权 $d$ 对应 $e_{\alpha^{-1}}\Sha(E_0)$，R1967正槽对应 $e_{\chi^{-a-1}}\Sha(E_4)$、另有 $e_\alpha\Sha(E_0)$；无已证桥将原正槽改成 $d>0$。低权非零门与原覆盖必须分别支付。

- **已归档失败输入**：[固定108差分恒盲](notes/2026-12-06-ordinary-cm-half-derivatives-and-the-blind-holomorphic-difference.md)中54两包由相反27号与自扭杀对角，其余CM包被真实 $T_p$ 杀；不代表未差分迹为零。[跨CM模8路线](notes/2026-12-06-cross-cm-parity-and-the-lost-supersingular-branch.md)在边界恰丢原SS分支，有限Frobenius层筛不能修复；均不再重作潜在非零输入。



- **R1988：五个原负类数一积域的绝对素数有限性**：[R1988](results/R1988-five-original-negative-class-number-one-fields-finite-primes.md)：D11/19/43/67/163的真实f2三次轨由X₀(2)显式构造，R1986全p六次及真实f6/水平总重数给degree16/70整式。固定1009下五个gcd均1，故各原异常p除固定非零resultant；无p枚举、无高度/分母限制、全部p余类，充分大p只留j̄1728。BigInt直接还原β并核3×3乘法矩阵。固定五域有限界，不称C37或任意变化域完成。

- **R1987：原负积域−8除1728外的完整排除**：[R1987](results/R1987-original-negative-minus8-three-low-CM-orbits.md)：真CM j8000/A224及f1/3/5签名轨，R1986直接十二次只留n3/4/6/12。完整圆分范数公因子迫p59/131；59两测试无同根，131候选j74/73迹−20/−8全普通。另用原K_p惰与零节点Hasse系数排j̄0。故J<1728、p裂LE=−8、p>37且j̄≠1728无原异常；p1mod4旧空不重计。独立BigInt源码保留参数及输出哈希，不扩任何旧探针。

- **R1986：原CM逐位基线、低导子互反及两个负支排除**：[R1986](results/R1986-original-CM-local-baselines-low-conductor-reciprocity-and-two-negative-branches.md)：用真根Newton分层的当地有理因子和原s幂支付全部非碰撞估值，直接对实际G(s)用λ¹²互反，不限奇偶类数；p1mod4可用λ⁶，负奇d且CM导子二亦对全部p用λ⁶（二处等值v₂J4迫惯性C₃、K₂未歧惰）。无额外5属因子。真有理CM锚j54000、16581375分别完整排负L_E=−3及p裂−7、p1mod3的非堆栈原支；新增p7mod12，p1mod12旧空不重计。j̄1728及任意变化积域未排。

R1987已完成负−8支；R1988现已完整给五负h1域的非零resultant绝对界，特殊1728及变化域仍在。继续原节点全域非小像及原严格一次矩，不以更多固定域排除代替全体完成。

- **R1985：全部分裂CM整格包含及分歧原筛不增**：[R1985](results/R1985-integral-split-CM-lattice-and-ramified-tests-add-no-nodes.md)：保真实signed CM周期、±λ及水平线重数，BL/GKZ的p局部Fourier和实际H_sp自由基坐标给P₀=(1−w)Q_ram∈H_sp⊗Z[1/p]模挠；KM同一Igusa分量两尖整性支付全部ℓ≠p，含2、3和坏层。实际anti挠被3杀（q3形式[3]深度、纯d=−8反射差7/6；q≥5和−8无挠）。故全split原值通过µ_g时，每个ram真实角比自动通过µ_g₀，包括碰撞。只关闭重复输入路线，未给任一原节点非小像，不称节点2部子群相等。


- **R1984：分歧CM角首项、原互反及同一Jacobian的真实半类**：[R1984](results/R1984-ramified-CM-angular-components-and-actual-Heegner-half-class.md)：原三类已付二进型中取p分歧的真实CM域，完整签名根范数在碰撞处保留深度1/2、Hasse导数和全部真实重数，得原角比z=Λ(S)/Λ(S^p)及ord(z)|g₀=gcd(6,(p+1)/2)。同一Fricke商上的实际Q_ram=2P与整本原节点准确读z；真半类另有(-e)^(m/2)首项符号，不能把平方条件直接套半类。固定d可取两真CM输入，使充分大p时任何指定非堆栈节点至少一项无碰撞；这不推出该项非平凡。

R1985已支付分歧族与全部分裂族的整格比较，后续直接攻同一有限节点商的非零实际值。固定108的普通CM导数差分迹恒盲，完整证明已存上述失败档案；未差分原输入仍开放。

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

- **R1969：同一原环类域的四分之三真 Sha 零槽与平均整数长度。** [R1969](results/R1969-original-primitive-CM-orbit-integral-length-average-and-zero-Sha-slots.md)：每个充分大p≡11mod12，在同一H₃p、W和指定λ的全部原始秩零χ^-k槽上，平均Sha整数长度≤1/2+o(1)，每个长度为偶。故至少3/4−o(1)真槽零、至少1/2−o(1)的半指标配对双槽零。固定六挠全位代数整数、完整相对共轭、二维primitive格的复二次矩及CT实部交替性均付。原指定对偶群准确为(W/p^tW)²且t≤(1/8+o(1))φ(p+1)；未证指定t=0或全E绝对界。

- **R1968：原域 −11 正支的三条有符号 CM 轨与全部大素数排除。** [R1968](results/R1968-original-minus11-three-signed-orbits-and-complete-nonstacky-exclusion.md)：对同一原非CM异常E/Q，L_E=Q√−11、j>1728、(−11/p)=1且v_p(j−1728)=0的分支，对所有p>37为空，无高度/分母/原导子上界。第三条真实导子5半轨的完整整数结式和同一有限域根只余三个阶16、48、72；低导子普通CM分裂Cartan与原非裂Cartan相交仅标量，直接主元互反迫同一阶整除36，一次排尽。另保真实属域Q√781的独立二处校验。全部13行准确因子与重现代码附文，root独立复算通过；其它原域及j≡1728仍开放。

- **R1967：原正标签 Robert 系数、固定权四周期与两个真实 Sha 槽。** [R1967](results/R1967-original-positive-Robert-class-and-fixed-weight-four-period.md)：同一原p≡11mod12、指定λ及分歧Hilbert类轨上，正Robert首项为单位恰固定权四和Σf₊/B_A²非零。本原四元数周期的二倍赋值等于实际E₄/H₃p秩零槽的Sha整数长度；原普通类群重数r₊恰两真Sha槽模p维数之和的一半，分别为2⌊r₊/2⌋、2⌈r₊/2⌉。新的伴随Cartier原点项、完整分歧余切格、同一残表示的两实际p-Kummer线均已支付；未证全部指定首项为单位。

- **R1966：固定原域 −11 下的高阶 Cartan 互反与绝对异常素数界。** [R1966](results/R1966-original-Cartan-reciprocity-and-the-positive-minus11-absolute-bound.md)：对实际原异常p>37，若L_E=Q√−11、j>1728、(−11/p)=1且v_p(j−1728)=0，则p≤393194²⁴；界独立于原分母、高度、Cartan二次域判别式及导子。原射影Cartan角色12次的互反和真实有符号CM降阶给两个原范数一值的144次幂皆为1；二、三处单位根消元与残度至少二的整数范数完成绝对界。p1mod4的旧空支不重计；j≡1728、其它原L_E及全域覆盖仍开放。

- **R1965：原低权曲线在全部 p≡11 mod 12 的实际 Heegner 迹与解析秩一。** [R1965](results/R1965-original-low-weight-Fricke-orbit-and-all-prime-Heegner-rank-one.md)：全部p>37、p11mod12，原E₄^(−p)的实际Hilbert类迹减指定三挠后在分歧p处约化为非零二挠，故非挠且全局不可被二除。108级Fricke固定点是判别式−432的单一轨；严格Manin常数与L/Ω=1/3控制整轨的非零二挠像，惰二通过原C₃取向的奇纤维回接。由此全部目标p解析及有理秩一、整Sha有限且二初级零；充分大p的真p-Selmer一维、Sha[p]=0。原对偶槽维数只余0或2，变化p形式首项仍未付。

- **R1964：全部原异常素数上的同一虚二次范数与整 Brauer 类。** [R1964](results/R1964-original-imaginary-quadratic-norm-family-and-integral-Brauer-classes.md)：全部原异常p>37、任意有理j，同取原虚二次域L_E。每个ℓ>3、ℓ3mod4、ℓ≠p及p|f（按实分支取v₂f=0/1）的整环类值均为正的L_E范数；无(ℓ/p)或随j的CRT限制。真实二挠、属域、原Frobenius含3/p及Hilbert二处均付。整族对应同一光滑模曲线模型的有限二初级Brauer群，且无穷多个p上共同零集保留排除有理CM点的非空adelic开集；无限辅助族本身未排原非CM有理点。

- **R1963：原四元数周期的整数长度与变化加性 p 处的具体逆命题。** [R1963](results/R1963-original-quaternionic-period-length-and-additive-prime-converse.md)：同一p≡11mod12、同一H₃p与λ，原带标Hilbert类轨的本原四元数周期P满足2vλ(P)=length_W eα^-1Sha(E₀/H)[p∞]。实际CM切向=f/B_A，全广义Hecke局部化一次性给真值格配对单位；六挠Gauss和付伴随值，CST全部坏因子与√p测度准确相消。故对偶Sha零恰T_p≠0，直接推出E'_p:y²=x³−4p³解析秩一及Sha[p]=0；等价代数条件为p-Selmer一维且原p局部化非零。未证所有p周期为单位。

- **R1962：原 Weber 对偶 Sha 的整数长度与固定椭圆函数判据。** [R1962](results/R1962-original-dual-Sha-integral-length-and-elliptic-function-unit-criterion.md)：同一H₃p、同一λ与原χ^-k槽，真实CM因子的余切格用Tr(x/(Nβ))完整计入相对不同理想；Betti整基给v_p(L/Ω₀)=k/(p+1)−1+length_W eχ^-kSha。全部原复中央值非零、挠与成分p部及p′Shapiro均付。对k1mod3且与p+1互素，真Selmer/Sha槽零恰等于已登记六挠核在m=(p−1)k的整系数为单位；半指标k=(p+3)/2无需预设低扭解析秩。核及最低系数不重登记；未证明全部半指标单位。

- **R1961：同一分歧素数的 Heegner 一点 Selmer 群与实际 CM 切向和。** [R1961](results/R1961-ramified-prime-Heegner-Selmer-line-and-original-CM-tangent.md)：对全部充分大p≡11mod12，E'_p:y²=x³−4p³的L′(1)非零即实际未除类数的Heegner迹生成整个p-Selmer，秩一且Sha[p]=0；同一判别素数p的点有限条件、两固定小水平与两次Euler互反均付。原带标CM轨道的一阶切向和T_p准确检测该真点当地非p倍；T_p≠0直接给解析秩一及R1959对偶槽零。固定母曲线中央值用严格尾级数正性证明。未证明全部T_p非零，主目标开放。

- **R1960：原分歧CM比较与同一实二次域的全部环类值。** [R1960](results/R1960-original-ramified-CM-collisions-and-one-real-splitting-field.md)：全部原异常p>37、任意有理j与全部导子f，取M=Q√−p及真实F=KM：A_f=b^hH_{d_M f²}(a/b)的奇估值奇素除子q≠p均在F裂。p3mod4或p1mod4且平方分母时全部奇素除子均裂；一般分母仅留q≡1mod4、(q/p)=(r/q)=−1的偶估值行。普通碰撞真Fq Frobenius在p分歧CM序多一位标量，迫4q≥|d_M|p²(f/q^v_qf)²。原二挠保留，三处补齐；纯CM偶估值与新增原限制分开。未强制同一F惰碰撞，主目标开放。

- **R1959：原对偶Selmer线与低权二次扭曲。** [R1959](results/R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md)：原p≡11mod12的对偶槽S_barα在同一素位等价于E'_p:y²=x³−4p³的实际剩余表示，但p处真Kummer线不同；两分歧跳跃相差p−1。若t为该曲线p-Selmer维、z为原p处严格核维，则dim_Fp² S_barα=2z+1−t，且槽零恰(t,z)=(1,0)。完整二下降与p∞奇偶给Sel₂维数准确为一；X≤p²的真非挠点给局部非p倍证书。未推出解析秩一、Sha有限或该点必存在。

- **R1958：原CM碰撞理想与不依赖素数的分子支撑判据。** [R1958](results/R1958-original-CM-collision-ideals-and-prime-uniform-numerator-tests.md)：对任意原有理j=a/b及p>37异常，p分裂的CM序碰撞整数A=b^hH(a/b)满足p∤A；A上每个分裂素的真实次数一Frobenius主化其理想，迫所有支撑在A的范数一比的w_M次幂为1。两Eisenstein范数的分裂素支撑在a即迫p|n，合rad(n)|a或两个互素参数排全部p≡1mod3；另给Gaussian、−7及齐次版本。任意分母与高度，无全局CM表示假设；未证所有原分子满足支撑条件。

完成标准仍是所有非 CM \(E/\mathbf Q\) 的绝对异常素数上界，或真实异常素数无界的完整反例族。主目标未完成，连续推进。至 R1957 的完整原文和全部旧入口逐字保存在[open 档案](notes/2026-12-06-open-through-R1957.md)；下列压缩仅为工作入口，不撤回其中任何原量词或尚未支付的门。

令 \(\mathcal J_p\) 为 \(X_{\rm ns}^{+}(p)\) 上非尖、非 CM 有理点的 \(j\) 值。要证明 \(\{p>37:\mathcal J_p\ne\varnothing\}\) 有限。O0–O6 未证明穷尽全部原异常点；不能只关一个技术分支而称主目标完成。

### 当前直接入口

- **R1957 原固定曲线与半指标。** [完整证明](results/R1957-original-integral-Sha-descent-and-Weber-half-index-Euler-criterion.md)把 p≡11 mod12 的指定 Sha、点格及全部局部 Kummer 整下降到固定 \(E_0:y^2=x^3+1\) 和真实 \(H_{3p}\)。实际 Weber 点当地非 p 倍恰由整数 \(B_{(p+1)/2}(0,1)\bmod p\) 检出。真正两素数 Euler 下降给全局 Kummer 非零 ⇒ 正向 Selmer 一维、对偶槽零；所以半指标非零 ⇒ 原 \(v^*(J)=1\)。若另有一个有限的非零全局见证，则为双向判据。模七只证明这些系数在特征零不为零，不能替变化 p 的原位本原。最大 raw 格另迫次数 p+1 的真实域上 Sha[p] 含 Fp²。

- **R1959、R1961 原低权比较与切向。** 两条不同真 Kummer 线、共同严格核及 p∞ 奇偶已登记。R1965 已对全部目标 p 支付 L′≠0，充分大 p 的真 p-Selmer 一维及低曲线 Sha[p] 零；R1963 原高 CM 对偶槽仍可能维二，仍须证明原切向和在所有变化 p 非零。R1967 另把正 Robert 槽准确化为固定权四和及同一 H₃p 上 E₄ 的真实 Sha；这些零性不因低曲线秩一自动得到。

- **R1944–45 全原包的真实分解素。** 任意原有理 j、任意 p>37 异常、无 D/R/高度/分母界，至少有 \(\log p/(60\cdot30^{15})-3\) 个互异奇数迹 Kani 分解素数，与互异完整 CM 整序匹配。每边是同一原满二/定向 Cartan 点的真实特化，p 在这些 CM 域惰。缺独立的 \(o(\log p)\) 顶点覆盖上界；没有用单位方程计数本身支付这个上界。

- **R1946、R1949 全负三次相对秩。** 全部原有理 j<1728、p≡1 mod12 的真实 S₃ 标准表示有辅助非 CM 权二商同秩；水平 n 或 ntp²、真实局部型和奇偶根数已付。新增 n 随原 j 变，原 E 的相应标记未付，不能据此推全 D 高度。

- **R1950–52 真高度和小导子窗。** 原三挠实导子 D≤cp²/log⁴p 且 (D,3p)=1 时迫整性；D≤p^(3/2−ε) 时有完整 \(h\ll_\epsilon p(1+D/p)\log^2p\log(2pD)\)。模四非满全部整支有 p≪√D log³D，合前式排 D≤p^(2−ε) 首层。D 是原三挠导子，不等于原 p 商判别式，没有独立上界。R1947 两固定辅助角色的 \(p\log^3p\) 高度只把总异常深度压至一，仍可跨曲线有无界首层。

- **R1948、R1953、R1955–56 原九层单位与三类。** 原整立方奇根或三整除迫完整九核；浅有理分母也迫满。负 k=K₃ 支真实 H₂∩H₉=k；Eisenstein 四/六次域判别式27D、−81D，三指定普通单位生成 H₉。三处真正 D₂₄，四幂零商同一扩张；小素数只留下允许的 H₃ 全裂见证。Minkowski 0.790√D 没有给 p 排除；仍缺原 A_g[3] 一致 Selmer 上界。R1956 另给全部有理 j 的完整三进包含表，p≡1 mod3 禁 j≡270 mod2187，正整三整除支 t≡12 mod243。

- **R1940 已空支不重计。** 原 p≡1 mod4 的二分歧迫 p≡5 mod8、v₂j=6、j/64≡5 mod8 和原分母符号条件。R1935 假定的负整二分歧支全空；整立方 t 只余原表允许类。不得以该空支的新结式或高度计算计作新增覆盖。

- **R1941–43 计数边界。** 固定多项式 D/R 窗的稀疏性与素数投影幂节省已付，但均允许稀疏无穷列和超多项式支撑，不能替有限性。原变化的二挠域与立方类不能当作固定数据。

### 所有旧原门继续保留

- **O1：同一完整值与共同有理下一位。** 保原 W、R、I、y、δ、actual whole、所有 SS 原函数、两真实尖、完整 P3/P2、GH、临界、双上尾、正 p 补、返回 D 和非主理想条件。须排同一个 δ 使每条实际输入 \(N_i+\delta D_i=0\)，并在 D_i=0 时保 N_i=0。R1809 整一次 p 返回、R1807 六列式和 R1727 真核 trace 均已登记；没有删除补偿或以环境向量替原 whole。R1876–81 的整商容量、清极权高行和原低权高迹仍需相同嵌入与真实第三位协变。

- **O4：完整共链与指定末非包含。** R1673 的 \(Z_\Omega\)、R1668 的负参考修正、R1651 完整 Bockstein、R1642 临界及双上尾全部保留。原限定末行是 \(\omega_{n-1}|_{E_M}\) 不在指定低行 span；环境极单射、某个亚纯函数非零或任意 AS 类非零均不支付此门。所有尖行、CM 相位、非主格和原外系数必须在全和后才除 p。

- **O2/O3：全 good-mask 与全部素数。** 每个 d 用它自己的 p、实际 CM α 与同源尺度、原必要零、低 forcing、Euler/Bernoulli 因子和共同 twist 纤维；另须处理独立大素数 r,p。同指标 \(B_p(G_d)=Z^p\) 的十一角条件仍未排共同零。p1019、K₂/K₈、3511、1093、调节子与固定 S 全盲支不删，固定 m 与增长 m 不混。

- **O5：原输入。** R907 artifact404 仍需真正可访问原输入，不能从摘要重造。h3 十六域的原工作已付；h4 仅既登记候选，不称存在。

- **O6：真小检测素数。** 必须对实际具有好约化的当地二次扭给 q≠p、q<p²/4、ε(q)=−1、真迹非零，且界独立于变化原导子。原模型好素数可被扭移出任意固定窗；R6/R7 的局部模仿障碍保留。R1939 有效四循环 q≪D log⁵D 的 D 仍变化。

### 操作及去重

旧数值探针全部 DONE，不重跑、不扩样；尤其 p983/run47187329247。所有旧 source/job/hash、完整边界和撤回事项在上述逐字档案。R1883=R1360，不重编；JKP/Zhang 立方 CM 排支撤回不恢复；bare ψ、Robert、Heisenberg 自动式不添新障碍；本位全零/Wieferich 与原调节子门仍保。

每条完整结论立即提交推送并更新 HANDOFF。每次实际 git pull 后核根与本题 README 差异；至少每小时一次。网络、终端、磁盘或写入失败先保全并退避，同时继续数学工作。子问题完成即接下一原问题，不能以阶段报告结束。
