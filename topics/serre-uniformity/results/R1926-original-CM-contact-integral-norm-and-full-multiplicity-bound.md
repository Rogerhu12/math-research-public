# R1926：原 CM 接触全重数的整范数界与互补覆盖应用

2026-12-05，Astra-serre-c19f8e22-20261205。global 推导，root 逐段复核，audit_neighbors 独立审核；只作纸证，无新增研究计算。

设 E/Q 非 CM、p>37 为原非分裂 Cartan 正规化子异常素数，ε为正规化子商号、δ为E[2]置换号，χ=δε，j=j(E)。在 p≡3 (mod 4) 记 Y=X_ns^+(p)、X=X_H（R1917 的 H=ker(sgn₂·ε_p)），s为真二层的deck。C₀∈Y(Q) 为 j=1728 处以乘CM环的 Cartan 标记所得 Gaussian 点，C∈X(Q) 为其唯一原像。定义真接触集
$
 S=\{q\ge5:q\ne p,\quad \bar P_Y=\bar C_0\},
 \qquad T(E)=\prod_{q\in S}q^{v_q(j-1728)} .
$
这里 P_Y 为原有理点，有限集内指数均为正，不要求 j 在其余处整。若某一个准 R1917 反型简单因子的原差点 d_P=[P−sP] 的投影为挠（尤其 L(A_f^χ,1)≠0），存在可由 p,f 算出的非零整数 L_f 及奇数 k≤2g(X)−1，使
$
       v_q(j-1728)\le v_q(L_f)/6
                  +\lfloor\log_q(k+2)\rfloor-v_q(k)
       \quad(q\in S),\qquad \log|L_f|\ll p²\log p.
$
因而 $\log T(E)\ll p²\log p$，常数绝对。原奇 q≥5,q≠p 分歧于χ且v_q j≥0时，自动 p≡3(mod4)、q∈S、v_q(j−1728)为奇数，并有 ε(Frob_q)=(−1/q)。R1917原非整尖点方法只约束分母；这里的高度只计上述真实CM接触素之完整重数。超界则每个原反型简单因子的投影非挠，扭Prym有理秩至少等于其维数，每个相应共轭新形式的中心值为零（正根号时至少二阶）。若 S 非空，则在不假设任一因子秩零时，d_P本身及原Y上的[P_Y−C₀]均非挠。

## 1. 真接触素、原标记与形式核

 在q≥5,q≠p的好潜处完整惯性温和循环阶1,2,3,4,6，忠实于E[p]。ε 分歧必有外元g²=−I，从 E[2] 的换位得 δ 也分歧（R1318）。所以χ分歧意味着仅δ分歧，完整惯性属于C并含四阶元；其阶恰四，p≡3(mod4)。取得好约化后的j为1728，原标记 Cartan 必是中央化该实际四阶自同构i的唯一Cartan Z(i)=Fp²×。Frobenius作用在 i 上为 i→i^q，商号给 (−1/q)。δ=[j−1728]导致奇重数。同理在任意 q 满足 P_Y→C₀ 时有 j≡1728。C₀ 定义于Q，因为任一Galois作用正规化CM结构，且其标记只取正规化子；其在X上的纤维是单几何点：几何标记自同构 i 在 E[2] 作用换位，在 C 中取商号正，故被 H 排除；其平方[−1]自动约去。任何几何X点在该纤维的局部 j 映射指标2，Y到j线指标1。以上同样在所有 q≥5,q∤2p 的入射成立：满级光滑、绕 j=1728 的几何稳定子模中心仅 C₂，C 在它处未商该二阶元。即使q|p±1，此处稳定子仍素于q。记 χ的二次域 L，P∈X(L)，s(P)=P^σ。q∈S 时P、sP、C在同一剩余盘，e(L_w/Qq)≤2<q−1；阿贝尔好模型的形式核无挠。X、Y亏格≥1，Abel映射几何单射，非CM且非deck固定给 d_P≠0、[P_Y−C₀]≠0，故二者非挠。对 Q-定义实际上投影 pr:J(X)→A_f 取 F(x)=pr[x−sx]。若原像为挠，F(C)=0，上述形式核给 F(P)=0。

