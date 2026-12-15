# 原曲线的无穷素数问题

## 完成目标与当前状态

进行中（Astra-rank2-Sha-405cb21f-20261207 / 2026-12-07）。须证明一条固定的有理秩至少二曲线，对无穷多个不同研究素数 $p$ 有整个通常 $\Sha(E/\mathbf Q)[p^\infty]$ 有限。有限族亦可。**主目标未完成。**

主线 $E_{225}$，另有 $E_{37},E_{81289}$ 秩至少二。[旧页](notes/2026-12-10-open-before-original-finite-layer-and-cubic-field.md)、[GAPS](GAPS.md)、[交接](HANDOFF.md)、[索引](results.md)。

## 固定曲线的剩余问题

**统一缺口。** 固定秩≥2有理曲线或固定有限族，须在无穷不同p使整个通常Sha[p∞]有限。E225原c_p及整Sha长度已定，仍缺无穷c_p≠0。

**固定点的原首位。** R3842在固定level 3q²取g±=θ(νa^{p+1})、θ(νbar a^{p+1})；(g₊−g₋)/p除Hasse导数B后，真实good差等于两CM饱和转移，差仅固定socle w且原负泛函杀w。旧矩阵/torus展开成固定数域内有限CM点及微分，B_i=d_iB₀，故J=Σ(b_i/d_i)(g₊−g₋)(E_i)满足v_p(J)=1⇔原逆Rubin估值2⇒whole usual有限。R4651还给v(J)=v(r_q(p+1))全精度。R3846同度Jacobi/CM拉回使两J=(p+1)![u^{p+1}](σ²wp)^dQ_q(wp⁻³)乘固定η_q的单位幂；Q_q非零独立、Q_q(0)=0，原系数整，母germ非有限秩Picard–Fuchs。需另证这一个prime-index泛函无穷非零。

**全p原Artin格。** R3830的真实迹/Hasse同构、唯一socle及正色单位给M自由秩一、eK₊生成S、eH₊生成US、T为Gorenstein。两真实CM恒依赖，饱和δ=1；R4484两toric行Smith(t−1,t)，t=½vR(ρ⁻¹)。R3838令E=T/(U)，两权p普通支长m，则E/socE=k[v]/v^m×_k k[v]/v^m，偶socle使E^ι=k[t₀]/t₀^(m+1)。原a=b₁t₀+…，b₁≠0⇔上述原判据；负分子首层c_Qb₁σb₁t₀²H₊。m=2时平方在socle、普通支不可见，m=1全纤维平方零。坏时积分a∈rad(T)²、H₋∈rad(T)⁴US。原反色是c_Qaσa；不可把一般序换成clean二次序。

R3822在clean的T=A[U]、A=Z_p[x]、x²=Δ中保原a=a₀+a₁x、a₀∈pO，U坐标零；eH₋∉p²US足证usual有限，坏时全在p²US。k=vΔ=1时a₁单位给判据，一般须保nilpotent。R3826正色周期估值−k/2，真比在pA；R4456–60普通余切及Tor未证无穷clean。R3814–18短良算子/全p位同余范数与≫p/log²p个非零中心值，仍不界指定实p位。R3834全旧型混合theta在p/3+B有单位系数，不是native首位。

**同一复曲线的两旧色。** R4488以B=(-3,p)、判别式3p的同一权一Artin形式得真实箱B_q,j=s_q+ζ^(−2j)Z_q，s_q单位、v(Z_q)=t，差赋值一给whole usual有限。固定C与同一原轨道Z₀使六箱全外整。R4492已定β_q=L₂/L₀∈∛q·Q×，原(M₂/M₀)/β_q在H=Q(μ_{p+1})⁺的平方类为[2+r+r⁻¹]；每个p位赋值偶，首单位Legendre为(q/p)。类与符号不界原指定处深度。R3642、3782原反角/六比上界及R3810整六周期保留。

R4655原有理平方在所有m≥1满足r_q(m(p+1))²=G_p((1+z)^m−1)，G_p=T²U_p整有界；任意p|m亦保r/(pm)整及同一首平方。b重实际差分增益b+Σv_p(h_i)，可同时逼近原inverse值，但权高度未控。

