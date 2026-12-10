# 完整缺口接续档

源页：GAPS.md。已证输入界与当时未付量词完整保留；相对链接按目录调整。

# Serre 一致性的全局剩余缺口

## G1 的全局余量词（2026-12-10 UTC）

全题仍开。若存在无界原异常素数列，可对每条非 CM 原曲线只取其中一个 $p$，并只用第一层。R1 将其像确定为满非分裂 Cartan 正规化子。R2065 (12) 排除了整个 $J-1728$ 或 $1728-J$ 为有理平方的族，因此充分大时 $L=\mathbf Q(E[2])$ 必为 $S_3$ 域，符号域 $k=\mathbf Q(\sqrt{J-1728})\ne\mathbf Q(i)$。R2065 (13) 在其指定行给剥去本 $p$ 后的符号判别式增长，其余行保留。六素数带号 CM 范数的计算给已覆盖平方族内的逐素数必要条件；R1318 已排其中 $79,103$，其余四素的零余类仍在。[R1](../results.md)，[R1318 §3](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md)，[R2065 (12)–(14)](../results/R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md)

近期真正消去整族的例子包括：仅一个坏素 $q\ge5,\ q\not\equiv7\bmod12$ 的所有原曲线在全部 $p>37$ 满射；一个加性素外容许任多乘性素的范围见同稿附节。对任意指定模数及有限候选 $K$ 表，可同时构造正密度的主裂证书素；原曲线上有这种真极且实际 $K$ 在表内，即排该表内的全部 $p>37$。构造证书的量词没有使每个非整 $J$ 必有证书极。[单坏素与单加性素](../results/R2119-a-cubic-invariant-and-curves-with-one-varying-additive-prime.md)，[主裂证书](../results/R2119-positive-density-principal-pole-certificates-in-every-prescribed-progression.md)

圆单位、浅惰极普通类、原射影域的无限 $p$-分裂塔及镜射类全裂条件约束同一原 $E,p$。普通类可非零，无限塔可存在，原 $p$ 也可能在指定类域全裂。任给 $p$ 排无限多个 $K$，仍容许其实际 $K_p$ 通过所有测试。整 $J$ 没有真极；此时无穷塔的裂极前件不可使用，镜类条件仍可取模数一，但相应商可平凡。仍须覆盖一个孤立大 $p$、变化的符号判别式与旋转域，以及整 $J$ 的无极情形。[全层圆单位](../results/R2119-the-full-cyclotomic-unit-splitting-condition-at-the-original-cartan-depth.md)，[浅惰极](../results/R2119-an-ordinary-class-at-the-lower-cubic-layer-with-shallow-inert-poles.md)，[分裂塔](../results/R2119-an-infinite-p-split-tower-from-the-top-real-unit-at-one-original-split-pole.md)，[镜射类](../results/R2119-splitting-the-actual-coefficient-prime-in-ray-classes-for-prime-order-rotation-quotients.md)

**一个足以关闭 G1 的待证命题。** 对上列剩余原曲线，在每个实际 $p>37$ 取 $N=p,\ \chi=\chi_{K_p}$。对该层所有可逆迹零标记 $\tau$，令 $B_\tau=(E\times E^\chi)/\Gamma_\tau$，令 $m(B_\tau)$ 为其有理极化的最小平方根次数。求一个绝对 $M$，使这些曲面均有 $m(B_\tau)\le M$。已证度谱允许在同一 $E,p$ 选择 $m(B_\tau)\gg p/\log p$ 的标记，所以这一个上界足以控制原 $p$，也适用于无极曲线。此处须在 $\mathbf Q$ 上取得极化，所需高度无关上界仍未证。[原曲面的有理极化度谱](../results/R2119-rational-polarization-degrees-detecting-the-original-cartan-levels.md)


会话 Astra-serre-272e3495-20261206；全体非CM E/Q的绝对异常素界或完整无界反例族尚未完成。此前完整覆盖、来源核对及全部更早链逐字保存在[notes/2026-12-09-GAPS-before-external_prime_product_fixed_cubic_rows-8d1dc97082c7.md](../notes/2026-12-09-GAPS-before-external_prime_product_fixed_cubic_rows-8d1dc97082c7.md)。以下原命题完整保留，已证结构与输入依赖界不当成绝对排除。

## 1. 新缩小的覆盖范围

本轮新增下述Sturm输入依赖界与固定两行的外q窗。此前真正子族排除仍见完整档及[results.md](../results.md)，不重计。

## 2. 仍须证明的原命题

**G1：任意非CM原曲线的全部异常素绝对有界。** 须存在绝对C，使所有非CM E/Q 的每个异常p≤C。现有P(E)≪(6DU)^C、含真实浅pole的界及UR界中的D/U/R可任大，尚不能推出此命题。整J、固定导子、固定接触支撑分别有限或有效也不能替代全部量词。 有理立方J已进一步归为P_all≪(2+D₂)^C，外加下述四个固定CM全层余支；D₂的任大增长仍未控制。 已另排所述固定三次norm分子、真实3处三循环的全p子族，允许U₃任大；任意分子是否通过这些norm测试仍是实际限制。 对|num J|奇平方的全族，原p≡1(12)已在两外实区间全部排，中间区间仅余五个固定非CM值的degree-one超奇异素；这种密度零尚不排孤立任大p，其他分子和p剩余类仍在。 新三CM接触另完整排0<J<1728、A=5x²的全部p≡1(12)，并把A=10x²限于p≡13(24)、3∤A的两条固定有理值同余；此子族缩小不覆盖一般分子。

固定二分域的实尖点部分现已由[全实际层积的实处界](../results/R2119-the-real-cusp-and-all-the-exceptional-levels-over-a-fixed-two-division-cubic-field.md)支付，含任变非整分母：若仍有任大N，则log⁺|J|/h(J)≪_FlogN/N，分母必须占几乎全部height。剩余需处理该有限实区域以及变化的原F，不能把固定正实份额当作所有原曲线。

原K=M输入的2/3局部号不同时，已由[规定的奇数极点集](../results/R2119-an-odd-set-of-original-poles-from-the-local-squareclasses-at-two-and-three.md)排整J，并把全部真实N压到同一d所给gcd(q²−1)、M部分gcd(q−χM(q))。仍须处理两号相等、B为空或全部指定q随d增长的原曲线；这不是绝对p界。

[部分CM theta全深同余](../results/R2119-partial-cm-theta-series-and-full-depth-heegner-traces-for-every-actual-rotation-field.md)已把逐点必要条件扩到任K、两类群均可含p、全实际P及全部own潜在SS类型；任split pole完整循环迹全P可除，nonsplit偶类阶亦有交错迹。无mult时该像条件无新限制。另[实际旋转自扭比较](../results/R2119-heegner-logarithms-for-the-two-rational-curves-related-by-the-actual-rotation-character.md)给整J在内的同导子两原Q曲线规范digit关系。尚须原点的实际冲突digit，不能从split Euler零推回CM basic trace零，G1仍开。

[原两Q曲线的秩差消费者](../results/R2119-rational-ranks-and-heegner-indices-for-the-rotation-field-quadratic-twist.md)现给真实pole权数d后的Sha完整P阶子群及每个basic指数P整除。要据此排原level仍须实际秩差与相应Sha指数上界或小Heegner指数；这些输入不由原normalizer自动给出。

[非CM同余数的平方整除](../results/R2119-squares-of-the-attained-cartan-levels-in-the-congruence-number-and-modular-degree-of-a-non-cm-curve.md)现以全部原实际层测试同一非CM r_C/m_C；可固定一个显式共同二扭取得平方。要变成绝对素界仍缺不随原E增长的上界；§4更深两Heegner log和也未强制相反digit。

[两显式严格原点族](../results/R2119-two-explicit-rational-points-and-the-basic-heegner-indices-of-the-rotation-field-twists.md)已去掉所构造二扭族上的rank/defect前件：同一C的两个点同时对全p饱和且全pole strict，故任K的C^K所有basic迹N_K可除。族数≫_E X^{1/7}/logX，但尚未强其中有不满足整除的原迹或小Sha，不能把族多当作冲突。

**G2：同一CM比较的两个余族。** 对原异常p>37、完整层h，须消费同一A上的E[2p^h]≅A[2p^h]：M支为R=1、原E[2]决定的两个立方类，U可增长；五域支为d=11,19,43,67,163、U=1、R=d、固定CM二挠。两支所有原极点阶偶。参考曲线经共同二扭后的数量已绝对有界，尚未证明这些实际比较的p绝对有界。固定S的高genus扭曲有限j只覆盖固定S，不能计成一般结论。 对其中J为有理立方的支，[R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons.md](../results/R2119-the-rational-cube-gap-and-four-fixed-cm-comparisons.md)已将额外固定D₂余支压到d=19,43,67,163、6|N及同一E[6p]；t=12−3x²且x⁴−12x²+48=3dy²。各固定参考的六层同模本来有无限非CM有理j（Rubin–Silverberg），必须继续消费变化p层和原极点阶；此四域缩小不替代一般J的五域清单。 Freitas–Mocanu v4的无条件Th10.3要求CM域在p分裂，实际本支在p惰；对应惰性Th10.6假设Serre统一性，不能用它闭合自身。 [真实6p中央符号核对](../results/R2119-the-actual-full-six-marking-preserves-negative-central-signs-for-four-fixed-cm-comparisons.md)已证加入原2/3标记后的所有自对偶因子仍负号，不能靠该线性Jacobian路线取得中央非零商；这不限制实际正秩或其导数，仍须新的原点关系。

四固定序列的同指标现已由[系数与指标不相同定理](../results/R2119-the-coefficient-and-the-index-cannot-coincide-in-the-four-original-mordell-sequences.md)全部闭合：充分大p时B_p不是非平凡p次幂，且任意指标m的P⁺(m)=p亦排。任固定r≤Dp还有gcd((r±1)/6,ord_pG)≤C_d,D及准确三阶号剩余式；原先同指标的素ℓ/2ℓ、惰ℓ和c∉{0,1}不再是开放任务。仍须处理r≠p符合这些限制的完幂，特别r/p任大；此闭合不替代变化(k,[J]₃)的全量词。 [参考域的指标素与相邻接触](../results/R2119-the-index-prime-in-the-reference-field-and-all-split-neighbouring-contacts.md)现另给r≡5(6)且r在k分裂时r≫p√logr，结合旧Eisenstein-split界，全部充分大固定比例指标只剩同时惰于k与Q√−3。相邻B_{r−ε}的全部k-split真q亦须服从逐位厚度预算，只有精确scalar-square/标量例外可逃；双惰及这些例外没有被排尽。 [非实邻元范数](../results/R2119-a-compulsory-small-prime-of-the-nonreal-cm-neighbour-norm-in-the-four-original-mordell-sequences.md)现排全部固定比例下V_r=(r²−r+1)/3为素数幂的指标；一般V_r仍须同时有有界非平凡小因子与≥c logp的另一素因子，包含两种因子的双惰余支继续开放。 其§4定向rad无小范数例外；[两fibres精确下降](../results/R2119-exact-descent-through-the-bounded-eisenstein-neighbour-and-the-combined-order-divisor.md)进一步在logp>CW⁴窗口付清整小ideal γ=(α_s)的全部旧小norm例外，并强6n₀tV_s|r−s。固定ratio下n₀≥2、V_s≥37，reduction index须≥(1−o)444/D；未知其统一上界。新增[双邻元小因子](../results/R2119-two-excluded-cubic-neighbour-primes-and-a-required-prime-factor-of-the-linear-neighbour.md)以八个固定辅助q排所有7,19|V_r，故线性n的完整小因子部分也必非平凡；n为任意素数幂的整个固定ratio支已排，含原先7/19两条残类。一般增长ratio给min(loglogp,logP⁻n)≪1+(r/p)²。真正余支须n、V_r互素且各有有界小素和增长大素，不能再把n素数或素数幂列作固定比例开放任务。

[线性邻元的ray限制](../results/R2119-eisenstein-ray-classes-of-the-large-primes-in-the-linear-mordell-neighbour.md)另排固定ratio中p1(3)、p|n；[三次邻元的系数素](../results/R2119-a-coefficient-prime-dividing-the-nonreal-neighbour-in-the-four-marked-mordell-sequences.md)还排固定ratio的p|V_r，量化为r≫p√loglogp。所有rough split因子须ℓ≥(t/√−3−1)²。t>√3(√n+1)时rough部分只余单个inert素，但一般t大小及其余双惰支仍须消费。

**G3：原half与全部真实大支撑。** 共M双平方任一有理half的原J=−432(u/v−v/u)²，现可把同一曲线全部不同Cartan域的实际p^g层合为m，真u=a^(2m)、v=(XY)^(2m)且q²=1(modm)。[完整混合层证明](../results/R2119-simultaneous-traces-modulo-sixteen-and-strict-squarefree-support-of-the-original-half.md)给sf(a)≥C m^(8+c)、sf(X),sf(Y)≥C m^(4+c)、sf(ab)≫m^(16+c′)；a的常数有效，两ordered factor的nonsquare分支亦有效，square分支保留旧DG有限性的无效常数。原单p、3|N时还得sf(b)≫p^(16+c1)、max(a,b)≫p^(72+c1)。a=1、a平方与shared-unit的退化支已排。仍须控制任大N与这三个同时增长的sf支撑、3∤N以及根本未被迫有half的原输入。必要下界不能推出不存在，也不能把端点幂误作未达到的Galois层；G3仍未闭合。

