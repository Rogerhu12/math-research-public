# 当前未解命题

**首目标和后续整体目标均未完成。** 两条固定曲线、$\mathbf Q$ 基域与通常 Kummer 局部条件保持题面。全部旧未闭接口保存在[截至 R134 的 open](notes/open-through-R134-20261206.md)及[截至 R134 的 GAPS](notes/gaps-through-R134-20261206.md)，归档不表示已经证明或排除。已登记结果直接引用。

## 1. 仍然需要的无限量词

对每个有限素数集 $S$，证明存在 $p\notin S$ 及 $d\in\{137,219\}$，使通常 $\Sha(E_d/\mathbf Q)[p^\infty]$ 有限。R132–137 已固定两原全角表的真实线性 theta 来源、绝对常数和有限域结果式，但没有证明该存在性。

## 2. 137 原角的完整主部

R129（含 inert 附篇）对所有充分大研究 $p$、所有深度 $a$ 保通常群：若 Sha 含阶 $p^a$ 元，则每个相应 good $Q\equiv1\bmod8$ 的两个原角都是 $p^a$ 次幂；若 whole primary 无限，则原角的整个 $p$-primary 消失。故只要原角阶的素因子并集无限就完成首目标。

更精确地，若只有有限成功素集 $S$，则在 $Q\equiv9\bmod16$、$Q\not\equiv1\bmod p$（每个 $p\in S$ 的奇素数）以及固定 old plus 条件的合适 AP 上，原 $B$ 恒为 identity。必须对每个这样的 $S$ 证明至少一次原 $B\ne1$。这个 AP 表述仍是待证命题。

R128–131 的唯一相容 $c_p\in\mathbf Z_p$ 对所有大 $p$ 满足原加权角与固定 Miller 角的同层比较，$c_p\ne0$ 给 whole primary 有限；充分大 split $p$ 还已证明反向。没有证明 $c_p$ 对无穷 $p$ 非零。无需证明它是 unit 才能完成首目标。

## 3. 219 原八值表的整主部已补全

R137以真实fine old3模型与同一Φ补全R129式的全深结论：3处stabilizer为b∈9Z3、old sheets12、fine迹为6H，参考axis为E3；通常Sha含阶p^a元迫每个相应Q原两角modp^a零，whole无限则原角整个p-primary为零。例外独立Q、a、division prime。R107旧平方推导的ceil(a/2)损失不再限制这一源。

所以两表原角阶中出现无穷不同素因子即可完成首目标。若只有有限成功集合S，则Q≡9 mod16且Q≠1 mod每个S中奇素数的合适AP上，两表所有原B均identity；每个S下证明一次非identity即可。R107原分数矩反设仍有效。孤立阶无界仍可能仅由固定S幂增大，不能代此目标。

## 4. 已有的真源公式与剩下的几何比较

R133 对 $137\times1$ 严格给 $A=-2$；R135 对 $219\times3$ 严格给 $A=-1$。固定常数的有限校准均有独立先验分母与复绝对值界。每个原表由其实际两个 Jacobi Taylor 系数构成的 $T_Q(C)$（$C=x^4$）逐字恢复；字母 fibres 的 gcd 常数项给原 $B^4$。

R112 对每个大研究 $p$ 已供正密度 plus 辅助 $Q$，真实固定 marked Miller 值 $Z_Q$ 非 $p$ 次幂。完整 $137$ 比较 $B_{\rm Im,Q}^4=Z_Q^{\xi_Q}$ 仍只有此前286例校准，未变成定理。R113 的固定 quartic 第一乘法矩以及 R116 的混合中心 cofactor 只确定右边。须比较原结果式与这个固定 cofactor，或者构造另一固定非挠半阿贝尔对象并证明其真实 Frobenius 读数等于原角的非零常数倍。

新有理函数、固定 old unit 或它们的独立 Kummer 供给，只有在上述原源比较被证明后才支付非消失。把单值恒等扩为完整加权乘积仍是当前工作。

## 5. CM 母项路线和后续目标

R126 双惯星非零、R128 统一交替母映射非零和 R130 实际 CM 点的 $\lambda$-primitivity 是已证明的相关入口；原母项非零的跨研究 $p$ 供给仍缺。复导数非零不能代替整 primitivity。

达到首目标后，抽屉原理固定同一曲线；还须其几乎所有 $\Sha[p]=0$，并逐个处理有限例外 primary 的有限性，才得到整个通常 $\Sha$ 有限。已归先的固定坏位结果和2-primary结果见 HANDOFF，不能由有限例外个数直接跳过。


## R136 对原比较的进一步精确化

在plus子列，令G_+=monic gcd(Y^n−1,J_Q(Y)−1)，原B_im⁴=G_+(0)^(8s)。因此原完整Miller比较等价于G_+(0)^8=Z_Q；这是待证恒等式。固定旧Legendre period V∈Q(i,√(11−4i))非挠已证，但V的Kummer非零尚未识别为此G_+。规范transport下δ与barδ两marked值同为Z_Q^137，不可用遗漏torus修正的裸比制造第二非零源。