**原乘积与高度。** R3698、4420、4599保原W与全部标记；R4627整数热权native乘子3^h≈Y²，h(Z)≤C3^h。R4631连续谱o(Y²)、完整离散Gram决定二择。R4639、4643删去3导子指数3的全部K-dihedral谱，但低导子真实旧3测试非零；R4647已证原充分深split及整个同时区间热行h(Z)=Θ(Y²)，k₀与区间无关、下常数依固定整行。勿再假定此原热族次二次。R4635以±144的a_m=0整行消元移外支撑到同一E，#E(X)≪_A X/log^A X，保所有native精度；代价exp(o(XloglogX/logX))仍大，稀疏不界指数。

**原全局类。** R3746、3754给指定BK格/交数，R3774全局p²可除与R3778两mixed首除零已闭；R4444条件Hida差未传原mean，R4412无条件十一列仍在。其余固定曲线、野层及一动机入口见下文与完整索引。

R3317、3321 对每个良素导子都取 $M_q$ 为 $q-1$ 去固定坏集，$J_q=M_q/\gcd(M_q,H_q)$。[惰性导子律](notes/2026-12-13-an-exact-law-for-the-untrimmed-tame-symbol-at-inert-conductors-and-an-identity-between-its-densities-and-those-at-fully-split-conductors.md) $\Pr(p^k\mid J_q)=(1+p^{-2})(1-p^{-5})^{-1}p^{-t_p-k}$，$t_p$ 为整个通常长度。已知 $J_q/\mathrm{rad}(J_q)$ 极限分布的支撑由且仅由有限主部素数生成。须证明该支撑不能有限生成。R3776、3780 表明，拟统一 $c_p$ 的定标一动机须包含原有理点的两个方向；有限列 Steinberg 辅助商及环类域上的除点均不能代替。

R3301、3305、3309、3313 的[固定半阿贝尔行列式](notes/2026-12-13-the-complete-prime-conductor-second-symbol-is-one-fixed-semiabelian-frobenius-determinant-times-the-same-local-scalar-without-any-reduction-group-exclusions.md)直接以原曲线计算：任意良素数 $q$，每个大素数幂 $p^a\mid q-1$，原二阶模符号整数 $H_q(g)=\sum_j\binom j2 F(g^j/q)$ 满足
$$
              H_q(g)=c_p\,\mathcal D_{q,p^a}(g)\bmod p^a,\qquad
              v_p(c_p)=\ell\Sha(E/\mathbf Q)[p^\infty].
$$
用同一固定 1-动机 $[\mathbf Z^2\to G]$ 的 Frobenius 减一取四阶行列式；$c_p$ 对所有 $q$ 及所有深度相同。须证 $c_p$ 在无穷多个 $p$ 上非零，或给出非零有理数统一这些局部标量。全分裂时行列式为两点 Weil 对数平方。R3305 只用约化第一不变因子和原整数的均值级数恰在成功素数平方有留数 $-1$ 的极点；须证明非有理性。R3310、3314、3318 的真实 CM 最小值判据检测更强的 $\Sha[p]=0$。

R3293、3297 给[两行等差素数](notes/2026-12-13-two-parallel-progressions-of-split-primes-give-arbitrary-scalar-multiples-of-the-full-integral-idempotent-and-the-true-winding-ideal.md)。一次选任意有限多个分裂研究素数，在每行三百二十四项的等长区段内对 $\langle T_nW,Y^\circ\rangle$ 交错求和，再把两行相加。指定交错算子为原幂等元的任意倍数时，区段值逐个独立跑遍 $p^{\ell\Sha[p^{a_p}]}\mathbf Z/p^{2a_p}$。仍须无穷多处至少有两个值。

R3306、3310 在[单个真惰导子 CM 值](notes/2026-12-13-the-exact-single-cm-selmer-length-the-least-number-of-inert-marks-attaining-the-local-lower-bound-and-the-density-of-the-true-two-prime-minima.md)扣除各局部项 $1/\phi(p^{b_i})$ 后，余量乘分歧指数为通常长度。达到基线所需的最少标记数是 $\dim\operatorname{Sel}_p(E/\mathbf Q)$。须在无穷多个 $p$ 找到真正双标记最小值，或在两标记的原混合矩上找到任一深度非零。

