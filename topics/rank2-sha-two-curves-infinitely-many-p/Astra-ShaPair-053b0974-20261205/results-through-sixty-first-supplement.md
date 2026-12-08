# 新增结论目录

截至 R183 线性窗口与 R99 惰性全深补篇的完整目录见[前段](notes/results-through-R99-inert-20261207.md)，递归保留此前全部结论与证明链接。**主目标与后续整个通常 Sha 有限均未证明。**

### R183 补篇：固定精度线性窗口中的全部残余 Hecke 系统

[完整证明](results/R183-supplement-the-residual-hecke-systems-in-a-fixed-precision-linear-fourier-window.md)。在同一原 primitive Euler 条件与共同 SS 极界 M 下，固定精度 a 的 O_a(X) 窗口使每个简单系统或为原 rho_G，或为在 p 野分歧的绝不可约系统。后者不变量直线为 omega^(−h)、商为 omega^h，0≤h≤M−1，扭后在原 conductor 548 以 ordinary 权 p−2h 出现。Wiersema 的两种 inertia 方向逐项核算；固定小权、unramified weight one（含 scalar Frob）和 reducible 系统用固定有限 good Hecke 测试排除。保留实际 wild orientation，不引入不存在的 companion；尚未处理原广义特征空间或两个 marked 值。

### R184：在X₀(4)上的实际提升超奇异除子与一阶首位极界

[完整证明](results/R184-a-common-pole-divisor-on-the-modular-curve-of-level-four.md)。X₀(4)无内点椭圆稳定子，其实际E_{p−1}零除子在Z/p^a上由degree (p−1)/2的monic多项式给出。以该真实lift作共同CRT，degree仍O_N((a+1)X)，所有旧CM值恰1，而fine SS极阶精确B_p，无j线的三倍或a−1开销。实际两原weight-p族在首位可取B_p=1，所以R183残余谱只剩原系统及ordinary权p的wild unipotent系统；未据此排广义原分量或marked值。

### R185：原 Hecke 分量的完整识别与每个探针一次作用的截止

[完整分量证明](results/R185-the-full-original-hecke-component-in-a-polylogarithmically-enlarged-fourier-window.md)；[一次作用改进](results/R185-supplement-one-hecke-action-per-quadratic-probe.md)。在O_N((M+1)X log²X)真窗口，候选投影到原rho_G的整个广义分量严格为sD，包括2、137与p的全部系数。三固定二次域的short-product类域论给≤C log²p的真正unit探针。两个inert探针压掉非Gaussian cotangent轴，matched central探针借fixed determinant的二阶项迫最大理想平方零；两符号、p倍Frobenius及primitive tame depletion再恢复完整D。base proof的log⁴截止由一次作用补篇改善。原互补wild系统及其指定marked读数仍未排。

### R186：短共同窗口中的原分量全精度整识别

[完整证明](results/R186-the-integral-original-component-in-the-short-common-window.md)。以R184真实lift作SS管，M+a−1<p时，在O_N((a+M+1)X log²X)窗对Z/p^a的joint候选仍有F_m=sD。先T₃排所有普通极部；任意Hecke word视为一次总同源，使真E-lift极阶只增a−1。高权≡1 modφ(p^a)的原Gα,D二平面给B→R_a[t]/t²满射，B/p≤2及Nakayama迫整个B整同构。完整p-shell在同一relative pole line逐次真除p，保所有旧与marked数据。未给投影的Fourier整成本、未减少原指定affine denominator，也未消互补wild。

### R187：固定二次ray坐标的有界深度与两原仿射分母

[完整证明](results/R187-fixed-quadratic-ray-coordinates-of-bounded-depth-and-the-two-marked-affine-denominators.md)。母R1239使任固定正密研究ray留下任意接近原密度的子集，同一个C同时界固定Gaussian mismatch系数、两虚二次反不变ray格的probe指数、实二次反不变ray群全长；对所有p^a统一。原两affine tests均满足max(t_i(0),t_i(e_r))=max(0,b_p(S)−min(vM′_i,vΛ_r))≥a−C，故真正低于a−C的指定非零校准足以原非消失。尚未构造该节省。加法Z_p余格长≤C不代modp群环长有界；d=1时后者已可为p。

### R188：固定5、13星上的两原完整超奇异主部有界深检测

[完整证明](results/R188-bounded-depth-detection-of-the-two-original-supersingular-principal-parts-on-fixed-stars.md)。原G137/G73、R166共同h及R170真代表保全部物理标记。母R1239给同一正密研究子集和固定精度a，任primitive两行组合在至少(|SS|−O(1))/6个真实点有非零完整主部；5、13固定相反符号的两星在Ω(p)个不交组上同时检测两列，两个Smith指数≤a−1。完整jets阶≤a+1，高jet非零不代residue。原完整h(T₅D)、h(T₁₃D)总和均为零；原两个未作用Hecke的signed总和仍未解。

### R189：两原CM曲线上固定非挠点的局部对数深度与实际Kummer指数

[完整证明](results/R189-bounded-local-logarithmic-depth-for-fixed-points-on-the-square-cm-curves.md)。任有限组固定E137(K)、E219(K)非挠点，任ε>0有常数S，使任一split place的Néron log深≥S的坏素数上密度<ε；因而在预指定正密ray同时有界深。证明以Gaussian Frobenius两site矩阵、Ga×E的2Ad交数zero estimate、Gaussian Int格及同一最大minor的全素数范数完成，不用未证外部非消失。优化fixed d给高深坏素上密度O(√((1+logS)/S))；不据此让S随有限窗口任意增长。对原rational P_j与iP_j，两处通常local Kummer余格长度精确2(t_p−1)，在同一集合有界。未界R155余下height/derived-class因子，未证明原marked总和非零。

### R186 补篇：所有极阶和精度上的完整Frobenius张成与两个原标记

[完整证明](results/R186-supplement-both-original-markings-on-the-full-integral-frobenius-span.md)。不要求M+a−1<p，真原投影在每个Z/p^a仍为有限Σs_jV_p^jD；逐p次根把SS极阶缩至floor((P−1)/p)，所有实际good-Hecke关系、两sign与旧槽保留。canonical V以dual differential定义，无p除法。在固定full-old Gaussian ray，实际π同源逐一固定两行全部CM曲/旧标/diamond，故两原泛函共读s=Σs_j barπ^−j乘各M′。不控制V-degree，不将一般ray的点假作固定，不付wild或标记非消失。

### R190：实际超奇异 T₃ 全核的对数维数界

[完整证明](results/R190-a-logarithmic-bound-for-the-entire-supersingular-kernel-of-the-inert-hecke-operator.md)。在固定 fine level，整个 H⁰(SS,ω^p) 上的真实 ker T₃ 维数为 O_N(p/log p)，包括 wild 系统。以四维整 Hom 格经 p 次微分映到真实 residual weight；对偶同源给整 adjoint，短环计数与树球 Bessel 界付 char0 零空间，再用有界谱和所有满秩 minors 控 modp 秩损。相同界适用于真 simple-SS-pole weight-one 候选。未界 generalized 零空间；线性窗原 Euler prime columns 已同为 O(p/log p)，故此界尚非原行列式的严格节省，也不决定两个指定 CM 值。

### R178 补篇：原单尖点 Euler 行的完整 Hecke 转置与唯一自身移位块

[完整证明](results/R178-supplement-complete-hecke-transposes-of-the-two-original-euler-rows.md)。对真正 corrected h+v 的 primitive∞·diamond 高极支撑，所有好 T_n 的完整 Euler 输出精确为 a_n 倍原行，含 r|n 的 Euler 导数项；[u,G]由两原 CM 恒等式和完整 residue theorem 为零。几何不同 conductor 极点不因此给独立原 Euler 行。匹配 study t 的自身 V_t block 有真 (1−2α_tV_t+V_t²) 例外，其余块零；保 ordinary p-shell，不以 D 的一阶SS mask消 V_pD 的 p+1 阶极。一般多cusp mask 不在单轨道退秩断言内。

### R175 补篇：两条实际 CM 分支的同余序与原 period 理想

[完整证明](results/R175-supplement-the-cm-branch-congruence-order-and-the-original-marked-period-ideal.md)。实际两 normalized CM family 的好Hecke像为B={(x,y):x−y∈TΛ}，conductor=TΛ²，完整整q格由H+、W=(H−−H+)/T生成且与B完配。按原Ωp、d0、2δ相位规范，两marked元素为(M137,0)、(0,−M219)。故Λ-Fitt0(B/J)=M137M219/T，Λ-Fitt1=(M137/T,M219/T)，并有conductor余商的两精确因子；T-DVR的Smith指数是min(r1,r2)−1及max(r1,r2)。同余阶(T)不迫两原元素生成conductor，原非消失正是未付的first-Fitting特化。

### R178 Cartier 补篇：自身p移位的真实低窗口伴随

[完整证明](results/R178-supplement-the-first-digit-cartier-adjoint-of-the-shifted-primitive-cusp-row.md)。在full-old ray首位，真正SS消极的单cusp测试u有u♯=Cartier(u/Ha)，精确把cusp cap pl降到l；所有原CM charge同乘barπ⁻¹，Frobenius的点、frame与标量均保留。真实V_pD=D^p/Ha使Cartier(uV_pD)=u♯D。若p(degω−degL)+2g−2<0，借B¹短正合、Serre dual和RR，所有u♯恰满整个对应低窗仿射空间。该对应识别移位漏掉的实际SS residue，未证明其为零；原marked零仍可由此SS项取消所选低窗cusp读数。

### R178 整精度补篇：自身p移位的完整低窗伴随

[完整证明](results/R178-supplement-the-shifted-primitive-cusp-functional-to-bounded-integral-precision.md)。固定a、p>a+2、full-old ray上，以E^a消去真实SS极的primitive测试u有模p^a的整伴随u♯；负权dual-isogeny trace与1−(1−E/VpE)^a付SS整延拓，保规范T_p中的1/p。高cusp cap pl→l、原两CM charge同乘barπ⁻¹，且l=O_X(a+1)时RR/相对Cartier/Serre dual/Nakayama给整个对应低窗仿射满像。两低窗选择的差可检测固定Gaussian log，并在R187固定深ray得到至少一个非零自身p的SS correction；这个项仍可取消cusp读数，未付原M′非消失。

### 文献与原局部测试：四个CM因子同时含两条原曲线

[完整审计及局部计算](notes/castella-four-cm-constituents-at-the-two-original-central-zeros.md)。显式构造η₂，四实际因子为E30003、E1、E137、E219；双中心零未被Castella generic类或MC平方消掉。2处导子指数(2,4,5)，bare companions给零；直接展开principal-series积分和Atkin–Lehner矩阵，(g_new,V₂h_new,φ_new)非零且两原g测试同得非零局部因子。该局部修补未付两原Mellin周期的全局等式或非消失。另记录Calonge Fabregat及nasqret theta-jets的实际前件。

### 几何比较记录：固定广义Jacobian的Frobenius提升深度

[证明及范围](notes/the-lifting-depth-of-frobenius-on-the-original-generalized-jacobian.md)。R112固定J在O/p^h上的特殊纤维Frobenius提升唯一且恰存在于h≤v_p log_E(T)；扩张类2T的精确阻碍是[2barπ(1−π)]T。R189因此界定真实几何目标的深度。原两个marked首导同零尚未被证明迫使这个Frobenius再提升一层，未据此声称完成R116比较。

### R191：两原marked residue在同一整Fourier矩阵上的精确相对gcd

[完整证明](results/R191-the-exact-global-divided-congruence-ideal-for-the-two-original-marked-residues.md)。一个primitive源、每r一个二坐标列，固定ξ消测试共同零；共同非monic CRT mask在任意target p>3√s+7、p≡1mod4、(p/137)=1消SS至k_p=floor(4s/(p−1))位，所有其余p≤4s+1取1。全∞行最大子式ideal除同一pure physical/comparison饱和，恰为∏target∏𝔭|p 𝔭^{min(k_p,vM′137,vM′219)}，无需χ73(p)或full-old条件。Katz整权作用给一般净上界3slog s+O(s)，真实prime-power shell与truncated log付唯一cyclic方向，双ratio粘合及fixed J排所有非target。无residue版指数恰k_p，原双bad只是占满同一个cycle；未给统一有限行截止，尚须独立证明两ideal商的素因子并集无限。