**G4：同一指定Mordell纤维的实际增秩。** 原全部K的两个Q靶与仅依p的纯三次域增秩均已支付；现用determinant二号与第二C线扩大成四个确切Q靶，及每个width在真实p分歧二次F上的两个rank eigenspace；共同幂替换后指定反向靶在代数闭常数域函数域上的秩严格为0。但实际有理纤维可跳秩，须消费同一原纤维的有理点/Selmer条件；不能用generic零秩、平均非消失或另选一个靶删去它。p≡1 mod9的两负号行可同时中心值0。 已新增[指定Q靶的cube-sum与2-Selmer消费者](../results/R2119-cube-sum-and-two-selmer-obstructions-on-the-specified-rational-mordell-targets.md)：真实p2(3)的三固定J立方类及指定b=2/4、无界合格D给rank0并排非整二层；还给同曲线全已达层N/p<p/2（固定六重pole支<p/12）。这只处理表中确切原参数，任意其他Mordell纤维、整J与首层小分母仍须继续；没有把平均零秩或另选一个D当作原靶。 [两实际互逆靶的移动三次域下降](../results/R2119-two-dyadic-selmer-lines-in-the-common-cubic-field-of-the-specified-mordell-targets.md)进一步不固定J立方类：在真实3处非cube、D3/D6单处支持及不同dyadic线下，odd h(Q∛(2p^jJ^e))迫一靶rank0，否则每个双深pole强普通类数偶。v2J=0,J3mod4覆盖p1与2mod3且p1不加任何K条件；v2J=9另付p2支。偶类数、多处支持及3处cube仍须继续。 [完整高度](../results/R2119-the-full-height-at-either-specified-rational-mordell-target.md)已把任一指定靶rank0扩为整与非整统一h(J)≪p²log p，充分大p时≥p的实际异常层总重数≤2；[同一迹范数的平方整除](../results/R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole.md)又给log den(J)≤L(p)/2和全N/p<(p−1)/4（六重pole支<(p−1)/24）。 [四分之一完整高度界](../results/R2119-the-quarter-leading-height-bound-for-a-specified-rank-zero-mordell-target.md)现将rank0原h(J)收紧为L(p)/2+Cp²，并消费own cubic或Gaussian接触排整二层；own cubic时p还是唯一最大异常素，其他r≤(1/√2+o)p。 [实际二层的Cartan判别式](../results/R2119-the-rotation-field-discriminant-at-a-second-layer-with-a-rank-zero-mordell-target.md)进一步处理剩余δ0/6：若rank0仍有p²，一般k₂≠K有|discK|≫εp^(24/5−14/(15√2)−ε)，K不包含k₂(i)的合格支由旧R2090进一步给指数8−1/(3√2)−ε；k₂=K由旧R2095得有效|discK|≫p^(4−1/(2√2))/log⁵p。任固定K的整二层遂排。整第一层、变化K的此增长支、非整首层小分母及双正秩仍须继续。 [三同源下降](../results/R2119-three-isogeny-selmer-ranks-and-a-variable-cube-class-on-the-specified-mordell-targets.md)新增任d₂、变量m=[p^jJ]、K/K′皆惰支持与3∤hK的明确W+零Selmer支；四固定CM两靶则Selmer corank恰1，超过L/2后真rank1且Sha₃=0，故仍须消费实际点的高度或新关系，不能重复要求3-Selmer消失。

 [width6三同源及偶极点消费者](../results/R2119-the-width-six-three-isogeny-test-and-even-original-poles.md)现也覆盖p≡8(9)的两个真实选项及δ=d₂dK的正负分支：符合镜像普通类数/惰支持与W+行时rank0；每个m素因自动是真偶pole，m^(2p)|denJ，m>1的全N/p<(p−1)/8。own cubic迫其全部二层排，仍未界首层，普通类数被3除或其他分裂支持未付。

 [四个实际Mordell靶](../results/R2119-four-rational-mordell-targets-from-the-two-characters-of-the-original-cartan.md)另给不依K或d₂的零秩分支：p5(12)、p2/5(9)、[J]_Q³=[2p^j]使新width3靶为A₁^(p)，两2同源下降秩零；任整/非整J有¼-height，充分大p无二层且唯一最大，非整N<p(p−1)/12。四靶可能全部正秩，过高度阈已强其如此；任大孤立首层仍未排。



[同一level6点的秩一比较](../results/R2119-a-rank-one-comparison-with-the-original-level-six-point-on-the-same-mordell-curve.md)现消费K=M、[J]₃=[s²]的真实rank≤1纤维，给同样¼-height、同一平方迹范数及整数指数≤(1/2+o)p。K=k₂=M、p8(9)、[J]=p/p²的特化已在R2054的同一旋转三次域支，非整J全空、整J的p已绝对有界。更高秩及其他cube类仍待消费。



[原不变量点的普通类群与全局可除性](../results/R2119-the-original-invariant-point-its-division-index-and-ordinary-class-groups-at-both-contacts.md)新增首层门：任K且own cubic/δ3或9接触，R=(c₄,c₆)在p局部深度k可除；若普通CM division-field类群杀全部pole后缺指定B[p]商，则R真全球p可除且h(J)≥p²(logp−C)−C。所有已付¼-height支因而必须有完整B[p^l]商至l=k；一般曲线可通过增高原height或非零class商满足必要条件，G1尚未闭合。



其§6进一步把缺层成本压到原有限分母本身：logdenJ≥(1−o)p^(2j)logp。于是非整分母≤(1−ε)p^(2j)logp已强depth-(k−j+1)完整普通商，无MW或arch高度限制；多个接触素的缺层费用以同R的乘积平方叠加。允许分母更大或ordinary模非零仍未矛盾。



[两个三次式的精确分母](../results/R2119-the-exact-coefficient-prime-denominators-of-two-diagonal-cubics.md)给所述秩一与原点指标假设下的局部深度等式和独立素值型；R2054已排全部非整输入并给该整支绝对p界，R1837的R=p亦处理整支，故不新增首层覆盖。



[原Heegner迹的同一Kummer线](../results/R2119-an-original-heegner-trace-at-every-strict-place-of-its-marked-selmer-class.md)现给K=Q√−3/Q(i)的真finite-Selmer消费者。e≤2时原两twist的真实Heegner点受全局同一unit及每处阶测试；非零共线两点在primitive行排p，包括整J/own-unit。e>2、所有basic迹高p含量、未有局地冲突及analytic rank≥2仍保留；finite Sha本身未将首层类提升为Mordell–Weil类。

**G5：原ordinary及off-diagonal全相容。** 首逃V-unit判据保留同一projective域、真实Tate系数和全部浅pole。须排所有原行同时消失或相消；九M参考及288a1的实际投影域off-diagonal类群分量本次已证为零，真实ray扩张只剩ordinary units且唯一；这些原unit行仍可能相容。其他域、其他分量的存在性/局部相容性均未自动矛盾。K=−7的一poleoff-diagonal构造与旧全部K普通构造是不同结论。非二扭好p保留真实局部类型。 原范数一极点单位另给[R2119-the-radical-of-the-original-pole-unit-and-its-real-ordinary-class-quotient.md](../results/R2119-the-radical-of-the-original-pole-unit-and-its-real-ordinary-class-quotient.md)中的实普通类群商；F=真实K_p时doubled角色仅准b_p损一层，own接触w>2h排单一非平凡浅贡献。多浅极点仍可在同一trace-zero线抵消，实普通类群商也仍可能非零；这两项不能由原offdiag消失代替。

[原交比与neighbor的类型读数](../results/R2119-the-own-prime-type-character-on-torsion-cross-ratios-and-neighboring-discriminants.md)现已证：全原Nns像和非quadratic own-p型中，这整批几何units的W分量在实际τ行上恒零；ν≥2更为local p次幂。故它们不能支付virtual-unit非零输入。仍须其他原virtual units的非零读数，或独立排除相容的ordinary/type-ray商；此结论没有把所有全局单位的读数一并判零。

**普通单位源已完全结清（整 $J$）。** [普通单位饱和定理](../results/R2119-local-saturation-of-the-neighboring-units-and-the-type-character-on-all-ordinary-units.md)证明原邻接 $W$ 整格为 $p^aU_W$、$a\le\nu-1$，且连同全部规范局部除法仍被实际类型字符消去。因此在整 $J$ 分支，G5 所需的非零虚单位读数只能来自原 $\operatorname{Cl}(F)[p]$ 的理想幂生成元；普通单位或其未饱和几何子格不能提供它。尚未证明每个原异常对象都有非零 class lift 读数，亦未把类群非零当成该断言。

**普通 mirror 重数与精确 class-lift 读数。** [普通 mirror 定理](../results/R2119-ordinary-mirror-class-ranks-giving-a-nonzero-virtual-type-value.md)给原 $F$ 与 $L=\mathbf Q(E[p])$ 的重数 $r,r'$ 满足 $\operatorname{mult}_W\operatorname{loc}_pV=1+r-r'$；$r>r'$ 已保证一个真实理想类生成元读数非零，孤立自身首层强 $r=r'$。读数现可由同一标记的有限 jet 系数逐 p 位相加计算。仍未证明所有原对象都落在不等秩或非零总读数情形；等秩零读数不是已排情形。

**非二次原首层的普通调节子必要条件已可直接使用。** [所有深度的不等式](../results/R2119-bounds-at-every-nonquadratic-own-prime-depth-from-two-ordinary-unit-logarithms.md)使原整J的三/六型必须1≤ν≤b_F，四型必须2≤2ν≤b_F⁽⁴⁾，两统计均为指定同一普通单位线的非零对数比/代数切线差。无需假设更高已达层。任意分母在超出相应统计时由全部真实极的唯一对数和确定至多一个J；这些是实际F依赖消费者，尚无全部变化F统计的统一限制。

**全局统一增长的等价缺口。** 在全奇异模数域H上令T(d)统计所有非CM有理源的任意几何同源目标、相对次数≤d的挠点最大基数；已证T(d)≪εd^{2+ε}，且上增长指数只能为1/2或2。完成G1足且必须把该指数严格压到2以下；目前没有这个改进。此处d是相对无限域H的次数，有限绝对数域上的挠点定理不能直接替换。 有限绝对次数现已证明全有理几何同源类基数≪εd^{1+ε}、非CM增长指数为1/2或1；其原good惯性费用在H中已部分被吸收，不能据此写成H上次二次。 有限绝对度的单点阶已加强至d^{2/3+ε}，其最优上指数二择为1/2或2/3；排除后者仍等价于原G1，平方自由阶的1/2界在两种情形下都成立。 H相对次数的近二次量现已迫集中于目标实际µ_mR，非阿贝尔剩余degree有D^δ即节省δ；固定根单位素支撑已有无条件√D界。尚未排的H(µ_p)允许随孤立原p增长，故这些节省仍非全量词次二次。

## 本次严格改进的输入依赖界（非绝对覆盖）

**R2119-every-large-order-principal-type-on-the-original-marking**（已证明）：[完整证明](../results/R2119-every-large-order-principal-type-on-the-original-marking.md)。每个充分大阶的 F_p^× 角色 α，在 p² 惯性对 α,α⁻¹ 中均有实际正秩系统；非立方 J 的三邻、满模四的四邻各迫该型至少一个正号双中心乘积零。含整 J，低层在 p 处分歧亦可。

**R2119-many-positive-sign-octahedral-zeros-from-original-three-or-four-isogenies**（已证明）：[完整证明](../results/R2119-many-positive-sign-octahedral-zeros-from-original-three-or-four-isogenies.md)。非立方 J 的三邻、满模四的四邻分别迫 ≫p/log p 个非 CM 活跃 p² 系统，整 J 同样适用。三维表示在 p 未歧时各得正号双中心乘积零；四固定 CM 比较的四邻无须另假设。

**R2119-a-quartic-relative-norm-and-a-compulsory-nonresidue-in-the-original-denominator**（已证明）：[完整证明](../results/R2119-a-quartic-relative-norm-and-a-compulsory-nonresidue-in-the-original-denominator.md)。p≡5 mod8 时原标记的四次半乘积给负相对范数。若实际四次域容许指定的未歧循环扩张，则真分母必有 (D/b)=−1，两个极号均适用。

**R2119-maximal-simultaneous-auxiliary-adic-images-over-a-fixed-full-six-field**（已证明）：[完整证明](../results/R2119-maximal-simultaneous-auxiliary-adic-images-over-a-fixed-full-six-field.md)。固定 B 且 E[6] 全在 B，除有限 j 外，每个预先指定的有限 S 的全部联合 ℓ 进像恰为模六及行列式准许的最大群。四固定 CM 比较若 p 充分大，原 E 的二进像必满；排除模四非满及全部更高首逃。 真极阶 gcd 除以 6 后最小素因子趋于无穷。