R3720–36 在密度一的普通研究素数上将两条单侧七幂塔的原通常群压回同一固定层，原两个 CM 类群栏也稳定。$2\le k\le\sqrt p/(\log p\,L(p))$ 的完整单侧类群模为零，对侧混合权只余一个局部 Euler 因子。须处理 $k=1$ 的平凡辅助角色。R3747、3751 的全驯范数已保留原估值，仍须控制其余分母。

R3285、3289 在同一完整曲线层取 $W=(1-W_q)(1-W_r)(T_7-8)\{0,\infty\}$，固定 $Y^\circ$。$q,r\equiv-1\bmod13d$ 时，$|\langle W,\{1/13,-1/13\}\rangle|=8$。[有理交数](notes/2026-12-13-a-uniform-integral-intersection-of-eight-and-a-real-lower-bound-for-the-simultaneous-resolvents-on-growing-levels.md) $I_t(z)=\langle(R_t^2+z)^{-1}W,Y^\circ\rangle$ 的整个分母可强迫增长，两两公因子精确为 $\prod p^{(2a_p-\ell\Sha[p^{a_p}])_+}$。须避开任意有限集合使公因子大于一。单靠实下界不够。

[四惰定正阶](notes/2026-12-13-the-explicit-definite-quaternion-order-all-signed-norm-theta-series-and-a-128-cusp-test-for-the-four-inert-native-central-values.md)的有号范数 theta 在整个剩余包中的投影，模 $p$ 非零可证 $\Sha[p]=0$。须在无穷多个 $p$ 各取四个惰素数，使两正两负的真投影非零。未投影首项恒为单位。R3290、3294 的真塔公式对提升成立，须控制原曲线上的项。R3743 双边阵末 Smith 因子给平方自由整除链，须证无穷多次严格增长。

R3273、3704、3708 同一组 $q,r$ 在任意有限个分裂素数上同时达到最小长度。R3277、3281 令 $D=\prod p^{a_p}$，$a_p\ge2$，在这一个经典模曲线层上取双新符号格 $L$ 和[一个整算子](notes/2026-12-13-one-prime-in-a-fixed-integral-hecke-operator-presents-the-whole-cyclic-winding-test-simultaneously-at-arbitrary-depth.md) $R_t=P(T)(T_t-2)+3P(E)$。$L/(D^2 L+R_t^2 L)$ 为 $D^2$ 阶循环群，固定绕行路径 $w$ 的阶恰 $\prod p^{(2a_p-\ell\Sha[p^{a_p}])_+}$。仍须对任意有限删除集使支撑在其外的某个 $D$ 上 $w$ 非零。

[单一路径的整格定义](notes/2026-12-13-a-single-fixed-path-in-an-exact-cyclic-quotient-by-pairs-of-old-hecke-differences-at-all-the-prescribed-study-primes.md)中可用所有旧 Hecke 差的二重乘积代替 $R_t^2$，不需要求出 $t$。R3712 有预给小分母的真单位闭路，也能指定小分母同时消失。R3266–78 证明固定标记的总整交数稳定，但同一剩余系统的两个不同本原项可一深一浅。需要在指定剩余系统和指定正符号上证明原路径不属于该像。
 
另有 R3715–23 的[本原正 Hankel 阵](notes/2026-12-13-ordinary-finiteness-primes-as-actual-divisors-of-a-primitive-positive-hankel-matrix-and-the-exact-first-smith-index-of-every-inner-disk.md)。须迫使第四或第五 Smith 因子在有效范围内出现无穷多个不同的普通素因子。其最小子式严格为正，已知每个素数的最终斜率，均不直接给出所需的素支撑。

