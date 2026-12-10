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

**R2119-effective-original-heights-from-one-marked-contact-and-large-single-contact-primes-at-sparse-support**（已证明）：[完整证明](../results/R2119-effective-original-heights-from-one-marked-contact-and-large-single-contact-primes-at-sparse-support.md)。五个原CM比较d=11,19,43,67,163中，任一个固定有理方向或六个实际标记接触方向，只要其允许素数支撑固定，即给原(X:Z)与j的有效高度界、可枚举有限候选表及全部原极点/极阶界；支撑内赋值、其余接触、分母根平方类及Y任意。以原F(X,Z)=WY^(N/2)作坐标变换，b=W/L³为S单位，BBGMOS范数型定理消去其无界高；Y为单位时改用m=3。各新增接触素在自身系数字段只有一个度一位，故若支撑数ω=o(logN/loglogN)，每组件最大单素q≥N^(1/9−o(1))；三不交轨道支撑同时稀疏给三个不同此量级原素。旧固定支撑N界与rad乘积界不重计；无支撑稀疏假设的全部原量词仍未排除。

**R2119-subpolynomial-counts-at-a-fixed-two-division-sign-or-rotation-field**（已证明）：[完整证明](../results/R2119-subpolynomial-counts-at-a-fixed-two-division-sign-or-rotation-field.md)。固定任意有符号平方自由d，对全部H(t)≤X的原非CM J=1728+dt²，存在任意p>37异常的参数总数≪d,ε X^ε；亦对任意固定有限旋转域名单内全部H(J)≤X的原j成立，含九个类数一域、任意分母。整数参数/整数j得到exp(C logX log₃X/log₂X)显式增长率。实际两分判别式只允许有限K；原全层有限域扭曲给trace零残类≪q/p，射影行列式筛同时处理分子分母，MW只付log高；有限小p窗口用Faltings。计数常数含非有效有限窗口，不给逐点素界，稀疏无限异常序列及全部移动K仍未排除。

**R2119-exact-moving-shifted-supports-with-a-prescribed-ordinary-trace-in-every-rational-cubic-class**（已证明）：[完整证明](../results/R2119-exact-moving-shifted-supports-with-a-prescribed-ordinary-trace-in-every-rational-cubic-class.md)。任意非立方类A、任正整数n（奇偶均可）、任大下界，构造同一精确活动V的两对偶立方类真实圆锥，在任意r≡23 mod24且r∤A的迹3余盘内每个原非CM点全p>37满像。全部新q≡1 modr使真实block局部为平方，配合三次resolvent与Hasse互反实现原点及固定真S4域；几何参数覆盖A4与2/各ℓ≥5全层无共同商，HIT带弱逼近在同圆锥给无穷元每个素ℓ均满。固定V仍有无界分母/移位平方类，但该末段的浅极不冒充全深极。cube和n=0仅记录Lemos旧覆盖；未排任意原J。

**R2119-every-exact-denominator-and-either-real-direction-in-one-traced-quadratic-norm-family**（已证明）：[完整证明](../results/R2119-every-exact-denominator-and-either-real-direction-in-one-traced-quadratic-norm-family.md)。预先任取精确正分母 D≥1、任一实方向 ε=±、任意 r≡23 mod24且r∤D，给非空整数同余进程 J=1728+ε(m²+r)/D；进程中每个非CM原曲线全p>37满像，并有无穷元在每个素数均满像。δ=(εD/r)正取真实迹3、负取迹2，所有活动1728素由二次norm强制在r为平方，使每个可能K惰；可同时指定任多任大的正奇接触及排除有限其它接触。全部极及其深度是原输入D：含整j、一个奇深极L^{p^h}与其p^h次幂Tate参数。23的两迹给手算表；小素由二次参数覆盖的真实PSL不交及整数HIT。旧norm pencil的整元/双深极不重计；新增任D精确、双实号和同一进程的全素满像，未覆盖任意分子。

**R2119-a-four-cycle-test-and-an-absolute-37-criterion-in-every-noncubic-class**（已证明）：[完整证明](../results/R2119-a-four-cycle-test-and-an-absolute-37-criterion-in-every-noncubic-class.md)。任意非立方 a 的 F=Q(∛a)，把所有正范数平方且在2/3外估价偶的有限平方类 H 同时加入实根，再用复共轭 Chebotarev 选一个 r(F)≡23 mod24 杀掉 H。所有实际标记主理想、q/r均正及∏π_q符号负的原点统一有 p≤max(37,2√r)，与V的数目/大小、原分母/K无关；小p仅有限例外支撑。每条已实现 W 圆锥都有同一 r 的迹1余盘，真实点在该盘全 p>37 满像；窄射线+互反给任奇数个任大活动素、两对偶立方类真S4实例。固定r0=23还给所有23∤a的指定W整圆锥绝对37判据。余盘中的新点不替代未满足判据的任意原点，未计全局完成。

**R2119-density-of-moving-odd-shifted-prime-supports-in-every-fixed-noncubic-class**（已证明）：[完整证明](../results/R2119-density-of-moving-odd-shifted-prime-supports-in-every-fixed-noncubic-class.md)。固定任意非立方类 a、S⊃{q:q|6a}及任意 n≥1，所有大小 n、max≤X 的移位正奇支撑 V 中，能容纳任一原非CM E、任一异常 p>37 的支撑比例趋零；每个好支撑同时覆盖其上全部原曲线/分母/K/p。用真实度一素标记、窄理想类及有限 S′平方类 H，射线商上的生成元单位作用先整体吸收，再对每个 β/I 联合探针得上密度≤|H|2^n(3/4)^m；先X极限后m极限，有限小p窗由gonality+Faltings支付。每个固定a有正密度 singleton 支撑真实承载无穷原 j，避免空计数。固定a/n及孤立剩余支撑仍未逐点解决，不是全局完成。

**R2119-one-four-cycle-test-for-each-nontrivial-rational-cubic-class-supported-on-two-and-three**（已证明）：[完整证明](../results/R2119-one-four-cycle-test-for-each-nontrivial-rational-cubic-class-supported-on-two-and-three.md)。把移动正奇 v_q(j−1728) 的两探针输入推广到〈2,3〉内全部8个非立方类：2/4 用71、3/9 用239、6/36与12/18 用47。逐域证明 h_F=1、正单位及3域的2处额外类在指定探针均为平方；真实标记 π_q 的乘积符号为负且所有 q 为探针平方即使真实 E[3] Frobenius 为四圈，排除该原曲线每个 p>37，任 K、任分母。窄射线+逐新素Hilbert互反给任意奇数个任大活动素，并同时实现每行两立方类的精确 V；原分母和移位平方类无界。存在性末段的浅极样本不声称满足指定 p 的全部深极条件，表外类及不满足符号判据的原点仍未付。

**R2119-one-prime-for-every-exceptional-level-on-a-fixed-projective-torsion-field**（已证明）：[完整证明](../results/R2119-one-prime-for-every-exceptional-level-on-a-fixed-projective-torsion-field.md)。固定任一满项目3/4/5除法裸域T，可在指定原E、标记、分母、全部异常p和各K之前选同一个r=r(T)，r≡−1 mod(120∏_{q|discT,q≥7}q)、r≪rad(30discT)^C。抽象项目群中选择与复共轭同阿贝尔像且阶>2的γ，含模4两种实际复共轭；任何实现T的原E在r都可真二扭为好且trace非零，所有实际达到层的∏p^{h_p}整除同一个a_r*。精确识别项目分歧的原正非三倍0接触、正奇1728接触及非m倍真极；全部不可见深极和坏扭素退出参数。非cube J用真S4模3域，允许全部K（含Eisenstein）同时变化，常数独立原分母；T/活动接触支集仍变，此为严格更小输入依赖界，非绝对完成。