### R175 全球边界补篇：两个原标记周期的真实三重积

[完整证明](results/R175-supplement-the-two-original-marked-periods-on-a-triple-product-boundary.md)。在同一split torus保两原CM嵌入、所有旧local operators及实际微分归一；Cai–Fan–Jiang Prop2.8/Th3.2给finite Shimizu preimage的全球Ichino和，精确等于b0⁻²d0(4δ)^m P137^(m)P219^(m)，两个Haar体积已付。ordinary trivial-Teich支上原bounded product是b0⁻²Ωp²d0(1+T)^ℓp(4δ)M137M219；其T²仍需两原M′的非零。m=8非零校准、arch因子2/(m+1)及dominant adjoint line-one非零均已证明；未由finite classical preimages推出一个analytic family，未由其他权分支非零替代原中心系数。

### R192：两个原首导的同一固定权二普通投影

[完整证明](results/R192-the-two-original-first-derivatives-on-one-fixed-ordinary-weight-two-form.md)。t=2473单侧quadratic ray使两列各只保一个原rank2 factor；w=4129再给同dominant的四rank0 reference。两变量实际toric periods保全部2/3/73/137 old operators、73^{s+2r}及p-unit轴；bilinear sharp把Waldspurger/Ichino作真正平方比较，逐地常数在固定face均非零。自足near-hol分解处理weight1 companion，Euler式保重复minor根。设u=s+2r=0，两原M′各自零等价于同L0 e_ord作用h_A D/h_B D为零，D是原Gaussian log ratio theta输入；投影不求导。多det/cusp Sturm只给U_p极限，D为nonclassical generalized Hecke向量，未将有限经典输出误当有限输入。八个Tunnell参考的独立exact证书附脚本；水平非消失仍开放。

### R193：同一Fourier格中的两原普通首导与两原辅助角

[完整证明](results/R193-the-two-actual-angles-and-the-ordinary-derivatives-in-one-fourier-lattice.md)。真正Q²两步同源保每个旧标与dual微分，直接读R168/R180两原star而无需full-old Q。只加CV、CGΣ两列；所有非Q Fourier频率的DFT给两纯格不变和真实mixed商O/p^k⊕O/p^a。两个原charge后的像精确为〈B/p^k,J/p^a〉，其长由两列与真实B1J2−B2J1的2×2 Smith给出。普通与角条件不得独立累加。p61/Q74177实物例在同一框架给两原B=(49,34)、物理角(30i,0)及两个d0单位，实际mixed minor为unit；完整可重算证书已独跑。仅排普遍成比例关系，无无限素数结论。

### R192 补篇：固定权二投影的逐精度有限公式

[完整证明](results/R192-supplement-the-finite-precision-tail-of-the-fixed-ordinary-weight-two-projections.md)。D_[a]为经典weight1 theta，固定tame、p层≤p^{2a+2}且p-central平凡，在各原multiplicative det-cusp图与D模p^a相同。真实U双陪集逐层降，2a+1步至K0(p)；固定tame covector配三次R_p(U)杀p-new及目标nonordinary root，DR2.19付原Petersson的精确归一。每图至多4B0个原输入系数、index≤B0p^{2a+4}，无随p变的Sturm输出或未知p单位。未求原M′与该row的积分比较标量，亦未证明任一row非零。有限Euler-prime分解的每项真trilinear为零，变层无限和不可逐项投影。

### R194：真实Q²辅助星上的原广义Jacobian与环面修正

[完整证明](results/R194-the-original-generalized-jacobian-on-the-two-step-auxiliary-star.md)。原扩张类2T逐分支的Frobenius障碍拉回全等，centered角权在char0已消；固定v的诱导像与各目标tautological divisor section之间的真差则为c^{Q²}/L_b(P)。唯一归一L_b给固定Miller比h在完整cyclic Q²核上的乘积，全部原j权恰分成两水平轴上的两个norm商；固定旧同源的norm常数明确保留。往返在整个J仍是[Q²]。这些实物恒等式没有识别原weight1 theta角和，未由全部star消失推出额外Frobenius提升。bare diamond检查只限P/T与frame固定的无旧系数构造。

### R192 第二补篇：两原普通投影的本原字符域迹

[完整证明](results/R192-supplement-the-primitive-character-traces-of-the-two-original-projections.md)。同固定ℓ、α与两个原h构造逐层整measure，精确U归一给pushforward及质量0；原C_i就是first moment。每层增量是Tr(Ξ_i,b/(ζ_b⁻¹−1))，不是unweighted trace；后者也有独立精确公式。原primitive周期为单一真正old translate的Haar integral乘Bβ^{2b+1}，相邻项被新向量conductor平均杀；全tame局部比在所有p幂层均p-unit。控制指定weighted trace的跨p非零仍为原开放问题。

### R194 补篇：原137 Gauss单位的真实marked norm和全Hecke分配

[完整证明](results/R194-supplement-the-original-gauss-unit-in-the-marked-two-isogeny-norm.md)。保原χ137，U_I(P,T)=L_I(P−T)/L_I(P+T)且h^χ的实际kernel norm恰U_target/U_source^degree；同一个v在old translates上的torus修正明确。Q处普通两步星全退化为[Q]，排固定有限碰撞后centered norm为局部n幂。完整远端r-star给∏U_C=U^rU([r]P,[r]T)^χ(r)，每个偶齐次k≥2有Eisenstein值1+χ(r)r^{k−1}，故不能经交换的old算子投至原CMΠ；整片residual版本保同一Hecke格条件。未识原U_ar非线性参考速度。

### R195：原两条divided graph周期的全局adjoint扩张

[完整证明](results/R195-a-global-adjoint-extension-from-the-original-divided-graph-periods.md)。真Φ/barΦ的整cycle lifts给原dot/m单位。Jacobian m²层pull/push与实际CM整格extension的Baer差构成被m杀的全球End(V)自扩张；无需假定q i为0或单位。ℓ处除以m的monodromy给primitive rank1 tame矩阵；旧坏处unram，研究p有限平坦，anti diagonal恰唯一真实ℓ-ray log的单位倍。保原η后与固定P的真正CM一轴Kummer相杯在局部H²非零。原conductor-one mother尚未由该扩张识别，无无限p通常Sha结论。

### R195 补篇：两种实际 divided monodromy 类与完整 relaxed adjoint Selmer

[完整证明](results/R195-supplement-the-two-divided-monodromy-classes-and-the-relaxed-adjoint-selmer-group.md)。固定原 Π 的 DFG adjoint Selmer 在统一有限研究素例外外为零；原两个真实 graph 类在一枚 ℓ 处给所有 relaxed ramification，完整群及每个有限深度分别为 (O/p^{v_p(ℓ+1)})² 与 (O/p^{min(b,v_p(ℓ+1))})²。逐个除原反对角单位后，(C₊+C₋)/2 恰为原 anti ℓ-ray character 乘 J，差落在 off-diagonal CM 部分。对原 E137 usual single-axis x，两个全球 cup 各自的精确阶都等于 λℓ(x) 的阶；Poitou–Tate 的全局 kernel 经 CM scalar/Chebotarev 自足消去。保 good-reduction short extension 的实际格条件，未由 adjoint 非零推出原 mother/c_p 非零。

### R128 补篇：原标量在29的第三位

[完整校准](results/R128-supplement-the-third-digit-of-the-original-scalar-at-29.md)。原Q585337、ξ=-1，unchanged R108 Brandt与独立Miller/quartic给c29=18292=1/4 mod29³；Z^24精确29³阶。固定29所有比较前件归私R361/363/365/R390，未套含未知large-prime门槛的抽象声明。完整原生checker由author/root/global各执行通过；这是已知成功素数29的一个新数字，不供应无限p。

### R130 补篇：实际积分 Hom 的系数迹与原单CM点

[完整证明](results/R130-supplement-the-coefficient-trace-of-the-integral-division-homomorphism.md)。在真实饱和Hom上，外系数eigenvector迹是Φ′p(h)，并与R130本原两Gaussian残值逐一比较；实际P始终有普通primitive，trace-zero primitive的精确norm误差仍保原未知。非零trace高度至少p²倍固定正下界，原点在ell的p-primary reduction恒零。Pan已刊第一cover模型与实际descent另证选定CM分量上的Hom为零；不据此识别不同分量常数。R130单点主比较、R64抽象norm身份均明确归先，无无限p通常Sha结论。

### R195 第二补篇：完整CM族上的整Hecke迹与精确当地差

[完整证明](results/R195-second-supplement-the-ordinary-hecke-trace-on-the-full-cm-packet.md)。普通CM good-Hecke image为Λ[C_m]，division image去trivial支；Frobenius双性给整group-ring等式π(D_A)=mB。已刊Maksoud旧branch公式与精确weight2控制给非trivial CM伴随Greenberg群至少一位，且该位在off-diagonal。当地unram D与char0传播条件恰差同一位；无由此推出sν=0或原usual母类NV。另给有限平坦complete-intersection模型取等号，说明更强结论需新算术输入。root/global/author全文与原文核对。

### R130 第二补篇：物理极化Fourier分子与两原sign

[完整证明](results/R130-second-supplement-the-polarized-fourier-numerator-of-the-division-morphism.md)。实际D(x)/Δ(x)整且首残值为完整old类型上两Gaussian descended arms的配对；global crossed endomorphism r h^a W r†恒零使两个实际sign contraction相等。topological cell复形给ker N=(h−1)V，未把全部Tate模错误称free。原unaveraged toric sum、Hom norm、area与compact local factor共给D/(c_old ℓ)；相对R59的几何比例为D/ℓ²，其余真正period/L因子仍保留。此结果不证明任何sν或原c_p的非零。

### R128 补篇：原共同标量在233的第二位

[完整证明](results/R128-supplement-the-second-digit-of-the-original-common-scalar-at-233.md)及[完整checker](scripts/the-second-digit-of-the-original-scalar-at-233.mjs)：Q8686241=160·233²+1，原符号−1，69489920个完整四平方非轴代表给angular log41288；独立Miller/quartic同Z6693937，Z^160精确233²阶，原B^160=(Z^160)^13572。私R390已付固定233²的真实graph/old/local全部前件；故唯一原finite-level c_(233,2)=40717=1/4 mod54289，兼容旧175 mod233。只增加一个已知成功p的精度；未扩成任意p标量恒等式。author native，root/global各完整V8独核。

### R195 第三补篇：原Frobenius坐标与所有classical strict adjoint群

[完整证明](results/R195-third-supplement-the-classical-strict-adjoint-localization.md)。真实moving Gr群λ-tors在原residual系数下恰R195 C_off线，p处短晶体检验保τ137(p)两号。其ell严格子群非零⇔原Fr_Kell坐标零；坐标非零时整个Gr群精确一位。任一z额外长度迫所有z的strict群非零；尚未确定实际哪支。sharp trace模型已归第二补篇，不再报新。

### R130 第三补篇：同一实际Hom的两GZ测试与原点相对指数

[完整证明](results/R130-third-supplement-two-gross-zagier-tests-of-the-same-integral-homomorphism.md)。真实η^cβ0角色及137 Weyl/311邻星把同一r的第二toric点送到固定rank1 E311(K)，系数B_j/(ζ^j−1)为真正整数k_j。保持同一Hermitian腿，两完整GZ消共同polarization、volume和moving adjoint；原R59负variety及[i]整Betti互换给v_p N(P/y)=v_𝔓(k_j)+v_𝔓c(k_j)。这消去此前未定period因子，保原实际点；未计算k_j首位或证明交集无穷。root/global全文独核，root另跑unchanged R57 rankOneCertificate(311)通过。