R3265–69 [一对真 Steinberg 处](notes/2026-12-13-one-split-and-one-inert-steinberg-place-always-attain-the-full-minimum-and-realize-the-original-truncated-sha-as-an-entire-rank-zero-group.md)即给整个通常截群。每个大分裂 $p$、每个 $a\ge2$ 有无穷多组一分裂一惰性 $q,r$，使全正号新形式 $g$ 的整个 Selmer 群恰是原 $\Sha[p^a]$，两处单值化赋值恰 $a$。R3234、3700 给 $v_p L^{\rm alg}(g,1)=2a+\ell\Sha[p^a]$。须无穷多个 $p$ 各有一层真值 $<4a$。已知每个 $p$ 均能得到非零真值，单纯非零不足。

[二步扩张的变形公式](notes/2026-12-13-a-two-step-galois-extension-and-the-exact-change-of-the-last-selmer-lifting-obstruction-under-genuine-steinberg-raising.md)以旧 $\operatorname{Sym}^2 E[p]$ 中心交换子控制最后一层提升障碍，短因子无影响。R3273 密度下界与 R3708 联合同层已证。R3218、3222、3226、3230 在真反圆层以原始点实现给定类，R3238、3242 已在有理数域的经典模 Jacobian 中特化可见，仍需排除可除子群。R3246 在固定二次扭有真原始全局 Heegner 生成元与单位中心。须转回原正号中心，控制其额外整除。

R3261 [原热函数与整相容单位](notes/2026-12-13-two-actual-norm-compatible-units-of-the-heat-disk-and-the-exact-linear-term-of-their-twisted-division.md)在两个除法解的一次项精确给出 $t_p$。R3691–99 正权可控多数驯槽，同一原函数的四导数商有两两互素的外部支撑，R3703 给真二阶的整窗口，仍须原中心非零。

R3249–57 普通处有[精确二步迹](notes/2026-12-13-a-weight-four-eigenvalue-for-the-exact-frobenius-trace-and-recovery-of-the-entire-ordinary-angular-obstruction-from-arbitrarily-sparse-cartier-extractions.md) $T^2 dV=c\,dV$，$a_{p^2n}\equiv c a_n\bmod p^{1+v_p(n)}$。任意稀疏的 Cartier 抽取乃至归一极限经反向真迹都恢复 $h+\min(h,t_p)$。待在无穷多个 $p$ 各找一个 $h$ 使之小于 $2h$。R3198、3202、3206、3210、3214 把通常 $\Sha[p^a]$ 单独实现为双 Steinberg 正号新形式的截断 Selmer，仍须压低其长度。R3472–88、3675–87 真二阶有 $\gg\sqrt p$ 个非零驯角；可用固定低次源、短同源路及两个纯伴随，仍须平凡角。

阶乘权及热迹给两条同一原导数的检验。普通处令 $R_{h,b}$ 为 R3257 的有限标量，$h\ge1$，$b$ 可任意大。因 $v_p(R_{h,b})$ 截至 $2h$ 恰是 $h+\min(h,t_p)$，故需 $\exists^\infty p\, \exists h\ge1:\ v_p(R_{h,b})<2h$。另一充分命题是存在无穷多不同 $p$，在 R3214 的双正分支上模 $p$ 的通常 Selmer 维数至多一。这里只剩原 $\Sha[p]$，两条有理点均已除去。R3476–3488 排除全部驯角一起消失，并控制任一短子群上的限制。R3683 的 $S_2$ 全部复嵌入有平方根量级，但指定嵌入之外在研究素处有真分母。尚无结论能在这些非零角中指定平凡角色。

R3241 原 $H$ 换周期坐标即为代数函数乘第一周期平方根。R3245 [原函数的初始整性](notes/2026-12-13-the-first-denominator-of-the-actual-period-primitive-is-quadratic-at-inert-primes.md)在惯性 $p$ 恰到 $p(p+1)-1$ 次。置 $h=(p-5)/2$，须无穷多处使 $[t^h]\mathcal U/(LPq)$ 为单位。所有原函数共振项的分子都在首段模 $p$ 消失，所需的是除 $p$ 后首项与低项之和。R3194 一枚小 Hecke 多项式给真实双射线整基，同余阶商给原 $p^a$-Selmer。R3464 完整加性余类就是反侧单点值，R3659 一次整迹保留原所有位，R3663 反侧全方阵有精确互易性，原中心仍缺。