**R2119-two-four-cycle-tests-for-moving-odd-valuations-of-the-original-j-minus-1728**（已证明）：[完整证明](../results/R2119-two-four-cycle-tests-for-moving-odd-valuations-of-the-original-j-minus-1728.md)。对原J=2t³或4t³，V={q≥5:正奇v_q(J−1728)}任意移动；若V每q在23/47均平方且实际一次标记素π_q的两个Legendre积之总积为−，则全部原p>37满射，任K及原分母。F=Q(∛2)中真3-division block类w=d(s−12)的奇价恰在q除标记一次因子外部分，ClF=1及正单位平方商将其精确还原为ε^i∏q/π_q；两探针消单位歧义并强制一处真实四循环、所有可能K同惰、0<|a_r|<37。完整非空：任正奇n、任B可用窄ray素和逐次Hilbert互反构造n个>B活动q，两种J类各无穷非CM曲线且真V恰等指定集；每固定V内原分母和J−1728平方类仍无界。本结论新增实际原曲线分支，互补符号/一般三次类未排。

**R2119-a-cuspidal-tate-pairing-and-mordell-weil-ranks-on-the-actual-full-level-twist**（已证明）：[完整证明](../results/R2119-a-cuspidal-tate-pairing-and-mordell-weil-ranks-on-the-actual-full-level-twist.md)。在原X_E(p)的真点P上，普适角cusp除子p整除及一次原单位非零残差给div(u)=pB、α=u(gP)/u(P)。Weil reciprocity和K的歧惯性证明Z=[gP]−[P]、其指定有理因子Z_m在加入标准Jac全部p挠点后仍非挠且模p本原；非标准角在原E全p塔与Q^(p)共同扩域中也保持。实际Q因子A_m和K二扭各rank≥φ(m)/2，原项目扭曲Jac rank≥(p−1)φ(m)。已完成131全纤维输出仅k=6650/20/800，故逐原曲线指定因子两侧Q秩各≥10、项目域秩≥2600，无需未知原E秩或类数前件。局部潜好比较为次数整除12的全分歧扩张，非误称必为二扭；这是几何必要条件，尚无相反秩上界。

**R2119-good-cubic-contact-division-of-the-original-point-and-its-ordinary-class-quotient**（已证明）：[完整证明](../results/R2119-good-cubic-contact-division-of-the-original-point-and-its-ordinary-class-quotient.md)。原任K/任sign、p≡2(mod3)、J=a²t³（a2/3）、s=v_p(t)>0、原正规化子已达h：同一c=ap的真实三个CM标记、3处相反取向和p处norm kernel迫s≥h+1。原不变量伴随B:y²=x³−1728Δ、R=(c4,c6)在p同构Y²=X³+a⁴，R−原3挠点的形式深度恰s，故真实p可除指数恰s−1。每l≤s−1普通类群（全部pD处分裂）满射B[p^{(l−b)+}]；真实除点R=p^rQ满足v_p(J_Q)=3(s−r)，把旧固定曲线height成本提高为(n²−C log(2n)^8)(min(3(s−r)logp,n)−C)−C。故足大p且log den J≤(3−ε)p²logp时全部l≤s−1（含h）不缺层。覆盖旧3∤v_pJ之外的逆立方零余类，未假设原E正秩/旋转K等于M；伴随普通商本身可在无异常像的原曲线上实现，不能当绝对矛盾。

**R2119-an-ordinary-plane-detected-at-787-for-every-upper-cubic-131-fiber**（已证明）：[完整证明](../results/R2119-an-ordinary-plane-detected-at-787-for-every-upper-cubic-131-fiber.md)。公开Actions48471510854逐一支付p131上三次原纤维安全角非零：787的726/726、523的715/715均有实际见证。故原满Nns、ν≥1、787惰于实际K时，任原分母均迫指定(g−1)[w]在普通131分裂二维商非零；523同理需原非极，两者允许辅助处非二次潜好。与整个原p∞扭点塔无交；非假设类群另有类再推出。实际命中k只6650/20/800，norm-one角色阶66/33。新面在C3/C5/C13三方向同时新，相应交错p类数长度≥2；与分圆irregular类独立，普通p分裂秩≥3。源码/完整stdout SHA及run/job正文保留，不提交可再生表。此为原131分支的确定消费者，全部原p绝对界仍未付；继续送入原扭曲Jacobian的指定Q点。

**R2119-the-exact-low-order-jets-of-every-ordinary-marked-cross-ratio-weight**（已证明）：[完整证明](../results/R2119-the-exact-low-order-jets-of-every-ordinary-marked-cross-ratio-weight.md)。对原满Nns、非二次own型任ν≥1及任真分母，以通用(g−1)交比模单位格的每个Cartan角秩≤1，给出精确普通p分裂输入核：ν1四次/上三次只读原CM中心一阶jet；下三次最多读两阶，实际理性unit u的全局部行恰ūa+ū²b，故每角通过全部、无或恰一个非零模p单位类；不把嵌入系数误作单位指数。原真极只需判断是否存在浅极，若存在则以primitive通用cusp Fourier坐标的p整性精确决定；全部深极自动。任何好纤维、任剩余度的非零安全角读数检测指定(g−1)[w]普通类，免旧有限域大小窗。p=617上三次固定k=62234以严格局部估值和617|num(B20)在ν1及任原极阶均存活，且超出旧低总次数消失区；只证通用角存在，不假定实际specialization非零。同步部署p131、ℓ523/787的逐纤维逐Cartan精确诊断及完整覆盖证明，结果待Actions实际运行。

**R2119-rotated-frobenius-eigenlines-and-independent-ordinary-planes-outside-the-full-torsion-tower**（已证明）：[完整证明](../results/R2119-rotated-frobenius-eigenlines-and-independent-ordinary-planes-outside-the-full-torsion-tower.md)。原ℓ惰于K、ℓ≡−1(mod p)、ℓ+1<p(p+1)/2时，把两Frobenius本征线精确旋到b^pY（b^(1−p)=g），同原交比全p次幂迫实际几何自同构α[p]=±g^−1；故四次型也迫jℓ=1728且ℓ≡−1(mod4)，三次型迫jℓ=0且ℓ≡−1(mod3)。自证整个原p∞扭点塔任初等p正规商仅为一份End(E[p])的子商，故非平凡norm-one部分只有唯一实际首退出Φ；非标准角与全塔无交。好惰ℓ的Φ(w)=0恰为p^{h+1}|aℓ；检测到的marked Frobenius在此前件下有与全塔无交的二维商。若ν>h且全部原极阶可被p^{h+1}整除，连同原Φ给两个独立普通p分裂面，dim Cl(O_L+[1/p])/p≥4及p⁴|h(L+),h(L)。原ν=1与任意极阶的ray结论保留；没有把条件类数下界计为绝对全覆盖。

**R2119-a-second-division-polynomial-factor-at-an-inert-good-prime-in-every-depth**（已证明）：[完整证明](../results/R2119-a-second-division-polynomial-factor-at-an-inert-good-prime-in-every-depth.md)。对原满Nns的所有自身类型、全部ν及任意分母，取完整范一Cartan生成元g的真实cross-ratio Kummer群W。任原K惰二扭好ℓ在4(ℓ^t−1)<p(p²−1)内，其真实Frob在W必非零；ℓ≡−1modp时两本征线及素域方向定理把窗口扩为ℓ+1<p(p+1)/2。选一次原Frob轨道、任意相应次数且ℓ惰的固定数域M、含p³和全部坏素的D，每个CRT单重命中的整数β都迫原Γ=D^m(ψp/p)(β/D)在ℓD外有另一非p倍素因子。探针在所有坏/p处为实际p次幂，付清射线贡献，无类数、原深度或真极阶前件；任意M交域/分歧均由完整tensor norm处理。ℓ≡−1时可M=Q；2801/7可固定M=Q(ζ11)，7惰已强制二扭好。未证明每个原曲线都有短ℓ或必能违背因式限制，仍未达全体界。

**R2119-principal-divisors-of-rational-kummer-sections-force-the-original-good-fiber**（已证明）：[完整证明](../results/R2119-principal-divisors-of-rational-kummer-sections-force-the-original-good-fiber.md)。原ν≥2、全部真极阶p²整除时，任意有理x可在其二次扭上给节T，始终使用同一原signed torsion域与cross-ratio商，无原rank条件。若[p]T所有非p倍的新好分母重数仅发生于一个原K惰短素ℓ，主理想恒等式即消去受检相对类，无任何类数前件迫J modℓ为相符0/1728；split短素用两个独立扭节及两反射积含g得同样结论。原真极的Tate比较可由局部逼近同时满足。精确保留所有其他新分母素贡献；singleton支撑、大小和反射条件尚未对每个原曲线强制成立。