**R2119-a-second-original-cardano-rank-from-the-inverse-cubic-contact**（已证明）：[完整证明](../results/R2119-a-second-original-cardano-rank-from-the-inverse-cubic-contact.md)。K=k₂=M 的每个原整 J：任一 q∤6p 真三次接触若 v_q b≡−v_q J 则两侧均正秩。任一秩零的实际 c 本身必在 27 个 2^i3^jp^k 立方类内。以二阶微分、Frobenius 饱和子束和 5 处 Cartier 清掉小特征例外。

**R2119-nearly-linear-hecke-rank-in-every-actual-quadratic-orientation-at-once**（已证明）：[完整证明](../results/R2119-nearly-linear-hecke-rank-in-every-actual-quadratic-orientation-at-once.md)。所有实际层 N 及任意分母，联合 Cartan 取向与可选二挠符号的每个特征上，原点 Hecke 循环秩 ≫η N^(1−η)，素数幂 ≫ N/log N。N=p 时两种实际 4p² 扭各有 ≫p/log p 个中心消失本征系，含整 J，按嵌入计。

**R2119-the-half-product-negative-norm-ideal-and-unbounded-quartic-obstructions**（已证明）：[完整证明](../results/R2119-the-half-product-negative-norm-ideal-and-unbounded-quartic-obstructions.md)。p≡3 mod4 时精确半乘积迫 M=Q√(pd) 的 p 歧理想在普通类群中为 L 次幂，并有窄号及定向范数。每个 p≡7 mod8 都构造无穷 K，2、3 惰且满足原分歧互反条件，但未歧实循环四次扩张排它们的所有分母与整 J。

**R2119-at-least-one-positive-rank-cardano-side-for-every-integral-common-eisenstein-invariant**（已证明）：[完整证明](../results/R2119-at-least-one-positive-rank-cardano-side-for-every-integral-common-eisenstein-invariant.md)。每个整 J 且 K=k₂=M 的原输入都存在 q∤6p 真三次接触并至少一条实际 Cardano 侧正秩。若 A_{b/U} 秩零则 b=(U/V)t，t 只支 2,3,p；对侧为 tJ 且正秩。

**R2119-the-specified-cardano-contact-for-every-inert-coefficient-prime**（已证明）：[完整证明](../results/R2119-the-specified-cardano-contact-for-every-inert-coefficient-prime.md)。指定 Cardano 侧的真三次接触正秩推广到全部原 p（含 p≡11 mod12），仍要求 K=k₂=M、H=M、ℓ≥5 且 ℓ≠p。已有 V₄=1 的六次比较保证变动全部温和角色时物理目标不变。

**R2119-the-quadratic-norm-shell-unit-at-both-signs-of-an-original-pole**（已证明）：[完整证明](../results/R2119-the-quadratic-norm-shell-unit-at-both-signs-of-an-original-pole.md)。二次范数权 ψ₂ 的实二次范数一值，所有真极上的阶精确为 ±L m_q，L=(p²−1)/4。惰极也有实际禁素类；固定值在相容进位中比例≤96/(p²−1)，无第二异常层。统一有理量 C 读出全分母同余。

**R2119-a-first-differential-at-every-genuine-cubic-contact-on-one-original-cardano-side**（已证明）：[完整证明](../results/R2119-a-first-differential-at-every-genuine-cubic-contact-on-one-original-cardano-side.md)。p≡5 mod12、K=k₂=M、H=M 时，任一 ℓ≥5 异于 p 的真三次接触都迫 vℓc≡vℓJ mod3 的指定单侧 A_c 正秩。以实际 CM 微分、椭圆 theta 群和 Wronskian 计数去掉接触素数大小限制，含整 J。

**R2119-curve-independent-forbidden-split-poles-and-global-denominator-tuple-densities**（已证明）：[完整证明](../results/R2119-curve-independent-forbidden-split-poles-and-global-denominator-tuple-densities.md)。每个 p>37 都有只靠 p 的正密禁止分母素数集及两组各自过筛但不能共存的素数。无 Vandiver 或 K 限制，s 个 q≡1 mod p 真极的联合密度上界为 p^d(np^{-L})^s，L≫p/log p。

**R2119-no-class-three-field-and-mandatory-splitting-sets-for-arbitrary-rotation-fields**（已证明）：[完整证明](../results/R2119-no-class-three-field-and-mandatory-splitting-sets-for-arbitrary-rotation-fields.md)。商域类数三的 17 对全部排除，合并类数二、四知 h=1 或 h≥5。对任意类数给出必有分裂素数的探针组，允许分歧；41、53 的高阶 p 主部也覆盖。

**R2119-genuine-supersingular-frobenius-in-the-joint-complex-conjugation-class-of-the-original-levels**（已证明）：[完整证明](../results/R2119-genuine-supersingular-frobenius-in-the-joint-complex-conjugation-class-of-the-original-levels.md)。任一原非 CM E、任意奇 n 和任意 m，存在无穷多真好素 q 满足整数迹零、−q 模 m 为单位平方，且 Frobenius 在真实模 n 像内共轭于 t·复共轭，tI 本身属于该像。全部原异常层可同时取；无最小 q 上界。

**R2119-many-trace-planes-and-the-class-number-divisor-in-the-whole-enhanced-product**（已证明）：[完整证明](../results/R2119-many-trace-planes-and-the-class-number-divisor-in-the-whole-enhanced-product.md)。所有同一实际 K、h(K)>1 的增强层乘积 P 满足有效 h(K)P≪_ε D^{1+ε}。因此 P≪_ε D^{1/2+ε}；整 j 或全部极阶含实际层积平方时，实际层积 ≪_ε D^{1/4+ε}，后二者用 Siegel 不保证有效。

**R2119-all-class-number-four-cartan-quotient-fields-are-excluded-by-global-cyclotomic-units**（已证明）：[完整证明](../results/R2119-all-class-number-four-cartan-quotient-fields-are-excluded-by-global-cyclotomic-units.md)。全部原 p>37 的商域类数四无条件排空。由 ψ₃ 真值构造绝对圆单位坐标，真极处同余保证赋值可除；惰性 q≡1 mod p 的外反射穷举使七对的公共向量全空，不限分母。

**R2119-the-original-1728-numerator-determines-every-rotation-field-without-restricted-quartic-inertia**（已证明）：[完整证明](../results/R2119-the-original-1728-numerator-determines-every-rotation-field-without-restricted-quartic-inertia.md)。J=A/B 既约，s=A−1728B。真实 K 上限制惯性无四阶时，所有同余类的实际商域统一为 Q(√−sf|s|)；一般情形精确确定奇素差集和二处条件。共同分歧 q≡1 mod4 还给全部这类层积的同一高斯坐标整除。

**R2119-one-prime-across-class-numbers-two-through-four-and-no-class-one-partner**（已证明）：[完整证明](../results/R2119-one-prime-across-class-numbers-two-through-four-and-no-class-one-partner.md)。跨所有实际商域，类数 2 至 4 的原 p>37 合计至多一枚。一旦出现，其他原 p 的商域类数全都至少五。整 j 仅余类数一或至少五。

**R2119-the-mixed-trace-lattice-for-discriminant-minus-eight-and-all-unshifted-moving-cube-classes**（已证明）：[完整证明](../results/R2119-the-mixed-trace-lattice-for-discriminant-minus-eight-and-all-unshifted-moving-cube-classes.md)。实际 K=Q(√−2) 的 3∤v_pJ 原异常素，必有另一 q≥5 的正非三倍接触，容许任意四次支。故任意商域、二挠号，若 J 非立方且立方类支撑于 6p，J−1728 在 ≥5 无正奇赋值，则全部 p>37 满射。

**R2119-an-effective-three-point-fiber-for-integral-invariants-on-either-original-cardano-side**（已证明）：[完整证明](../results/R2119-an-effective-three-point-fiber-for-integral-invariants-on-either-original-cardano-side.md)。原 K=k₂=M 且 j 整时，任一真实 Cardano 比较曲线秩零即落在只依 p 的固定非恒定映射的 18 点原像；除立方类 1、4 外仅需三点。给出终止构造，不要求先求秩或给定比较类，尚无统一排空。

**R2119-a-homogeneous-determinant-for-all-actual-levels-over-a-moving-rotation-field**（已证明）：[完整证明](../results/R2119-a-homogeneous-determinant-for-all-actual-levels-over-a-moving-rotation-field.md)。同一变动商域 h(K)>1 的全体原增强层积 P≪_ε D^{b+ε}，b=e/gcd(2,e)≤6；最坏从 9 降到 6，整 j 的实际层积从 9/2 降到 3（均带 ε）。不限制分母，D 仍可增长。

**R2119-both-cardano-sides-in-the-original-double-depth-cm-comparison**（已证明）：[完整证明](../results/R2119-both-cardano-sides-in-the-original-double-depth-cm-comparison.md)。原 K=k₂=M 且有极时，同一 H 同时约束 A_{b/U}、A_{b/V}：全深两侧有理秩正，浅层两侧各新增至少 2(p−1) 维。零 p-Selmer 强迫某浅极阶为 6p 倍，若分裂则 q≥3p²−3p+1 且 U、V 均为当地立方。

**R2119-common-ramified-signs-and-the-seven-class-number-four-candidates-at-depth-one**（已证明）：[完整证明](../results/R2119-common-ramified-signs-and-the-seven-class-number-four-candidates-at-depth-one.md)。实际类数四域：由所有分歧理想的一致符号得到仅七个必要 (D,p) 对，各必有极且极阶公因子的 p 赋值恰一；同一 E、同一 K 至多一个 p，未证存在。

**R2119-a-trace-plane-and-a-near-linear-discriminant-bound-for-every-nonprincipal-rotation-field**（已证明）：[完整证明](../results/R2119-a-trace-plane-and-a-near-linear-discriminant-bound-for-every-nonprincipal-rotation-field.md)。每个类数>1 的真实商域，D=|disc K|，任一原增强深度 p^k≪D log⁶(2D)，有效。若 gcd(12,所有选定 p+1)=2 或几何惯性指数整除2，整组增强积亦受此界。整 J 的实际单层 ≪√D log³(2D)。

**R2119-one-common-quadratic-row-on-all-actual-cartans-with-the-same-moving-field**（已证明）：[完整证明](../results/R2119-one-common-quadratic-row-on-all-actual-cartans-with-the-same-moving-field.md)。所有同 K 原 p 的局部有限惯性指数 e 整除 gcd(12,各 p+1)，e 偶时 e/2 次符号在主理想比上共用。h(K)>1 时增强深度积有效 ≪D^(3b/2+ε)，b=e/gcd(e,2)≤6；全积最坏指数降到9+ε，整 J 的实际层积降到9/2+ε。

**R2119-a-second-positive-odd-contact-at-every-original-eisenstein-quartic-prime**（已证明）：[完整证明](../results/R2119-a-second-positive-odd-contact-at-every-original-eisenstein-quartic-prime.md)。商域 M=Q(√−3) 的异常 p>37 若 v_p(J−1728) 正奇，必有另一个 q≥5 也使 v_q(J−1728) 正奇。不限二挠号、原分母和 J 的三次接触。

**R2119-archimedean-grouping-of-same-class-primes-at-all-actual-depths**（已证明）：[完整证明](../results/R2119-archimedean-grouping-of-same-class-primes-at-all-actual-depths.md)。任意 h(K)>1 的原旋转域，同类裂素同层计数给 T/t≪√D log³(2D)。按复角分组，全部增强深度积从 D^(24+o(1)) 降到 D^(18+ε)，以 1/gcd(12,p+1) 加权的积 ≪D^(3/2+ε)，有效；任意原分母。

**R2119-another-positive-cubic-contact-at-every-gaussian-own-prime-and-all-moving-classes-for-eisenstein-sign**（已证明）：[完整证明](../results/R2119-another-positive-cubic-contact-at-every-gaussian-own-prime-and-all-moving-classes-for-eisenstein-sign.md)。每个原 Gaussian 异常 p>37 若 3∤v_pJ，则必有 q≥5 异于 p 且 v_qJ>0 非三倍，任意二挠号、V、分母。因而二挠号域 M=Q(√−3) 下，J 立方类由 2,3,p 生成则 E[p] 全满，27 类全排，不限商域。

**R2119-quaternion-inertia-and-the-only-remaining-gaussian-case-in-an-unmarked-moving-prime-class**（已证明）：[完整证明](../results/R2119-quaternion-inertia-and-the-only-remaining-gaussian-case-in-an-unmarked-moving-prime-class.md)。二挠号域 M=Q(√−3)，[J]=[2^a3^bp^e]、e=1,2，不设 CM 匹配。全排十六混合类；余者 K=Q(i)、p≡35或71 mod72、原二分域 M(∛p)，J=1728(1−y²) 且 v₂y,v₃y≥2、可令 1−y 为有理立方，二处惯性 Q₈。

**R2119-a-short-norm-for-the-original-eisenstein-quotient-with-moving-binary-sign**（已证明）：[完整证明](../results/R2119-a-short-norm-for-the-original-eisenstein-quotient-with-moving-binary-sign.md)。原 J 非立方、V=1、异常商域 Q(√−3)，二挠号任意。每个实际深度 p^h 满足 p^(2h)<24S 且必有 l∤6p、3∤v_lJ；有共同奇数层 Mordell 比较时同时适用整个 P。S 为 J 全部非三倍赋值素数之积。