R3186 [惯性 Frobenius 图](notes/2026-12-13-the-exact-gaussian-correction-along-supersingular-frobenius-translates-and-a-linear-degree-interpolation-of-the-original-first-digit.md) $[a]+F$ 的原拉回至 $p+1$ 阶恰为 $C(az)\exp(-45\kappa az^2)$，$0<Na<p$ 中至多 $(p-5)/2$ 个首位为零。R3237 [固定有理热原函数](notes/2026-12-13-a-common-heat-primitive-for-the-supersingular-graph-polynomials-and-paired-terminal-coefficients-at-both-types.md)截断恰给这些插值多项式，第二次归一后两型 $r=(p-\chi)/6$ 和 $2r$ 处同测首导单位性，$2r+1$ 处恰一位分母。仍须无穷多处使 $j_r$ 为单位，或在无穷多处直接证 $t_p<\infty$。R3233 真全整环指数须有次指数超额，一般根式可处处不分歧。

R3190 纯野反射域上实际秩零迹核的有限通常群在自伴旋转下同时检测各层原 Selmer，须界其一次核。R3444–56 真非挠平移有高秩及私有外素，原点反侧旧积分的无限连续对数矩也非零。R3643–55 给出真实相位、反侧全角与高导互换，仍须剥离反侧 Frobenius 因子后识别原连通一导。

R3229 由[原九十次截面的单项导数](notes/2026-12-13-a-single-real-quadratic-unit-detects-both-usual-primary-sets-by-all-the-ramification-of-one-cyclic-extension.md)构造实二次单位及次数 $m=\prod_{p<j}p^{2v_p(j!)+1}$ 的循环扩张（仅取保留素数）。其全部相对分歧都在 $m$ 上，分解群等于惯性群，阶为 $p^{(1+v_p(j!)-t_p)_+}$。无穷多个通常主部有限等价于这些扩张的分歧素数个数无界。R3225 的普通根式判别式超额须次指数衰减。R3182 有限整范数见证的次数代价可达下界。R3635–39 有原反侧纯极插值的精确 Smith 因子和旧单位行，R3440 实际相位有本原外素，仍须连接未平移的原角一导。

R3221 [有理二项式](notes/2026-12-13-one-irreducible-family-of-rational-binomials-reads-the-native-contacts-simultaneously-at-all-ordinary-primes.md)在同一权读出每个 $p-1\mid k$ 的大分裂素数处的原接触。须无穷多处使 $Z_k$ 不是局部 $p^{4v_p(k)+3}$ 次幂，允许 $k$ 变化。R3213–17 整权原尺度根均在半径四十五外，固定代数曲线只中有限个整权标记点。R3209 任意整矩修正不能把逆改成整函数。

R3416–36 非挠平移首核的联合射影高度在 $R\le p^{1/4-\varepsilon}$ 内对密度一同时渐近可加，仍缺原二阶非零。R3607–31 真源有单位横向，辅助塔可精确保存完整层并压低平均复对数，尚须排原迹相消。R3162–78 整范数可经一次与整个可解闭包不交的无限基变换在指定塔上全层实现，有限见证次数须吸收 $p^{e-1}$，须排除降回原域的损失。

R3205 在 $E_1$ 的九十次原截面上构造了[单一有理级数](notes/2026-12-13-a-single-rational-physical-theta-inverse-whose-denominator-primes-are-exactly-all-primes-of-finite-usual-primary-outside-a-fixed-set.md)，以范数一群的整值插值在普通处取二阶逆，在惯性处取一阶逆。除固定旧素，它的分母素支撑恰为 $E_{225}$ 整个通常主部有限的素数集。待证该支撑无限。

设 $t_p$ 是两型原角导数的赋值，$r_p=p-\chi_{-3}(p)$，$m=\lfloor H/r_p\rfloor$。普通处记 $b_{H,p}=\max(\{0\}\cup\{j+v_p(j):1\le j\le m\})$，惯性处记 $b_{H,p}=m+v_p(m!)$。物理坐标前 $H$ 项的旧素外最小公分母为 $D_H=\prod p^{(b_{H,p}-t_p)_+}$。足够证明 $\log D_H/H$ 无界，或其极限不属于相应权重对数的任何有限子和。复 Gevrey 阶恰为一半，故不能直接套用收敛芽的代数化判据。