**R2119-actual-frobenius-and-the-geometric-automorphism-forced-on-a-good-kummer-fiber**（已证明）：[完整证明](../results/R2119-actual-frobenius-and-the-geometric-automorphism-forced-on-a-good-kummer-fiber.md)。原满Nns、非二次自身p、ν≥2且全部真极阶被p²整除时，任实际良约化或局部二扭后良约化ℓ，令A为原标记Frobenius、t=min{u:A^u=±I}、Q=ℓ^t。若4(Q−1)<p(p²−1)，原p全裂普通类商中(g−1)[w]=0迫真实几何Aut α[p]=±gA^{-i}且ℓ^i=1。反之检验失败检测同一具体相对素理想类[g w]−[w]的非零二维ordinary商，无须全部类群消失。任意Lucas位数的二次关系恢复Segre积；Weil pairing消除signed标签的标量歧义。A scalar或ℓ在原K惰时必须有相符j=1728/0约化；7与p=2801给纸面小素实例。旧整J下三类与四型L(i)分支不重计；未证明每个剩余原曲线都存在满足大小和类条件的良素。 另仅凭(p,K,ℓ)的split-CM/惰K算术见证即可强制二扭好及该类非零；p=2801时7惰已足，不需额外好约化前件。

**R2119-actual-curves-with-several-prescribed-coefficient-primes-excluded-by-one-ordinary-mirror-field**（已证明）：[完整证明](../results/R2119-actual-curves-with-several-prescribed-coefficient-primes-excluded-by-one-ordinary-mirror-field.md)。对任意预先给定的有限素数集 P（每个 p>37 且 p≡17 mod36），构造无穷多个实际二分符号域 K_t=Q(√(-3(4t³−27)))，使每个具有该符号域且分母为平方的原有理 J 都同时排除 P 中所有异常系数素数。若全部真极点阶的公因子的 >37 素因子均在 P，则原曲线对每个 p>37 都满射。另构造只有一个真极点 q 的无穷非CM原曲线；q 可同时完全分裂于任意预定有限Galois域、相应射线类域和规定扭点域，全部所选原极点局部检验通过，而排除仍由同一个普通镜像域在实际系数 p 处给出。整 J 亦在前一有限 P 排除命题中；没有把有限 P 或该构造子族冒充全体非CM曲线。

**R2119-inertness-between-actual-exceptional-primes-and-full-depth-bounds-at-supersingular-primes**（已证明）：[完整证明](../results/R2119-inertness-between-actual-exceptional-primes-and-full-depth-bounds-at-supersingular-primes.md)。同一原曲线任意两真实异常p,q>37，至少一方在另一方Cartan域未歧惰；p,q均1(mod4)时同域且双惰。任一原势好SS素r≥5在实际K裂，取其理想类阶b后，p^{min(2h,v_p gcd极阶)}整除四个未平方非零整因子之一，故≤3r^b，p≡1(mod3)时≤2r^{b/2}。相同未平方整数及原split-SS素共同主理想关系同时控全部原p和h(K)；所有其他真实异常素可同时加入既定镜射类导子。任意原J、sign、小素型均保留。

**R2119-the-cubic-subfield-its-class-group-and-its-own-prime-unit-at-strict-inertia**（已证明）：[完整证明](../results/R2119-the-cubic-subfield-its-class-group-and-its-own-prime-unit-at-strict-inertia.md)。原严格三次惯性ν≥h≥2的实际S₃子域B及反射三次域C，最高圆单位在原裂极首次非p幂迫p|h(C)且所得类在p/惰极全裂；完整p^{h−1}精度失败则迫p|h(C)或C全部单位在唯一一次p处满足Wieferich。h=2只需普通C类数测试；高h再给一个不满足同余的真实单位。加v_p h(L)=v_p h(F)便得q≥p^h(p−1)+1，允许射影域有任多p类/无限塔。C判别仅受原K及正三次支撑控制，|disc C|≤1000时h(C)≤38。

**R2119-positive-density-principal-pole-certificates-in-every-prescribed-progression**（已证明）：[完整证明](../results/R2119-positive-density-principal-pole-certificates-in-every-prescribed-progression.md)。任意预先给定整数N及有限原虚二次K表，都有正自然密度的证书素q≡1(mod N)，且q在每个K主裂，同时避开全部原p>37的α¹²=1射类测试。新公共范数一局部惯性元解除R2109原有限Frobenius兼容前件，不再限制N的判别式/类群相交。由此单真极族J=1728+d(s/q^N)²在该唯一极的整个projective N-torsion可平凡，同时所有p>37均满射；真实Tate单位与有限比较旧R2109§10已明引、不重计。一般原曲线的极不必为证书，未达总量词。

**R2119-splitting-the-actual-coefficient-prime-in-ray-classes-for-prime-order-rotation-quotients**（已证明）：[完整证明](../results/R2119-splitting-the-actual-coefficient-prime-in-ray-classes-for-prime-order-rotation-quotients.md)。对任意原J/K及ℓ≥5|p+1或ℓ=3且9|p+1，原p在镜实域R=(Kμℓ)^+的ν=ωℓχK指定射类商全裂，导子可取全部真实极的任意重数。附ℓ²并除规范未歧Kummer线后，n个K裂极强迫该固定类域次数≥ℓ^n；不需类数/rank假设，一个裂极已有非平凡测试。f=1给原普通类消费者：X³−tX−1的实际全实未歧三次域，在p≡8(mod9)且模p不可约时排任何J以K_t作Cartan域；可先给有限p集再造无限不同K_t同时排。

**R2119-an-infinite-p-split-tower-from-the-top-real-unit-at-one-original-split-pole**（已证明）：[完整证明](../results/R2119-an-infinite-p-split-tower-from-the-top-real-unit-at-one-original-split-pole.md)。原非二次本p型ν≥h≥2，任一真实K裂极若最高实圆单位不是p^{h−1}次幂，就无类数/Bernoulli假设迫原射影域F=Q(P E[p])有p处全裂的无限普通p类域塔。先构造p和所有惰极全裂的独立普通类，秩四型≥(p−7)/2、三型≥2(p−2)/3−5，再用原版GS；高层不声称惰极全裂。最高单位根域无条件满p^{h−1}次数，故有限p全裂塔迫全部原裂极在该非平凡固定域全裂。无限塔本身不构成例外矛盾。

**R2119-an-ordinary-class-at-the-lower-cubic-layer-with-shallow-inert-poles**（已证明）：[完整证明](../results/R2119-an-ordinary-class-at-the-lower-cubic-layer-with-shallow-inert-poles.md)。原下三型ν=h=1，允许任意J及深裂/惰极；若每个浅真极均在原K惰且q≡−1(mod p²)，则原L=Q(E[p])必有非零普通p类。Bernoulli单位支给V_{5p+1}，非单位支给圆分ω³；相应类域在p和所有惰真极全裂。另任一裂真极不在第四圆单位p根域全裂，即无Bernoulli/浅极前件给同一V_{5p+1}消费者。

**R2119-the-full-cyclotomic-unit-splitting-condition-at-the-original-cartan-depth**（已证明）：[完整证明](../results/R2119-the-full-cyclotomic-unit-splitting-condition-at-the-original-cartan-depth.md)。原全非分裂正规化子、任意实际K/J与三种非二次本p型，普通p类零时每个真实K裂极q在同一圆单位域中全裂；该域在Q(μ_{p^h})上次数p^{h(p−3)/2−1}。所有原实圆单位在q为p^{h−1}次幂，h≥2推出q≥p^h(p−1)+1。另给不依赖类数的全部偶角极估值精确式，最高偶角确有一层损失。未排普通p类非零、无裂极或任大q。