**R2119-an-outside-nontriple-valuation-for-each-eisenstein-level-without-a-binary-match**（已证明）：[完整证明](../results/R2119-an-outside-nontriple-valuation-for-each-eisenstein-level-without-a-binary-match.md)。原 E 的二挠号域与异常 p 的商域同为 Q(√−3)，则必有 l∤6p 且 3∤v_lJ。不另假设任何 CM 模同构。任一共同奇数层 P 的 Mordell 比较亦迫 l∤6P，不需二标或配对。

**R2119-noncentral-ordinary-marks-force-a-unique-extra-invariant-in-the-four-full-comparisons**（已证明）：[完整证明](../results/R2119-noncentral-ordinary-marks-force-a-unique-extra-invariant-in-the-four-full-comparisons.md)。四个满6p CM比较，q=(d+1)/4，p+1=q^a n。ω(n)有界且⟨q⟩包含某有界模数核（如固定素支撑），不限制a。充分大p时全体原有理点在q仅≤4个射影标记；若有非中心标记，则恰一个额外 J，v_q(J−j_A)=1，所有该 J 的标记有同一平方。全中心情形仍未排。

**R2119-two-small-frobenius-primes-for-all-eight-noncube-classes-without-positive-odd-contacts**（已证明）：[完整证明](../results/R2119-two-small-frobenius-primes-for-all-eight-noncube-classes-without-positive-odd-contacts.md)。非 CM 原 E，J 非立方且 q≥5 时 3|v_qJ、J−1728 的正赋值皆偶，则所有 p>37 满射。二挠号可变、含奇阶极、不需 CM 匹配。若二挠号域为 Q(√−3)，连同 R2005 全部九类均排。

**R2119-a-nontriple-valuation-away-from-six-and-all-matched-eisenstein-levels**（已证明）：[完整证明](../results/R2119-a-nontriple-valuation-away-from-six-and-all-matched-eisenstein-levels.md)。实际共同 Eisenstein 2P 标记、J 非立方时，必有 l∤6P 且 3∤v_lJ。去掉两枚额外小素的剩余情形先压到单个 p<216，实际三线特征的普通及射线类群经公开 Actions 认证全部排除，任意分母和接触深度。

**R2119-arbitrarily-many-original-denominator-primes-in-the-unramified-at-three-eisenstein-comparison**（已证明）：[完整证明](../results/R2119-arbitrarily-many-original-denominator-primes-in-the-unramified-at-three-eisenstein-comparison.md)。K=M=Q(√−3)，k 为实际二挠号域、在二未歧且异于 M。三处单位平、二处真三次且 p 端差为非平三次时，把 δ_k 加入扭角。种子 a≤p^(1−ε) 上，任加同一正密度类的任意非空有限集作真实导子均排除。新素满足 1 mod p 且在 M 分裂，允许真极；类独立于种子。

**R2119-the-actual-three-line-character-excludes-all-coefficient-supported-noncube-classes**（已证明）：[完整证明](../results/R2119-the-actual-three-line-character-excludes-all-coefficient-supported-noncube-classes.md)。实际共同 Eisenstein 2P 比较中，非立方 J 的立方类必含 P 外素数；包含任一单独 p 的 p、p² 两类，p≡−1 mod9 也全排。另排 {2,3} 支撑八个非平凡类。S 为立方类素数积时，三处未歧 P²<24S，分歧时用两个互补整元及有理平移给显式 P²≪S^(4/3)。

**R2119-a-dyadic-three-isogeny-fixes-the-numerator-disk-and-the-signed-side-of-the-original-eisenstein-comparison**（已证明）：[完整证明](../results/R2119-a-dyadic-three-isogeny-fixes-the-numerator-disk-and-the-signed-side-of-the-original-eisenstein-comparison.md)。真实 Eisenstein 2P 比较必有 M≡±24N mod512 且 v₂J≥13。r=v₂W，三处野时 s=χ₁₂(N)sgn(r)；即使三处不野，3∤r 时 s=sgn(r)，确定同一六次类。由此排整组，另在 p≡5 mod12 的真缺陷三情形加模八限制。

**R2119-both-original-wild-cubic-marks-and-arbitrarily-many-eisenstein-conductor-primes**（已证明）：[完整证明](../results/R2119-both-original-wild-cubic-marks-and-arbitrarily-many-eisenstein-conductor-primes.md)。实际 K=Q(√−3)、3∤vₚJ，三处真野分歧的相消角与裸角。3^(e−1)c≤p^(1−ε) 的种子上，可从同一正密度类任加有限多导子素因子，仍 h(J)≪p^(2−ε/4)log²p，Σ_{r≥p}h_r=1 且 log den(J)^(1/p)≫p^(1/3)。全部真极的 p 次根及导子处全部正接触各整除仅依 p 的整数；裸角不需满惯性。

**R2119-at-most-two-invariants-per-marked-ideal-and-the-one-bad-prime-test**（已证明）：[完整证明](../results/R2119-at-most-two-invariants-per-marked-ideal-and-the-one-bad-prime-test.md)。三处未分歧的负判别式二阶点三次数域内，固定本原标记理想且 v₃J>0 时至多两个 J（单位检验可降至一），容许任意极深。单坏 q≡19 mod24 必有范数二迹零主生成元，3∤h(−q) 时每 q 至多两值；q≡7 mod24 给实虚两侧指定消类和四次主理想排除。

**R2119-a-level-one-modular-norm-for-the-complete-matching-contact-at-the-elliptic-fibers**（已证明）：[完整证明](../results/R2119-a-level-one-modular-norm-for-the-complete-matching-contact-at-the-elliptic-fibers.md)。任一已供的真实秩零尖点分量、φ 在 C[t] 非平凡时，全部 q≥5、q≠p 的真正匹配正接触乘积（全赋值）整除一个显式整数。单张 log≪p² log p；遍举所有标准资料的统一整数 log≪p¹¹ log p。未修剪的纯主分裂类适用，含 q|(p²−1)，无互素余部和原分母限制。未排除完全落在容许因子内的输入。

**R2119-rank-dependent-distance-for-every-subspace-of-the-actual-eisenstein-cubic-differences**（已证明）：[完整证明](../results/R2119-rank-dependent-distance-for-every-subspace-of-the-actual-eisenstein-cubic-differences.md)。同 E 的实际 Eisenstein 三次差张成空间中任一 r 维子空间，H 仅计组合后仍分歧的 q≥5，L 为各组加深模数积之最小，θ=1 时 s=2 否则 s=1。固定 r，H≫L^(2sρ⁻¹(3^−r)−ε)，两组指数提高一半；统一大 r，H>L^((2s log3−ε)r/log r)。逐个共二标匹配且 N 非平方时 P_mat≪(UT₁)^(.25+ε) U^(1/(4exp(2/3)))。

**R2119-one-positive-density-class-excluding-all-four-original-mordell-perfect-power-sequences**（已证明）：[完整证明](../results/R2119-one-positive-density-class-excluding-all-four-original-mordell-perfect-power-sequences.md)。已证存在一个正密度素数类，对 d=19,43,67,163、任意正指标 r 同时排除 B_{d,r}=Z^p>1（p 充分大）。5 的公共 Frob 类在后三域惰且满 6p 比较只留 j(A_d)，首域分裂；另有 13 的类在首域惰且亦只留参考 j。仅四条原序列及指定素数类。

**R2119-all-rotation-convolutions-and-a-two-jet-test-on-the-four-original-comparison-disks**（已证明）：[完整证明](../results/R2119-all-rotation-convolutions-and-a-two-jet-test-on-the-four-original-comparison-disks.md)。四条固定 CM 比较满足全旋转对数卷积恒等式，含非本原角且不除 p+1。单盘上的 U₁,V₀,W₂ 由模 d 二阶导数和模 d² 常数得到；P=U₁V₀、Q=U₁W₂。P∉F_d Q 则仅参考 j；Q≠0 至多一个额外有理 j 和一个大素指标。实际 B_r=Z^p>1 必有 P=λQ、λ∈F_d^×、λ²=b_A⁴(r/n₀)²。未证所有 p 非退化。

**R2119-the-entire-remaining-cartan-depth-and-growing-pure-primary-norm-shells**（已证明）：[完整证明](../results/R2119-the-entire-remaining-cartan-depth-and-growing-pure-primary-norm-shells.md)。原满惯性四次 8|p+1 或三次 9|p+1，K 任意，实际匹配导子为种子 c 乘指定分裂类任意有限积。√D c≤p^(1−ε) 时不限制互素余部 b，整与非整均 h(J)≪p^(2−ε/4)log²p；同 E 的 r≥p 全部异常深度恰为一。D^(3/2)c≤p^(1−ε) 时整支全排；m=4b 或 3b 满足 C m²φ(m)²log(2m)<log p 时弱界迫整、强界全排。

**R2119-a-fourth-power-bound-for-two-moving-supports-at-the-same-eisenstein-companion**（已证明）：[完整证明](../results/R2119-a-fourth-power-bound-for-two-moving-supports-at-the-same-eisenstein-companion.md)。同一j=0参考和真实2P标记、N非平方时，正三接触U与原极阶恰2 mod4的支撑T₁=sf(N)同时任变，仍有效UT₁≫P^(4−ε)。W在三处非cube时覆盖所有逐个共二标匹配的整层积；一般至多两组，多付U^(3/(8exp(2/3)))。更深首层b若同参考有真2^b同模，也有UT_b≫P^(4−ε)，不计更深极。未由极阶整除推出深层标记，未界两种支撑。

**R2119-one-normalized-eisenstein-companion-for-all-matched-levels-at-a-wild-three**（已证明）：[完整证明](../results/R2119-one-normalized-eisenstein-companion-for-all-matched-levels-at-a-wild-three.md)。同一原E上不同p^h逐个有共二标的j=0比较时，若W在三处非立方，归一后全部参考为同一Q同构类，真严格辛合至2∏p^h，无U或极支上限。一般W至多两类c、1/c；任分裂q上W非立方时较小整组积<2√q。M≡N≡1(mod7)先定真实方向，单端M+24N有一分裂接触ℓ使(N/ℓ)=−即全部此比较排除。余下同一参考正标记尚未绝对排。

**R2119-a-weighted-support-bound-for-the-whole-residual-conductor-operator**（已证明）：[完整证明](../results/R2119-a-weighted-support-bound-for-the-whole-residual-conductor-operator.md)。任K的满惯性匹配导子a=a₀∏q：整个残余导子算子（可除与探针交换的可逆因子）若在完整标记格写成Hecke普通单项式之和，令Z=a₀乘各必需角色中最大的非零指标和，则√D Z≤p^(1−ε)逼整、D^(3/2)Z≤p^(1−ε)全排。每个T_q由同一T_r替代时Z≤a₀σ₁(r^m)，固定K,a₀,r可排m≤(1−ε)log_r p的任大素数；分裂型和水平相位毋须匹配。并非一般导子都有低成本表示。

**R2119-clean-residual-hecke-columns-at-larger-initial-conductors-and-arbitrary-final-conductors**（已证明）：[完整证明](../results/R2119-clean-residual-hecke-columns-at-larger-initial-conductors-and-arbitrary-final-conductors.md)。满惯性有限乘积排除的初始导子c（反侧锚时含b）范围扩到√D c≤p^(1−ε)逼整，D^(3/2)c≤p^(1−ε)排所有原J。固定K时c可近线性增长，固定p仍可任加指定类中任意有限多个素数；原混合分裂/惰性、反侧锚、纯t角、野二反射和多层共类的前件各自保留。移动D用Siegel；未排任意新增类。

**R2119-an-odd-trace-test-for-the-signed-denominator-at-every-split-prime**（已证明）：[完整证明](../results/R2119-an-odd-trace-test-for-the-signed-denominator-at-every-split-prime.md)。j=0共2P分支：每个q≡1(mod3)、W在Q_q非立方，若(δN/q)=−1则全层积P<2√q；q可不在接触支撑，含分歧三循环，不假设W在三处非立方。q≡1(mod12)直接消未知号，13处给全p排除；两个7(mod12)给联立行。N非平方时第一类合格测试素密度1/12，但其最小素随两类变化，未付绝对界。

**R2119-the-denominator-determines-the-oriented-square-class-on-a-wild-eisenstein-comparison**（已证明）：[完整证明](../results/R2119-the-denominator-determines-the-oriented-square-class-on-a-wild-eisenstein-comparison.md)。原E₀[2P]与同一j=0参考比较，J=1728−3(M/N)²：一次3同源选择使[D*]=[±N]，全2P严格保配对；W=(24N+M)/(24N−M)在Q₃非立方时强[D*]=[(N/3)N]。两端各有一个分裂正接触q使((N/3)N/q)=−1即排全部此类原p；若有p≡1(mod4)，两端亦可用惰素。无全局四挠同标及极阶四整除前件，允许任大极与接触；其余输入未排。