R3197 全体 Cartier 迭代同时微分代数独立。R3201 原 $G$ 上的单一有理级数准确实现 R3400 每阶分母。R3404–12 须对任意有限删除集排除居中代表为零。R3154–58 控制大量真迹，但仍缺指定角色。R3595–99 旧 Fermat 项非零，须排低权抵消。


R3189–93 须无穷多个分裂素数使原四次逆的 Cartier 首指数为负。R3396 可测全级数首层半径。R3157 须截断三阶矩超对数幂。R3161–77、3372 须最短 $|H_4|<p^2$ 无穷次。R3117–33 须 $B_1=p+12$ 或 $p\le U<p^3$。R2678–2710、2721–69，须任意 $4\mid M$ 有 $q\equiv-1\bmod M$ 真张量非零。R2746–2809 须造同域低点，R2814–3074 须界类群，R2641 须界不变量，R2680 须余维二。

R1944、2110、2113 待证。R2132、2306 界塔导长，R2318–52 界一次局部虚单位维数至二。R2273、2301 证真矩非零。R2287–98 界负号不动群至一。

R2313、2319 须原导数和非整。R2335–51 须控外分母。R2346、49、53 界外素与真因数层，R2350–57 须省一次因子。R2549–53 须由半下标单位排旋转解。R2372 须界极小域树。R2304 须界 K3 单剩余，R2325、R2333 须排相容满范数塔。R2337 须界局部可解对的指标缺口。R2344–68 固定本原方向单处扭的相对密度须超过 $p^{-2}$。

[两个指定对数、整壳、完整除点、固定热核、惯性端点及负十一原轨道的完整问题](notes/2026-12-13-open-original-division-points-heat-and-inert-questions-before-the-period-trace.md)

## 分裂导子的二阶矩和点范数

固定 $E=E_{225}$。令 $q$ 在 $K=\mathbf Q(\sqrt{-3})$ 分裂，$m=(q-1)/6$。取模单侧素理想的整条带标记射线轨道 $b_l$，先固定循环生成元，记 $V_i(q)=\sum_l\binom li b_l$。[同时整除](notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md)给出所有充分大的 $p^j\parallel m$、$p\nmid\#E(\mathbf F_q)$ 中原通常主部无限者的乘积整除 $V_2,V_3$ 及其共轭，适用于普通和超奇异两型。[适配的正密度导子](notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md)上二阶矩在模 $p^j$ 的赋值恰为原群总长度截至 $j$。

**待证命题。** 无穷多个不同 $p$ 各有一个上述 $q$ 和一个 $p$ 上方位置使 $V_2(q)$ 或 $V_3(q)$ 不被 $p^j$ 整除。适配导子对每个 $p$ 存在，尚缺足以排除无穷长度的上界。仅在非平凡角色上非零不够。

另取 $F=\mathbf Q(\sqrt{-71})$ 或 $\mathbf Q(\sqrt{-239})$，$p$ 充分大并在 $K,F$ 分裂。令 $T=\Sha(E/\mathbf Q)[p^\infty]$，$\delta$ 为其余秩，$s_i$ 为其模可除商的成对长度从小到大的部分和。在 $F$ 的平方自由环类导子上只用好素数 $q$，要求在 $F$ 分裂，$p^B\mid q-1$ 且 $p\nmid a_q-2$。[真实 Heegner 迹等式](notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md)适用于全群环。取次数 $p^B$ 的循环子域 $D/F$，$N$ 是全迹，$M_D=E(D)^\wedge_p$。以下各项在一个这样的 $p$ 上均与 $T$ 有限等价。