**R2119-vanishing-of-all-interior-even-cyclotomic-moments-at-the-actual-split-poles**（已证明）：[完整证明](../results/R2119-vanishing-of-all-interior-even-cyclotomic-moments-at-the-actual-split-poles.md)。任意原有理J、满Nns、任变K、全部三种非二次own-p型及ν≥h≥1，若原L=Q(E[p])普通类数不被p除，则每个K裂真极q（必q≡1 modp）的全部内部偶圆单位矩∑s^d f(s)=0，d=2,4,…,p−5；因此f=A+ns/2+Cs²，q≥p(p+3)+1。任一原split pole一矩失败即迫同一L的指定高镜面普通p类，且p处全裂。每矩取同一原高角j=−a−bp与Frob伴角；严格Gauss盘及角同余给所有p处真p可除，Tate仿射矩与标量矩各贡献一p，杀整ρ与universal ζ相位，余下恰原分裂极的(1−ζ^s)矩。未界普通类数，无split pole（包括整J）此结论不产生排除。

**R2119-a-fixed-rational-mordell-target-for-original-primes-with-cubic-cancellation**（已证明）：[完整证明](../results/R2119-a-fixed-rational-mordell-target-for-original-primes-with-cubic-cancellation.md)。在原 K=E[2] 符号域、v₂J=v₃J=0、3∥p+1 的活跃own-p支，将原旋转三类迁到不随p变化的 A:y²=x³+d³J² 的同一三同源Selmer群。二处检验恰2T³−6T+3在F_p有根；各q≡1 mod3的正三次支撑处另用p^e/2立方条件。自身e+v_pJ抵消时，原二除类分歧而旋转类平凡，故两类必独立：rank A≥2或实际Sha(A′)[φ]非零。对同一E的n个此类抵消异常素，平方局部评价使Sym²Sel满射F₃ⁿ，得n≤s(s+1)/2；删除全部局部测试仅损真实失配地方数b，仍n≤(s+b)(s+b+1)/2。任多任大真极保留，旧非挠判别式点只作输入，不重计。

**R2119-a-second-original-cubic-class-on-the-specified-three-isogeny-selmer-target**（已证明）：[完整证明](../results/R2119-a-second-original-cubic-class-on-the-specified-three-isogeny-selmer-target.md)。原 K=E[2] 符号域、v₂J=v₃J=0、3∥p+1、H₂/K非平凡。对原固定 D=p^eJ，若每个q≠p、q≡1 mod3的正三次惯性素处p^e/2为立方，且自身p非活跃或e+v_pJ不抵消，则原旋转三商与原二除三商同时进入同一有理二扭三同源Selmer群。显式γ=(1−√(1−J/1728))/(1+√(1−J/1728))是第二原类；所有真极及2处为零，3处未歧线逐项验证。两实际S₃域不同便线性独立；p不活跃时自动不同，故维数≥2。其余同域分支已有p<8,000,000，因而充分大p时算得该同一群或其完整3-Selmer维数≤1即排原例。允许任多正支撑与真分母，不把Selmer类写成未证明的MW点。

**R2119-a-simultaneous-sign-test-for-every-cubic-inertia-prime-of-the-original-two-division-field**（已证明）：[完整证明](../results/R2119-a-simultaneous-sign-test-for-every-cubic-inertia-prime-of-the-original-two-division-field.md)。同一原 K=E[2] 符号域、v₂J=v₃J=0、任意 p≡2 mod3 和已达P，全部真实三次惯性素Σ在原m-虚单位上满足同一个方向向量：∏t_q=1，b=∏t_q^{s_q}∈μ₃。m=(p+1)p^{h−1}，可加入原2/3及所有真极的已知Frob；每个小位根方向只选一次。signed sums恰subset sums，秩|Σ|−1且每个幸存原标记b=1时，强迫全部真实局部方向一致，任多Σ遂有完整环类回缩与P<4·2^{r₂/2}。另不需v₃J=0：任一主分裂好扭曲素ℓ，其原E[2] Frob为3-cycle，即给P<9ℓ；原三次扩张分歧时这种见证必存在，同K全部实际层乘积≤4ℓ³。p≡1 mod3的此见证条件实际为空，已明确证明并不计新增覆盖。

**R2119-an-unconditional-ordinary-class-for-every-cartan-field-at-the-lower-cubic-isolated-depth**（已证明）：[完整证明](../results/R2119-an-unconditional-ordinary-class-for-every-cartan-field-at-the-lower-cubic-isolated-depth.md)。整 J、满剩余非分裂正规化子、原自身 p 为下三型 θ=1/3 且全局 h=1 时，对每个实际变 K 和全部 ν≥1，无条件有 p|h(Q(E[p]))。新增孤立 ν=h=1：若 B_{1,ω^{-3}} 单位，原普通类群有 p处全分裂的 V_{5p+1} 商；若其被p整除，则实际子域 Q(μp) 的 ω³ 普通类非零并 p′ 注入原 L。两原低角5p+1、p+5交换微分阶，高镜面N−4p、N−4；真正 Hilbert 端点比为5:14，非旧候选的恒等抵消。S_{3(p+1)} 是否为单位完全转成该原 cyclotomic Bernoulli，补因子 B_{1,ε₃ω²}≡2/9 恒单位，无未知高系数前件、不需辅助CM域包含于L。

**R2119-the-original-two-division-cubic-character-and-the-full-ring-class-retraction-at-one-inertia-prime**（已证明）：[完整证明](../results/R2119-the-original-two-division-cubic-character-and-the-full-ring-class-retraction-at-one-inertia-prime.md)。对原 K=Q√(J−1728)、v₂J=v₃J=0、p≡2 mod3 和任一已达 P=p^h，若正 J 赋值不被3整除的 q≥5 至多一个，则用原 E[2]|G_K 的同一个 τ 及唯一共同 e∈{0,±1}，使 λ_h²τ^e 的原主理想值恰 α²，完整普通环类序列导子 P 分裂。该 q 可等于 p；允许全部真实分母。原2处 τ 在整个分解群平凡，故 P|T_{r₂}(−1,2)±Trα₂≠0，得到 P<4·2^{r₂/2}；在指定原3相位下亦有 P<4·3^{r₃/2}。特别覆盖任意 −q^a t³ 且与6互素的负整 J 在 p≡5 mod12 的实际表示。任多支撑时两完整字符的 p 外导子互素、乘积为原三次支撑，保留旧分割方法的准确归属。r₂可无界，未给绝对覆盖。

**R2119-the-quartic-class-or-shallow-pole-alternative-at-the-actual-depth**（已证明）：[完整证明](../results/R2119-the-quartic-class-or-shallow-pole-alternative-at-the-actual-depth.md)。原任有理J、四型own-p且ν=h：若每个真实浅极（v_p m_q=h）都在实际K惰且q≡−1 mod p^{h+1}，则无Bernoulli前件必p|h(L(i))，i∈L时p|h(L)。regular高斯Bernoulli支更给原Cl(L)/p的V_{p+3}或V_{−2}普通p全裂商，h=1指定前者；缺该类就必有真实split浅极或v_p(q+1)=h的浅惰极。任多任大深极完全保留。高包Tate valuation多一整p且惰极μ_p相位恒零；两规范root在共振浅极同属valuation线，互易与非零own-p配对给真实ordinary、非仅ray类。

**R2119-ordinary-classes-at-every-quartic-depth-and-the-gaussian-bernoulli-alternative**（已证明）：[完整证明](../results/R2119-ordinary-classes-at-every-quartic-depth-and-the-gaussian-bernoulli-alternative.md)。原整J、满Nns、四型own-p、任ν≥h≥1：若B_{1,ε₄ω⁻²}为p单位，原Cl(L)/p有V_{p+3}或V_{−2}普通p全裂商，ν=h=1时指定V_{p+3}。若该Bernoulli被p整除，Q(i,μp)的ε₄ω²普通分量真非零。故所有p及全深度无条件p|h(L(i))；i∈L时（特别K=Q(i)）p|h(L)。四角实际cross-ratio的不同全局可除次数与Hilbert端点5/3迫类群，非单纯镜像等秩；变化类群仍未界。