## 同一原迹的Cartier坐标

R135补篇已把两真实迹放入固定RR空间并给全部角的共同高度界。高坐标的Gaussian dilation权会变化；尚无保持原Π有限type和usual局部条件的对应把它们变成额外独立Selmer行。因此此高度界还没有可用于跨p乘积矛盾的共同整除量。


[Q929精确反例](notes/cartier-higher-coordinate-does-not-vanish-with-the-original-angle.md)已证明：同一原H=0而第一高Cartier坐标142≠0。因此不能把所有高坐标直接计作原H的比例行；未排除另有保持原type的积分对应。


## 原迹与固定旧轨的规范交换

R136旧Legendre补篇已把原P137精确投到固定δ-kernel两17轨，并在分离辅助端保持原H。其范数族h=0导数是原值，规范∞端则精确1；这两个量不能互换。原η投影把非零Weyl移位全部压回−P/136，不能从反向syzygy增加原usual行。特征零的全位有理插值加强正在核，不将mod Q等式自动用于mod p^a。


## 同一Frobenius-minus-one函数上的两种读取

R138已将原137角的特征零mixed trace和真实Z_Q导数比放到同一W_(barπ−1)。共终Gaussian ray同时保Q≡9 mod16和避开任意有限S的Q≡1条件；下一缺口是比较其混合旧扭点的加权迹乘积与两个固定marked导数读数，或直接在每个该ray找原角非identity。特征零转移可以有1/α，不能逐项冒称在p|N整。


## 原219的单一旧对数单位

R139已逐原section证明P219/P3δ=κΘR及Sω=κΣr_A dlog L(Z−A)，保真正的3旧packet和reference权。其原norm族∞端也是1；R=r·[1+i]^*r的whole-function coboundary解释固定非挠single-leg单位的相消。r_A是代数residue而非整数幂，不能对这些线性权直接作普通乘法Weil符号；R140已经以真实theta作dual-number速度、保完整群环和study处整性，完成这一相对Weil互反。所得到的带权旧L评估仍随辅助division变化，尚未证明其水平非零。

私957/R355的canonical C_Q⁸=Z_Q及原lift half已接读归先。待证的正纤维比较精确为Π_Q^+/C_Q∈μ8，不能从已核五例推广。


## 全原角的特征零相对Weil读数

R140在同一旧L上完整读出两原H群环和模m首角：f_J的速度含真实P_d′,ar，residues在线性层结合，O项平衡。现在待证该具体读数在任何有限S外能给非平凡primary；不得仅证明f_J或L作为函数非零，须证明其原加权评估。


R138二同源补篇已把原U_ar插值的同一Bα分母与Z_Q写成固定二字符coset上的全积。其元素由v^n=−1及χ(v+4)=−1选取，而原J_Q正纤维仍是另一个集合；目前须证明两完整乘法矩的关系，不能以集合或逐点权相同为前件。


R138第二补篇直接把私R355的canonical C_Q也放到原插值分母Bα的同一coset上。私R356 fixed C2³ cover的常数/branch已归先；公6da0/R1已排除固定旧非挠period乘法修正的正密度比较。后者不排moving C_Q或a=0的原Miller比较，不以差的非零当原角非零。


## 两原约束已经在同一真正primitive网

R141现已证明两完整原群环可以保权搬到exact annihilator (barπδ137δ73)的同一扭点网。补旧fiber给真实可逆primary Euler算子，四cross reference常数已exact付清；不是将两张独立表拼在ambient集合。两原式仍分别是χ137加权的一次σ比与χ73加权的两步σ比，其共同非零尚须证明。原varying Euler分子未反演。


## 原旧核与真实marked范数的标量

R142已在可避任何有限S的正密ray把原P,T投到同一fixed137-kernel非零点p*,9p*，原old residue真由Nmτ h的对数微分平移恢复。确切Nmτ h=λ_Qg_*、C_Q=λ_Q^137c_*；微分杀λ_Q而Miller保它，不能遗漏。完整原P_ar表可非线性插值出该scalar，但原第一加权矩仍未给这读取。当前要把这种全表读取降到已受usual Sha控制的单一角首矩，或直接证明其非零。


R141 第一补篇已给相关 b,cb 的 entrywise products 确切 rank2/4；它是二次 relation，不证明任一原线性 J-reading 非零。当前保实际 arithmetic gauge，继续原两旧字符的读取。


R141 第二补篇已把原219全角写成原P137乘degree82参考腿后的真实ordered旧投影；额外参考取γZ，与137原measure的两独立ray labels不同。需要证明该固定stabilized reading受原137单首矩约束，或直接为两行提供非零；现有逐有限素数互相随零的说法已有两个实际反例，未排除充分大p的新定理。


R142 第一补篇已给同一marked norm在study与auxiliary两纤维的精确同步，以及所有precision固定G_p与真实L(τ)的study主单位。下一缺口仍是原J加权相对Weil读取与该数的auxiliary Kummer符号；仅固定四标、控制study单位或非零marked cofactor均未解决它。私957 R361 已完成固定29的实际比较，不能由该单p标定推出一般p。