### R195 第四补篇：原几何极化与ordinary同余因子的整可除性

[完整证明](results/R195-fourth-supplement-the-ordinary-annihilator-on-the-polarized-division-hom.md)。在原J′上构造实际integral good-Hecke算子；完整old投影、ordinary control与双Gaussian saturated Hom保各本体。Poincaré codifferent、Cartan–Leray非Eis精确列及Pan同惯性两parity，在真实Raynaud abelian quotient给D_j/(ζ^j−1)|B₂(ζ^j)。原Baer Frob²差商识sν，故ordinary同余额外λ位⇔classical strict非零⇔两sν零；非零支精确vB₂=1、Gr长1及vD=2。未证明某ℓ属于何支，也未称辅助adjoint为原通常Sha。

### R130 第四补篇：原single-star及真实calibration单位

[完整证明](results/R130-fourth-supplement-the-single-inert-star-and-the-actual-calibration-unit.md)。在固定E311/E42607于ell活动的明确前件下，双rank0 augmentation的整BSD/period使同一真实definite β星全Norm p价2；augmentation0迫两个Gaussian一阶读数皆unit。既有R126 Cayley节点机制归先；完整old trace、两符号真实toric quotient及full 2-d残余Schur比较先于CM投影，互补真rank0槽整零，于是原k_j在两位皆unit。与第三补篇合得P与R59 y总指数相等。共同首位和无穷成功p均未证明。

### R130 第五补篇：两种study分裂型上的同一无穷测试族

[完整证明](results/R130-fifth-supplement-the-common-large-factor-packet-at-both-study-splittings.md)。既有R57 large-factor族可加全old模数与E311活动，仍有≳X/logX个ell及无界p>X^.667；R53的实际惯study系数格、usual Kummer与CM分轴使同Hom/calibration比较延至惰性研究p。原a±和k每位unit，P/y总指数零，两总指数皆2d<p−1；惰性唯一位给d(P)=d(y)，而d=0恰原通常Sha[p]=0。未证明任何新d=0，也不宣每种分裂型各自无穷。root/global全文及R53/R57 primary scope独核。

### R130 第六补篇：moving division Hom的真实反射与逐位指数

[完整证明](results/R130-sixth-supplement-the-reflection-of-the-moving-division-hom.md)。同一实际single-lift P的共轭通过完整det组件、137 Weyl、dyadic全toric线及ell uniformizer送回同一Hom格，全部反向操作整且old p-unit；degree-zero修正保原evaluation。故cP=eP、e在每个p位皆unit，P两split指数相等。与第五补篇的总指数及R59真y phase合得每个λ上dλ(P)=dλ(y)=d，进而每个真实Hecke位的first digit非零恰原usually Sha[p]=0。未评出共同d。root/global全文独核，2处重数一准确引用R108的Tunnell–Saito输入。

### R126 补篇：惰性研究p的一枚第二Frobenius

[完整证明](results/R126-supplement-a-single-second-frobenius-at-inert-study-primes.md)。保原two-star系数及R126 finite/singular identity。在R130实际共同包上，d=0的strict D与relaxed reference各为Fp²线，semilinear conjugation使每块Fr²读数为t+a t^p（Fp秩1）；两不同Fp不可约块独立，条件相对density恰(1−1/p)²。d>0原mother零，完整old progression所有第二系数零。未产生非零第一mother；不是无限成功p结论。root精确重建author blob并全文核，旧split cases一处排版修复。

- [R195 fifth supplement: the exact supersingular square sum for the finite quartic Flach coordinate](results/R195-fifth-supplement-the-supersingular-square-sum-for-the-quartic-flach-class.md). The two actual adjoint maps vanish exactly when the full Frobenius-plus square sum vanishes. Both vectors are nonzero; no self-pairing nonvanishing or original-mother identification is asserted.

- [R63 supplement: the canonical Flach norm root and the specified original genus class](results/R63-supplement-the-canonical-flach-norm-root-and-original-genus-class.md). The common one-dimensional coinvariant class group and its actual Heisenberg extension are explicit, and the two specified Poincaré classes have coordinates exactly twice the original bivector evaluation. Their nonvanishing remains open.

- [R195 sixth supplement: the ramification of the single signed level-raised system](results/R195-sixth-supplement-the-ramification-of-the-single-signed-level-raised-system.md). The actual full localized Hecke ring is $\mathbf Z_p\times_{\mathbf F_p}R$ with $R$ a single totally ramified DVR. Its ramification degree is one exactly when the original adjoint square sum is nonzero; no supply of that degree-one case is asserted.

- [R195 seventh supplement: a fixed study-prime trace for the supersingular square sum](results/R195-seventh-supplement-a-fixed-study-prime-trace-for-the-supersingular-square-sum.md). A fine modular level and the fixed elliptic Kummer cover isolate precisely the full supersingular set when $p^2>4\ell$. The actual square sum is an integral alternating trace quotient of valuation three, read modulo $p^4$. Outside that window a complete ordinary fibre can contribute nontrivially. The fixed-$p$ trace does not supply a prime in the required short interval or identify the original Kummer mother.

- [R63 second supplement: simultaneous nontorsion in the actual mixed-conductor subfields](results/R63-second-supplement-simultaneous-nontorsion-in-mixed-conductor-subfields.md). On the unbounded common large-factor packet, one second Frobenius gives $|S_d|\ge p-1-b_d$ on each curve and $|S_{137}\cap S_{219}|\gg\log X$. The prescribed actual diagonal traces are nontorsion, their two CM $L$-factors are nonzero, and each negative auxiliary usual primary group vanishes. The positive auxiliary residual Sha has dimension exactly that of the original curve. These are simultaneous auxiliary nonvanishing results; the original dimension is undetermined.

- [R63 third supplement: a uniform bound on missing mixed orbits at every auxiliary depth](results/R63-third-supplement-uniformly-bounded-missing-mixed-orbits-at-arbitrary-auxiliary-depth.md). For each fixed actual $(p,s)$ and every $a$, one allowed $\ell$ with $v_p(\ell+1)=a$ leaves at most $b_{137}+b_{219}$ missing mixed rational character orbits on the two actual stars. This supplies arbitrarily many complete primitive levels of simultaneous analytic nonvanishing. Since the other conductor still has order $p$, the actual cyclic derivative on each primitive level has exponent at most $p$ at the indicated precision; no additional original $c_p$ digits or higher-level Selmer identification are claimed.

- [R195 eighth supplement: both actual division coordinates on the semistable correspondence](results/R195-eighth-supplement-the-two-division-coordinates-on-the-semistable-hecke-correspondence.md). On the true level-$M\ell$ curve, the translation followed by Atkin–Lehner and Frobenius has exactly the prescribed supersingular fixed nodes. Special and generic alternating traces are respectively $p^2N_t$ and $(1+\ell)p^2N_t$. The square sum is therefore read for every allowed $\ell$, at precision $p^3$ or $p^4$ respectively. The representation varies with $\ell$, through the actual node gluings, so this removes an ordinary-locus issue without supplying horizontal nonvanishing.

- [R57 supplement: two small auxiliary primes and four separate mixed moments](results/R57-supplement-two-small-auxiliary-primes-and-four-separate-mixed-moments.md). A positive proportion of the original full packet can be placed into growing groups of small primes sharing one $p$, with $p\le X^{1-\epsilon}$. Every distinct pair has the four stated individual mixed means and actual double-star height $o(p^2)$. The proof retains all original fixed-point conditions and old factors. The positive and negative means may occupy different rational character orbits, and the actual double-star has not thereby been proved nontorsion.

- [R195 ninth supplement: the horizontal branch divisor and its Miller reading](results/R195-ninth-supplement-the-horizontal-branch-divisor-and-its-miller-reading.md). The complete branch-value cycle of the true sum of the two modular parametrizations specializes to twice the supersingular image plus the exact fixed old cycle. Its actual differential-ratio norm has the stated Hasse-invariant leading unit, and Miller evaluation reads eight times the original square sum. These identities keep cusp and ramification multiplicities. The branch divisor varies with the auxiliary prime and supplies no nonvanishing estimate or original-primary comparison.

- [R57 second supplement: the true diagonal and signed remainder of the joint moment](results/R57-second-supplement-the-true-diagonal-and-signed-remainder-of-the-joint-moment.md). The actual joint angular condition gives a positive diagonal of order $\log(s\ell)$, with the fixed Hecke $L$-value and all old Euler factors retained. On a thick annulus, equal-label non-diagonal terms already have total absolute mass at least a constant times $s\ell/p^2$. Thus a termwise absolute estimate cannot supply a smaller error; signed cancellation or a different arithmetic input is required for simultaneous positive and negative nonvanishing.

The two-small-prime R57 supplement now retains a positive proportion in groups of size $\gg H_p/\log H_p$, $H_p=(X+1)/p$. At least half the consecutive cofactor gaps in each retained group are $O(\log X)$. This strengthens the actual marked prime supply, without adding a cross-localization or common-orbit nonvanishing claim.

The ninth R195 supplement now uses a fixed degree-$2p$ Miller coordinate $g_b$ on the norm-one torus. Its exponent is the short cofactor $(\ell+1)/p$, and its signed branch-cycle reading remains exactly $8\sum u_s^2$. The old cycle is subtracted before evaluation; the moving branch divisor remains an unresolved arithmetic input.

- [R57 third supplement: arbitrarily large actual zero-cross-localization packets](results/R57-third-supplement-arbitrarily-large-zero-cross-localization-packets.md). For the fixed rank-zero curve $E_1$, intrinsic one-prime transverse Selmer lines have symmetric vanishing of their mutual finite localizations. At every sufficiently large fixed study prime, actual marked auxiliary sets of any cardinality can be chosen with every such localization zero; their modified Selmer group has exactly that cardinality as its dimension. The next-prime relative density is $p^{-N}(1-1/p)^7$. These sets have no common size bound and do not settle the small-prime packet.

- [R57 fourth supplement: actual cross-localizations as norm-one residues](results/R57-fourth-supplement-the-actual-cross-localizations-as-norm-one-residues.md). On the full $p$-division field of the fixed rank-zero companion, an explicitly specified finite virtual-unit/local-Kummer system gives norm-one classes whose short residue powers are precisely the inverse Weil readings of the finite localizations. This works for both splitting types. All representatives of nontrivial supported products satisfy the exact Cartan height lower bounds. A nonzero pair in the marked small packet and an original-scalar comparison remain open.

- [R195 tenth supplement: a fixed Ribet section and horizontal Gaussian division norms](results/R195-tenth-supplement-a-fixed-ribet-section-and-horizontal-gaussian-division-norms.md). The exact whole norm-one relation removes the complete cusp correction, including its 2-primary part. One fixed CM torsion mark makes the actual horizontal numerator and old denominator separately invertible in a fixed number field. Weil reciprocity expresses its value through the four stated division norms of the actual branch-divisor function. The cycle and function remain variable; this provides no original-primary nonvanishing or identification with the two prescribed Poincaré ideals.

- [R57 fifth supplement: the divided point on the rank-one Gaussian companion](results/R57-fifth-supplement-the-divided-point-on-the-rank-one-gaussian-companion.md). Two fixed rank-zero companions permit a true split modular construction. The saturated elliptic Hom lattice is identified integrally by its first Fourier coefficient, and the actual norm/evaluation telescoping gives a point congruence whose first cyclotomic digit is nonzero at every study place. All old transports, both Gaussian projections and the necessary full-level repositioning are retained. A second small prime supplies a non-torsion moving point on the original negative companion. The changed positive factor and the unbounded prime-to-$p$ clearing remain explicit; no original-primary conclusion is asserted.