**R2119-a-cubic-invariant-and-curves-with-one-varying-additive-prime**（已证明）：[完整证明](../results/R2119-a-cubic-invariant-and-curves-with-one-varying-additive-prime.md)。原J=t³的B=t²+12t+144若在ℓ≥5均有偶赋值，则任何原异常p>37只可能p≡3 mod4、K₂=Q₂(i)、二处Q8；好二次扭或v₂t∉{1,2,3}立即全排。整J及好二次扭的对应立方支实际只有CM，不虚记非CM族。只允许一个加性素q≥5、其余任多乘性素时，q≡1 mod4或非III/III*型即全排；q≡11 mod12且各真极阶3整除时也全排。q≡7 mod12缺陷4分支仍保留。

**R2119-one-absolute-coefficient-layer-bound-with-moving-original-numerators-and-denominators**（已证明）：[完整证明](../results/R2119-one-absolute-coefficient-layer-bound-with-moving-original-numerators-and-denominators.md)。原J=A/D在0与1728之间且单位于2、3，d=sf(1728D−A)≡23 mod24；逐一原K候选m仅需1728B_m−1=mz_m²且supp B_m⊂supp D的真实极点标记，便使全部实际p^h|同一固定H(1)、p^h≤1727^8。A为立方时精化为h=1及固定七素数，原J=1于这些素数即可全部排除。给分子分母及原域素支同时无界的显式族，并用固定H(1)素支的一次正own-p接触构造不要求A为幂的新族；没有证明所有原域都有标记。

**R2119-a-high-hurwitz-coefficient-forcing-a-nonzero-ordinary-class-at-the-isolated-upper-cubic-orientation**（已证明）：[完整证明](../results/R2119-a-high-hurwitz-coefficient-forcing-a-nonzero-ordinary-class-at-the-isolated-upper-cubic-orientation.md)。若明确高Hurwitz系数S_(p−2)(p−1)在原p为单位，则整J、θ=2/3、ν=h=1的同一第二角色/镜像普通类群不能同时为零：r₂+r₂′≥1，得到真实ordinary/p全裂Kummer平面。完整原交比两线性高角与两二阶低角的Hilbert互易给非零配对，而不再只得等秩。同一高系数条件还使两三次方向θ=1/3或2/3、全部ν的第二普通单位下界取等，ν=a₂,F。高系数全p非消失仍未证明。

**R2119-all-coefficient-classes-on-the-original-reciprocal-integers-and-a-fixed-numerator-bound**（已证明）：[完整证明](../results/R2119-all-coefficient-classes-on-the-original-reciprocal-integers-and-a-fixed-numerator-bound.md)。所有原J=1/D一律排p>37、p≡1 mod4；对(3)的每个实际K候选m，若真分母支撑中存在B满足1728B−1=mz²，即排全部p>37。明确给任多任大分歧素的唯一K族，也给两个实际候选须分别用B₀、D排除的无限族。核心六个精确范数只余7素，同一j=1好模型在七素迹全非零；原J≡1在K可能为proper子支撑时仍由全分母二次角色证明。更一般固定正平方A、(A,6)=1、0<J<1728且实际K匹配，所有p^h整除显式非零H(A)且p^h≤max(A,|1728−A|)^8；六次幂指数降4，分母及K均可变化。

**R2119-a-p-torsion-artin-value-in-the-next-cyclotomic-class-group-that-forces-a-true-virtual-type-value**（已证明）：[完整证明](../results/R2119-a-p-torsion-artin-value-in-the-next-cyclotomic-class-group-that-forces-a-true-virtual-type-value.md)。原整J非二次自身p，令d=d_V(L)≥1，原普通镜像单位的真实p^d根式在K=L(μ_{p^{d+1}})给指定普通p全裂类群商φ_d:C→(Z/p^d)²。若φ_d(C[p])非零，便存在原项目域F的真实普通p理想类a、a^p=(x)，其实际类型读数τ(x)非零，强ν≥h+1；即使两镜像普通类群等秩也能用。ν=h反而迫同一φ_d兼容提升到(Z/p^{d+1})²；K的实际W块指数≤p^d即足以触发非零读数。

**R2119-the-kummer-extension-at-the-first-global-exit-and-its-exact-tame-inertia-at-every-original-pole**（已证明）：[完整证明](../results/R2119-the-kummer-extension-at-the-first-global-exit-and-its-exact-tame-inertia-at-every-original-pole.md)。任意有理J、满Nns与非二次自身p型，原Siegel平面在实际S-unit格的饱和为S=p^αT，α≤min(ν,min_q v_p(m_q))−1且α=0恰h=1。原p^b根式真扩张在全部p位全裂，各真实极q的惯性阶精确p^{max(0,b−v_p(m_q)+1+α)}，该扩张内最大普通商恰(Z/p^c)²、c=min(b,min_q(v_p(m_q)−1−α))。若原Cl(F)[p]的W部为零，则任h皆α=h−1且h=min(ν,min_qv_p(m_q))，几何格指数不再未知。

**R2119-original-square-shifts-at-every-coefficient-prime-congruent-to-one-modulo-four**（已证明）：[完整证明](../results/R2119-original-square-shifts-at-every-coefficient-prime-congruent-to-one-modulo-four.md)。同一原有理J的移位平方标记若Norm常数c为平方，则主理想去尽非真极因子后，所有p≡1 mod12立即排除，p≡5 mod12只容J≡(3a+1728)/4。以有理4同源比较值保证后者普通，得明确3008/9<J<1728且9A−3008D=(56n)²、以及1728<J<557248/9且557248D−9A=(368n)²两族，分母任意，排全部p>37、p≡1 mod4。另完整降低原理想角色到四次/二次，并给3处三次惯性的精确同余表及六次方分子消费者。

**R2119-the-exact-own-prime-depth-from-all-ordinary-mirror-units-at-the-first-global-exit**（已证明）：[完整证明](../results/R2119-the-exact-own-prime-depth-from-all-ordinary-mirror-units-at-the-first-global-exit.md)。原整J、全部三/四/六型、自身深度任意时，真实Siegel镜像普通单位格非零且恰 S_V=p^α U_V，精确 α+d_V(L)=ν−1；首个全局退出h=1时α=0，故ν=1+d_V(L)。d_V用同一实际L的全部普通单位在全部p位的局部可除性定义。ν>1的首退出于是给L(μ_{p^{ν−1}})的普通且p全裂(Z/p^{ν−1})²商，原Cl(F)[p]的W部非零。

**R2119-two-ramified-primes-excluding-every-large-coefficient-prime-for-density-one-of-the-imaginary-quadratic-fields**（已证明）：[完整证明](../results/R2119-two-ramified-primes-excluding-every-large-coefficient-prime-for-density-one-of-the-imaginary-quadratic-fields.md)。密度一的虚二次K在任给有限素集外，含两分歧素q₀,q₁≡5 mod8，其Gaussian坐标积c(q₀),c(q₁)的gcd恰2；R119遂一次排此K的全部原p>37，J分母任意。证明可令正比例K没有任何单素37-smooth坐标证书，而二素证书仍成立，故组合确增加点态排除。对p≡1 mod4的原J，R1927把它变成A−1728D的两奇赋值素证书；再加原J两单赋值素，所有其余同余只剩11 mod12。

**R2119-square-numerators-between-zero-and-1728-and-the-coefficient-prime-rotation-quotient**（已证明）：[完整证明](../results/R2119-square-numerators-between-zero-and-1728-and-the-coefficient-prime-rotation-quotient.md)。原0<J=A/D<1728且A为平方：6|A时全部p>37、p≡1 mod12满像；允许2或3单位时，所有该同余异常素的原J模p只落七个固定非CM值，因而跨全部这些原曲线的异常素并集密度零。另给四个明确移位区间的原平方条件排除同一同余类。任原J的同一奇旋转商经实子域下降给全部真极conductor上的指定p素理想ω加权ray-class关系；9|p+1时无[J]₃条件也有真实实镜像ring-class立方约束。

**R2119-complementary-small-torsion-characters-with-primitive-ordinary-units-at-every-nonquadratic-depth**（已证明）：[完整证明](../results/R2119-complementary-small-torsion-characters-with-primitive-ordinary-units-at-every-nonquadratic-depth.md)。原整 J 的所有非二次自身 p 类型、每个 ν≥1，在同一 L=Q(E[p]) 的小挠点角色 V_i 中，CM展开系数 w_i 非零即给 primitive 普通单位，迫 r_i≥r_{p+1−i}。精确微分恒等保证至少一对不同互补角色同时非零，从而原普通 p 类群必满足该对等秩；包括三/六型与四型、无需深度或单位指数假设。若原 J 有分母而所有真实极阶皆被 p² 整除，同一交比为虚单位，相同类群约束仍成立。