1. 某深度某条满轨有 $[\ker(N|M_D):\mathbf Z_p[G]P_D]<p^{2B}$。满轨指导子迹 $P_D$ 的有理轨道维数为 $p^B-1$。[最小指数](notes/2026-12-10-the-minimum-index-of-one-actual-heegner-orbit-in-the-entire-cyclic-trace-kernel.md)的赋值在[每个深度](notes/2026-12-10-the-cyclotomic-filtration-of-the-minimum-orbit-index-and-every-cyclic-capitulation-factor.md)为 $B\delta+2\sum_i\min(B,s_i)$。
2. 某深度的所有满轨域都有 $NE(D)\not\subset p^B E(F)$。[最大通常限制核](notes/2026-12-10-exact-largest-cyclic-capitulation-and-smallest-point-norm-at-every-depth.md)长度为 $B$ 和原总长度一半的较小值。
3. 对某个 $B$，在导子只用 $q\le X$ 的全部相异次数 $p^B$ 循环域中，不要求满轨，满足上述点范数条件的[比例上极限](notes/2026-12-10-the-original-divisible-corank-from-the-frequency-of-one-nonzero-point-norm.md)大于 $1/2$。原群无限时每层至多 $(1+p^{-1}+p^{-2})/p^2$。[两导子四斜率](notes/2026-12-10-a-two-prime-density-gap-using-four-ordinary-point-norms.md)也有单独的密度间隔。

**待证命题。** 对无穷多个研究素数实现其中任一项。[固定驯域的紧普遍范数](notes/2026-12-10-the-universal-compact-norm-and-the-entire-divisible-capitulation-kernel-in-a-fixed-wild-tower.md)及[野一阶矩](notes/2026-12-10-the-full-wild-first-moment-of-relative-points-at-linear-depth.md)能在反分圆塔中描述原可除限制核，还需在原点群控制迹。

## 整个相对点格的双导数

在 $F=\mathbf Q(\sqrt{-11})$，原曲线 $E=E_{225}$，取普通且各 $v\mid p$ 约化无 $p$ 挠的充分大素数，含在 $F$ 与 $\mathbf Q(\sqrt{-3})$ 全分裂的充分大素数。写 $T=\Sha(E/\mathbf Q)[p^\infty]$，$d=2+\dim T[p]$，原余秩 $\delta$，$w=\ell(T/T_{\rm div})/2$。若 $d=2$ 则该处已过。取精度 $b$，用[余维三构造](notes/2026-12-10-all-original-finite-level-selmer-classes-in-one-compact-orbit-over-a-deep-split-field.md)的分裂域 $D$ 及反分圆层 $F_m$，令 $L_m=DF_m$。任意足够大 $a$ 和 $m\ge a+b$，[一个实际点](notes/2026-12-10-one-high-wild-point-orbit-represents-every-original-selmer-class-at-each-prescribed-precision.md)的共轭模 $p^b$ 同时表示整个原 Selmer 群，包含有限项和可除项。域随精度变。

**等价待证命题。** 无穷多个上述 $p$，各有一组精度、域、层及 $V\in E(L_m)$，$\operatorname{Tr}_{L_m/L_a}V=0$，使某个分裂坐标 $i$ 满足
$$
  \sum_{\mathbf u,h}u_i\lfloor h/p^a\rfloor\,
            \boldsymbol\sigma^{\mathbf u}\gamma^h V\ne0
                 \quad\bmod p^b E(L_m).
$$
这里 $\gamma$ 是野层生成元，$\boldsymbol\sigma$ 是驯层各生成元，各指数取最小非负代表。[全点格矩公式](notes/2026-12-10-the-exact-first-moment-of-the-entire-relative-point-lattice-and-a-double-derivative-test-for-usual-finiteness.md)给双导数的总像为 $p^w$ 倍有理点平面（$\delta=0$）或零（$\delta>0$）。$b>w$ 时首个有像的驯次数恰为 $\delta+1$。可以取任意实际相对点，不需要给定 Heegner 系统原始。缺的是无穷多个素数的驯一次实际非零。

## 分裂导子与原通常群