- [R57 sixth supplement: two polarized toric height comparisons on the same elliptic line](results/R57-sixth-supplement-two-polarized-toric-height-comparisons-on-the-same-elliptic-line.md). The original and split modular positive factors enter two actual polarized comparisons sharing the same negative elliptic line. The full field norm of the point ratio divided by the original single-prime calibration has valuation exactly the difference of the two actual rank-zero mixed augmentation Sha lengths. The proof retains the moving Euler factors at 5, both local Tamagawa contributions and the correct squared periods. It assumes both stated nonalignments and makes no separate Gaussian-place equality or claim of an original successful prime.

- [R57 seventh supplement: the integral two-variable point lattice](results/R57-seventh-supplement-the-integral-two-variable-point-lattice.md). For an actual common Chebotarev choice of the second auxiliary prime, the fixed modular donor generates the complete saturated intersection of the two elliptic norm kernels over the integral two-variable order. The original fixed compact point has one integral coordinate in that same lattice; every mixed point ratio is its specialization, and the actual reduction row fixes its first possible degree. R62 already supplies the two-prime primary-order formula; the new common coordinate identifies all its nonzero-slope indices at once. The second prime has no common small bound, and the augmentation value remains undetermined. R64's already-proved full-depth finiteness bridge is retained without repetition.

- [R57 eighth supplement: two full tame endpoints and the original mixed Kummer class](results/R57-eighth-supplement-two-full-tame-endpoints-and-the-original-mixed-kummer-class.md). At every finite common depth, actual choices of both auxiliary primes make the fixed donor generate the complete two-variable norm-kernel lattice. The additive order of the augmentation of the original integral coordinate equals the additive order of R64's actual mixed Kummer class, including its usual local conditions and real phase. Same-pair descent to smaller quotient groups is proved integrally. There is no size bound and no assertion that a coordinate belonging to a different auxiliary pair is compatible or nonzero.

- [R57 ninth supplement: primitive orders on every mixed character](results/R57-ninth-supplement-the-primitive-orders-on-every-mixed-character.md). For possibly unequal exact local character orders, the true primitive trace kernel, its integral self-duality, Fourier denominator and both ramified component groups give the complete arithmetic length formula. The fixed donor has zero primary group on both primitive auxiliary factors; at every active original compact character the original positive auxiliary length is the full field norm valuation of the same integral F. All study-prime splitting types are covered. The conclusion is about these specified auxiliary varieties and gives no nonzero original augmentation.

- [R57 tenth supplement: the mixed tame Katz coefficient and the original point tests](results/R57-tenth-supplement-the-mixed-tame-katz-coefficient-and-the-original-point-tests.md). An integral full-ray Katz construction at split study primes, with all actual Euler factors and the two axes retained, identifies the original double augmentation ideal with the Hermitian product of the actual point coordinate. The fixed donor's quotient is a unit in the entire nonsemisimple order. Strengthened actual packages connect each Gaussian augmentation order to the already registered R83 scalar; R89 gives the exact truncated finite original primary length for the mixed moment at split p. This is an arithmetic comparison and does not supply a successful original study prime.

- [R57 eleventh supplement: a fixed rational function for the original two tame primes](results/R57-eleventh-supplement-the-fixed-rational-function-for-the-original-two-tame-primes.md). A literal rational function in Q(x²), fixed independently of the study and auxiliary primes, gives the entire finite interpolation element by a complete punctured two-prime torsion sum. The proof retains the Gaussian factor four, the ideal-character inversion and all imprimitive axes. Disjoint division loci give integrality at every sufficiently large good study prime, including supersingular primes; the mixed coefficient is rational modulo p^a and measures the Hermitian original point ideal. Its required nonzero value is not supplied.

- [R57 twelfth supplement: both original tame moments on the same Robert function](results/R57-twelfth-supplement-both-original-tame-moments-on-the-same-robert-function.md). The exact two original mixed coefficients are the two integral quadratic projections of one genuine weighted evaluation of R160's fixed Robert function. All old Euler factors, the nonreal conductor phase, the differential scaling and the semilocal deck action are retained. On a simultaneous basis packet at a split study prime its truncated valuation is the smaller of the two usual original primary lengths, truncated at the chosen depth. Its existential comparison with the old wild test does not identify their finite readings or provide horizontal nonvanishing.

- [R57 thirteenth supplement: high critical values of the original tame moments](results/R57-thirteenth-supplement-high-critical-values-for-the-original-tame-moments.md), with a [linear critical-weight window](results/R57-thirteenth-supplement-a-linear-critical-weight-window.md). Both study-prime types admit exact congruences through every digit, including the supersingular period factor and the common Robert-function deck action. An elementary trace on the connected study-prime kernel reduces precision p^a to Taylor order a(p^f−1); a strict Lubin–Tate coordinate requires at most a actual critical weights. The integer Newton sums, factorial cancellation and integrality after grouping are explicit. These are computations of the same original readings, with no horizontal nonvanishing conclusion.

- [R57 fourteenth supplement: the usual ground Fitting ideal on the original angles](results/R57-fourteenth-supplement-the-usual-ground-fitting-ideal-on-the-original-angles.md). **Proved, intermediate progress.** At split study primes every genuine anticyclotomic tame element lies in the Fitting ideal of the original usual ground Selmer dual. The imprimitive correction is handled by an integral norm expansion, giving the full original primary-length lower bound on arbitrary pairs and equality on the previously constructed basis packets. At either study-prime type a nonzero first mixed digit forces the original whole primary group to vanish, using the actual integral real augmentation and the registered two-strict injection. No horizontal nonvanishing is obtained.

- [R57 fifteenth supplement: the original inert moment and the twisted elliptic-unit derivative](results/R57-fifteenth-supplement-the-original-inert-moment-and-the-twisted-elliptic-unit-derivative.md). **Proved, intermediate progress.** Twist the integral elliptic-unit system on the full p-ray tower, then retain its cyclotomic direction at all tame levels. The true regular Betti identity coordinate gives p exp* of its original derived class as the actual positive mixed coefficient times a unit. Four usual ground Selmer directions force that class to vanish by three strict conditions and one further finite-singular test. Unconditional usual p-parity yields original whole-primary finiteness from any nonzero finite-depth original mixed moment at an inert study prime. The finite-primary bound uses its exponent. No successful study prime is produced.

### R57 第十六补篇：共同 genus 两符号的短 rank-one admissible 素数

[完整证明](results/R57-sixteenth-supplement-joint-short-rank-one-admissible-primes.md)。共同 $K_0$、genus character 与原 dyadic 模型直接归先 c9c9d1e4 R17。固定 $1/3<a<1/2$，除 $o(X^a/\log X)$ 个普通研究 $p\in(X^a,2X^a]$ 外，两符号各有 $\gg X/(p\log X)$ 个 $q\in(X,2X]$，满足 $p\parallel\#E_1(\mathbf F_q)$、$q\ne\pm1\bmod p$，分别检测一条原曲线的固定有理点空间。Huxley BV、三个 norm-$p^2$ 格与四生成元高度删除给完整证明。仍容许同一 sign 的所有局部映射共核，未给原全局 genus period 或 usual-primary 非消失。

### R195 第十一补篇：split level32 的真实 signed 新分支必为偶分歧

[完整证明](results/R195-eleventh-supplement-even-ramification-in-the-split-level-thirty-two-packet.md)。对 R57第十六的每个 q，重新核 level32 下 full Hecke 的 Gorenstein 与 old root 深度1，得 $T=\mathbf Z_p\times_{\mathbf F_p}\mathcal O_L$，$L/\mathbf Q_p$ 唯一全分歧。实际 $\chi_{-4}$ 内扭保 q-new 正符号而非恒等，故次数偶、余切纯负，split good Hecke 差在最大理想平方。完整2处 lift 刚性另证；原 genus 周期随扭改变 character，未推出原非消失。

### R57 第十七补篇：两原完整角函数的整留数读数、形式解与代数独立

[完整证明](results/R57-seventeenth-supplement-residues-and-formal-primitives-of-the-two-original-functions.md)。真实 $g_+,\sigma g_+$ 的两个原留数行给 $M\delta_{ij}$；扩到真实辅助division点的兼容权消全部指定rational dilation coboundary。原完整双角函数的读数为 $M\delta_{ij}n_sn_\ell\bmod p^a$，精确aux深度时张成split rank2。原未平移两源另有整ordinary formal差分解；用有限轨道/ML构造并用不变多项式、Hasse偏导和极点树证明两个解在特征0及modp对几何函数域代数独立。没有把极点泛函、形式解或函数类非零认作指定 $V_j(O)$ 非零。


### R57 第十八补篇：两个固定 genus ray 的大素因子

[完整证明](results/R57-eighteenth-supplement-large-factors-in-the-two-fixed-genus-rays.md)。对 $1/2<\theta<1-e^{-1/4}/2$，两种符号分别有正比例 $q\asymp X$，附 $p>X^\theta$、精确一次 $p$-整除和真实 rank-one 条件；固定射线的 log mass 分割使用 Huxley BV 与 Hinz–Lodemann BT，全部高素数幂和大 inert ideal 都为 $o(X)$。排除大小 $X^\delta$ 的所有非零 rational MW 核向量，$4\delta<2\theta-1$。通过任意对数精度的异常集界与 Gaussian 格计数，同一 p 保留两种较长 sign 供给。该短范围的 signed Hecke 全局系数域次数至少4；Sturm 比较包括 ordinary $a_p$ 同余。短符号分别计数，不声称共 p；未证原周期非零。


### R57 第十九补篇：原双角在超奇异循环商上的读数

[完整证明](results/R57-nineteenth-supplement-original-two-angle-readings-on-supersingular-cyclic-quotients.md)。完整旧 Robert 除子逐个推过真实 $s,\ell$ 循环线商，centered 角权的零边缘给 char0 原 $V_j(O)=\sum J_sJ_\ell G_j$。惰性研究 p 时，保留残数公式的 $1+p$、R102 真源原函数与 $c_d=-d^{(p+1)/2}C_n$，以及 trace 除 $s\ell$ 的目标微分归一，得 $V_j(O)=(c_ds\ell\sum J_sJ_\ell B_j)^p$。各目标旧标、Weil pairing 组件和两行不同有限权不变。规范源原函数与单 cyclic norm 直接归先；未加权零迹不供所需 weighted sum 非零。

### R57 第二十补篇：原 signed genus 有限深非零与通常 Selmer 余秩

[完整证明](results/R57-twentieth-supplement-signed-genus-periods-and-usual-selmer-coranks.md)。对普通 p、真实严格正辅助支持 S、原 dyadic/完整旧标及 actual E1-Hecke 函数 $\phi\bmod p^a$，原属周期 $\lambda_S\ne0$ 蕴含两 usual rational Selmer corank 分别不超过 $|S_+|,|S_-|$。图梯度/monodromy、全深 CH 矩阵单位、唯一 unramified lift、实际 polar 商、原 conductor-one CM 类的 singular 读数、usual finite-flat 及 primitive Selmer 核与 Chebotarev 全部入证。因两秩各2，至少两正两负；2+2同时给两完整primary有限，支持≤6时至少一条有限。两strict supports的实际周期必在同余深为零；无任意S/depth水平提升或原非消失声明。

第二十同篇的“elementary divisors”节进一步证明 $\lambda_S$ 湮灭原精度的 strict $\mathrm{Sel}_{p^a}$，从而阶大于 $p^v$ 的循环因子至多 $|S_\delta|$ 个，$v=v_p\lambda_S<a$。由 MW 的 $R^2$ 直和及有限 Cassels 成对因子，支持数2或3时完整 usual primary 指数不超过 $p^v$；单位周期使该 whole-primary 为0。非primitive输入除共同因子后的精度逐项恢复。这是 exponent 界；未付原非零或无穷量词。


### R57 第二十一补篇：两原双角截面存活与固定第一角的真实内和

[完整证明](results/R57-twenty-first-supplement-the-two-angular-sections-and-the-fixed-first-cartan-readings.md)。旧权由R160在同一物理网格逐点恢复，137/219的首个Tate系数分别在3与1；实际各角加性DFT在合法determinant cusps存活，得到单角及完整双角权一截面modp线性独立。固定原旧标和原第一角后，充分大第二辅助素数的真实循环商命中全SS marked组件，Hasse/valence界给内和至少p−2个射影方向。二次商微分、旧Weil组件及首角均保持；指定外角收缩在原CM点的非零仍未证明。