**R2119-the-second-projective-character-its-ordinary-mirror-and-the-cubic-own-prime-depth**（已证明）：[完整证明](../results/R2119-the-second-projective-character-its-ordinary-mirror-and-the-cubic-own-prime-depth.md)。原整 J 的三/六型自身 p，第二项目角色 W₂ 的同一 F₂ 普通单位给下界 a₂,F=2−θ−4/(p+1)−v(A₂,−/A₂,+)≤ν，与已付 faithful 角色 ν≤b_F 同时成立。完整二阶 p 挠变分给两角度 2(p−1)、3p−1 的首项非零；θ=1/3、ν=1 时 W₂ 与其普通镜像均有 primitive 本位单位，迫同一原域 r₂=r₂′。不是另选域或独立调节子。

**R2119-two-small-frobenius-tests-for-the-same-cubic-rotation-radical-at-its-coefficient-prime**（已证明）：[完整证明](../results/R2119-two-small-frobenius-tests-for-the-same-cubic-rotation-radical-at-its-coefficient-prime.md)。原3∥p+1同一三次旋转实镜像radical，在v₂J=0或v₃J=0处的local cube与原Fp上的三固定多项式有根严格等价：2X³−6X+3，以及J mod3对应的3X³−9X+5/2。空估值支集且3∤h(F)时radical为唯一真实fundamental-unit线，2处化为F₄剩余1，3处取η=x+y√D的Pell系数得必须3|y且9|y恰等价对应Fp三次有根。原固定K,p和J mod3即可测试，不需任何分母。

**R2119-the-exact-prime-support-of-the-cubic-rotation-radical-and-a-dyadic-class-obstruction**（已证明）：[完整证明](../results/R2119-the-exact-prime-support-of-the-cubic-rotation-radical-and-a-dyadic-class-obstruction.md)。原3∥p+1、任意有理J及任原K≠Q(ζ3)，真实三次旋转Kummer线在实镜像Q√(3d)的估值支集完全确定：2当且仅3∤v₂J，q≥5≠p当且仅v_qJ>0且3∤v_qJ，p当且仅3∤Bδ，3当且仅v₃J>3且3∤v₃J。得到每个实际split prime非零±权的普通Cl/3关系，并在全部真实极的同一ray／ring类群成立。指定[J]₃=[2pʲ]₃时支集恰{2}，dyadic prime必为cube；若两分sign也等K则原p prime另必为cube。实F的实际fundamental-unit指数在所有真极须为同一个值。给X³−tX−1的未歧扩张所产生的无穷明确dyadic非cube禁K族；原p可预给且保持惰性，不用squarefree值猜想。

**R2119-bounds-at-every-nonquadratic-own-prime-depth-from-two-ordinary-unit-logarithms**（已证明）：[完整证明](../results/R2119-bounds-at-every-nonquadratic-own-prime-depth-from-two-ordinary-unit-logarithms.md)。固定同一实际 F 和非二次 own-p 表项，在整个原 ν≥1 而不等待未知深盘：三/六型普通单位比的 b_F=v(A_+/A_-)−θ+2/(p+1) 必为整数且 ν≤b_F；四型显式代数切线 λ₀ 下 b_F⁽⁴⁾=v(λ_F−λ₀)+2/(p+1) 必为整数且 2ν≤b_F⁽⁴⁾。因此 b_F≤0 或 b_F⁽⁴⁾<2 分别排全部原整 J，包括孤立ν=1。全真分母也有直接消费者：ν>b_F 或 2ν>b_F⁽⁴⁾时，同一全极和的 Z/Z′(0) 已在明示整盘双射等距，固定全分母与Tate标记至多一J。三型可计算有限整数 L_p≥0 在3(ν−1+θ)>L_p时进一步给精确 ν=b_F−L_p 和唯一J。

**R2119-the-two-exact-cm-vanishing-orders-for-the-cubic-own-prime-regulator**（已证明）：[完整证明](../results/R2119-the-two-exact-cm-vanishing-orders-for-the-cubic-own-prime-regulator.md)。原 p 的三/六型有限局部表中，两 faithful 权邻居对数的精确消失阶分别为1、2；四型两者都恰为1。证明用带原 p 标记的 CM 格形变、Kronecker 极限公式和显式 Hecke 角特征；Euler 乘积正性直接给所有单位允许阶的系数非零。故三/六型 R=Y_+/Y_- 的首项是非零 R₁T，普通单位调节子深盘中的 m 恰为1、R₀=0，达到该 p 依赖盘的原整 J 至多一个，且 t=v(A_+/A_-)−v(R₁)。

**R2119-the-exact-deep-coefficient-from-all-actual-pole-orders-and-marked-tate-lines**（已证明）：[完整证明](../results/R2119-the-exact-deep-coefficient-from-all-actual-pole-orders-and-marked-tate-lines.md)。任意有理 J、实际 full-normalizer 项目域 F 和原 p 非二次好化类型，把全部真实极 q 的精确阶 m_q 与原 Tate 线同时保留。对主化原线理想的普通 p 进对数构造 C_q，得同一实际参数的严格恒等式 Z(T)=Σ_q(m_q/p)C_q；主化和单位选择均不改变该数。普通单位两权对数的 Brumer 独立性及已付首阶型计算给 Z′(0)≠0，从可计算 F 依赖半径起 Z/Z′(0) 为双射等距，故原深度和 T 由这个全极和唯一决定；固定全部分母与标记至多一个深 J，全极和零则无深解。包括 p|h_F、任意多浅极，不要求任何单个 C_q 非零。

**R2119-at-most-three-integral-invariants-below-1728-per-original-cubic-two-division-field**（已证明）：[完整证明](../results/R2119-at-most-three-integral-invariants-below-1728-per-original-cubic-two-division-field.md)。指定 $p\equiv5(12)$、$p\equiv2/5(9)$ 与 $[J]_3=[2p^j]$ 的整 $J<1728$ 全支，不限原 $K=\mathbf Q\sqrt{-d}$ 的分歧支撑。剔除 R2079 已排的 dyadic 4 行后，实镜像 $F=\mathbf Q\sqrt{3d}$ 的两种 dyadic 估值与真实虚单位给至多 $6|\mathrm{Cl}(F)[3]|$ 个原三次二分域候选。每域恰一理想 $I=\mathfrak l_2^2\mathfrak P_p^j$ 的迹零格范数式 $H=1$；其判别式负且被 p 整除，Delone–Nagell 的所有四/五解例外均被排，故每实际域至多三个 J、每对 $(p,d)$ 至多 $18|\mathrm{Cl}(F)[3]|$。实际域唯一≥5全歧素为 p，所以每域界跨 p 仍有效；$d=3$ 的两纯三次域只作完整列举，不重计旧排除。

**R2119-the-ordinary-unit-regulator-and-the-exact-possible-deep-own-prime-valuation**（已证明）：[完整证明](../results/R2119-the-ordinary-unit-regulator-and-the-exact-possible-deep-own-prime-valuation.md)。对所有整 $J$、满 Nns、非二次自身 p 型，候选原 projective 域的同一批普通单位给两个实际角色对数 $A_\pm$；Baker–Brumer 使其比 $\lambda_F$ 非代数。有限局部表仅依 p：原邻接模函数的两角色解析比 $R(T)$ 非常数，$R_0,R_m$ 代数且 $1\le m\le p(p^2-1)/12$。每个实际深原点精确满足 $m(\nu+\theta)=v_p(\lambda_F-R_0)-v_p(R_m)$，并来自至多 m 个同一 p 位的具体根。故固定标记 F 每表项至多一种深 ν；阈值 D 不随 F 漂移，浅支仍保留，未给变化域上监管量的统一界。