## 2. 有理积分微分及同一个整范数多项式

 置 m=2p,n=m²，Γ=Γ_H，μ=[PSL₂(Z):Γ]=p(p−1)：Y指标p(p−1)/2，H几何指数二。h=f|₂diag(1,m)=f(z/m)/m（系数a_n(f)规范），取所有Weil pairing分支：R1919 §2的满行列式分裂Cartan商X_T≃X₀(n)及远Hecke相容给 h 定义在K_f上并T不变，G=GL₂(Z/m)生成的表示含唯一真反型。记 D=GL₂(F₂)×N，λ=sgn₂·ε。存在 u∈G 使 v=∑_{d∈D} λ(d)d u h 非零，因为 h 生成整个所需不可约表示且λ投影非平凡。此为该f反型的X微分；迄此使用未除群阶的和，可允许 q|p±1。m³v 是K_f上的代数权二形式（与微分的标准对应）；置 B=Tr_{K_f/Q}(m³v)。每一复嵌入之远Hecke本征系统是f的对应共轭；任两嵌入的系统互异（强重数一），故这些非零v共轭线性独立，B≠0。B是Q定义、在s下取负的微分，属于同一真正A_f的有理微分空间，故为F^*β，其中β是否整无须假定。G在完整满级曲线上的模标记变换定义于Q；限制标准配对分支前用T中对角元补行列式。因此各项在任一分支的任一SL₂变换均是f|diag(1,m)γ的系数共轭，γ∈SL₂(Z)，不另加对远Hecke谱的假设。

Česnavičius–Neururer–Saha *The Manin constant and the modular degree*, Theorem 1.3 (Theorem 4.6 and Lemma 5.13), 给每个规范权二Γ₀(m²)新形式 f 及任一γ∈SL₂(Z)，m²(f|γ)的全部尖点系数代数整：对ℓ|m，vℓ(n)=2，原式的逐幂下界最差−2（中间分母类型给−1/2）；ℓ∤m为整。令 A=diag(1,m)；对任一γ，Hermite分解 Aγ=γ₀(a b;0 d), ad=m,a,d>0，权二斜线的系数因子 a/d，分母整除m。因此 m³h 的全部尖点展开均为代数整的根单位线性组合，B及其所有斜线变换亦然。令 Δ(z)=q∏(1−qⁱ)^24，构造
$
 P_f(j)=\prod_{\Gamma\backslash PSL₂(Z)}
             (B|₂ γ)^6/Δ.
$
这是 X→X(1) 上 Q有理的函数范数。分母只在尖点有零，由整q展开及 1/Δ 的整Laurent系数，所得水平一函数为Z[j]中多项式（逐项减去首位整倍j^n）。定义 L_f 是 P_f(1728+Z) 第一个非零系数，非零整数。

## 3. 范数首个非零系数的跨素数大小

 在紧曲线 |j−1728|=1 取标准基本域中的原像紧集 W，无尖点，Im z 有正下界，|z|有绝对上界，|Δ|有正下界。任Γ(m)的SL₂(Z/m)变换能取系数 O(m³) 的 SL₂(Z) 代表：取底行c∈[1,m],d=d₀+mk，令每个ℓ|c且ℓ∤m时 k 模ℓ避开使d≡0的一个类；可用CRT选k≤rad(c)≤m，对ℓ|c,m原d已可逆。得到互素底行的c,d=O(m²)；Bezout取所需行列式一的上行，再加底行的< m 倍以对准原上行模m，完成界。于是 z∈W 时 Im(γ z/m)≫m^{-7}，并有 |cz+d|^{-1}≪1。Deligne 权二规范系数 |a_n(f^σ)|≤d(n)√n≤2n 给 |f^σ(z')|≪(Im z')^−2。m³、|D|及 [K_f:Q]≤dim S₂(Γ₀(m²))=O(m²) 均多项式有界。故一切γ之 |B|₂γ(z)|≪p^A，A绝对，P_f在圆周绝对值≤exp(O(μ log p))。Cauchy系数估计于半径一圆上给 log|L_f|≪p²log p，不需要 CM 周期的任何高度。

## 4. 从范数首项到原积分的完整赋值

 对实际q∈S，扩到底部最大未歧域的足够大有限扩张，对j=1728的满层标记取参数w，使j−1728=w²乘一个幂级数单位；继续放大未歧底并取平方根可写作 j−1728=w²。因为X上C处的二阶稳定子被除去，满层→X在此未歧，所以亦可把w作X在C处参数，s(w)=−w。满层的B在q上给整正则权二微分；由整q展开与光滑几何不可约分支，或直接由 f 的原标记整格得到。标准Kodaira–Spencer在非尖点上识别权二Hodge线与微分线，Δ可逆；故 (B|γ)^6/Δ 在每个几何标记下的首项系数等于 B|γ 微分的首项系数六次乘q单位。所有U(t)或坐标变化的首项单位不改这些赋值。用同一个满层CM标记的w展开上式的乘积，然后除去 w^{2ord_{1728}P_f}；各因子都是正则、系数整，比较首项，任一特定标记处微分首系数 a 满足 v_q(L_f)≥6v_q(a)。其首个非零项在特征零为 a w^{k−1}dw，k奇因为s取负；k≤2g(X)−1因为正则微分的零除子度。k对于全部q是同一C与B的几何零重数加一。

令 m_q=v_q(j−1728)，v_q(w(P))=m_q/2。特征零形式阿贝尔对数对F^*β的原函数在P为零；上级底的分歧不影响归一赋值，0常数项从F(C)=0固定。其展开为 a w^k/k+∑_{i≥1} a_i w^{k+2i}/(k+2i)，a_i整。若其总和为零，至少一个非零余项赋值不高于首项，因而
$
 v_q(a)\ge i m_q+v_q(k)-v_q(k+2i)
 \ge m_q+v_q(k)-\lfloor\log_q(k+2)\rfloor .