### R57 第二十二补篇：同一四星分支的实际四元数周期定标

[完整证明](results/R57-twenty-second-supplement-the-actual-four-prime-quaternionic-period-normalization.md)。对两研究素数型，保持原χ₀、旧dyadic向量和四个实际局部匹配角色，在同一新B/Π中构造Gaussian辅助split r高导子单位周期。真实非回退CM路径、有限p′Fourier和逐层trace保证原始测试导子；global normalizer保两共轭估值。Finis2006已刊Th1.1及CST2014(2-1)逐处比较给原四次值v(L_M/Ω_E²)=4/φ(p^a)+2v(R_k)，其中R_k是原属标代表和。四q的β=(q−1)/q、辅助r的β=r^(2−n)/(r−1)²、旧odd β=1、dyadic比1/3及全局测度全部写明。未证明原R_k单位或非零；仍须原无限量词及弱q通常比较。


### R57 第二十三补篇：四星族在固定Gaussian最优顶点的单位

[完整证明](results/R57-twenty-third-supplement-a-unit-at-the-optimal-gaussian-cm-point-on-four-prime-packets.md)。对每个足够大两类型p和任意a，逐次Chebotarev选择四双inert q，保持六原点测试并令E1 relaxed/transverse矩阵为两可逆互读块。真实primitive A的全usual Selmer零、四q各一次Tam、实际系数格/period/双tors和BT/BF已刊定理给全primitive轨估值4；Finis逐项下界逼各值恰4/φ(p^a)。同一新B的固定Gaussian最优类值与共轭均单位；全四角积分去面商在A0是单位，因而同S不同非平凡p次阶也满足各1/φ(m_i)之和。没有原k属标单位、没有无穷原成功p声明。


### R57 第二十五补篇：弱惰性辅助素数的原通常全深互反

[完整证明](results/R57-twenty-fifth-supplement-signed-reciprocity-at-the-weak-inert-primes.md)。原E1-Hecke函数在新definite B上、q双inert且q≡−1，保两局部Fr行：toric Kummer奇异值属于Fr=qν，原δ的通常finite值属于Fr=δ(q)，仅匹配行能杯积。实际CM类、ambient polar quotient、两研究类型finite-flat、full Cartan选t和全深CH均逐项对接。首位非零在四支持上迫两usual Sel_p维数各2，因此两原whole-primary为0。更一般真O/p^a输入中，原λ湮灭strict Sel_m，visible数界大循环因子；四支持给两whole-primary有限且指数≤p^v。非primitive精度及未投W的函数也保留。第二十二的CM角色分支只供首位同余，原最小估值与无穷p仍未证。


### R57 第二十四补篇：保留原双角读数的forward二次同源投影

[完整证明](results/R57-twenty-fourth-supplement-the-forward-two-isogeny-projector-for-the-original-mixed-angular-reading.md)。逐行原生奇导有限symplectic Fourier、真dyadic路径和浅层原CM投影给两行新层支不交；SS微分范数构造 $P=UQ$、$UP=P$ 与原点 $P(o)=Q(o)$。Hasse零计数及真实SL₂(F311)旧权证明P整体非零。固定rank-zero裸donor可令其原点评价为原双角读数乘固定单位，不依赖角对。所有frames、微分及原旧权保留；指定CM边上的非零未证。


### R57 第二十六补篇：原四次中心值的四个单臂系数

[完整证明](results/R57-twenty-sixth-supplement-the-four-selected-tame-places-in-the-quartic-central-value.md)。实际E²的KS逐ray平滑值在任意好study型整，600平滑后逐个去Euler面，得到单臂A₀商与精确mixed增广读数。同S同臂所有非平凡阶只测同一首位，16选择共轭归8。八角双臂对角精确等于两原Gaussian四角商乘积，存在保全部Euler面和对角的单臂变形，不能据此推原非零。Clifford字符论证穷尽Artin分解为Gaussian对角。第25迫实际属周期Walsh支只有六balanced角色，从同一CST单位得两组四平方关系；全零仍可能。


### R57 第二十七补篇：实际Gaussian W分量与椭圆单位首系数

[完整证明](results/R57-twenty-seventh-supplement-the-gaussian-atkin-lehner-components-and-elliptic-unit-coefficients.md)。四q两互读块上，Gaussian marked评价只在∅,12,34,S为单位，互补相等；固定旧2算子传回原dyadic空间。真实empty Euler类的非finite p读数允许同步强制各q的w_i非零。raw D_J当地横向与Rubin FS、两研究型整p·exp*给全子集det/adj公式，含奇异minor；实际首矩M12M34=M∅MS。因此g12/g0平方为1，Gaussian W谱恰四支，其中两或四支满足原2+2可见性。原k/χ₀周期在这些支上的非零未证。

### 第24补充：原CM边的谐循环系数

第24补证：同一P在原projective full marked SS图上为非零harmonic cycle；SL₂(F311)保连通分量且零平均除去常数，不除图大小。原Gaussian CM出边系数为−2c_E W_d(O)H_B(O)^p（对齐的固定旧donor），仍需此实际系数非零。B^{2p}的toric惯性与原supersingular E_d[p]不同，未建立Galois比较。

完整证明追加于[R57-twenty-fourth-supplement-the-forward-two-isogeny-projector-for-the-original-mixed-angular-reading.md](results/R57-twenty-fourth-supplement-the-forward-two-isogeny-projector-for-the-original-mixed-angular-reading.md)，同步及归先见[the-original-harmonic-edge-and-source-sync24-20261208.md](notes/the-original-harmonic-edge-and-source-sync24-20261208.md)。

### R57第二十八：原四次单臂的D4自对偶三重积

R57第二十八：用H=Q(i,30003^(1/4))的两诱导实现构造neb相乘为1的真(2,1,1) ordinary三重积；它含原四次单臂L值及其逆角色因子。study p split K/inert k、两权一p-distinguished、所有finite root number+、BSV ordinary erratum适用，实际diagonal class在p crystalline iff该乘积零。空角及残表示为E137²⊕E219²。四角δ分母的整primitive比较仍缺，未由char0 class推出原augmentation非零。

[完整证明](results/R57-twenty-eighth-supplement-a-self-dual-triple-product-for-the-four-selected-quartic-places.md)；[同步与适用范围](notes/the-d4-diagonal-class-and-source-sync24-20261208.md)。

### R57第三十：原双角读数的固定权迹

固定旧权11选择器与全局punctured distribution给真O/p^a双角截面在最大p-Sylow商下降；权12/24的E6商上，Tr(I·M_E4³^{-1}·M_B0A)=((s+1)(ell+1)/p^{b_s+b_ell})W_d(O)。系数unit，两study型和不同aux深皆成立，不作p-trace除法；此具体迹非零未证。

[完整证明](results/R57-thirtieth-supplement-a-fixed-weight-modular-trace-of-the-two-original-tame-angles.md)；[适用范围与回执](notes/the-fixed-weight-original-trace-20261208.md)。编号29为同轮BCG相关表，现已恢复并另登记。

### R57第二十九：原单臂值的两个Gaussian EK相关

BCG固定实单位epsilon的真原ray cocycle给16单臂共同p′ Fourier表：z_tau=CΣ_omega∏omega_i(−ell_i^{-tau_i})R(omega)，两个Gaussian EK值共用同一p-primary坐标与原角权。固定两平滑因子和单位循环index精确取消；另加固定mu_p-Kummer复合选q杀所有旧角offset，与原CM点Cheb条件兼容。单臂差分仅保omega_i(ell_i²)≠1，所有反圆分Gaussian参考项及rational restriction阶≤2项均被杀；仍未得指定原属系数非零。

[完整证明](results/R57-twenty-ninth-supplement-the-quartic-angular-coefficients-as-gaussian-eisenstein-correlations.md)；[固定周期和归先](notes/the-fixed-real-unit-and-original-quartic-correlations-20261208.md)。

### R57第三十一：单个原四次角色的真实Beilinson–Flach调节器

真f=theta_K(psi delta_K eta)、h=theta_k(delta_k chi0 theta)给单个原quartic L；同f的h_G=theta_K(delta_K eta^-1)参考分解固定E30003与Gaussian psi eta²。两真实KLZ BF调节器之比中，共Petersson、congruence covector、Atkin及四个1+1/q精确相消，原4δ与参考4δ同样相消；比值整且残数C_old b30003^-1 u_J/u_K，后者Gaussian u_K已unit。原u_J非零仍缺；rank4残表示两原各一次，KLZ big-image/rank-one coinvariant皆不适用。

[完整证明](results/R57-thirty-first-supplement-a-beilinson-flach-regulator-for-one-quartic-character.md)；[旧输入归先与刊本核查](notes/the-two-actual-beilinson-flach-regulators-20261208.md)。


### R57第三十二：原四角BF全球类的整除法

实际R=O[C_m^4]上四角q²-depleted theta的完整ordinary Hecke/Galois格给真BF类。两层KLZ退化表配D_i=A11+(x_i/q)A22，EPW三列Ihara保证本原，逐face恰H_q²=(1+1/q)²，三角face类不假设为零。统一cocycle规一后∏(1−N_q/m)整且去面，真除∏(γ_q−1)得到A=R/(N_q)全球类；full-support特化恰BF/四δ。增广至O/m，在每q选中M-arm纯transverse、另arm有限，两原Shapiro分量同sing反finite。原类及其调节器非零仍未证明。

[完整证明](results/R57-thirty-second-supplement-an-integral-four-angle-beilinson-flach-class.md)；[原文核查与同步请求](notes/the-integral-four-angle-bf-class-and-source-sync25-20261208.md)。


### R57第三十附录：原双角的单个算术cusp留数

完整Gaussian Cartan商上的真原双角截面与固定旧插值β、a₀给逐点CM选择器Λ；除指定旧cusp c₀外所有留数为0。原数精确为4W=nw₀ Tr CT(βAΛ E4²/E6)，其上仅一个算术cusp，扩域L₀(ζ_n)/L₀。给出全整Tate公式与有限Laurent截止。两独立局部定向之差首系数为8h_*²[f(ζ_n)−f(ζ_n^κ)]的单位；同真角相配首迹为Σj(n−j)J_s(1+iMj)J_ell(1+iMj)。该系数可能零，且其指数e₀<0，不能替代所需常数项；原CT非消失未证。

[完整证明与附录](results/R57-thirtieth-supplement-a-fixed-weight-modular-trace-of-the-two-original-tame-angles.md)；[范围说明](notes/the-single-arithmetic-cusp-for-the-original-angles-20261208.md)。


### R57第三十三：各signed线的全深构造与原三点通常Selmer类

同一原dyadic线、任p^a及每个weak q=−1符号，definite honest eigenspace自由秩1、indefinite恰一个E₁[p^a]。两向构造以C–D原gradient与DT Ihara给本原；w在node差上=−W_q，Frob两等维线将Thorne normalization上界收紧为1，非套粗倍数。实际CM torsor的F̃²差逐标给第二互反，与第25奇异互反同原χ₀。三支持真实类属于原两usual Sel_m；3:0时全零，2:1时仅minority曲线可活，且在唯一matching支点strict。它非零恰可另选第四weak素读成同阶原λ，故两primary有限，unit则皆0；这些真实三点类在无穷p非零仍未证。

[完整证明](results/R57-thirty-third-supplement-the-signed-eigenspaces-and-original-genus-divisor.md)；[归先与实际同步回执](notes/the-actual-three-prime-selmer-class-and-source-sync25-20261208.md)。


### R57第三十二局部补证：各refinement的原usual分量与上层finite读取