**R2119-the-actual-coefficient-prime-in-simultaneous-ring-classes-of-the-imaginary-mirror-field**（已证明）：[完整证明](../results/R2119-the-actual-coefficient-prime-in-simultaneous-ring-classes-of-the-imaginary-mirror-field.md)。整 $J>1728$、指定 $p\equiv5(12)$ 与 $[J]_3=[2p^j]$、原 $K=\mathbf Q\sqrt{-3D_0}$ 支中，同一 $\mathfrak p\mid p$ 在全部小惰探针的乘积 conductor 上属于 $3\operatorname{Pic}(\mathbf Z+f\mathcal O_{\mathbf Q\sqrt{-D_0}})$。由 $(p,D_0)$ 列出至多 $|\mathrm{Cl}(\mathbf Q\sqrt{-D_0})[3]|$ 个真实二分域候选，类数不被3除时唯一显式；每个须通过既有普通 p 类群平面商。每候选三次域的真实整元满足 $(u)=\mathfrak l_2^2\mathfrak P_p^j$，在该理想的迹零格上得到一条整二元三次 $H=1$，每域至多十个原 $J$。实际三次域内 p 是唯一≥5全歧素，故每域十个的界跨所有系数素仍成立；变化域尚未界。

**R2119-ordinary-mirror-class-ranks-giving-a-nonzero-virtual-type-value**（已证明）：[完整证明](../results/R2119-ordinary-mirror-class-ranks-giving-a-nonzero-virtual-type-value.md)。整 $J$ 原曲线令 $r=\mathrm{mult}_W\mathrm{Cl}(F)[p]$、$r'=\mathrm{mult}_{W^\vee(1)}\mathrm{Cl}(\mathbf Q(E[p]))[p]$，则 $\mathrm{mult}_W\operatorname{loc}_pV=1+r-r'$、$|r-r'|\le1$。$r>r'$ 保证一个真实理想幂生成元的非零类型读数，强 $\nu\ge h+1$；孤立自身首层必须 $r=r'$。同一生成元的精确本位读数为 $c_\tau[Z^{N-\theta N-p}](../\bar U'/\bar U)$，按原标记跨 p 位相加，上分歧 break 恰 $N-\theta N-p+1$。另付规范单位可除性给同一 cyclotomic 底上的普通 $p^b$ 平面商，及与小 Gaussian 分歧素的指定 ordinary class 关系合用的点态排除。

**R2119-the-gaussian-coordinate-at-an-actual-ramified-prime-is-a-first-exit-artin-value**（已证明）：[完整证明](../results/R2119-the-gaussian-coordinate-at-an-actual-ramified-prime-is-a-first-exit-artin-value.md)。同一原曲线、实际 $r\equiv1\bmod4$ 分歧素的 Gaussian Frobenius $a+b\iota$ 在已达 $p^h$ 层满足 $\Phi_h([\mathfrak r])=(b/(ap^h))\bar\iota$；以全部真实浅极构成的宽 p-ray 商中指定素理想类消失，便使 $b$ 再多一重 p。整 $J$ 时这给 $r\ge4p^{2h+2}+1$，且允许任意普通类数。已证有限 $(p,K)$ 域/标记枚举判据；并把原 $r$ 的 ordinary class 关系转成非齐次实际类型读数，在 $r<4p^4+1$ 时迫使自身最初深度恰为一。

**R2119-local-saturation-of-the-neighboring-units-and-the-type-character-on-all-ordinary-units**（已证明）：[完整证明](../results/R2119-local-saturation-of-the-neighboring-units-and-the-type-character-on-all-ordinary-units.md)。在整 $J$、满非分裂正规化像及非二次自身超奇异类型的原曲线上，邻接判别式比的 $W$ 整格恰为 $p^aU_W$，且 $0\le a\le\nu-1$；$\nu=1$ 时饱和。首个真实局部系数非零并精确给出 $\nu-1+(\theta(p^2-1)+p-1)/(p^2-1)$ 的深度。连同全部 $p^{\nu-1}$ 次规范除法后的零读数，证明实际类型字符消去所有普通单位，其虚单位读数因而规范下降到原 $\mathrm{Cl}(F)[p]$ 的实际理想幂生成元。

**R2119-simultaneous-ray-characters-at-small-inert-primes-of-the-actual-rotation-field**（已证明）：[完整证明](../results/R2119-simultaneous-ray-characters-at-small-inert-primes-of-the-actual-rotation-field.md)。指定p5(12)、[J]₃=[2p^j]在原三次预解域的正S单位范数平方空间给无ordinary类数假设的ray字符。整J>1728且K=−3D0有全r|D0的选定Frob乘积1；任有理J、单r的原K，每个ℓ2(3)、5≤ℓ<p²/4且K-inert时ω=nθ−12m在Lℓ是rational scalar×square。全部m个辅助素产生独立字符和至多六个2/3局部sign值，旧Gaussian/dyadic比较素的相对上密度≤2^-mΣ binom(m,u)min(1,6/2^(2+u))≤(3/2)(3/4)^m。每有限筛仍留无穷比较素，不给r点态或绝对p界。

**R2119-original-ramified-primes-in-the-ordinary-ideal-classes-of-the-cubic-resolvent**（已证明）：[完整证明](../results/R2119-original-ramified-primes-in-the-ordinary-ideal-classes-of-the-cubic-resolvent.md)。原指定cube class的三次预解域L=Q∛(2p^j)，ω=nθ−12m的principal ideal精确给Σ_{r>3|dK}[𝔯]=δ₃[𝔳₃]于ordinary Cl(L)/2；δ₃是原J的明确3-adic分支，每𝔯为实际选定degree-one prime。任真分母均计入；K=−3D0且r5(12)时由(p,r)唯一决定。若有合格非零class字符，S4诱导域与Gaussian ring-class域分离，单r旧比较素恰一半不合格。未假定类数偶或原靶rank，ordinary Cl/2=0时测试自动。

**R2119-the-actual-coefficient-prime-in-the-ordinary-class-group-of-the-mirror-field**（已证明）：[完整证明](../results/R2119-the-actual-coefficient-prime-in-the-ordinary-class-group-of-the-mirror-field.md)。指定原[J]₃=[2p^j]在mirror F=Q√((1728−J)/27)给真实α=8+√d、tr16、normJ/27。p处分裂的选定𝔭满足[𝔭]∈3Cl(F)，除2split且v₂J≥13时精确改为j[𝔭]+[𝔩_val4]=0；所有真分母和3价均付。整J>1728、K=−3D0时F=−D0、2ram，另ord[𝔭]>2ω(D0)。这是实际原不变量的ordinary Artin必要条件，Cl/3=0时自动，未排任大D0或孤立p。

**R2119-many-elementary-divisors-between-the-exact-pole-types-of-the-original-finite-module**（已证明）：[完整证明](../results/R2119-many-elementary-divisors-between-the-exact-pole-types-of-the-original-finite-module.md)。同一原有限p^a模在真pole标签0/St±之间的共同整Hecke阶给多个独立elementary divisors。固定N_pg、S与全部exact-new标签，C=(∏A_λ)/A只用away-L traces；若t_p个极可删除、其中u_p个有p^a|q+1，则C满射至⊕_p(Z/p^{a_p})^{2^{t_p−u_p}3^{u_p}−1}。相反St号以q≡−1modp^a的同一完整Tate矩阵实现，全own-p类型及无理newforms均保留；不把多个C因子误作仅总order。C本身随原导子/S变化，未给绝对p界。

**R2119-simultaneous-parities-at-the-two-physical-widths-of-the-common-rotation-field**（已证明）：[完整证明](../results/R2119-simultaneous-parities-at-the-two-physical-widths-of-the-common-rotation-field.md)。同一原K使width3P所有偶G行子集、其余det B行的真实靶rank0；若分母奇阶素支持在5(12)，width6P所有奇G子集也rank0，频率逐ℓ为2a,a。原真q同位满足全部parity valuation不等式；置Jℓ共同理想norm、Kℓ=M_B M_G/Jℓ²，得Y^w|∏Jℓ·gcdℓKℓ(w=1或2)。共同K=−3D0、D0素支持5(12)时全部parities可用，Y^w|∏Jℓ，每真q在每已覆盖width必有某ℓ同位两行共同零点；singleton双width给Y²|Jp和det完整高度1/24主项。D0需1(8)且与P互素，固定或较小D0旧已排，余下大D0和共同零点不被假定消失。