**R2119-repeated-small-hecke-operators-at-arbitrary-actual-full-inertia-conductors**（已证明）：[完整证明](../results/R2119-repeated-small-hecke-operators-at-arbitrary-actual-full-inertia-conductors.md)。任K、任满三/六次或四次惯性且反侧与原分母任意：a=a₀∏q，新增素在完整标记格mod t的T_q若为普通Hecke单项式的线性组合且首项整数L_q>1，则Da₀∏L_q>p^(1/2−ε)。一个小素r的同一类可重复替换、事先不依K或种子，任有限层共用，不要求q与r分裂型或水平边相位相合。新增数随p可达对数阶，含Gaussian与Eisenstein无反侧、p+1余部无界的层；固定p不主张任意个。

**R2119-pure-primary-characters-and-a-wild-discriminant-reflection-at-the-original-full-inertia-level**（已证明）：[完整证明](../results/R2119-pure-primary-characters-and-a-wild-discriminant-reflection-at-the-original-full-inertia-level.md)。满惯性导子有限乘积排除再去两处限制。p+1=bt^v、(b,t)=1且b有固定上界时，任K、任反侧导子均有共同分裂类，Da₀≤p^(1/2−ε)，固定p允许任意多新增因子；不假定该形素数有无限多个。四次K=Q(√−2)更不限制p+1，分裂与惰性两类可任混。v₂(D)=3的野反射可在多个不同层同时使用。尚不含−4、−3在各自剩余特征的所有层。

**R2119-an-opposite-inertia-conductor-prime-and-one-frobenius-class-for-distinct-original-levels**（已证明）：[完整证明](../results/R2119-an-opposite-inertia-conductor-prime-and-one-frobenius-class-for-distinct-original-levels.md)。匹配导子有限乘积定理可取任意单位群和任一d|D、d≠t（含2）。p≡−1(mod12)时还可不用d：若反侧导子b有q₀|b、q₀≠t且Da₀b≤p^(1/2−ε)，从q₀最后单位群指定一个正密度分裂类，排除a=a₀乘该类任意多个不同素的全部原曲线。显式互素条件下，任意有限个不同层可共用一类、独立选各自有限子集，层数及新增因子数均无预设上限；不推出无限列表共用或一般导子排除。

**R2119-the-external-eisenstein-unit-and-the-separation-of-full-original-cartan-levels**（已证明）：[完整证明](../results/R2119-the-external-eisenstein-unit-and-the-separation-of-full-original-cartan-levels.md)。实际商域M=Q(ζ₃)的满惯性层p必有p外可见三次单位贡献。可见集W有一/二元时，其中实际M系数素的惯性指标分别为三/一。|W|=3时两枚满惯性系数必对应不同实际扭；以U₀计q≥5、q≡±1(mod9)的正非三倍接触，κ=(4/3)e^(2/3)（θ=1则加倍），得p₁p₂U₀≫min(m₁,m₂)^(κ−ε)，三枚满层m₁≥m₂≥m₃则p₁p₂p₃U₀≫(m₂m₃²)^((κ−ε)/2)。可再删小分裂素；不限制原分母，不覆盖一般孤立大层。

**R2119-excluding-arbitrarily-many-split-conductor-primes-from-one-frobenius-class-at-every-full-inertia-level**（已证明）：[完整证明](../results/R2119-excluding-arbitrarily-many-split-conductor-primes-from-one-frobenius-class-at-every-full-inertia-level.md)。每个充分大、满Cartan的三/六次或四次惯性原层p，K单位±1且有奇d|D、d≠t，Da₀≤p^(1/2−ε)时，指定一正密度split类，排除匹配导子a=a₀乘该类任意有限个不同新素的全部原有理点。固定p素因子个数亦无界；四次可同一证明任意混入指定inert类。p≡−1(mod60)的split类可独立于a₀。以真实标记格单位子式、共同残余块、同尖反演、整算子和双反射消挠完成，未删除p-only候选点；任意其他导子仍未全排。

**R2119-positive-shifted-contact-at-every-original-quartic-own-prime**（已证明）：[完整证明](../results/R2119-positive-shifted-contact-at-every-original-quartic-own-prime.md)。任一原异常p>37若v_p(j−1728)为奇数，则V_ext/√Disc(K)>p^(1−ε)，V_ext只含q≥5、q≠p的正奇1728接触。真实匹配四次导子满足Disc(K)c≈V_ext；非整支用单匹配界，非高斯整支用旧二分点判别式界。新高斯整支在原复尖选同一物理角色，以带权下降Gram的多Hecke系统、整有理分量压缩、两枚反射Frobenius及原高度下界完成排除。任意极、三次支与所有K均容许；V_ext仍可能增大。

**R2119-simultaneous-comparison-with-fixed-cm-curves-on-the-remaining-two-division-fields**（已证明）：[完整证明](../results/R2119-simultaneous-comparison-with-fixed-cm-curves-on-the-remaining-two-division-fields.md)。固定二分点域的两类剩余情形在每个充分大的真实层P=p^h，都迫原E的某个有理二扭满足E′[2P]≅A[2P]：五个类数一域各一个固定maximal-CM A，纯三次域仅A_b/A_b²。ν=λ/ψ的十二次幂为1，ν²只在固定有限S分歧，有限非单位相位由split素的非零整迹范数剔除；再以二挠奇偶迫同2P。固定二挠号域的p≡1(mod3)整层积有效界仅余这五个比较。已有Anni–Siksek的首层有限CM列表不重计；固定CM比较本身不作排除。

**R2119-a-positive-cubic-numerator-bound-at-every-original-cubic-own-prime**（已证明）：[完整证明](../results/R2119-a-positive-cubic-numerator-bound-at-every-original-cubic-own-prime.md)。任一原异常p>37若3∤v_p(j)，不论满/三次小Cartan惯性、二三处型、外四次惯性及有理分母，都有√Disc(K)·A₊^(p)>p^(1−ε)；A₊^(p)只含q≥5、q≠p的正非三倍j赋值素。实际匹配三次导子介于A₊与18A₊之间。小惯性p≡11(mod12)以全部杀二角色和真实CM/Steinberg商付同一μ12恒等式，去掉旧bc门槛的b；整支接R2086/R2092。D和正分子积仍可任大。

**R2119-all-original-cartan-levels-at-a-fixed-two-division-field-outside-the-eisenstein-and-conductor-two-exceptions**（已证明）：[完整证明](../results/R2119-all-original-cartan-levels-at-a-fixed-two-division-field-outside-the-eisenstein-and-conductor-two-exceptions.md)。固定原二分点三次域F，以真实全深十二次主理想式和三循环Frobenius奇迹，得到可计算整数B(F)，整除所有原曲线各异异常素数达到层p^a之积；任意有理j、原分母及实高度均容许。仅留下K=Q(√−3)的纯三次正规闭包，以及K=Q(√−m)、m=11,19,43,67,163且T=H₂(K)的五个特定域。非主类及其余类数一情形逐一有明确非零整数见证；不声称这两类剩余域已排除。

**R2119-only-the-matching-external-inertia-bounds-a-nonintegral-original-curve-at-large-full-additive-primes**（已证明）：[完整证明](../results/R2119-only-the-matching-external-inertia-bounds-a-nonintegral-original-curve-at-large-full-additive-primes.md)。原曲线非整有理j、满Cartan三次/四次/六次own惯性时，仅以匹配阶的真实外导子c即得显式Pi界及p≪ε(Disc(K)c²)^(1/2+ε)，另一阶外导子完全任大。p≡11(mod12)选择同一μ12限制的全部实际行；十二项关系的定量Weyl独立性给绝对门槛P*=(2000·145^5·259^3+1)^4。常数移动K时可无效，仍非全曲线绝对界。

**R2119-the-genus-three-fermat-twist-carrying-every-original-line-over-its-own-field**（已证明）：[完整证明](../results/R2119-the-genus-three-fermat-twist-carrying-every-original-line-over-its-own-field.md)。每个原异常p>37（任整/非整j）在Q上构造光滑genus3扭Fermat曲线 Tr_T/Q(d^ε z⁴)=0，d=disc(f)/f′(e)。有真实P_U∈F(Q(U))且Q(P_U)=Q(U)，不添二分根域；显式对称j-map恢复每个目标。全八级共同盘保留完整n=p+1忠实一阶项，Jacobian三sign商范数和=[2]，故原Jac(D)含全部Q(ζ_n)及反射半rank，不损失先前选二线可能的3倍角。固定整个(T,[d] mod Q×T×⁴)时，由原有理点及Faltings给所有原J有限、所有异常p有界（非有效）。变量T和第四次类仍未统一；此为新原点目标与准确固定数据消费者，不宣称绝对界。

**R2119-two-rotated-six-term-operators-force-an-integral-j-at-large-full-cubic-own-primes**（已证明）：[完整证明](../results/R2119-two-rotated-six-term-operators-force-an-integral-j-at-large-full-cubic-own-primes.md)。原满normalizer、满Cartan惯性、own-p缺陷3/6：全部p>37，完整实际三次角色族只要逐一满足Pi准确稳定/误差门或另有真秩零商，则原j必整数。p≡5(mod12)只需匹配c₃；p≡11(mod12)至多c₃和c₂c₃。两个固定六项旋转的Newton斜率互不相交，30列右乘adjugate造非零Laurent C、次数宽≤56；真q处torus特征行须support≤56却≥ceil(2p/3)，故p>83矛盾。53/71由已付9|n维数论证，41/47/59/83由单次公库Actions全圆整数norm-gcd证书排全部q>p+1；无选频率或换剩余嵌入。覆盖浅三次3∥n并合并此前9|n整性，不把两者重计为不同原点覆盖。仍未排整j或全部导子范围。

**R2119-integrality-from-the-matched-cubic-eigenspaces-of-the-original-full-inertia-twist**（已证明）：[完整证明](../results/R2119-integrality-from-the-matched-cubic-eigenspaces-of-the-original-full-inertia-twist.md)。满三次/六次own惯性且p≡8(mod9)：对每个实际s≡1(mod3)匹配cuspidal类型有真非零中央值，即原j为整数；每真导子通过已付Pi稳定/误差门即可。p≡17(mod36)仅需匹配a₃、另一类a₂任大；p≡35(mod36)至多a₃与a₂a₃。固定原CM-order的整Brandt算子替换给全族角色同时非零，故单一a₃情形的任大替换素数组合在删除有限例外之前即整。全Mellin投影Πη秩一位于阶3旋转平凡奇块，而六项算子奇左核唯一可能线在非平凡块，得同一原分母剩余域矛盾。无局部depth、类数或原分母限制；整j与任大全部匹配导子仍未排除。

**R2119-replacing-every-prime-of-a-fixed-cm-order-by-arbitrarily-large-primes-at-full-cartan-inertia**（已证明）：[完整证明](../results/R2119-replacing-every-prime-of-a-fixed-cm-order-by-arbitrarily-large-primes-at-full-cartan-inertia.md)。先固定任意无额外单位K、导子因子数k和t-admissible参考a*；除显式B*=6D a*|disc(H)H(0)H(1728)|的有限p外，每个允许inert满惯性层p（含浅三次p≡2,5 mod9及浅四次p≡3 mod8），各位置都有正密度Chebotarev素集，任意替换为其中任大素数后准确原周期仍非零，给真秩零商与有效p-only有限原j名单。实际Ω的prime-to-t角色χ完整保留；清除特征零特征基及逆矩阵分母，以足够高t-adic有限Galois商保证整个可能非半单Brandt格算子同余。删有限例外导子素数后全部组合原曲线（整/非整j）排除。K=−7实际原始角色全存在；量词是先k后p，再任大各导子素数，并非单一p上任意k。

**R2119-full-quartic-inertia-with-unbounded-cartan-discriminants-and-matching-conductors-at-every-level-seven-mod-eight**（已证明）：[完整证明](../results/R2119-full-quartic-inertia-with-unbounded-cartan-discriminants-and-matching-conductors-at-every-level-seven-mod-eight.md)。每个p>37、p≡7(mod8)满四次own惯性：原CM包在j≠1728有奇坐标即给其准确2-primary深度零周期非零、真非CM秩零商和有效p-only有限j名单，无D a²上界。对每个p构造正密度无界prime-discriminant K，允许其他任意有限奇素局部符号；每K有两正密度split/inert素集，任意多个混合squarefree导子均保留此非零，所有指定原始p局部角色和各真二次导子均可延拓。删有效有限K名单即全部这些原曲线（整/非整j）不存在。精细p标记每点重数w_j/u_a，未除t|p+1；Mazur模2+Tate+Chebotarev给真实全Hecke模消费者。另付K=−7、p≡8(mod9)满三次的无界导子族。仍非全部K或绝对p界。