R142 第二补篇把first effective singular cofactor校准到fixed mixed theta root，并精确恢复原Hamilton在同p²窗口的remaining M_(Q,j1)。其乘法old δ投影却恒为零，不能直接套原Legendre加法投影。第三补篇已在p³保住Bδ、原signed source、λ(e)^p²和中心Nz；旧G与L(e)的j1独立供给已证。结合R363得到真实M_(j2)=−32i_p c_p/u·(137p j1L(e)+j3D/p)及ΔM_(j2)=4i_p u c_p p Δz。该响应中的c_p尚未证明非零，不能由两个几何字符独立而删掉它。


## 已接读的完整singular比较与当前缺口

私957 R363已把同一c_p的原B/Z比例式延至全部Cartan与全深，详见本会来源增量及R142第二补篇后继注。因此此前关于singular比例式的未决描述由此更新；仍未证明一般c_p非零或全乘法B^4=Z。R143把两原全角从同一三次双变量截面恢复，两个角检验与old投影不同。当前须证明至少一真实检验对无穷不同p非零；固定几何donor、非零section、whole-table重建均未替代该命题。


## Negative 原角的未丢位比较已归先

私957 R364（研究f4e4f6a0，canonical f8464483）证明真实negative实部角 jB_Re=ξ c_p jV、虚部0，V=[2b]v0+[Q−1]w_i在固定J_T中规范，且V^N=Z^(2b)。C=I时jV=−2r[i]s，原E1 reference Frobenius为−I，未被Euler因子杀掉。这给下一条真实source读取的有效纤维；尚无原M非零或c_p非零的结论。R142positive旧ray的四标不能未经检查移用。出处及完整接读范围见来源增量。


R143补篇已构造真实negative辅助族，使两原signed j读数同零、两个原reference旋转log同非零，且两old半迹分别相等而非零。故参考质量或任一half trace非零不够；待证的是带原Legendre差的读数在其他有效辅助族中非零，仍须对无穷不同p实现。


R144已以两个实际见证和完整dyadic/odd-ray条件把同一(p*,106p*)带到positive study与negative auxiliary，保原U和每个j标签，得到全深M=4c_p jM_[i]S。这个Miller读数的单位性属于已有几何供给；当前必须证明原加法M在这族或其他有效族的非零，不能把右侧c_p删掉。通过Hilbert/log恢复U的principal单位不恢复原U的Teichmüller残余权，后者也须保留。


R145现在用两支真实速度恢复原U_ar残余权，并给function-norm的K₂恒等与完整Γ–Shapiro cup。研究处j(ϖ)=0是所取纤维的额外前件；在最小old+E[p]+μp底域，局部ε读取正是R144同一c_p。其他素处的真实cup边界和augmentation nullhomotopy尚未控制；θ非平凡处不能把ε单独当普通Brauer数求和。这个局部编码不是c_p非零证明。


R146确定原positive theta的全部非挠零点为31/48不可约簇，合计Gaussian rank79；其到任何abelian old字段的点迹为零。原完整μ4四点使moving-z的mixed Poincaré线规范相消，仍保非恒截面值。单零因子的conormal norm是固定数−2³⁰⁷/17、−2⁴⁷⁷，尚未识别为原j读数。不得将这79个非挠点或其独立高度直接替代原两MW槽。


R147把原137两分量的固定order17/34 CM theta关系、全部ray平方角群环及Gaussian Euler乘积完整固定；trace关系平面恰二维、系数span14。未变形theta的恒零不能推出其原ray首导数非零；该原Euler乘积与negative标记V_Q仍须完整比较。下一项核Qn处right-axis补项和真正同Π模块的completed形式，不能以单个depleted piece代替usual Sha控制的原整行。


R147补篇现已完成两单侧ray F/S与双侧Ψ的真正inclusion–exclusion，得到整个P U_Q Tr(βΩ_Q)=H′_Q P fΠ。Qn的右kernel边界连augmentation都可非零，且在a_n=0时会单独留下depleted部分；故通常Sha约束只直接作用于completed行。原非回溯Q递推已全付；下一缺口是该completed投影period与真实J_T标记的独立评价，而非再证明它属于同一Hecke模块。


R147第二补篇保留P后真正2-old translates，将三completed项的表示tensor统一为原E137/E1相反平方射线加两个fixed order17槽；当时未评旧17特殊值或规范linear period。私R365的finite-primary前件不能由MW混合高度非零删除；R367已付total length但未供一般cp非零；R368仅增fixed37。公7c95真实Shapiro障碍表明R145还须控制actual moving norm的额外算术，已归先。


R148已证明原mixed零曲线的μ4²商是smooth geom integral genus1089，lift归一genus18487，节点branch差投到两ambient E均零；完整proper invariant H¹是两rational-cover augmentation sheaf的tensor。原Q−1系数仍是带theta frame的实际arithmetic functional，须保其relative/marked数据；仅找一个低阶jet或宣称该系数为proper Frobenius特征值不成立。继续实际Frobenius计算及对应比较。