**R2119-one-rank-zero-mordell-target-on-a-product-of-original-cubic-cartan-levels**（已证明）：[完整证明](../results/R2119-one-rank-zero-mordell-target-on-a-product-of-original-cubic-cartan-levels.md)。原S全为ℓ5(12)、P=∏ℓ、s=4∏ℓ^{αℓ}≡±1(9)、[sJ^e]₃=1时，同一真实3P tensor marking与各det行下降到A1^(P)。完整两同源下降使其在Q及M均rank0；原极同位tensor Schur平方给Y=den(J)^{1/P}|∏M_B(ℓ)，从而非整N/P<Σ(ℓ−1)/36。此约束同曲线全部已达层，不需Galois独立性。实际Kℓ由R1927必相同；共同K=M已R2040旧绝对有界，singleton退回旧类，孤立任大首层与整J未排。

**R2119-two-physical-widths-and-the-height-at-a-specified-cubic-mordell-target**（已证明）：[完整证明](../results/R2119-two-physical-widths-and-the-height-at-a-specified-cubic-mordell-target.md)。在原共同6p标架，真正3p/6p index-one频率为2a,a，同一parity分别rank0的h=1或2个宽度访问h个不同实cyclotomic素位。Y=den(J)^{1/p}满足Y^h|M_i；同时从同一范数去掉实际h个复共轭，得h(J)≤p²logp/(6h)+O(p²)或det行p²logp/(12h)+O(p²)。指定[ J ]₃=[2p^j]、p5(12)的单宽rank0已有2下降，非整N<p(p−1)/36；整支以实际v=vpJ及共同K的既有半倍常数作同输入新旧比较。没有把固定纯三次域、K=M旧绝对覆盖或已有非整r<p/12窗口重复计入。

**R2119-a-virtual-unit-test-for-one-further-literal-own-prime-depth**（已证明）：[完整证明](../results/R2119-a-virtual-unit-test-for-one-further-literal-own-prime-depth.md)。在真实投影域F，V_S取所有finite价为p倍且每S位为local p次幂的virtual units。own-p单位idele映射的核精确loc_pV_S；实际弱τ切线的独立局部行ℓ由每p至多12条明确参考曲线的p²扭点给出，非零且只差scalar。新τ-ray比strict商多一个W当且仅当ℓ杀全部V_S。若一个原virtual unit读数非零，真实Φ即p-split，迫v_pJ≥3(h+1)或v_p(J−1728)≥2(h+1)。证明不假定总有这样的unit，变化普通类群/单位仍未控。

**R2119-the-own-prime-type-tangent-recovers-the-actual-first-exit**（已证明）：[完整证明](../results/R2119-the-own-prime-type-tangent-recovers-the-actual-first-exit.md)。非quadratic own-p的原Φ不需ν_p>h：在全p-ray有限模数上只容Savitt实际τ的一维非framed切线，定义最大type-W商。它到strict p-split商的核≤一个W；用ρ与χ_K JρJ^{-1}这两个真实同型点的差除p^h再modπ，精确得2Φ，故原Φ无条件在新商。ν_p=h时其局部非零线补strict空间；所有raw/AL/split-St/marked-inert小惰素生成证明照用，因为非quad U_p恒0。未把原strict商改名或误称所有p-ray类都可模。

**R2119-marked-inert-uniformizers-and-squarefree-cost-ray-generation**（已证明）：[完整证明](../results/R2119-marked-inert-uniformizers-and-squarefree-cost-ray-generation.md)。整个原p-split W-ray允许惰浅极q的无分歧/St±三支局部商O[[t,x,y]]/(xy,(t−q−1)x,(t+q+1)y)，经z=t+x+y成秩3自由CM代数，保全部W切线。原理想类Frob加至多每q一个W的标记u_w=Frob_q²，统一生成阈值B=⌊I(L)/(6·2^{e0+|D|}∏Z(q+1))⌋；只需标记q≤B。给三支共用的cusp积分trace多项式及同一O线性λ，标记零恰杀非∞cusps的额外正指数项。无单ray multiplicity假设；原Φ在该strict商的读回仍守原own-p条件，后续type扩大商另证。

**R2119-the-first-nonzero-coefficient-at-every-shallow-steinberg-cusp**（已证明）：[完整证明](../results/R2119-the-first-nonzero-coefficient-at-every-shallow-steinberg-cusp.md)。每个浅St极的∞/中间/0三种局部Fourier乘子统一为显式η无关表。选定K的非共振惰浅极J精确贡献Σ_{B⊂J}(∏B q)min({s}∪B)，共振极贡献∏(q+1)；因此小窗可能检测真浅极而不是界住good首逃。全实际sign fibres允许任D,Z互斥，把此前加权sum再乘∏_{Z}(q+1)，无需共振深度。保全部split浅极、消其余后有效因子为split(q+1)/2、其余q。逐cusp最低π阶与原Tate M|q+1保证适用于原p^{h+1}，仍为原导子依赖界。

**R2119-resonant-inert-shallow-poles-in-the-genuine-first-exit-window**（已证明）：[完整证明](../results/R2119-resonant-inert-shallow-poles-in-the-genuine-first-exit-window.md)。同一原首逃p^{h+1}，split浅极D保留St，惰浅极R满足v_p(q+1)>h时其q²中间与两端cusps全部保留相同最低π阶和首单位项。因而B*=⌊I(L)/(6·2^{e0+|D|}∏_{q∈R}(q+1))⌋，真实good惯性首逃或深pole共振必在此窗，同K层积2N_K−1≤B*，小pole被排时N_K²≤4B*。给出任U⊂R的同时中间cusp矩阵、翻转误差在p|L时的积分控制及全部width，未把inert St商误当整个W切空间；原导子和浅极仍变化。

**R2119-summing-all-joint-sign-fibres-at-the-steinberg-cusps**（已证明）：[完整证明](../results/R2119-summing-all-joint-sign-fibres-at-the-steinberg-cusps.md)。同一原曲线、任浅极保留集D及任a0∈A=Gal(H/Q)，令κ_U=∏_{q∈U}Frob_H(q)、M(a)=∏_{χ_s(a)=−1}s^{h_s}，所有真实St sign lifts同时给2^{e0}Σ_{U⊂D}(2M(a0κ_U)−1)≤I(L_D)/6。每个符号纤维都在原p^{h+1}非零，首单位项≥2M(a)−1；W_U将F_a精确换至F_{aκ_U}，全部对应cusps各自DVR正规化后累加，不要求最低π阶相同。此比只取AL核的2N−1界多计其余正项，仍依赖原导子及浅极。

**R2119-steinberg-branches-and-the-squarefree-shallow-pole-product-window**（已证明）：[完整证明](../results/R2119-steinberg-branches-and-the-squarefree-shallow-pole-product-window.md)。同一原曲线的全own-p类型：已有有限R0上施加固定符号St商，固定p′惯性局部光滑、BKM St局部CM和Gee framed表示的维数给整商无p挠，兼容vexing。对selected-K split浅极可q²→q且每处增AL因子2，真正首逃与整个W-ray生成同步；全实际K的层积允许任D⊂T（含所有浅极）改q，AL额外指数|D|−rank_F2(Frob_H D)，2N_all−1≤⌊I(L_D)/(6·2^{e0+e_H})⌋。惰retained极以原Tate M|q+1分配，未误称M|b_q。平方改进须另排全部可分配小极；变化N_pg/T仍未给绝对界。

**R2119-even-conductor-atkin-lehner-refinement-of-the-first-exit-window**（已证明）：[完整证明](../results/R2119-even-conductor-atkin-lehner-refinement-of-the-first-exit-window.md)。同一原首逃有限Hecke点的全部特征零槽，在每个正偶数潜好导子处有共同Atkin–Lehner号；包括2、3和非quadratic own-p的p²型。若e计这些处，原B_p可全体替换为⌊[SL₂:Γ0(L_p)]/(6·2^e)⌋。完整coset norm在2^e个不同cusps累加首项，即使p|L仍通过逐因子DVR正规化保住全p^{h+1}精度；原全异常层乘积与平方改进同步加强。不把变化的导子界当绝对界。 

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