**R2119-the-full-odd-cartan-character-family-forces-an-integral-j-at-a-quartic-own-prime**（已证明）：[完整证明](../results/R2119-the-full-odd-cartan-character-family-forces-an-integral-j-at-a-quartic-own-prime.md)。原满normalizer、own-p缺陷4满惯性，全部p≡3(mod4)：若每个实际奇Cartan角色ord>4满足本篇准确Pi稳定门/带u_a误差门（或另法逐一有非CM真秩零商），则原j必为整数。p≡7(mod12)只需真a₂；p≡11(mod12)至多a₂和a₂a₃，共同p≥D(a₂a₃)²即足。全奇角色Mellin给Πδ(D_a+D_−a−D_ia−D_−ia)=0；二断点递推、旋转特征基和完整等差根多项式矛盾在每个真分母剩余域成立。order4缺角色是字面零行，可补Mellin而不假造商。取消此前p≡7(mod8)限制；没有排除整j或任大D a²。

**R2119-a-rank-zero-quotient-on-the-full-cartan-inertia-twist-using-only-the-matching-additive-primes**（已证明）：[完整证明](../results/R2119-a-rank-zero-quotient-on-the-full-cartan-inertia-twist-using-only-the-matching-additive-primes.md)。原p>37潜好超奇异加性e=3,4,6且I_p=C的满惯性分支：由实际Honda指数B取ψ=ψ0^(6/t)、θ=ψ^B，θ≠ψ±；准确Ξ仅保留与own-p同型的射影惯性t=3或2，异型接触及所有极全部消去。仅其真prime-to-p导子a与K进入门：p≥D a²，或p>u_a a_D²4^ωD16^ωa0 T(Da²)²Da²/(h(O_a)L_a²)，即有精确型非CM level-p²非零中心值及每个实际配对扭曲分支上的有理秩零商，并给可计算的仅p有限j名单。a_D|9或4；无类数、分母、深度或其他素支持界，仍不覆盖任大D a²或good-own-p且不推出绝对p界。

**R2119-unbounded-cartan-discriminants-and-primitive-cubic-conductors-at-each-original-small-inertia-level**（已证明）：[完整证明](../results/R2119-unbounded-cartan-discriminants-and-primitive-cubic-conductors-at-each-original-small-inertia-level.md)。每一原小惯性p>37、p≡2,5 mod9及任意有限指定奇素局部条件，构造无界极大整环二次域K且v_K≠0 mod3；对每个K有分裂/惰性两正密度素集，任意非空混合平方自由导子积的每组本原局部三次角色都可扩成真全局角色，且每个实际Gross周期非零。删去前条秩零商有效给出的仅p有限候选字段后，全部这些原非CM E（任意分母）不存在。已付超出固定K/小D：无界D、c及因子数可随各p变化；不声称单一K集同时覆盖无穷p，不重计单层Faltings的定性有限性。

**R2119-the-antipodal-plane-model-and-sparsity-of-all-original-exceptional-invariants**（已证明）：[完整证明](../results/R2119-the-antipodal-plane-model-and-sparsity-of-all-original-exceptional-invariants.md)。全体原非CM有理J、任意分母/旋转K/异常p>37：H(J)≤X的异常(J,p)总数≪εX^ε，并有全有理exp(C logX/(log₂X)^(1/6))、整数exp(C logX(log₃X/log₂X)²)统一增长率。用原p+1同源邻点的反足配对S=Σj_i j_hi，逐尖点唯一最高极项恢复matching，真平面模型精确次数δ=(p²+1)(p−1)/2；每根只用一次的Gauss/Mahler高给h[1:J:S]≤(p+2)logX+O(p logp)，CCDN得逐层p^12 X^(2(p+2)/δ)。MW截prime尾，Rémond有效点数支付有限低层，全程不固定K；p≥sqrt(logX/log₂X)的pair仅polylog。严格超越刚登记固定K计数的总覆盖，仍允许每个任大p孤立高点，不给绝对素界或无界反例族。

此前全部已证输入界及各自边界保存在[2026-12-10-gaps-before-simultaneous_residual_brandt_operators_for_original_cubic_conductors-8381f4f330f3.md](../notes/2026-12-10-gaps-before-simultaneous_residual_brandt_operators_for_original_cubic_conductors-8381f4f330f3.md)；下方全部全局未付量词和结构缺口原样保留，旧结果不重计。

**R2119-simultaneous-residual-brandt-operators-and-unbounded-cubic-conductors-at-original-exceptional-levels**（已证明）：[完整证明](../results/R2119-simultaneous-residual-brandt-operators-and-unbounded-cubic-conductors-at-original-exceptional-levels.md)。原small-inertia C³分支：模3 Brandt局部单位门保留实际CM packet，对任意有限允许层集合及同一K（vK在各层非零）构造一对共同正密split/inert素集合，任意非空平方自由混合导子积、每个实际primitive cubic η都使真Gross period非零。K=−7给41/47/59/83共同集合，所有此类原非CM点（含整j、任意分母）由R92+R109排除；K=−11另有41的显式F27谱，所有导子真可实现且无素因子数量/大小上限。任固定p的非零实际period经真三色除子映射及degree≤6 torsion界给p-only有效有限原j表，故该导子族充分大成员亦在任固定p排除。层的惯性幺幂正规闭包独立构造共同素类，不声称无限p共同集合或绝对覆盖。

**R2119-effective-original-heights-from-one-marked-contact-and-large-single-contact-primes-at-sparse-support**（已证明）：[完整证明](../results/R2119-effective-original-heights-from-one-marked-contact-and-large-single-contact-primes-at-sparse-support.md)。五个原CM比较d=11,19,43,67,163中，任一个固定有理方向或六个实际标记接触方向，只要其允许素数支撑固定，即给原(X:Z)与j的有效高度界、可枚举有限候选表及全部原极点/极阶界；支撑内赋值、其余接触、分母根平方类及Y任意。以原F(X,Z)=WY^(N/2)作坐标变换，b=W/L³为S单位，BBGMOS范数型定理消去其无界高；Y为单位时改用m=3。各新增接触素在自身系数字段只有一个度一位，故若支撑数ω=o(logN/loglogN)，每组件最大单素q≥N^(1/9−o(1))；三不交轨道支撑同时稀疏给三个不同此量级原素。旧固定支撑N界与rad乘积界不重计；无支撑稀疏假设的全部原量词仍未排除。

**R2119-subpolynomial-counts-at-a-fixed-two-division-sign-or-rotation-field**（已证明）：[完整证明](../results/R2119-subpolynomial-counts-at-a-fixed-two-division-sign-or-rotation-field.md)。固定任意有符号平方自由d，对全部H(t)≤X的原非CM J=1728+dt²，存在任意p>37异常的参数总数≪d,ε X^ε；亦对任意固定有限旋转域名单内全部H(J)≤X的原j成立，含九个类数一域、任意分母。整数参数/整数j得到exp(C logX log₃X/log₂X)显式增长率。实际两分判别式只允许有限K；原全层有限域扭曲给trace零残类≪q/p，射影行列式筛同时处理分子分母，MW只付log高；有限小p窗口用Faltings。计数常数含非有效有限窗口，不给逐点素界，稀疏无限异常序列及全部移动K仍未排除。

**R2119-exact-moving-shifted-supports-with-a-prescribed-ordinary-trace-in-every-rational-cubic-class**（已证明）：[完整证明](../results/R2119-exact-moving-shifted-supports-with-a-prescribed-ordinary-trace-in-every-rational-cubic-class.md)。任意非立方类A、任正整数n（奇偶均可）、任大下界，构造同一精确活动V的两对偶立方类真实圆锥，在任意r≡23 mod24且r∤A的迹3余盘内每个原非CM点全p>37满像。全部新q≡1 modr使真实block局部为平方，配合三次resolvent与Hasse互反实现原点及固定真S4域；几何参数覆盖A4与2/各ℓ≥5全层无共同商，HIT带弱逼近在同圆锥给无穷元每个素ℓ均满。固定V仍有无界分母/移位平方类，但该末段的浅极不冒充全深极。cube和n=0仅记录Lemos旧覆盖；未排任意原J。

**R2119-every-exact-denominator-and-either-real-direction-in-one-traced-quadratic-norm-family**（已证明）：[完整证明](../results/R2119-every-exact-denominator-and-either-real-direction-in-one-traced-quadratic-norm-family.md)。预先任取精确正分母 D≥1、任一实方向 ε=±、任意 r≡23 mod24且r∤D，给非空整数同余进程 J=1728+ε(m²+r)/D；进程中每个非CM原曲线全p>37满像，并有无穷元在每个素数均满像。δ=(εD/r)正取真实迹3、负取迹2，所有活动1728素由二次norm强制在r为平方，使每个可能K惰；可同时指定任多任大的正奇接触及排除有限其它接触。全部极及其深度是原输入D：含整j、一个奇深极L^{p^h}与其p^h次幂Tate参数。23的两迹给手算表；小素由二次参数覆盖的真实PSL不交及整数HIT。旧norm pencil的整元/双深极不重计；新增任D精确、双实号和同一进程的全素满像，未覆盖任意分子。

**R2119-a-four-cycle-test-and-an-absolute-37-criterion-in-every-noncubic-class**（已证明）：[完整证明](../results/R2119-a-four-cycle-test-and-an-absolute-37-criterion-in-every-noncubic-class.md)。任意非立方 a 的 F=Q(∛a)，把所有正范数平方且在2/3外估价偶的有限平方类 H 同时加入实根，再用复共轭 Chebotarev 选一个 r(F)≡23 mod24 杀掉 H。所有实际标记主理想、q/r均正及∏π_q符号负的原点统一有 p≤max(37,2√r)，与V的数目/大小、原分母/K无关；小p仅有限例外支撑。每条已实现 W 圆锥都有同一 r 的迹1余盘，真实点在该盘全 p>37 满像；窄射线+互反给任奇数个任大活动素、两对偶立方类真S4实例。固定r0=23还给所有23∤a的指定W整圆锥绝对37判据。余盘中的新点不替代未满足判据的任意原点，未计全局完成。

**R2119-density-of-moving-odd-shifted-prime-supports-in-every-fixed-noncubic-class**（已证明）：[完整证明](../results/R2119-density-of-moving-odd-shifted-prime-supports-in-every-fixed-noncubic-class.md)。固定任意非立方类 a、S⊃{q:q|6a}及任意 n≥1，所有大小 n、max≤X 的移位正奇支撑 V 中，能容纳任一原非CM E、任一异常 p>37 的支撑比例趋零；每个好支撑同时覆盖其上全部原曲线/分母/K/p。用真实度一素标记、窄理想类及有限 S′平方类 H，射线商上的生成元单位作用先整体吸收，再对每个 β/I 联合探针得上密度≤|H|2^n(3/4)^m；先X极限后m极限，有限小p窗由gonality+Faltings支付。每个固定a有正密度 singleton 支撑真实承载无穷原 j，避免空计数。固定a/n及孤立剩余支撑仍未逐点解决，不是全局完成。

**R2119-one-four-cycle-test-for-each-nontrivial-rational-cubic-class-supported-on-two-and-three**（已证明）：[完整证明](../results/R2119-one-four-cycle-test-for-each-nontrivial-rational-cubic-class-supported-on-two-and-three.md)。把移动正奇 v_q(j−1728) 的两探针输入推广到〈2,3〉内全部8个非立方类：2/4 用71、3/9 用239、6/36与12/18 用47。逐域证明 h_F=1、正单位及3域的2处额外类在指定探针均为平方；真实标记 π_q 的乘积符号为负且所有 q 为探针平方即使真实 E[3] Frobenius 为四圈，排除该原曲线每个 p>37，任 K、任分母。窄射线+逐新素Hilbert互反给任意奇数个任大活动素，并同时实现每行两立方类的精确 V；原分母和移位平方类无界。存在性末段的浅极样本不声称满足指定 p 的全部深极条件，表外类及不满足符号判据的原点仍未付。

**R2119-one-prime-for-every-exceptional-level-on-a-fixed-projective-torsion-field**（已证明）：[完整证明](../results/R2119-one-prime-for-every-exceptional-level-on-a-fixed-projective-torsion-field.md)。固定任一满项目3/4/5除法裸域T，可在指定原E、标记、分母、全部异常p和各K之前选同一个r=r(T)，r≡−1 mod(120∏_{q|discT,q≥7}q)、r≪rad(30discT)^C。抽象项目群中选择与复共轭同阿贝尔像且阶>2的γ，含模4两种实际复共轭；任何实现T的原E在r都可真二扭为好且trace非零，所有实际达到层的∏p^{h_p}整除同一个a_r*。精确识别项目分歧的原正非三倍0接触、正奇1728接触及非m倍真极；全部不可见深极和坏扭素退出参数。非cube J用真S4模3域，允许全部K（含Eisenstein）同时变化，常数独立原分母；T/活动接触支集仍变，此为严格更小输入依赖界，非绝对完成。

**R2119-two-four-cycle-tests-for-moving-odd-valuations-of-the-original-j-minus-1728**（已证明）：[完整证明](../results/R2119-two-four-cycle-tests-for-moving-odd-valuations-of-the-original-j-minus-1728.md)。对原J=2t³或4t³，V={q≥5:正奇v_q(J−1728)}任意移动；若V每q在23/47均平方且实际一次标记素π_q的两个Legendre积之总积为−，则全部原p>37满射，任K及原分母。F=Q(∛2)中真3-division block类w=d(s−12)的奇价恰在q除标记一次因子外部分，ClF=1及正单位平方商将其精确还原为ε^i∏q/π_q；两探针消单位歧义并强制一处真实四循环、所有可能K同惰、0<|a_r|<37。完整非空：任正奇n、任B可用窄ray素和逐次Hilbert互反构造n个>B活动q，两种J类各无穷非CM曲线且真V恰等指定集；每固定V内原分母和J−1728平方类仍无界。本结论新增实际原曲线分支，互补符号/一般三次类未排。