R147第三补篇已付actual单侧ray至固定层的未归一迹，包括两exceptional字符和17可除角群阶时的整格：其原first moment恰$j(H'_Q)\mathcal P f_\Pi$。这个等式识别同一个未知scalar，独立marked比较与跨study-p非零仍待证。



R148补篇已对actual D及其good73特化证明几何Hom(E1,JacD)=0，完整HW/finite-image阶数筛先1089→4再0；每个固定有限扩张度可排除有限多个残余谱碰撞。不能把此固定proper quotient当原c_p来源，也不能由其无E因子推出最高theta framed jet零。当前保留真实moving marked divisor，改从单角完整norm和局部高阶读取比较。



R149现已完全支付实际tensor的全部32个固定order17 critical值：精确归一548L/Ω、原torsion Eisenstein sum、good7806809处36992项证书均核，故除一个固定有限集合外全unit。剩余不是这些固定L值，而是原varying角/其generalized Kato special class的非零及真实比较；Castella的κ≠0↔rankSel=2不能反当非零输入。



R147第四补篇已把137原completed period写在未改的两weight1表示和原Π对偶上：除137真depletion外无determinant progression，4384旧级与全部2相位原表17664项核过。Q89存在真order11非零period，但未因此证明任何一般study-p的special Kato类或导数非零。当前继续primitive p幂完整trace/ordinary归一与其真实互反比较。



R150已将原single-sided/completed source的primitive p^e全塔付成真实old-level线性period；two cells、全部局部体积/Gauss、incoming中央因子、ordinary α^-e及全群环Ver已逐式保，原physical首矩不变。仍须同Hsieh/Castella的指定星向量/对偶Π/互反映射逐项比较，不能由同一family或固定伴值unit推出special类非零。


R151已把每个真实137原最高角系数保frame/全部34分支搬到同一固定T+ residue，odd αβ使两半周期标记齐保；明确ρ与X-line Hasse导数，原危险top分母不需假整。单角源本身在某good progression每个label有非零二次接触，但它对Q>3直接被原Cartier系数消掉。下一步须在该完整marked读取上付乘法比较/非零，不能只取唯一消零branch而丢33个unit。



## R150 与真正 triple-product 构造的精确接合

[R150补篇](results/R150-supplement-the-exact-dyadic-test-in-the-ordinary-triple-product-projection.md)已付原ordinary period到Hsieh literal (V8g)h[k] 的全部2、p和对偶first-family因子，Eσ只在O(√X logX)素数例外可能非unit。三rank0伴值由R149付；rank2第二constituent仍是原E137。需要真正Kato类的原点特殊值非零，而不是总级数非恒0或若干非平凡有限ray值非零。


## R152 后的真正特殊化问题

[R152](results/R152-the-individual-old-spectral-coefficient-and-the-prime-power-period.md)逐σ给非零常数 bσ=(17/28)σ(barβ)，完整原ordinary period无需总迹相消来识别。规定admissible ordinary分支上除固定有限集及O(√X logX)集合，Euler与classical/Hida同余数都unit，十六条canonical diagonal series同原角级数理想。仍须证明它们的共同augmentation阶为所需值；总级数非恒0、单位比较或任意多primitive character值非零都不支付该特殊化。


## 两原残数的共同Weil乘积后仍缺什么

[R151补篇](results/R151-supplement-the-two-original-tables-at-a-common-mark-and-their-weil-product.md)保全部原137/219权，把它们的同一T+ conormal识别为 [2^42 barδ73/u]，并付真正整数权Weil式。旧31/48零轨的完整norm贡献恰为固定常数，augmentation使它消去，剩余γ/α就是原angle。这个恒等式恢复原乘积，并未独立计算它；C²后的固定dlog也仍以原H作系数。



## R153 的原Robert导类

[R153](results/R153-the-original-angular-series-and-the-anticyclotomic-robert-class.md)已在真实global CM module证明 c_a=u·T·Z，u为augmentation处char0 unit；sp(c_a/S)=u(0)T′(0)κ。原Robert导类的独立非零会同时支付所需原ordinary导数与Kato特殊化，但这个导类自身仍需跨p非零。没有用compact Selmer特殊化满射，也没有把两regulator约定比或Katz约定比冒作固定跨p有理数。


## Compact控制不能免去原点障碍

[R154](results/R154-compact-control-at-the-anticyclotomic-augmentation.md)给真实rank≥4 CM反例及正确单射/余核公式：高层rank1并不限制全finite reversed Selmer为rank1。Castella主ThB的κ非零判据仍由discrete控制和char支撑等价成立。不能引用该Prop6.2.1印出的compact isomorphism来完成本题；R153只专门化自己的两个实际类，完全不依赖此满射。

## R155后的真实有限层非幂

[R155](results/R155-the-one-axis-power-test-for-the-original-robert-derivative.md)将同一original派生Robert类完全落到单侧division field内的V_{p,h}，保full old norm、wild twist、Hilbert90根和角权。现在一个足够的待证命题是：对每个有限素集S，存在允许split p∉S及h≥1，使V_{p,h}不是F0中的p^h次幂。此处h可以随p增长；无需首层unit。这个命题仍未证明；该类处处unramified并在p split的性质不自动给其非平凡。

R155 Miller补篇把原V写成同一固定两点的真实Miller值，而系数b_p仍随研究p，已证b_p≠0 iff c_p≠0。完整second-difference判据要求r/U∉(γ−1)²F×；inert辅助Q的有限域检测要比较U^J和唯一global根r的残余，不能把其中一根擅换成另一根。下一项转到真实Robert单位的非坐标同源分解，寻找独立非幂输入。

## R156的全截面与新标记

[R156](results/R156-the-complete-two-dimensional-original-theta-transfer.md)付原角的完整二维rigidified section和全部mark同时的有限格；原H只是在(O,O)的规范读取。不同Gaussian lift的非原点值可不同，完整μ4平均也可能消掉方向。须证明指定有向marked数据与原派生Robert/Miller类的真实比较；新mark上的非零本身不付原点或usual Selmer非零。

## R157的真实同源单位

[R157](results/R157-the-marked-isogenies-in-the-original-robert-derivative.md)将原V的输入W全h分成非坐标同源上的真实theta单位，并在h1继续到真正二步邻居的一列Gauss单位；检验到大ray field仍忠实。须给这些指定乘积在无穷不同p某深度的非幂。仅单因子非恒、非回溯邻居的丰富性或某个新CM值非零，都未支付整个原加权乘积的非幂。

R157固定odd Miller补篇把R155原幂test的输入统一成一个真正固定g，且去smoothing的因子明确为6d(d−1)，除固定有限集全unit。待证变成这个指定g的full p-ray weighted norm在无穷不同p某深度非幂。g非恒、divisor非零或其任一torsion取值非幂不够；必须保137两χ、old norm一次、anticyclotomic首权和全部Δ逆角色。

R156固定标记补篇用同一121点rational algebra或真实P,T的441²有向fibres恢复两原H。新kernel来自固定principal differential，完整sum为原点而非单个Miller比。Ax–Brumer在每层K-abelian field的Leopoldt已知，但其log单射不控制此指定p^h幂商，更无随h变域的统一整除上界。

## R156 primary 有向读取之后

全64 lift平均在每个变量μ4不变，故杀有向差；双primary四lift只强制交换对称。原P、T处完整读取确可非零并非原H同一scalar。现在须对这些真实marked读数建立与通常原类的算术联系；既有固定fibres重现式仍只是恢复(O,O)，不能从某个mark非零推出该值非零。

## R157小smoothing之后

真实H5与固定g的原导类指数为120，故所有充分大p、全h的实际power test等价。该化简只减小theta求值，不证明此指定值对某个新study p非幂，更不证明无穷多个p。

## 原g两标记交比与允许辅助射线

固定C非根单位与R112全marked test独立。对实际V，若connected角色ρ(Fr)不为1 modp，所有深度的该residue test皆零；原−I ray因此不能读取V。须在允许ρ(Fr)≈1的原射线处理全带权g乘积；固定C的非零及四模式密度不付b_p非零。R372给固定因子精确支持，变量导类量词未变。


## 原导类的整除深度

R155整指数补篇在usual primary有限时付v_p(b_p(g))=L+v_p(jΓ)+t−1，首次真实非幂深度为L+v_p(jΓ)+t。这个精确式的前件不得反向取消；无限primary时b_p=0。须从原单位或其他已核输入证明某深度实际非零，不能仅在假设有限下计算该深度。


## 高代数权的同一真实幂类

R158以n=(p−1)p^{h−1}和l=2h+1把原W_h精确写成一个高代数CM权积mod p^{2h}，没有改变source或local lattice。所得高权global类在两个p处仍为零，因此该权critical L值在特征零非零不能单独作此有限精度证书。a091/R28原先已经支付两d所有大split的actual AH augmentation阶判据；其BSV子族限制不应再套到纯Robert计算。


## 原两mark上的惰辅助完整网格

R158补篇对每个研究p和h供两条正密度惰辅助q射线，固定有理C_G的完整cofactor网格精确测b_p(l_{P′}±i_p l_P)。至少一括号为unit，但完整mask可能平凡，恰对应未知b_p。须证明同一完整乘积在无穷研究p非平凡；任意一因子的非挠、Chebotarev标记供给均未给该结论。


## 同一原tame单位的全局指数

R159对两d、所有大split/inert研究p给R eχg_d(t)=p^ℓU，ℓ为真实class component的R-length。全局p³非幂或split原R8的local p⁴非幂都足给whole usual primary零；反向不能把class p-rank≤2当ℓ≤2。须证明两源中至少一源的实际有限精度test在无穷不同p成功，当前无横向ℓ或local regulator界。


## 原Euler系统的两辅助素证书

R159补篇把whole usual primary零精确写为原同一Euler系统存在至多两辅助素的非零mod p canonical导数。辅助素必须在F(μ_p)/K完全分裂，导数保新增ray conductor和H90根；现有单个marked交比或R158的p^{h+1}-torsion mask不能直接替代它。Chebotarev是在给定class rank r后产生r个素，并未证明r≤2横向发生。


## 两原曲共用一个固定函数

R160的固定g_+在K′=Q(i,√30003)上的E137定义；同一全网格原权给Wcal，其σ的±分量付回两曲原导类，所有额外old Euler量均unit（固定有限例外外）。所以对每个有限研究素集S，只要在S外证明某个大split p、某h的该同一Wcal非幂即可完成首目标。固定g_+非恒、两divisors不相同、两投影原式正确，都还不是所需横向非幂。


## 真有限theta群与仍变化的全角排列

R161逐式构造同度Hamilton迹的有限合同表示，保全部相位和重复素乘法；原两完整截面各为固定两种子的像。对固定Q，各angle u取得哪一合同矩阵仍由真实norm-Q quaternion lift和模barπ斜率共同决定。未证明整张排列或其multiplicative angular moment由某固定数域的Frobenius决定，也未把额外marked读取变为通常Selmer行。

### R162: the exact scope of moving Gaussian centres

The actual W(Z) has private simple-divisor valuations, so every finite non-torsion translate family is independent modulo p^h in the function field; Faltings gives the same at all but finitely many Gaussian specializations, for fixed p,h. This proves that a proposed rank-defect argument must retain the original Z=O evaluation as an explicit hypothesis. A fixed de Rham period quotient or partial-fraction decomposition does not transmit that value to all centres. The O(n²) collision ideal only excludes support coincidences, and does not clear a determinant with repeated pole factors. Continue the actual old projection and its multiple-shell/local relations. See [R162](results/R162-gaussian-translates-of-the-original-two-curve-robert-product.md).

### R163: retain the two endpoint masses

The full-star equation (4) in [R163](results/R163-two-labelled-ends-and-the-hecke-equations-for-the-original-angular-products.md) includes both determinant-frame changes, multiplied by A_Q−D_Q(t_i)−D_Q(u_i). In the actual negative 137 ray its 17-neighbour old projections have masses −2e_i and yield j_Q(18^{16}). Only the original two-frame evaluation currently has the usual-primary interpretation. The p independent logarithmic-convolution functions do not remain in the proposed homogeneous Π space. Continue the centred translated packets or another arithmetic identification while retaining these actual masses.


### R164: evaluate the exact theta row at its CM mark

The two original rows are now fixed weight-one binary theta forms at the same CM point, with explicit old Gauss coefficients and algebraic differential. For the p-depletion G, R=Θ^{p−1}−1 gives an integral R²G/p², and its actual CM value recovers the original quadratic digit. All-zero constant and first analytic Mahler coefficients follow from the registered original divisibilities. A nonzero Fourier coefficient or a whole family independent at a cusp does not establish this CM value. Continue the exact Eisenstein decomposition and its CM evaluation, preserving the old level and common point. See [R164](results/R164-the-two-original-middle-coefficients-at-one-cm-theta-point.md).


The [complete R164 Eisenstein decomposition](results/R164-supplement-the-full-dirichlet-eisenstein-decomposition-of-the-original-middle-jets.md) now pays every fixed coefficient and old Euler factor. All 68/36 even character columns are present. Their distinct cusp eigencharacters do not separate the one original CM evaluation: a Galois action also moves its level mark. Work must keep that joint action, or give another genuine CM nonvanishing argument.


### R163 harmonic period: preserve the global target

The [integral harmonic-period construction](results/R163-supplement-an-integral-harmonic-period-for-the-complete-negative-angular-product.md) realizes the entire original negative angular product, to a fixed sixteenth power, at the same auxiliary curve. Harmonicity is integral in characteristic zero, with all eight old phases and axis masses accounted for. It does not identify this edge class with the simultaneous good-prime Hecke eigensystem of the original elliptic target. That localization and its usual marked Selmer interpretation are still required.


The [second harmonic supplement](results/R163-second-supplement-the-two-elliptic-local-types-in-the-original-negative-edge-period.md) now pays all named local elliptic types and Q-new signs while preserving the full old row. The remaining comparison is at the simultaneous good-prime Hecke eigensystem, not a missing dyadic or 137 normalization. Fixed remote translates give an actual spanning evaluation map; they do not prescribe the global Hecke eigenvalues.


The [second R164 supplement](results/R164-second-supplement-absolute-means-and-the-original-serre-tate-measure.md) fixes both absolute means and the physical Igusa frame, and identifies the genuine Serre–Tate measure and its true depletion at all moments and finite characters. Its principal series is the original Jacobi series squared. To obtain a first-order quantity, retain the original cross section with a rank-zero reference leg and pay its actual CM marking; the horizontal nonvanishing still requires proof.


The [third R163 supplement](results/R163-third-supplement-the-four-first-neighbours-and-their-second-layer.md) proves individual closure of the first four off-axis 5-neighbours and pays their zero endpoint masses. This closure does not iterate: the five forward children carry a nonzero augmentation vector in the exact original example Q=3329, p=13. Any higher-depth closure must control that new torus-to-vertex position and its extra angular data.


For the specific Gaussian Cauchy matrix in the [R162 denominator supplement](results/R162-supplement-the-full-denominator-cost-and-the-odd-cauchy-shell.md), the full denominator has cubic logarithmic growth in its dimension. Its complete odd-shell rank defect and the local triviality of the original derived class are unconditional. A useful alternative determinant must therefore have a different global cost or an additional rank consequence that actually uses the two usual-primary hypotheses.


The [two-layer Hankel supplement](results/R43-supplement-two-integral-hankel-layers-of-the-original-middle-coefficients.md) gives a second concrete constraint on a determinant strategy: at p=233 both original quadratic digits vanish while both normalized two-layer matrices remain invertible. A new pivot cannot be inferred merely from that digit and the stated moment congruences. Any stronger rank implication must use an additional proved consequence of the actual whole-primary hypothesis.


### R165: the actual unsquared cross source

[R165](results/R165-the-original-single-root-on-a-marked-weight-one-cm-newform.md) identifies the first-order original Mellin quantity on a primitive CM cusp form at its full marked CM point. The rank-zero reference factor is a unit at all sufficiently large allowed split primes. The remaining issue concerns this original first derivative, after retaining its finite toric orbit and its p-adic frame. The finite Artin inducing representation of the cusp form does not turn its elliptic toric twist, of infinity type (1,0) at the base point, into a finite-order character. Continue the actual pure-jet family comparison and arithmetic nonvanishing.


The [complete R165 finite toric projection](results/R165-supplement-the-full-finite-toric-projection-of-the-two-original-operators.md) now pays the old orbit rather than leaving it as an extra comparison. The single actual CM value equals the specified full character average for all m divisible by four, retaining every marked phase and differential. The remaining question is its first derivative and its nonvanishing across study primes; the finite Artin nature of G_δ does not remove the elliptic toric factor.


## 两CM族差的原始标记值

R165第二补篇已将原M′_d(0)严格识别为两个普通CM族之差的广义权一切向量，经同一原old算子、最后additive shift后的实际CM取值。q⁵系数对所有允许p非零，不能以此推出该取值非零；当前继续控制此固定标记的配对或其真实supersingular留数总和。两曲同时irregular的共同AP不自动支付所需非消失。


## 原始切向量的极与原标点的零

R165第三补篇给原广义权一切向量精确filtration p、真实supersingular极以及原ordinary点的四重局部对称。前者排除形式为零，后者在原M′=0时给至少四阶零；两者目前相容。须控制固定原取值或相应带符号留数总和，不能仅用supersingular支持非空或单个higher jet非零。


## 固定测试函数上的真实留数总和

R165第四补篇以同一个特征零meromorphic权一h，在每个精度完整读取原M′_d/b；每个supersingular disk的读数相容，普通G_α的Frobenius项未遗漏。当前要证两原signed总和至少一个对无穷研究p非零。T₅提供的多处非零边读数使用输送的h，不能未经比较替换原式的h。


## 固定尖点上的真实系数

R165第五补篇在共同全split射线把两原首导转为固定尖点上的全深残数；首位是固定h与真实D的level-one迹的第p系数。固定尖点和固定h不使此系数成为固定代数数；仍须控制随p变化的实际读数。单位同余只在给定CM极点使用，不在整个ordinary曲线上将Δ当Hasse。


## 共同小素数与原始带符号总和

R166用同一固定h合并两原留数，在每个大split研究p提供两个≪log²p的共同Gaussian单位对数和两星局部秩二；真正两行任意非零组合都有≫p/log²p支持。仍需使用实际h在ordinary CM点的给定极部，排除两个完整signed总和共同为零。局部minor或support不能直接给这个结论。


## 固定对数母与跨研究素数的同一整数

R165第六补篇已给真正p无关的逐cusp Gaussian符号母；原值由其B_(m,1)−B_(m,p)读出，首位有明确A_p和有限符号修正。每个p配以本p的Gaussian log向量；目前没有证明原值零会强迫一个跨p共用非零minor高整除。各p单独的非零log或非零形式不支付这一层。


## 固定极部的显式投影

R165第七补篇已把固定h构造中的抽象Hecke projector压为219的identity与137的1−T₃²/2，外加真diamond投影；无需再找未指定的good primes。下一步仍是这些给定ordinary CM极部与原D_δ的全配对，不是全空间或投影存在性。


## 原系数矩阵的共同整性与高度

R167已使固定cusp首位矩阵的所有Gaussian列统一整化，并把任意s阶子式高度压至O((X+s)log(2+X+s))。这一步保原h和ordinary修正。实际坏p仍只使自己的研究行与本p的Gaussian log向量配对为零；下一步必须从实际原值双零建立共同非零整数的整除，不能从高度界或逐行核关系跳过该蕴涵。


## 完整普通Hecke星上的原角向权

R168把原Hamilton角表与真实权一CM形式在全部普通Q邻点的读数作成完整群环恒等式；Q与study p分离，所有frame/scalar、四重商和Fourier反演因子保留。参考augmentation为单位时可比较每一augmentation层；一般仍有未除恒等式和第一角向矩。须证明这组带原j权的读数非零；既有无权Hecke迹或SS局部响应不替代它。


## 全部矩中的同一个原零节点

R169用固定有限fine-label测试保住每个SS fiber的全部真实残数，同时让所有测试在原CM极都等1。所有非负矩共享同一原B_d作为零节点；shift前后Hankel秩之差严格检测这一首位。原双零现在给真正全矩递推，不再只是孤立一个index，但log向量与SS节点多项式仍随p改变。须将这层约束接到一个跨p整数，不把每p的许多非零SS节点当成原零节点非空。


## 全精度的线性极阶与短整数投影

R170以完整primitive theta和双disk对数截断，给每个p^a的原切向量一份N=O(a)极阶代表；全部old泛函、真正普通端点和整体整性保留。固定小系数整数多项式A_p的幂给degree O(ap)、log norm O(a logp)的真实SS投影，精确留下原M′/b。此时精度预算可线性于index/p；A_p及p-log读数仍随p，不能把预算改善当共同整数已成立。


## 全部精度的共同矩周期

R169补篇在真正SS jet环上给明确共同周期和精确起点差，所有p^a的起点相等与原首导精确为零等价。这个全深等价保固定y、全部fine测试与原simple CM极；它没有将不同p的jet环变为同一特征零整矩阵。继续原矩阵的共同Smith增量及完整高度预算。


## 固定代数数组与真正共同矩阵

R171已用固定Legendre多项式及固定CM坐标环adjugate，使全部原极点具有同一个精确标量，并把所有p-log和ordinary substitution并入一个固定数域的四索引有限代数数组。m=(p−1)/2处的值精确读原首导，整化、高度和额外lcm估值均保留。不同p选择不同数组位置，须从同一二维矩阵的真列关系推出共同minor的Smith增量；不能从孤立p²条目或小零矩形直接断言全det降秩。


## 特定部分Hecke除子的原Artin坐标

[R172](results/R172-the-two-original-angular-moments-as-artin-symbols-of-one-partial-hecke-divisor.md)的两覆盖在固定study p有全几何积群，且原通常bad蕴涵所有适用kernel(j)部分Hecke除子的两个剩余Artin坐标为零。它们的第一层投影由全星mass零恒消失。必须证明这些实际部分除子在剩余坐标的供给；任意闭点的Chebotarev、整个点集的Zariski密度和任意除子的满群都没有给出该结论。


## 同一整数中的原零读数已经进入Smith关系

[R173](results/R173-a-common-integral-determinant-with-an-extra-smith-relation-from-the-original-marked-residue.md)给出真正共同非零det以及完整列关系；原B_d=0确实增加其整除，不能再仅视为各p无关的局部零块。全split基础整除与height都在同一leading量级，原bad额外量为O(X)。须控制基础整除后的真实剩余商或建立收益超过成本的共同标量，不能仅相减两个含未知常数的O界。


## 单个linear-height整数的严格常数

[R174](results/R174-a-single-linear-house-integer-for-the-two-original-first-digits.md)已把原首位读数同时放入单个真非零整数，窗口p的坏性确实增加其整除，loghouse从det的二次量级降为O(X)。坏素总贡献也为O(X)，因此还须严格优于CRT、真实cusp几何及有限Gaussian评价格的全部成本；不能仅据量级下降宣称目标成立。


R172补篇已同时支付残余群环阶数与真正p^a系数精度，两者不混用；原全主部坏性只接到已证first angle。扭曲Igusa基域不随a增p因子，所有几何积群和原框已付。仍须指定kernel(j)部分Hecke除子的真实分布，不能以全覆盖连通或全Jacobians的Artin满射取代。


R174全深补篇把同一integer读取推至任意p^a，且直接归一化A_i*无需全局除study-prime乘积。首位实际finite Gaussian pair全像虽满，逐pair保持读数的局部指数为p^(2e)，不能靠加形式degree省掉它；原cusp权汇总后条件更少，尚需联合该真实加权格与完整height获得严格不等式。


## 同一primitive切向量上的两个真实原测试

[R175](results/R175-both-original-mellin-derivatives-on-one-primitive-cm-tangent.md)将两个原M′放入同一个G137的普通族差导D137，完整族的两个固定测试呈交换分支的对角式。参考D(0)非零已证且为几乎所有p的单位，但两测试在weight-one base form上均为零，不能由D137非零或两个测试不同直接推一个评价非零。继续研究其同一真实切向量上的联合原值约束。


## 有理下降后的真正总预算

[R176](results/R176-rational-descent-of-the-original-marked-scalar-and-the-fractional-gaussian-cusp-coordinates.md)已去掉额外系数域norm的次数损失，并严格区分fractional Gaussian半径与D₀整数缩放；coset构造保两Gaussian place后给更小整数输入。明确native polynomial常数只占总height一部分，不能省掉共同SS mask的CRT坐标、原谐波目标的CRT坐标或真实cusp principal parts。继续在同一Z整数上比较所有成本与bad-prime收益。