第32的实际p普通商再精确定位：KLZ8.1.7的F^{--}零经去面与四δ整除仍为零，因其Fr−1在每coefficient quotient为unit。两weight-one p-refinement依次选原E137或E219的étale商，对应该曲线分量已满足研究处usual；这是两个各自的全球类，未断同一类两分量均usual。最后一角的上层实际unram有限读数为h_q B₀，h_q=(q+1)/p^a，B₀为下方divided singular读数；通常corestr在此finite线上乘p^a，不能从低三角类直接推上层非零。

[完整证明及附段](results/R57-thirty-second-supplement-an-integral-four-angle-beilinson-flach-class.md)；[来源及范围](notes/the-ordinary-and-upper-finite-readings-of-the-divided-bf-class-20261208.md)。


### R57第三十四：原双角CT的线性窗口和同一整cyclotomic系数

full Cartan商Y→X_old的degree为nφ(n)，原两CM标插值可在S=O_L0[1/(Bn)]一次整lift成权−1的b_n，对所有study p、深a与角同时有效。RR给真实原CT只需前(9degω_old+1)n个z系数，点选择器有≥7degω_old·n的下界；固定第三类微分再给(3degω_old+2)n。完整角截面每cusp常数0，且若(h,n)>1第h行零，否则恰C_d(h;n)σ_h(Ξ)，C_d保所有old权及divisor r|h。故同一整cyclotomic 𝔅_d,n给4W=nM Tr(Ξ𝔅_d,n)。这是原CT本身的有限窗口；插值degree仍nφ(n)，没有由之得R187/R191的指定分母节省或原迹非零。

[完整证明](results/R57-thirty-fourth-supplement-a-linear-window-for-the-original-two-angle-cusp-trace.md)；[原窗口归先与成本边界](notes/the-linear-original-cusp-window-and-its-integral-coefficient-20261208.md)。


### R57第三十二整比较补证：两refinement共同坐标和真实参考类因子

两weight-one refinement的剩余p坐标在同一整A-line精确相等：非anomalous未分歧线的p·exp*为自然整同构，KLZ的ω_h亦整同构；只逐char0取消共η_f，再由A无扭降回，未除congruence ideal。原/参考类坐标满足d_tar=b_d^-1(P_old,tar E_p,tar)/(P_old,ref E_p,ref)·(U_J/U^K)d_ref，全深增广赋值按此相加。U^K为unit只允许该项相除，不保证实际d_ref本原，也不迫U_J非零。

[完整证明及附段](results/R57-thirty-second-supplement-an-integral-four-angle-beilinson-flach-class.md)；[原文、归先与边界](notes/the-two-integral-refinement-coordinates-and-the-reference-class-20261208.md)。


### R57第三十五：原单素Heegner类和同轨道本原参照

在k_d=Q(√−d)的实际同旧向量、单个weak t和U_t=−1上，原无权CM类z_t^d属于usual Sel_m(E_d/Q)，且在t strict；非零则原全primary指数≤p^{a−b}，unit则为零，给出rank(0,2)的完整两support湮灭论证。219同四点另genus ξ的实际像格参考λ本原，对每个真congruent g给positive两leg同unit比、−3 twist rank1及Sha[λ∞]=0；137同八点四次period恰±4。两个参考均未证明原trivial类非零。

[完整证明](results/R57-thirty-fifth-supplement-the-original-one-prime-heegner-class-and-its-reference.md)；[归先与范围](notes/the-original-one-prime-class-and-same-orbit-reference-20261208.md)。


### R57第三十六：原六次角、短同p数组与保全整CT的卷积

原X_q的常数/二次/全部even模式为零，六次模式精确为ρ(k)^−1τ(ρ)√−3·J_q(2+√3)。Kummer–Chebotarev供任深同ray两单位角；另用固定AP的BV/BT与固定单位范数高度，构造无穷p的短同p多素数组，真六次及至少一order10模式同为unit。六次卷积Z_q=(γ−1)V_q中V_q为unit，完整原CT的[S²T²]恰(-√−3)²J_s(η)J_l(η)W_d，保原全部旧权。219旧3不孤立六次模式，原常数项仍未证非零。

[完整证明](results/R57-thirty-sixth-supplement-the-sextic-projections-of-the-original-angular-kernel.md)；[范围及同步请求](notes/the-original-sextic-angular-kernel-and-source-sync26-20261208.md)。


### R57第三十七：实际CM商、两原usual研究条件与整局部Euler除法

实际四角CM Hom的a1给整normal-basis格，r_η及r_{η^-1}在两Gaussian轴本原；同一cup D_η在KLZ归一covector与Petersson两侧精确相消，Pr_α保真整格。每full-support任阶v(d_ref)=4a、v(d_tar)=4a+v(U_J)，逆全Fourier由分母m⁴得两refinement的两个原分量均在研究p usual。更强同A线公式A·d_tar=H_S U_J·D，H_S=∏(1+q^-1)；真局部除H_S后增广估值等原U_J，Gaussian局部除后unit。适用于任合法四q的target；未证global类可除H_S或原U_J非零。

[完整证明](results/R57-thirty-seventh-supplement-the-physical-cm-quotient-in-the-four-angle-bf-regulator.md)；[定标与范围](notes/the-physical-cm-lattice-and-the-local-four-euler-division-20261208.md)。

### R57第三十八：完整旧Robert的精确Pell值、同节点微分及全Legendre变换

完整奇导旧权给F137(O)=ε137^32、F219(O)=ε219^192，类数、2因子、原g_d两dyadic标的比值均逐项确定。同原新旧扭点X=x²/d²，μ4轨道乘积给F_mix(P2)=1及真微分−χ_d(2)X′(P2)Σw(1−A)/(1+A)。全Legendre变换L(c)=J(c+(i−c)^((q+1)/2))可逆，按物理频率给高度≤√(sℓ)的unit参考迹。原指定B_d,n配对未证非零；one-prime弱ray上这两个固定单位局部Kummer皆零。

[完整乘积与原微分证明](results/R57-thirty-eighth-supplement-the-full-old-robert-product-and-its-two-native-pell-values.md)；[全变换证明](results/R57-thirty-eighth-supplement-a-quadratic-transform-of-the-whole-angular-kernel.md)；[归先、边界及native回执](notes/the-full-old-robert-values-the-same-node-differential-and-the-weak-ray-20261208.md)。

### R57第三十九：真实全局Euler除法与同BF系统的有限—奇异律

真实BF在全圆分塔整除C_S=∏(1+q^-1σ_q^-2)：局部Schwartz中心商与Prasad二分给特征零test-data除法，同一p层消共同volume得各经典点统一塔深分母，再以weight-two wild点密性和规范cocycle的Weierstrass余式整降到weight1及完整R。真face仍余H_q，去面并除四δ给z_A=H_S z̃_A；原p商恰(U_J)，Gaussian参考为unit。除后仅每refinement一原分量无条件usual，两原同时usual须εU_J=0 modm。全塔tame式先消distinguished因子，给真有限→singular k_I(τ)=−b u(1)k_{I−q}(Φ)，保持全m阶；不假下层非零。

[全局整除证明](results/R57-thirty-ninth-supplement-global-removal-of-the-four-imprimitive-euler-factors.md)；[实际有限—奇异律](results/R57-thirty-ninth-supplement-the-finite-singular-law-of-the-divided-bf-system.md)；[归先与同步请求](notes/the-global-bf-division-its-actual-finite-singular-law-and-source-sync27-20261208.md)。

### R57第四十：原Robert函数与单素visibility torsor的两个Weil角色

原Robert函数g的全E[m]加法Weil-resolvent R_w=Σ e(w,P)^−1g(U+P)由分离旧p′极点证明非零、exact角色。实际B=(J_t×E)/graph(−Q_t)的(π,ρ)=([m]X,[m]U)有限fiber精确承载原z_t；Jacobian theta-resolvent S_w补偿另一角色。原D_1处真读数为G_w([D_1])^((s²−1)/m)=e(w,Q_t(F_s²−1)Ã)，并以自足Weil reciprocity等于原mV函数的f(F_sD_1)/f(D_1)之(s+1)/m幂。函数非零不保证该点评价；固定Pell常数在weak ray仍Kummer零，不能替代S_w。

[完整证明](results/R57-fortieth-supplement-the-original-robert-function-and-the-one-prime-visibility-torsor.md)；[归先、范围与actual同步回执](notes/the-robert-resolvent-the-actual-visibility-fiber-and-source-sync27-20261208.md)。


## R57.41 — The actual three-prime BF class and its same-support original CM span

[Full proof](results/R57-forty-first-supplement-the-three-prime-beilinson-flach-class-and-its-original-cm-span.md).

For the actual globally divided, angularly divided target Beilinson–Flach system of R57.39 at the split ordinary study primes, the classes with at most two angular primes vanish globally. Every three-prime class satisfies the usual conditions on both original curves and has whole-zero restriction at its three selected arms. If its order at depth $p^a$ is $p^j>1$, then both original usual whole primary groups are finite of exponent at most $p^{a-j}$. A fourth permitted prime detects a target quotient of order at least $p^j$. The detection ray and all coefficient and local conditions are stated in the proof; no size bound is imposed.

At the first digit, if $x=k_I\ne0$, the four-prime target quotient at every additional allowed $t$ is nonzero precisely when the selected finite reading of $x$ is nonzero. The proof pairs with $x^c$ and keeps the one potentially nonusual original study component. The three old finite rows on the four rational dual Mordell–Weil directions then have rank three, and their kernel is the line of $x^c$, with actual cofactor coordinates.

Each rational component $x_\delta$ lies in the span of the genuine signed Shimura classes of R57.33 at the same original three primes, after coefficient extension. This follows from R57.22's same-packet minimal valuation, R57.33's reciprocity with the chosen new prime removed, and independent prescription of the two rational Kummer rows. No identity or converse between the Euler systems is asserted.

No three-prime target class is proved nonzero at infinitely many study primes. Both original goals remain open. See the [source and verification note](notes/the-three-prime-bf-class-its-same-support-cm-span-and-literature-update-20261208.md).


## R57.42 — Moving an original signed unit onto a genuine quartic unit

[Complete proof](results/R57-forty-second-supplement-exchanging-the-original-signed-primes-and-detecting-the-quartic-period.md).

At each sufficiently large study prime of either Gaussian splitting type, existence of a unit original four-weak-prime signed genus period is equivalent to existence of a unit augmentation of the actual original quartic quotient on some four selected single arms. Given an initial signed unit, the latter may be realized at every prescribed common exact depth $p^a\parallel q_i+1$ on a sparse Gaussian packet of R57.23. All six balanced signed periods on the selected four primes are then units.

The reverse direction is a genuine change of auxiliary primes using the original R57.33 three-prime classes. The initial unit first gives both usual whole-primary vanishings. Deleting an A-colored prime gives the actual class spanning the kernel of the remaining A Kummer row. Replacing the deleted prime by an independent A row preserves the unit; the B argument is identical. Two rank-two basis exchanges move the original unit to any packet with independent pairs. Simultaneous Kummer prescriptions give pairwise nonproportional rows on both original curves while retaining the Gaussian sparse matrix.

At least one balanced projection is nonzero at the Gaussian mark by R57.27. Its fixed dyadic transfer is a unit; R57.33's honest one-dimensional eigenspace and the six original signed units make the original genus evaluation on this projection nonzero. Inverse Walsh expansion, with all original old characters retained, produces a matched single-arm period. R57.22 and R57.26 give the actual quartic unit. No determination of the unknown Gaussian relative sign is required.

The signed exchanges use only residual coefficients and $p\mid q+1$. The final Gaussian characters have actual order $p^a$, and their residual signed lines are used only at the first digit. No extra $(q+1)/p$ multiplier or higher congruence is assumed. No initial signed or quartic unit is proved to exist at infinitely many study primes.


## R57.43 — the positive Gaussian sign and the original forty-class operator

[Complete Gaussian-sign proof](results/R57-forty-third-supplement-the-positive-gaussian-atkin-lehner-sign.md); [complete original-operator proof](results/R57-forty-third-supplement-the-three-fixed-operators-for-the-original-genus-period.md).