## 真实低挠比较的缺口

**固定判别式六次类仍欠的四个 CM 目标。** 仅凭二、三分点域有限性不能完成排除。在固定二分点剩余比较中，−11在3分裂，爱森斯坦比较曲线有有理三同源；但−19、−43、−67、−163在3均惰，故三挠四循环的平方迹可能与比较曲线一致。需控制这四个固定CM目标上、同一原曲线的全部实际P比较及其匹配二、三挠模；未证固定判别式六次类的全界，更不能视为绝对一致性。

## G12固定行的已证特征p结构（外素共同单位未付）

**2026-12-09-gauss-products-and-bessel-translates-at-the-fixed-cartan-place**（已证明）：[完整证明](../notes/2026-12-09-gauss-products-and-bessel-translates-at-the-fixed-cartan-place.md)。原固定B(s)=Kχ(Ds²/4)。Gauss反射经Mellin只给Σ_u Kχ(u)Kχ⁻¹(u/t)=p²δt1的全norm卷积逆；Fp²唯一quadratic ηp∘N在同壳为常数，不能产生真正h加权C。h的central-trivial扩张恰p3(4)存在并为quartic，此时C参数order12；p1(4)根本无此扩张。另逐trace-norm计数重证b(a)=−Kχ(−1/a)/p的Fourier=−ψ(3s^(1/3))，包括square shell及重根。Gu新稿的整circulant可逆使用inverse-norm参数，不给原固定place两项的单位，G12保持原问题。

**R2119-an-external-prime-product-bound-for-the-two-fixed-cubic-cartan-rows**（已证明）：[完整证明](../results/R2119-an-external-prime-product-bound-for-the-two-fixed-cubic-cartan-rows.md)。固定两原C行的同位共同理想下降到实cyclotomic域：e=k mod2、U=(E1−E2)/(ζp−ζp^{-1})^e整，脱p理想范数J|gcd(M_B,M_G)，每允许q的坏频率及深度正由各实素位min(vB,vU)计，避免rational norm跨位假阳性。Parseval给M_B<√e·p^{(p−5)/12}；原频率精确为Birch平方参数，Katz SL2的二次拉回及Sym^j/GOS/Weil界、正规化log级数再给logJ≤(p−5)logp/12−(p−1)/4+O(p^{3/4})及全p显式式(5)。排除所有超窗外q；窗内两原行同位单位仍未证明，不计原p绝对排除。

## 全局原问题的精确数值接口（上界未付）

**2026-12-09-ordinary-double-points-marked-by-the-original-cartan-torsion**（已证明）：[完整证明](../notes/2026-12-09-ordinary-double-points-marked-by-the-original-cartan-torsion.md)。同一原反等距Cartan图的genus2 Jacobian，经补同源u到E²：统一大p后像恰有p²−1个普通节点，全部非挠，{±节点}与原ker(u)\{0}/±真Galois等变，故其Kummer标记有同一实际Cartan域mod±的剩余域。Baker–Poonen+已刊GGK对C³差像deg≤768给三点torsion packet差阶的一致界，再由Merel和原K上椭圆子簇/商排三重与相切。任有限秩Γ内节点满足2#nodes≤c(2,2)^{1+rankΓ}，原标记张成秩≫logp；同域上各实际δ扭的秩和同受下界。变化域/节点秩没有上界，未排G1。另校正Gao–Gu的Q(i)-simple分支并保留其高度条件，三新预印本不作证明输入。

**R2119-rational-polarization-degrees-detecting-the-original-cartan-levels**（已证明）：[完整证明](../results/R2119-rational-polarization-degrees-detecting-the-original-cartan-levels.md)。同一原E及χ、真实已达N上的tracezero graph给Q面Bτ，全部Q极化精确对应a,b>0且a≡ub modN、degλ=(ab)²；每p处u非平方，故有deg=m⁴极化当且仅N|m，整个原同χ层积由该未标记Q面内在恢复。可选同原E,p的τ使最小sqrt(deg)≫p/logp；同K=Q√−d可同时选τ²=−d给≥(N−1)/d，p3mod4及p5mod8分别有精确p−1、(p−1)/2。Serre uniformity反向用Arai全小素深度与旧c(B)|2M²造有界第四幂度Q极化，得到新的数值等价接口。几何主极化/二次扩域不付Q上界；R上显式反例和GR高度依赖均已保留，未解决G1。 

## 3. 路线判断与登记边界

**R2119-noncubic-denominators-and-a-large-odd-pole-on-the-remaining-127-row**（已证明）：[完整证明](../results/R2119-noncubic-denominators-and-a-large-odd-pole-on-the-remaining-127-row.md)。七类数一域定理仅余k=−163、p127、f=6/326/489时，原numerator A必signed cube；B在172个共同小素位为非零cube。B本身不能是cube：否则原mod3落Nns，四个真实good probes只余f489的ε₃=det₃，该实际群又在Nsplit，Lemos已刊Th1.4排127。另精确F2对偶证书迫一个odd-order真pole的素数>500000（不指所有pole，亦不与prime-to3之pole混同）。只登记这一个固定诊断，不推绝对p界；脚本/参数/内联run/输出SHA齐备。

**R2119-the-own-prime-type-character-on-torsion-cross-ratios-and-neighboring-discriminants**（已证明）：[完整证明](../results/R2119-the-own-prime-type-character-on-torsion-cross-ratios-and-neighboring-discriminants.md)。全原Nns像、own-p非quadratic e3/4/6时，原p挠Kummer交比及其全部Galois组合的W投影被实际τ局部行全杀；ν≥2时更是local p次幂。深度一的θ≥1/2由torsor ramification阈值，θ1/3由LT迹公式：仅剩角d+p−1，可能迹要求m=d−p+2，与formal log有效项p|m矛盾。Vélu归一neighbor discriminants的W由交比central norms生成，故同样零。全是纯局部结果，浅pole的virtual-unit条件仍另守；不代表所有全局units皆零。

任大D/U、原浅极、变化原projective域的指定类群分量及原点特殊增秩仍未全面排除。最新全部层积已可用rad(T)，真正首逃/整个W只已在selected split处降低费用；selected-inert共振cusps的完整后续稿正核。外q窗内仍需同β同s同位排除，不得以别的频率或单独范数替代。

原p扫描DONE，不扩范围扫描；只已登记p59一个结构诊断。Chebotarev辅助素不是原pole；generic零秩不排特化，局部相容不证明全局谱非零，固定对象的Northcott/Faltings不变为移动对象的共同阈值。已排的纯p二分域整支和未付来源均在完整档，不另计新覆盖。global专职审视全部完成量词并核新输入。

## 原标记节点的结构约束（变化域秩上界未付）

**2026-12-09-two-independent-coordinates-in-each-cartan-marked-kummer-point**（已证明）：[完整证明](../notes/2026-12-09-two-independent-coordinates-in-each-cartan-marked-kummer-point.md)。统一大原p的每个Cartan标记节点取canonical双倍Z=(x,y)，其Kummer域恰H=K(E[p])/{±I}。真实外元σ经K内调整满足RσZ=±Z，故σ²Z=−Z，两个坐标同正高度且正交，在同一非平凡δ扭E^δ(H)上线性独立。原label另给ρ(σ)²=−I、det1；H(Z)/H^h为cyclic quartic且base含μp，不误认H(Z)为division field。变化域上的秩上界仍缺，未给绝对p界。

## 全局路线的精确结构边界（不计原p新覆盖）

**R2119-joint-supersingular-reflections-through-arbitrary-dyadic-depth**（已证明）：[完整证明](../results/R2119-joint-supersingular-reflections-through-arbitrary-dyadic-depth.md)。真超奇异 Frobenius 可同时命中所有指定原奇 Cartan 层及任意 2^a 的联合射影复共轭类。假设模二 S₃，正判别式无额外前件（亦可 C₃），负判别式要求 √2 不在 L(i,√Δ)；仅此层存在性，不给最小 q 或 p 界。

**R2119-uniform-absolute-unit-characters-without-vandiver-and-the-limit-of-unramified-orientation-probes**（已证明）：[完整证明](../results/R2119-uniform-absolute-unit-characters-without-vandiver-and-the-limit-of-unramified-orientation-probes.md)。任意 p 无 Vandiver 前件，至少 ≫p/log p 个绝对除法多项式圆单位坐标有一维比较。固定有非堆叠 CM 点的 p 时，即使检遍所有未分歧 q≡1 mod p，此层 CM 标签和取向也允许无穷多 K；不产生非 CM 有理点。

**R2119-exact-order-local-images-and-long-jordan-blocks-on-the-ordinary-original-orbit**（已证明）：[完整证明](../results/R2119-exact-order-local-images-and-long-jordan-blocks-on-the-ordinary-original-orbit.md)。固定 q≥5 良普通且约化自同态域非高斯及 Eisenstein，p+1=q^a n，q∤n，ω(n) 有界。原六标邻点所有 q 位联合去挠模 q 像中，对每个固定 h|n，精确阶 n/h 至少一轨 Jordan 长度≥(1−o(1))q^a；⟨q,−1⟩在单位群指数≤D 时维数≥(1−o(1))(p+1)/D。

**R2119-many-independent-local-images-on-the-original-projective-field-at-an-ordinary-prime**（已证明）：[完整证明](../results/R2119-many-independent-local-images-on-the-original-projective-field-at-an-ordinary-prime.md)。固定 q≥5 良普通，真实六标同源点在原投影 p 域所有 q 位的联合模 q 去挠局部像维数 ≥exp((log 2−o(1))log p/loglog p)。单位置另有同型 Frobenius 阶界和统一稀疏例外，任意 Cartan 域及分母。未给相撞上界。

**R2119-fixed-shift-frobenius-transfer-for-the-two-jet-test-on-the-four-original-comparison-disks**（已证明）：[完整证明](../results/R2119-fixed-shift-frobenius-transfer-for-the-two-jet-test-on-the-four-original-comparison-disks.md)。四个固定 d 的每组固定 α 移位相关由同一有限 Galois 扩张的 Frob_p 决定。任一惰性测试素 p₀>3 的数表若排除所有许可标量，至多两次移位即可传给正密度惰性素数。反之任一固定有限清单及固定精度均有正密度的复共轭类使这些未归一和全零。

**R2119-one-ramified-prime-residue-disk-for-all-original-points-in-each-fixed-full-cm-comparison**（已证明）：[完整证明](../results/R2119-one-ramified-prime-residue-disk-for-all-original-points-in-each-fixed-full-cm-comparison.md)。四个 d 与任意惰性 p 的满 6p 比较，二标只保留判别式取向后，所有原有理点可由保 j 的有理自同构移到 O 的同一 d 处剩余盘。参数 t=√d·b，b∈Z_d，每值确有局部满标提升；本原商与对数方程下降，换标和许可的扭只整体变号。没有进一步局部同余或全盘唯一性结论。

**R2119-all-rotation-characters-of-the-marked-difference-in-the-wild-three-adic-eisenstein-disk**（已证明）：[完整证明](../results/R2119-all-rotation-characters-of-the-marked-difference-in-the-wild-three-adic-eisenstein-disk.md)。Eisenstein 野三处非立方且真正共二标比较时，归一满 p 扭上 P−O 的全部 (p+1)/2 个旋转在 k 上线性独立，含平角和小阶；固定三商也给全部 (p+1)/6 角。非平三角保留变动的立方类。固定商已有 j=−12288000 的另一 CM 点在同盘且也给全角，故仅凭该商的秩不能排除。

**R2119-a-primitive-heegner-quotient-with-exact-chabauty-rank-on-the-four-original-comparison-curves**（已证明）：[完整证明](../results/R2119-a-primitive-heegner-quotient-with-exact-chabauty-rank-on-the-four-original-comparison-curves.md)。对 d=19,43,67,163、惰性素数 p>37、n=p+1，原满 6p 比较曲线有本原 Heegner 商 B，维数 φ(n)，有理秩与每一有限处对数张成维数均恰 φ(n)/2。每一本原逆对的斜率超越；代数解处公共交数恰为映射首个非常数阶。逐 p 孤立，未给统一半径和全盘唯一性。

**R2119-the-exact-local-weil-multipliers-at-the-ramified-prime-of-the-five-fixed-cm-targets**（已证明）：[完整证明](../results/R2119-the-exact-local-weil-multipliers-at-the-ramified-prime-of-the-five-fixed-cm-targets.md)。五固定CM靶d=11,19,43,67,163的任意n≥3、(n,d)=1全层扭曲在Q_d无尖点；有点当且仅当全部乘子同时在单位平方类{1,d}（偶n）或{1,2,d,2d}（奇n）。偶层两类均有有理CM点，一次K扭即可严格辛。四个d≡1(mod3)的反辛水平六曲线当地空，d=11例外。合数相位分类，不把原正辛余支算为已排。