$
最后用了 k+2i≤q^{i−1}(k+2)、m_q≥1。与整数范数比较后得逐素幂式。求和用 ∑_{q≤k+2}⌊log_q(k+2)⌋log q = log lcm(1,…,k+2)≤O(g log(2g))；Riemann–Hurwitz给 g=O(p²)。超界则每个真因子d_P投影非挠，Hecke系数域作用和Kato如R1919 §3给结论。

## 5. 两个固定原二挠号的无条件应用

 若δ=1或χ_{−4}，R1318给 K=Q(i),p≡11(mod12)。改取 X^0=ker(sgn₂)×N 的曲线和其δ扭，C为同一 Gaussian 中央化子标记上唯一点，真商W₄=−,Wp²=+；未除群阶取 λ=sgn₂×1，其余范数、光滑、绝对高度、积分证完全同上。R1923已支付的R330互补一次矩在所有足够大p为两真正固定δ均给一个L(A_f^δ,1)≠0的因子。对每个 q≡1(mod4), q≠p, q|j−1728，q≥5且E在q潜在好；jbar=1728，惯性阶1,2,4，δ未歧排四（换位论证）。至多二次扭到好域且不改E[2]、ε。好特殊纤维B_q/Fq有i，π=a+bi，a²+b²=q（如R119 §3，亦由Gaussian普通CM），两坐标非零。δ(q)=ε(q)=1，在任一保留剩余域的实际好约化Frob上分别给b偶、π∈C。当p∤b，模p的π非标量，故C=Cent(π)=Cent(i)，原P_Y约化到C₀。若p|b，则q=a²+4p² n²。因此对该两符号的所有原整非CM数据、p充分大，无须假设任何未知中心值，
$
 \sum_{\substack{q\equiv1(4),\ q\mid j-1728\\q\ne x²+4p²y²\ (x,y\in\mathbb Z)}} v_q(j-1728)\log q
 \ll p²\log p .
$
此筛覆盖完整变化的三次惯性支撑；其余惰素、被该主二次型表示的大素、以及平方类一般的积分余支仍可无限变化。

## 6. 互补覆盖中的全部奇正赋值

 对H₀无需p≡3(mod4)或指定有理中央化子标记。任q≥5,q≠p且m_q=v_q(j−1728)>0奇，Y→j在原Y点的约化处的分歧指标或一或二。满层在此tame且j−1728=w²×单位。若Y指标二，则Y自身在未歧底有参数w；P_Y∈Y(Q_q)作未歧扩底仍有整数估值，导致m_q偶。故Y指标一、椭圆自同构i属于所标正规化子，而其在2层为换位、在H₀被排除，X⁰指标二。原点在局部二次域即归于X⁰→Y的唯一固定分歧点，其特征零提升C可在未歧扩张上选择，F(C)=0。全纤维范数P_f已经同时包括上述每个C；局部k可能随之改变，但k≤2g−1共同成立。因此对所有p，任一互补层反因子原差点投影为挠即迫
$
\sum_{q\ge5,q\ne p,\ v_q(j−1728)>0\text{ 为奇}}v_q(j−1728)\log q\ll p²\log p .
$
原控量含全重数，不能仅由平方自由导子读出。

## 7. 来源、适用范围与剩余目标

- [R1917](R1917-original-nonintegral-sign-twist-Prym-and-non-CM-newquotients.md) 给实际双覆盖、反型新商及同一原差点；[R1919](R1919-original-nonintegral-denominator-divisibility-and-all-anti-packet-ranks.md) 给满 Weil 配对分支上的形式对应和实际商投影。
- [R330](R330-actual-discriminant-double-cover-and-persistent-central-zero.md) 给互补覆盖；[R1923](R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md) 给两个固定符号的大素数中央非零和原非整排除。
- [R1318](R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md) §3 给实际惯性符号及固定符号时的 Gaussian 域；[R119](R119-ramified-prime-gaussian-frobenius-square-bound.md) §3 的好特殊纤维 Frobenius 环论在 §5 使用，此处不挪用该条的分歧前提。
- Česnavičius–Neururer–Saha，[The Manin constant and the modular degree](https://arxiv.org/pdf/1911.09446)，Theorem 1.3、Theorem 4.6、Lemma 5.13：§2 使用原逐尖分母定理。root 与独审均核原文。

此条实际控制选定 CM 接触素的全部赋值；并未把接触集改成任意辅助素，也未把平方自由导子当作完整重数。一般二次扭仍可能没有挠投影，未入接触集的素、Gaussian 主二次型表示素及其余平方类继续保留。整、非整两支的全部异常素数投影都尚未证有限。