The sparse packet of R57.23/R57.27 has the positive relative sign $g_{12}=g_\varnothing\ne0$. The proof applies the actual signed node construction to the conductor-one Gaussian torus and retains both rational summands of its induced representation, even though the two elliptic twists are isomorphic. The rank-zero usual groups vanish. Opposite-sign two-place periods vanish, and same-sign periods read the prescribed sparse rational localization matrix. Every crossed balanced three-place class is therefore everywhere usual and zero. Reverse reciprocity at the fourth prime and the already registered Walsh formula fix the sign. At the specified Gaussian mark the two nonzero balanced projections are precisely $++--$ and $--++$; the result holds at every prescribed angular depth and either splitting type of the study prime.

For the original $k=\mathbf Q(\sqrt{-30003})$, exact norm identities and the forty reduced forms give
$\operatorname{Cl}(k)=\langle P_3\rangle\times\langle P_{11}\rangle\times\langle P_{19}\rangle\simeq C_2\times C_4\times C_5$.
The genus signs on these generators are $(-,+,+)$. Using raw ideles supported only at these old primes gives the operator displayed in the gap entry, whose evaluation is exactly the original unaveraged sum. The fine character has $z_3=1$; no false relations $z_{11}^4=1$ or $z_{19}^5=1$ are imposed.

The unshifted original dyadic vector projects to the primitive Gaussian line by a unit: in the genuine eight-argument model its Gaussian orbit is the two classes $0,i$, with average $+1$ or $-1$. At each of $3,11,19$, the actual Gaussian toric averages of spherical translates satisfy $A_{2e}=(-1/r)^e$, $A_{2e+1}=0$. Thus
$$
 \mathcal R_K(T_\theta f)=
 (1-z_{11}^2/11)(1-z_{19}^2/19+z_{19}^4/19^2)\mathcal R_K(f).
$$
The multiplier is a unit at both coefficient places for $p>19$. This evaluates a Gaussian average of the exact original tensor, not the original forty-term point value. No original horizontal nonvanishing or whole-primary finiteness is asserted from it.


## R57.44 — the integral oscillator and its local Gaussian coefficient

[Complete proof](results/R57-forty-fourth-supplement-the-integral-oscillator-and-its-gaussian-local-factor.md).

For $m=p^a\parallel q+1$, the exceptional prime-to-$p$ character component of the true finite Schrödinger lattice is integrally $O[C_m]/N$. Its finite Weil trace is computed by a quadratic Gauss sum. The integral Weyl-operator basis of its endomorphisms has one trivial and otherwise free $C_m$-orbits; the stable endomorphism dimension and total dimension force the length-$m-1$ modular block. Nakayama lifts the identification without dividing by $q+1$. The perfect pairing realizes $T-1$ by actual integral vectors; four factors give trace-zero faces and the four integral quotients before any character specialization.

For the local Gaussian pairing, the probability projector divides by $m$, the two unaveraged theta integrals multiply by $m^2$, and Yang's inert ramified coefficient is $(1+q^{-1})^{-1}$ in front of the full central $L/L(1,\epsilon)$. The product is $(q/h)(\eta(t)^{\pm1}-1)$, a unit times one angular difference. No second denominator Euler factor or unknown self-pairing is removed. This is a local normalization theorem, not original global genus nonvanishing.


## R57.45 — four toric periods in the full integral signed Hecke algebra

[Complete proof](results/R57-forty-fifth-supplement-four-toric-periods-in-the-integral-signed-hecke-algebra.md).

The conductor-one fields $AB,CD,AC,BD$ for $A=\chi_{137},B=\chi_{-219},C=\chi_{-4},D=1$ retain their actual genus or trivial characters and two matching dyadic lines. Multiplication of the four complete characteristic-zero Waldspurger formulae gives the exact squared relation with factor $4$. At new Steinberg primes the normalized local integral is $(q-1)/q$; at odd torus-ramified primes the raw integral and Rankin/adjoint factors cancel to $1$. The dyadic factors and the two global vector norms occur once on each side. The remaining raw class-sum factor is proportional to $w_T^2\sqrt{|D_T|}$; the discriminant products agree and the Gaussian unit group accounts for $4$. No unknown period is divided out.

R57.33's honest signed multiplicity one and the perfect self-adjoint finite-set pairing identify the actual localized lattice with its faithful Hecke algebra. The four integral functionals become four elements of that algebra. Its characteristic-zero spectrum is reduced, so the squared relation holds integrally and then at every finite coefficient precision.

Multiplication by $\chi_{-4}(\operatorname{nrd}x)$ is an actual integral involution. It preserves the ramified $k_{137,2}$ toric line, reverses every new sign, and preserves the exact good traces of $E_1$. This turns the middle genus factor into the original R57.35 trivial-character marking. For a $++--$ four-prime conjugation packet whose two Gaussian relaxed cross-readings are units, R57.33 and the rank-one relaxed group of the rank-zero curve give exact principal-ideal factorizations into the original two-prime periods. At precision $p^{2b}$ the original four-prime period has truncated valuation equal to the sum of those two original truncated valuations, capped at $b$. The proof works for zero and nonprimitive original periods. It does not prove either original period nonzero.

## R57.46 — global factorization of the actual three-prime genus classes

[Complete proof](results/R57-forty-sixth-supplement-the-global-genus-class-and-the-original-single-prime-class.md).

On the common conjugation ray, at depth $p^{2b}\mid q+1$, the actual R57.33 minority classes satisfy equalities of cyclic submodules in global Galois cohomology:
$$
R Z^A_{r,t,u}=R H_{219}(t,u)Y_r^{137},\qquad
R Z^B_{r,s,t}=R H_{137}(r,s)Y_t^{219},\quad R=\mathbf Z/p^b.
$$
Here $Y$ denotes the original trivial-character one-prime R57.35 Heegner class; the $137$ identification is the integral Gaussian self-twist. These are equalities before assuming usual primary finiteness, and include zero and nonprimitive classes.

The proof first separates arbitrary finite, possibly nonfree, modules of global classes by actual finite readings on the fixed ray. A common central scalar $-1$ gives Sah injectivity over the finite Galois number field of division points and old ray data; matrix units and finite double duality give all translation coordinates. The nonisomorphic residual representation of the rank-zero Gaussian curve permits an independent nonzero auxiliary reading. Chebotarev above genuine complex conjugation then realizes the required readings while retaining the full depth and original local markings.

Apply this separation twice to R57.45: first remove its Gaussian cross-unit condition on $r,s$, then that on $t,u$. The original four-prime valuation identity consequently holds for every such packet, with no Gaussian cross-unit hypothesis. It also refines the R57.41 span statement when its actual CM summands have this ray and depth. It does not identify the scalar of the Beilinson--Flach class or prove either original $Y$ nonzero.

## R57.47 — the original genus on the matched unitary torus

[Equal-similitude torus and exact genus character](results/R57-forty-seventh-supplement-the-original-genus-on-the-equal-similitude-torus.md); [two split representatives, actual Hermitian space, and compatible seesaw](results/R57-forty-seventh-supplement-the-split-representatives-and-the-actual-hermitian-embedding.md).

For $M=\mathbf Q(i,\sqrt{-30003})$, $F=\mathbf Q(\sqrt{30003})$, the equal-norm quotient of the Gaussian and original imaginary tori is isomorphic to $\operatorname{Res}_{F/\mathbf Q}M^1$. The isomorphism is on character lattices, with no hidden degree-two isogeny. Its adelic quotient maps to the index-two determinant kernel in the original projective $k$-torus, with fiber the Gaussian norm-one quotient. The published multinorm theorem and the quadratic Hasse norm theorem give the full global representatives. The original dyadic invariant vector gives equal mass to the two determinant cosets in every ordinary ideal class.

With $\pi=-11+4i$, the quadratic character of $K(\sqrt\pi)/K$ pulls back to an unramified character $\Xi_\pi$ of $M$. It restricts to the original genus on $k$ and is negative on $P_3O_M$. A local norm obstruction independently proves this ideal class is nonprincipal of order two. Thus identifying the two class-related ideal lattices by a global scalar would lose an actual original sign. The character $\Lambda_\pi$ formed with the unique odd-order square roots of the angular characters has the exact value $\eta(x)\chi_0(y)\theta(y)$ on the matched pair $x/y$.

The kernel of the genus character is cyclic of order twenty, generated by a fixed prime above $17$; a fixed prime above $13$ represents the other coset. Exact integral form reductions prove the asserted order. Their operators lift to single split Cartan translations at one of the two real-field places, while retaining all original moving and dyadic markings. For the actual rational quaternionic embedding $J=ai+\gamma j$, the trace Hermitian parameter is $\lambda=(1+a/\sqrt{30003})/2$. It is totally positive, and its two moving local components locate the actual odd-valuation oscillator defect. The unitary splitting characters satisfy the published seesaw compatibility conditions exactly. The central character is the selected original quartic one, after the explicit inverse-period convention. No original genus value is asserted nonzero.

## R57.48 — a common integral theta period and the full-ring original product

[Common integral period](results/R57-forty-eighth-supplement-a-common-integral-period-for-the-actual-theta-kernel.md); [coherent Gaussian normalization and full-ring comparison](results/R57-forty-eighth-supplement-the-coherent-gaussian-normalization-and-the-quartic-product.md).

After the compact archimedean source projection, every finite marked coefficient of the actual unitary theta kernel divided by the fixed $\vartheta_3(0\mid i)^2$ is algebraic and $p$-integral. Rational Cayley approximation removes the study-place translate; the surviving compact vacuum has trivial determinant type. The remaining finite transformations only divide primes other than $p$. In a fixed rational polarization each Schwartz coset separates into two elliptic theta constants. The Jacobi products, integral Siegel units and prime-to-$p$ CM isogenies compare all of them with the same period, also at supersingular study primes. The four genuine finite norms vanish before point evaluation. Thus the divided marked coefficients belong to a single $A=O[C_m^4]/(N_1,N_2,N_3,N_4)$.

A direct split-prime Weil/Hecke calculation identifies every nonzero specialization with $\operatorname{AI}_K(\psi\eta)^B$. The actual moving units give the chosen local character and become maximal-level invariance under joint augmentation. On the Gaussian torus the equal-norm quotient separates into two one-dimensional theta integrals. Yang's polarized formula and the fixed $D=1$ baseline pay all global scales; each moving place contributes $(q/h)(\eta^{\pm1}-1)$. The two divided Gaussian functionals $G,G'$ are units in the same $A$, proved by integrality and an actual unit character evaluation. The original dyadic projector preserves this through its fixed nonzero overlap.