**R2119-actual-twelfth-power-characters-and-the-small-list-of-moving-rotation-fields**（已证明）：[完整证明](../results/R2119-actual-twelfth-power-characters-and-the-small-list-of-moving-rotation-fields.md)。仅记结构，不增计已由全j反足模型覆盖的计数。原J=A/B满足B=b^p、Dodd|A−1728B及D≤8·1729X；实际十二次幂角色定向后主理想值固定，可能μ组成Cl(K)→μ_(p+1)的一部分，至多|Cl(K)[p+1]|。普通大筛高矩给仅由二次角色定义的polylog薄字段名单；名单外不同K的原点在共同trace-zero模q集合做混合碰撞，不付字段总数。每(K,p)另有实际分歧短区间及μ两独立界，合成的X^(1/4+ε)总计弱于已发布X^ε，明确不重算新覆盖；逐点仍可落任一分支。

**R2119-a-gaussian-quartic-orbit-over-one-original-two-line-and-fixed-modular-elliptic-targets**（已证明）：[完整证明](../results/R2119-a-gaussian-quartic-orbit-over-one-original-two-line-and-fixed-modular-elliptic-targets.md)。每个原非CM异常p>37（含整j、孤立p）：在原二线三次域L上，用Q-有理eta形式g_p给真四次根 a_U，不扩张LQ(U)，构造同一Gaussian G_H上的全部p同源邻点。满八级共同标记、源差分与Hasse一阶项给v=1/(p+1)的忠实旋转初项，固定好模型形式挠值排挠；其C_L循环span含Q(ζ_d)，d=n除且仅除原S₃二分闭包⊂D时d=n/3，真实反射域rank≥φ(d)/2。并行固定Q椭圆目标X₀(11)（非CM）与X₀(32)，d_m≥n/12或n/48，亦强制primitive rank。新目标结构，无绝对p或全部域秩上界，按结构登记，不重计成新增原点排除。

**2026-12-10-why-the-three-detected-131-weights-miss-the-positive-sign-rankin-factors**（已证明）：[完整证明](../notes/2026-12-10-why-the-three-detected-131-weights-miss-the-positive-sign-rankin-factors.md)。已核失败路线：131的三实际权j=−20,−6650,−800共有square-prime Hecke特征q^{−10}+q^{11}；由实际归一化自伴对应和同点Tate配对得某个承载原有理点的同余Hecke块。其残余惯性比ω^{±21}，Savitt corrected Cor6.15经实际不可裂格给supercuspidal i=22/110，norm-one类型阶6；原upper-cubic旋转角色在同群的阶仅11/22/33/66，局部匹配失败，所检测特征的块为负根数。R166的阶44正号商不能消费这个见证；不声称原点所有其它正号投影都零，不计任何新原p覆盖。

**R2119-primitive-dihedral-characters-of-the-original-isogeny-fiber-in-J0p**（已证明）：[完整证明](../results/R2119-primitive-dihedral-characters-of-the-original-isogeny-fiber-in-J0p.md)。对每个 full Nns 原 E[p]，在固定 J0(p) 中证明同一 E 的 p+1 个同源核所给二面体角色 D_{A,d} 在 d>(1600/7)2^{ω(d)} 时非挠；显式稀疏除子、实际 p 惰性中 cyclotomic 核元素及 gonality 给满 φ(d) 原始秩，所有 d≥7320 可用，rank J0(p)(Fpr)≥p+1−O(1)，每个反射域取半。推回实际 X_E(p) 的 Z_m 后有 rank J(Fpr)≥(p−1)((p+1)/2−O(1))。全部原分母/K/高度适用；只付指定点秩的必要条件，不计新原 p 排除。另澄清 A_m 与 K 扭由 h−h⁻¹ 在 Q 上同源，两侧秩相等。

**R2119-a-primitive-dihedral-rank-jump-on-one-fixed-quadratic-base-modular-jacobian**（已证明）：[完整证明](../results/R2119-a-primitive-dihedral-rank-jump-on-one-fixed-quadratic-base-modular-jacobian.md)。把指定角点移到只依赖p的固定标准J_sc(p)/k_p，k_p=Q(√((-1)^((p−1)/2)p))：中央标量的半线性下降保留全部PSL₂甲板，F_pr∩Q(μp)=k_p。令K′=Kk_p、B_d/F_pr为原项目表示给出的相对K′次数d循环层，则∑_{d|m}μ(m/d)rank J_sc(B_d)≥(p−1)φ(m)，指定真点精确迹零至每个真中间域且模p本原；每个反射定域的原始新秩至少一半。原131两测试分支固定基Q(√−131)，逐行m33/66，真新秩≥2600及≥1300，原数域次数4m/2m。此为固定Jac上实际变化循环域的必要条件，未提供未知新秩上界、不计新的原p排除。

**R2119-one-ramified-sign-inertia-normally-generates-the-entire-determinant-one-tower**（已证明）：[完整证明](../results/R2119-one-ramified-sign-inertia-normally-generates-the-entire-determinant-one-tower.md)。原full Nns且K在p不歧时，每个歧于K的r≠p均有真实四阶惯性s（s²=−I）；其在整个实际p进像中的闭正规包恰为det=1核，逐层sl₂无不变量/余不变量证明，并独立处理每个有限层。因而Q(E[p^∞])∩Q^(p)=Q(μ_{p^∞})，所有n也有精确有限层等式。任实际非标准普通角平面B/L⁺同时与Q(E[p^∞])Q^(p)线性无交；指定cuspidal Tate读数的非p可除性在两座全部挠点塔共同加入后仍保持。本项为精确结构结果，非全原p新排除，也不重复旧two-division环类one-inertia。

**R2119-the-exact-angular-weights-passing-all-shallow-Tate-pole-valuations**（已证明）：[完整证明](../results/R2119-the-exact-angular-weights-passing-all-shallow-Tate-pole-valuations.md)。原满Nns的全部g非平凡偶角无需再扫描未知primitive cusp行：写−j≡u=a+bp (1≤u<p²−1)、d=(a+b)mod(p−1)，只要原曲线有任一浅真极，整条marked角的所有真极估值被p整除当且仅当a+b≤p−5，或d≤p−5且p|num(B_{d+2})。以四点Gram/Lucas证明非canonical tuple有单位因子、affine Gauss项精确估值0/1、scalar Bernoulli项含d0/p−3端点、canonical两角的原始cusp坐标缴足全部充要性；Frobenius交换digits不改判据。因而有浅极时全部scalar j≡2(modp−1)输入消失；若好惰ℓ的−ℓ生成signed scalar群，整个ordinary marked residue必零，不能再从该辅助素处索取非零见证。此闭合输入分类及来源边界不计新增原p覆盖；own-prime jet测试仍必须同时满足。

**R2119-the-canonical-marked-cross-ratio-weights-give-exactly-the-original-second-layer-plane**（已证明）：[完整证明](../results/R2119-the-canonical-marked-cross-ratio-weights-give-exactly-the-original-second-layer-plane.md)。对任何原满Nns、任own型与任真分母，证明交比(g−1)的canonical角2/2p实际Kummer radical恰为原E[p²]/E[p]反Cartan投影。Miller除点函数给真实Weil字符，联合cusp单位格逐角秩≤1；generic p² monodromy保证Miller原始，四点Gram/Teich反射与倍点多项式证明每p存在原理性signed tuple使Σδ[z]²恰一重p，故原交比也原始，未假设cusp子格p饱和。h1恰为原Φ₁，h≥2全局specialize零；ν=h1时不能从此角造普通p分裂新面。好惰ℓ的canonical读数非零恰p²∤aℓ，特别aℓ0全零；Cartan内非标量好Frobenius也全零。此为已有扭点源的精确识别，不计新原p覆盖，撤销把局部同线相减误当两个全局独立面的路线；继续非标准角及全局实际消费者。

**R2119-the-real-mirror-ring-classes-at-all-original-poles-and-the-actual-coefficient-primes**（已证明）：[完整证明](../results/R2119-the-real-mirror-ring-classes-at-all-original-poles-and-the-actual-coefficient-primes.md)。原v₂J=v₃J=0、K为实际二分符号且3∥p+1时，在同一实镜像L及全部真实极任意重数导子的普通ring class群中，两条实际三次根同时给Σa_q=0和e_p[p]=Σ_{q∈I_p}a_q，I_p对所有导子相同，允许p本身为活跃正J素。若有n个K裂真极、m个活跃三次正J素，所有原p在次数至少3^{max(0,n−max(1,m))}的同一指定子域全裂。旧平方自由全极导子的旋转关系已扣除；新增公共subset/维数信息，不把必要全裂条件当作绝对排除。

**R2119-a-nonreal-two-isogeny-and-the-wild-ring-class-norm-for-every-negative-sign-field**（已证明）：[完整证明](../results/R2119-a-nonreal-two-isogeny-and-the-wild-ring-class-norm-for-every-negative-sign-field.md)。对所有原J<1728的非退化S₃二分域，使用原非实2-isogeny标记与实际符号虚二次域F的CM二分点，构造β=Norm(z−y)；在原p第h层给β∈O_F[1/p]^×(Zp+p^{h+1}O_F,p)^×。2裂时选择第三非本征线并证明CM标记处处dyadic单位，2不裂时用唯一上升线；任变F、原分母、原p裂/惰/歧均保留。共轭两标记仅一独立约束，尚无同一点数值不相容，明确只记结构边界、不计新增原p排除。

**R2119-two-marked-cm-ring-class-norms-constrain-the-same-original-digit**（已证明）：[完整证明](../results/R2119-two-marked-cm-ring-class-norms-constrain-the-same-original-digit.md)。对同一原J=1728+u²、有理u及任意真分母，原p^h层迫每个选定奇判别式一类数CM场的带号范数G_F(u)≡bar(G_F(u))(mod p^{h+1})，每个模p坐标惟一提升且零提升恰为零。Actions实算p=59,71,79,83,103,107的两外场在每个非零SS坐标的次位冲突，故这些p的原平方支必须v_p(J−1728)≥2(h+1)。零坐标与其他p仍未排，未宣称六素数全排。 旧覆盖归属更正：平方sign全族的绝对有效界已由[R2065式(12)](../results/R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md)登记；p=79,103更已被R1318排除。本条是已覆盖族内的指定素数/局部提升条件，不计新增绝对覆盖。

**R2119-a-lower-bound-for-a-split-prime-with-vanishing-even-cyclotomic-moments**（已证明）：[完整证明](../results/R2119-a-lower-bound-for-a-split-prime-with-vanishing-even-cyclotomic-moments.md)。有限域引理：p≥7、q=np+1均素，z∈F_q阶p，令(1−z^s)^n=z^{f(s)}。若全部d=2,4,…,p−5的∑s^d(f(s)−f(1))为零，则q≥p(p+3)+1。偶矩消掉插值的全部≥4偶项，反射关系迫f=A+ns/2+Cs²；有限Fourier的Gauss值二阶乘差恒定，排n≤p−4并逐式排n=p−3,p−1,p+1。原曲线须另证这些矩同时为零，本引理本身不计新增原异常素覆盖。

**R2119-the-least-dimension-of-a-geometric-power-carrying-rational-torsion-at-the-original-prime**（已证明）：[完整证明](../results/R2119-the-least-dimension-of-a-geometric-power-carrying-rational-torsion-at-the-original-prime.md)。对同一原 full-N_ns 椭圆曲线 E，任意 A/Q 几何同源 E^n 且含有理 p 点的最小维数恰 φ(p²−1)，包括 p 整除同源次数的全部格。下界由 Hom(E,A) 的有限整 Galois 作用、逐元特征多项式及 cyclotomic 度数；显式 Z[ζ_{p²−1}] 正规化子下降构造达到界，并在实际 p 挠上嵌入 E[p] 的对偶给真有理点。对L给 n≥φ(|ρ(G_L)∩C|)、(p²−1)/|ρ(G_L)∩C|≤[L:Q]。原所有范数−1斜率的Res图曲面整轨道维数≤4(p+1)，故大p连整积及其Q子商也无有理p挠。

## 普通类群的点态必要条件（绝对覆盖未付）

**R2119-the-complete-binary-ring-class-test-and-the-single-dyadic-sign**（已证明）：[完整证明](../results/R2119-the-complete-binary-ring-class-test-and-the-single-dyadic-sign.md)。任意原 j、任意已达 p^h 层，在同一实际商域 K 中用 ν³ 乘原二除符号的奇判别式部分消掉全部奇处几何惯性，并在自有 p 保留完整 LT 比值。对每个阶 2^l 普通类 a^{2^l}=(α)，精确得 (α/ᾱ)₂∈ε(c)U₂^{2^l}；所有类的 ε(c) 来自同一个二处符号。K 奇基本判别式或 K=Q√−m 且 m 偶时，整个普通二主部环类序列分裂。补回旧 λ¹² 检验在 2^l≥(p+1)₂ 丢失的一位，包含整 j 和无真极；阶八显式类及 Kummer 交换子证明新旧位确实不同，但不宣称原点新增绝对覆盖。