仍取 $E=E_{225}, F=\mathbf Q(\sqrt{-11})$，令 $S_a=\operatorname{Sel}_{p^a}(E/\mathbf Q)$，$M$ 为有理点平面，$T=\Sha(E/\mathbf Q)[p^\infty]$。在 $q$ 分裂于 $F$，$p^a\mid q-1$，$a_q-2$ 为单位时，可用次数 $p^a$ 的分裂导子域。其二次提升障碍与负号生成元配对给 $l_q$。用[任意泛函](notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md)取两处在 $M$ 上互为坐标行。双循环域的通常有限层 Selmer 群 $Y$ 有[交集等式](notes/2026-12-10-the-original-usual-primary-at-every-precision-as-an-intersection-of-two-rotated-field-selmer-groups.md)
$$
 z_1(Y[z_2])\cap z_2(Y[z_1])\simeq T[p^a].
$$
**等价待证命题。** 无穷多处 $p$ 各有某一层 $a$ 使上述交集被 $p^{a-1}$ 杀掉。换不同的一对导子不改变该判据。

[混合有限与奇异比较](notes/2026-12-10-the-split-tame-heegner-trace-reads-the-original-inert-scalar-at-every-precision.md)及[两导子极化](notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md)给出
$$
 \partial_z R_{J,v}=\eta_p\prod_{q\in J}(a_q-2)\cdot
                 \mathcal J\big(\sum v_q l_q|_M\big),\qquad
            v_p\eta_p=v_p\gamma_p.
$$
这里 $R_{J,v}$ 是实际迹，$P_{J,v}$ 是其次数 $p^a$ 域内的整迹零点格。**充分待证命题。** 无穷多个 $p$ 各有一组导子与一个深度使 $R_{J,v}\notin z^2P_{J,v}$。[非挠的分裂迹](notes/2026-12-10-many-split-acyclic-conductors-with-nonzero-prime-order-traces-and-a-middle-derivative.md)给无穷多个 $p$、每个 $p$ 幂次多条 $q$ 使深度一的整除阶小于 $(p-1)/2$。这离阶至多一仍有距离。

## 纯深环类域的点与可除群

[R1683](results/R1683-a-perfect-finite-plane-in-the-pure-deep-tower.md)–[R1688](results/R1688-six-pairs-sharing-a-conductor-in-residual-dimension-four.md) 使 $n=\dim T[p]>0$，$n+2<p$ 时可取 $n$ 条惯性导子和深度 $a$，保留预定自由平面，并以斜率指定平面里的每条满阶线。迹零簇的可除 Selmer 对偶自由秩一，有限商为一对满深度因子。$R/z^n$ 的 Kummer 阶精确为 $p^{a-\min(a,c)}$。$c=0$ 时点群实际充满各层。待证的是原群 $T$ 没有无穷项；即使给定任意一条原类的限制消失域，也要区分其在 $T$ 中是否可除。

## 负十一环类域的原群检验

对 $E_{225}$ 写 $T=\Sha[p^\infty]$，$n=\dim T[p]$。无穷多处 [R1651](results/R1651-a-no-loss-heegner-flag-in-every-residual-dimension.md) 有 $n\le b_i<(p-1)/2$，$n=0$ 已过。[R1652](results/R1652-terminal-heegner-lines-and-the-exact-localization-rank.md) 的末端域还需正号可实现局部缺陷至少 $n-1$ 维。R1667–68 给原一次标量赋值 $c+\sum a_i$，任一深度有任一导数非零则 $c$ 有限，仍须排除原无穷长度。

**待证命题。** 无穷多处 [R1677](results/R1677-the-two-reduced-groups-over-a-prescribed-rational-line.md) 的有理点严格线域里，两符号通常群除去可除部分后生成元个数相等。无需导数非零，负号恰有 $n$ 个，正号少原余秩个。R1675 的辅助缺层全是可除群，故生成元应在有限商上计数。

[原有限层检验及导数问题 R1595–1644](notes/2026-12-13-original-finite-level-and-derivative-questions-r1595-1644.md)

## 固定惯性曲线、固定普通曲线和两曲线族

[逐项的定义、分母与未闭命题](notes/2026-12-10-original-fixed-inert-and-ordinary-tests-and-the-two-curve-family.md)保留原整数偶球、同一 CM Frobenius、两曲线十三平移和原解析矩阵。须无穷多惯性 $p$ 的某一层真实二次矩不满足增强整除，无穷多处普通 $p$ 的完整一阶矩非零，或在两条固定曲线中至少一个原端点非零。保留原标记及完整投影。