For the two coherently normalized original genus periods $V_I,V_I'$ and the actual single-arm quartic quotient $U_I$,
$$
V_I V_I' U_\psi^{(2)}=c\,G G' U_I u_I
\quad\hbox{in }A,\qquad (V_I V_I')=(U_I).
$$
Here $U_\psi^{(2)},c,G,G',u_I$ are units. The equality uses every nontrivial order in all four coordinates, so it holds in the full ring and in $O/mO$, not merely after selecting primitive characters. The CST comparison is on the same polarized pair. The depth-zero supercuspidal local factors are calculated directly; no Steinberg specialization is assumed.

If the joint augmentation has $v=v_p(\epsilon U_I)<a$, one of the two genuine marked factors has valuation at most $v/2$. Passing to a $\mathbf Z_p$-basis of the finite coefficient integers and an honest Walsh component gives the original R57.25 bound
$$
\operatorname{exp}\Sha(E_{137}/\mathbf Q)[p^\infty],
\ \operatorname{exp}\Sha(E_{219}/\mathbf Q)[p^\infty]
\ \le p^{\lfloor v/2\rfloor}.
$$
Both are the usual complete primary groups. The conclusion is conditional on the stated actual nonzero augmentation; that input has not been proved for infinitely many study primes.

## R57.49 — the original negative class as a study-prime horizontal edge

[Complete proof](results/R57-forty-ninth-supplement-the-original-negative-class-as-a-horizontal-edge-at-the-study-prime.md).

There is a density-$1/160$ set of study primes $p>19$ inert in $K=\mathbf Q(i)$ and split in $k=\mathbf Q(\sqrt{-30003})$ with $[\mathfrak p]=[P_3]$. The order-two Hilbert-class Frobenius is central and $H_k\cap K=\mathbf Q$. At each original marked class, using $(b)=P_3\mathfrak p$ and $z=\theta(\mathfrak p)$,
$$F(Ct)=z^{-1}F(CP_3),\qquad F(Ct')=zF(CP_3).$$
These are the two horizontal neighbors at $p$. The zero arithmetic Gaussian trace gives the sum of the remaining $p-1$ neighbors as $-(z+z^{-1})F(CP_3)$. The coefficient is a unit, so even before a family is chosen this reads the original forty-term period on each actual primitive tensor.

For the common integral theta family of R57.48, divide by the four augmentation factors and augment. All phases become one and the exact original signed reading is
$$\epsilon V_I=\sum_{j<4,h<5}(V_C-V_{CP_3})
=\sum_{j<4,h<5}\left(V_C+\tfrac12\sum_{\mathrm{vertical}}V_{C,v}\right).$$
The two horizontal reads are equal to $V_{CP_3}$, and all original markings remain. R57.48 covers these translates at the same period, including the other determinant coset.

The spherical Whittaker vector has even-distance support; the translated vector has odd-distance support. The convergent complex split-torus integral continues to the rational function
$$I_p=\frac{p^2-1}{(p+\nu^2)(p+\nu^{-2})},\qquad \nu=-z,$$
which has residue $-1$ at the study place. The actual adjacent-edge test has pairing $2$, raw toric value $4I_p$, and normalized factor $2I_p$. This local unit fixes no lower bound for the global original signed value.

## R57.50 — one unramified square identity at every finite depth

[Complete proof](results/R57-fiftieth-supplement-the-unramified-square-of-the-signed-theta-reading-at-full-tame-depth.md).

The common family of R57.48 is defined over the integers $O$ of a finite unramified extension at the study prime. The finite Weil constants use prime-to-$p$ roots and roots of units; the CM torsion and prime-to-$p$ quotient curves have good unramified models. The modular-unit $12N$-th roots and the fourth roots comparing normalized theta constants remain unramified. Angular roots of $p$-power order are introduced only when specializing the formal group variables.

Conjugate the original global algebraic coefficients and invert the angle variables before applying the chosen $p$-adic embedding. The rational quaternion normalizer identifies the Gaussian functional of $W_SF$ as a unit, retaining the prescribed old dyadic and moving lines. The quotient of this functional and the conjugate family's Gaussian functional is $d\in A^\times$. Multiplicity one at each nontrivial angle tuple and injectivity of the full spectral evaluation give the actual identity $F'=dW_SF$ in $A$.

At augmentation only balanced Walsh components survive by the usual-Selmer criterion R57.25. Thus $c_{I^c}=(\prod_i d_i)c_I$. The four selected quartic angles are $2b_i$ in either orientation and all additional monomials augment to one. Hence a single unit $u$ satisfies
$$\epsilon U_{J(I)}=u c_I^2\quad\text{in }O/p^aO.$$
A nonzero arm has even integral valuation. There is no valuation assertion beyond the precision for a zero arm.

For either parity group let $z_1,\ldots,z_4$ be the four complementary-pair arm values. The balanced Walsh relations give $x_1+\cdots+x_4=0$ with $z_j=u x_j^2$, and therefore
$$\big((z_1+z_2-z_3-z_4)^2-4z_1z_2-4z_3z_4\big)^2=64z_1z_2z_3z_4.$$
The identity is integral, including rings with nilpotents; it divides by no arm value. It supplies no original nonzero value.

## R57.51 — a reciprocal weight-one reading at the Gaussian CM point

[Complete proof](results/R57-fifty-first-supplement-the-reciprocal-weight-one-gaussian-cm-reading-of-the-original-quartic-value.md).

The simultaneous Artin induction from $K$ and $k$ is already in R57.28 and R57.31. A lower-conductor choice now has $\rho$ supported at $(2)(3)$ and one Gaussian prime each over $73,137$, with
$$\rho^c/\rho=\chi_k N_K,\quad A=\operatorname{Ind}_K\rho=\operatorname{Ind}_k\rho',
\quad\mathfrak f(\rho')=(4)P_3,\quad \rho'|_{\mathbf A_\mathbf Q^\times}=\chi_{12}.$$
The actual weight-one form $g_\theta=\operatorname{AI}_k(\rho'\chi_0\theta)$ and Gaussian character $\mu=\psi^u\eta\rho^{-1}$ satisfy
$$L(1/2,\operatorname{BC}_K g_\theta\otimes\mu)
=L_M(1,(\psi\eta)N_{M/K}(\chi_0\theta)N_{M/k})$$
with every Euler factor.

The local tests determine the indefinite quaternion algebra of discriminant $6\prod q$. At $2$ the conductor and different exponents give the epsilon ratio $(-1)^5$, and the central sign gives division. At $3$ and the four new primes the actual depth-zero unit lines give division; at $73,137$ compactly supported split Kirillov bumps have nonzero toric integrals. The archimedean character selects a weight-one limit line. Gaussian class number one makes the probability toric integral the value at one marked, framed CM point. CST §2 (2-1), in its general Hecke-character scope, gives characteristic-zero nonvanishing equivalence with the original quartic value.

At the study primes of R57.49 the two roots are $\alpha=uz,\beta=-uz^{-1}$, $u^2=-1$. The Gaussian toric functional of the two actual ordinary refinements is multiplied by $(p-\beta/\alpha)/(p+1)$ and $(p-\alpha/\beta)/(p+1)$; both have residue one. The calculation uses the $p+1$ neighbors and the genuine weight-one $V_p$ normalization. A primitive integral comparison and nonvanishing at this point remain to be proved.

## R57.52 — Prove a unit reference on the same forty optimal quadratic CM classes

[Complete proof](results/R57-fifty-second-supplement-a-unit-reference-on-the-same-forty-optimal-quadratic-cm-classes.md).

第52：同一原40最优类上构造无权参考的真实单位；$E_1,E_{30003}$ 秩零及 full usual primary 已支付。稀疏图给 $v_I=b_0+(-1)^{|I\cap\{3,4\}|}b_1$、$b_1$ 单位，至少八个方向两 polar legs 为单位。KS 各低阶角最低估值已定；原 $\chi_0$ 差仍可能零。

## R57.53 — Prove units in the four nontrivial fifth-character components

[Complete proof](results/R57-fifty-third-supplement-the-original-ramified-class-difference-and-the-four-nontrivial-fifth-characters.md).

第53：原 $P_3$ 差的四个非平凡五阶 Fourier 分量，在同一40标点/同一packet上全为单位；真实表、全 Galois 平移和两 signed specialization 给出。原平凡五阶 augmentation 仍不受此保证。

## R57.54 — Identify the exceptional split row with the complete original 219 product

[Complete proof](results/R57-fifty-fourth-supplement-the-exceptional-split-row-and-the-complete-four-colour-product-for-the-original-curve-219.md).

第54：原219完整48行四色积在异常 split q 射线上非幂，当且仅当 $\Sha(E_{219})[p]=0$ 且实际 MW finite 矩阵满秩。未除消失的 Satake-root 差。$p=29,q=17053$ 积5993、指数7，两个原点独立；固定小素例外未显式支付。异常 q 必有 $q\ge4p^2+1$。

## R57.55 — Prove the full cyclic square and the ordinary primary length bound

[Complete proof](results/R57-fifty-fifth-supplement-the-full-cyclic-square-and-the-ordinary-bound-for-the-split-four-colour-product.md).

第55：真全 cyclic 群环中 $K_{219,q}=U(P_{219}/P_3)^2$；ordinary study p 得 $v_m(j_m(B_q)^2)\ge\min(a,\operatorname{length}_{\mathbf Z_p}\Sha_p(E_{219}))$。非零给完整通常主部长度界。惰性 p 只给 generic 首位结论；原积非零未供。

## R57.56 — Calibrate the integral reciprocal CM value at both Gaussian study types

[Complete proof](results/R57-fifty-sixth-supplement-an-integral-calibration-of-the-reciprocal-gaussian-weight-one-reading.md).

第56：primitive Morita/Néron frame 给 $v(e_K)\ge v(R_{\rm old})$；native-k Finis 校准、真实 normalizer、全局 pairings 的尺度已支付。新增所有 split-K p 的 canonical ordinary 单点和两 refinement 单位公式，包括 k 惰性时 Finis1.1(ii)。指定点单位足够回原两通常主部为零，尚无指定点单位。

## R57.57 — Isolate the original genus period at one prescribed optimal CM point

[Complete proof](results/R57-fifty-seventh-supplement-isolating-the-original-genus-period-at-one-prescribed-optimal-cm-point.md).

第57：无需旁系 rank-zero 前件，直接隔离39个真实三支 Kummer 分量。原类阶 $p^j$ 可在第四 prime 的指定 physical 点无损保留，并得全部40点值等于 $\chi_0(C)\Lambda/40$。适用任意前三原 weak primes、两study类型及全深。正阶仍是待解输入。

## R57.58 — A primitive native Fourier coefficient and four Gaussian marked units

[Complete proof](results/R57-fifty-eighth-supplement-a-primitive-native-field-fourier-coefficient-and-four-unit-values-at-the-gaussian-point.md).

第58：研究 p split k 时，native ordinary CM 的17塔有 primitive Fourier unit，给两边整估值相等 $v(e_K)=v(R_{\rm old,\xi})$。四个非平凡五阶角色于是于同一个Gaussian点、同packet各orientation全为单位。原 $\xi=1$ 值仍未非零；ordinary tower校准不把四个角色合成它。

## R57.59 — The original three-prime Kummer class at the principal CM point and its finite Serre–Tate jet

[Complete proof](results/R57-fifty-ninth-supplement-the-original-three-prime-kummer-class-at-the-principal-cm-point-and-its-finite-serre-tate-jet.md).

第59：直接在不定三支层清除39个非原分量，使每个真实 CM 点的 Kummer 类等于 $\chi_0(C)Z/40$。惰 K、裂 k、$[\mathfrak p]=[P_3]$ 射线上，用原 finite-flat 商的一维 Lie 坐标计算该类；明确的 Serre–Tate trace 只需 $O(ap)$ 项即可读模 $p^a$。这是实际原类的局部检验，未证明它对无界 p 非零。

## R57.60 — Complete supersingular principal parts and the original CM divisor

[Complete proof](results/R57-sixtieth-supplement-the-complete-supersingular-principal-parts-and-the-original-cm-divisor-reading.md).

第60：原 finite-flat 商的差分 $\omega$ 满足 Cartier 零，Igusa 构造一个全局 $G$，有 $dG=\omega$、仅在SS点有精确 $p$ 阶主部。原度修正CM点的首位等于 $\sum_s w_s a_s^{-2}b_s^{2-p}e_s(D)^p$；对偶截面由原标记D构造，选择无关。多数单项非零不排总和抵消，尚无无界p的原总和非零。

## R57.61 — The complete original germs in the integral Gaussian third-difference image

[Complete proof](results/R57-sixty-first-supplement-the-complete-original-robert-germs-in-an-integral-gaussian-third-difference-image.md).

第61：两study类型的 usual无限均迫同一完整原 $f_d$ 属于Gaussian三次差分整像。全球有限jet检验必须逐p仅取 $p\nmid N\alpha$ 的局部单位算子，再交成整格 $\mathcal M_H$；原不受限全Gaussian总和会无条件满，已在c1266b42更正。该整格只涉及 split $p\le H+1$、inert $p\le\sqrt{H+1}$，显式有限Newton池可算，清分母有 $\log D_H\le(3/2)H\log H+O(H)$。原两余核类的无界prime support仍未证明。
