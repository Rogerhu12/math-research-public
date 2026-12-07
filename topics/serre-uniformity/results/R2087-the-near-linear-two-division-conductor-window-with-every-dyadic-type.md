# R2087 — 同一二挠号域的原分歧三角与近线性导子窗

2026-12-07（台北），Astra-serre-272e3495-20261206。冻结源：
2efb49973d67f5744ce4f81b6ab3db4a52c0580b
（blob 0b15f7db1ed908d9539f3cbbcf9c6ed7decb2367）；
68eed0042e46b9541a5d12c5afefce9949e000c0
（blob 9849588df15e3d57035b014b1be90b0d78eccab9）；
56930a167f7a39b4ff15c0cdc802343b2340cefd
（blob 939fc21ed21c22ac2200e69ac14130ff74120add）。
三文全文根审。以下把一般二处构造、相关有限表示核心和偶分量补证完整合并。

## 原输入和结论

设非 CM \(E/\mathbf Q\) 在原 \(p>37\) 异常，实际非裂 Cartan
正规化子号域与二挠号域相同：
\[
 K=k=\mathbf Q(\sqrt{J-1728}),\qquad J=j(E).
\]
设真正的三次扩张 \(\mathbf Q(E[2])/k\) 在 \(p\) 分歧。
置 \(D=|\operatorname{disc}k|\)，\(f\) 为其任一非平三角的去 \(p\)
环类导子，**包含二、三因子**。则对每个 \(\epsilon>0\)，
所有充分大的原输入均满足
\[
                     \boxed{\sqrt D\,f>p^{1-\epsilon}}. \tag{2087.1}
\]

允许全部有理分母、任意二进分裂/惰性/分歧及约化类型，
也不假设二挠三次域与原旋转三次域不同。
\(p\) 处分歧迫 \(p\equiv2\pmod3\) 且 \(3\nmid v_pJ\)，
故 \(J\) 非有理立方。没有覆盖 \(p\) 处三角平凡或不同原号域的分支。
证明用变化环类数的 Siegel 下界，目前不提供有效数值阈值。

更具体地，先证明
\[
              \sqrt D f\le p^{1-\epsilon}\ \Longrightarrow\
              J\in\mathbf Z. \tag{2087.2}
\]
再由 R2086 在同一原整数点上消费该窗。若 \(K\ne M=\mathbf Q(\sqrt{-3})\)，
原活动三次根基 \(A\ll pf\)，而 R2086 给 \(DA\gg_\delta p^{4-\delta}\)。
小窗却给
\[
       DA\ll pDf\le p(\sqrt Df)^2\le p^{3-2\epsilon},
\]
矛盾。若 \(K=M\)，原二号亦为 \(M\)，R2040 的另一奇接触根基平凡，
其 \(p^2\ll A\log^5(2A)\) 与 \(A\ll pf\) 直接矛盾。
两篇早期有限表示冻结稿末端的 \(5/6\) 指数是使用旧 R2042 的消费者；
它在本条已由正式 R2086 提升到 (2087.1)，不另作一个新增结论。

## 一般二处、两分量和实际秩零

取每一个真实物理 \(\kappa\in\widehat C\)，
\(C=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times\)，及 \(z=\theta^{\pm1}\)，
在同一完整二标与 \(p\) 标记上构造 \(\Omega=z(\kappa\lambda)\)。
[Furio–Lombardo，Theorem 1.5，原页3](https://arxiv.org/pdf/2305.17780#page=3)
给 \(p>37\) 的原异常像恰为整个正规化子，故全局
\(\lambda(G_k)=C\)；这不是从局部惯性满推出。
该原文已直接核读。若两个三次域重合，真 Galois 像在物理循环
deck 群中可有指数 \(t=3\)，仍保留 \(\sigma Z=u^tZ\) 与
限制后的实际 \(\Omega\)，不把该角色错误地当作满阶。

在 \(B_{p,\infty}\) 的所有非 \(p\) 地方统一用球形表示，
在真完整导子 \(a=f_\Omega\ll f\) 的环类格点测试。
R2085 的全部极大序计数给孤立的正规化 CM 类。
若 \(p\) 型为一或二次、全局可能含一维范数表示，
环类列的支持至多 \(h_a=o(p)\)，而极大序类数至少
\((p-1)/12\)；范数线在每类均非零，故孤立列仍有真 cuspidal 分量。
二处的物理标准型来自同一球形系统的主二级旧拷贝；
两非平 \(A_3\) 权都读同一原尖的非平 \(U_2\) 首槽。

偶阶源保留完整算术曲线的两个几何分量；点所在分量使用
\(\deg(j_i)P-j_i^*\infty\)，另一分量置零，整个除子随
\(\sigma,u\) 一起交换。只对真实 \((g,\Omega)\) 使用秩零。
\(\Omega\) 为一或二次时分成两个有理 Dirichlet 扭并用 Kato/Nekovář B(a)。
额外 CM 二次域包含在偶二面体域时，通过两个虚二域的实二次子域
做 Mackey 分解和两次 CM Hilbert 诱导，使用 Nekovář B(c)；
辅助完全裂的好素在惯性上给一个特征值一、另一个无限阶。
原 Theorem A/A′/B(c) 已直接核，不假定实二次底域满足奇次数条件。

## 相关有限型怎样排掉同一个原极点

原 \(p\) 惯性缺陷为三或六，最小判别式赋值
\(\delta\in\{2,4,8,10\}\)。R294 的实际同框公式在全部 \(C\) 上给
\[
 B=1-\delta(p^2-1)/12
   \equiv1+c(p+1)/3\pmod{p+1},\qquad
 \beta_0=\tau^{\pm1}\kappa^B,\quad \tau=\theta_p\ne1.
\]
只测试这些相关 \((\beta_0,\kappa)\)，不独立平均两个角色。
在一个原极点 \(q>p+1\) 上，统一全 \(2p\) 标记、原根和原频率 \(b\)；
真实秩零和整首项给每个供给对的 \(e_b e_\kappa=0\)。

四维有限 Weil 表示在两对称平面上分解。由
[Gurevich–Hadani，Theorem 2.2 与 Appendix A](https://people.math.wisc.edu/~sgurevich/YACHA673.pdf)
的真非裂环面重数，中心权 \(\psi\) 的下降型恰为
\(W_{\eta\beta}\)，物理权恰为 \(\gamma/\beta\)。
根已直接核该原定理/附录及冻结稿的椭圆迹公式。
固定 \(\gamma=\eta\tau\)，供给对占三次权中的至少两项。
同一 Schrödinger 向量 \(\delta_x+\delta_{-x}\) 的像是
\(A_v=W(v)+W(-v)\)；两项的相位相同，且 \(A_v\) 可逆。
若剩余像只在一个三次权中，则 \(\phi\) 及 \(A_v\phi\) 都是三旋转本征向量。

在一个 Heisenberg 基中，两协变关系给
\[
 f(n+1)+f(n-1)=\lambda(z+z^{-1})f(n),\qquad
 s\{zf(n+1)+z^{-1}f(n-1)\}=\lambda^2(z+z^{-1})f(n),
\]
其中 \(z=\varepsilon^n,\ s^2=\varepsilon,\ \lambda^3=1\)。
消元和相邻槽兼容迫一个非零有理式恒等式在每个非零槽成立；
清分母后度数至多八，加例外槽后支持至多十二。
第一递推却不容相邻两零，故支持至少 \((p+1)/2>12\)，矛盾。
所有分母和有限群阶都是此同一 \(q\) 的单位；
这给 (2087.2)，再完成上述同原曲线的整数消费。

## 新旧范围

R2085 的二处好扭小窗、R2079 的相应二惰子窗在本条所加
\(\theta_p\ne1\) 前提下被包含。新增是接近 \(p\) 的全分母整性范围，
以及二处分裂/分歧、两三次域重合、偶阶全算术分量等真正原输入。
它不提供 \(\sqrt Df\) 的反向上界，故变化大导子和其它分支仍需处理。
没有新增原异常素数扫描。

## 完整证明一：任意二处与重合三次域

### A spherical dyadic test on the actual two-division and rotation marking

Let $E/\mathbf Q$ be a non-CM curve with $J=j(E)$ and an original exceptional nonsplit-normalizer prime $p>37$. Assume its normalizer field $K$ equals the imaginary quadratic sign field $k=\mathbf Q(\sqrt{J-1728})$ of its two-division. Suppose the cubic extension $H_2=\mathbf Q(E[2])/k$ ramifies at $p$. Let $D=|\operatorname{disc}k|$ and $f$ be the conductor away from $p$ in the ring-class sense of either cubic character $\theta$ of $H_2/k$.

For every $\epsilon>0$, all sufficiently large original inputs in this branch satisfy
$$
                         \sqrt D f>p^{1-\epsilon}.                   \tag{1}
$$
In particular, the bound includes nonintegral $J$ and arbitrary dyadic behavior. There is no assumption on the intersection of $H_2$ with the projective $p$-division field over $k$. We first prove integrality throughout the opposite window, and then use the original noncube conductor inequality.

Throughout the proof $p$ is inert in $k$. The ramified $3$-part of the two-division at $p$ requires potential good reduction with semistability defect $3$ or $6$ and $3\nmid v_pJ$; these are the $j=0$ supersingular reductions, so $p\equiv2\bmod3$. Write $C=\mathbf F_{p^2}^\times/\mathbf F_p^\times$, $N=p+1$, and let $\lambda:G_k\to C$ be the original full rotation. For $z=\theta^{\pm1}$ and every physical $\kappa\in\widehat C$ put $\Omega=z(\kappa\lambda)$, and denote its field by $H/k$. Fix the original simultaneous two-mark and projective $p$-mark for all $(z,\kappa)$.

## 1. The family when the two cubic fields coincide

Use the entire arithmetic modular curve for the kernel of the deck character $\chi(c,t)=z(c)\kappa(t)$ on $A_3\times C$. Let $u$ denote a generator of its cyclic deck group of order $m=\operatorname{lcm}(3,\operatorname{ord}\kappa)$. By [Furio–Lombardo, Theorem 1.5](https://arxiv.org/pdf/2305.17780#page=3), a non-CM elliptic curve over $\mathbf Q$ at any $p>37$ has image either $\mathrm{GL}_2(\mathbf F_p)$ or the full nonsplit Cartan normalizer. Hence $\lambda(G_k)=C$, irrespective of the size of local inertia at $p$. The ramified cubic character also gives the full $A_3$ image. The image of the original $G_k$ on the two marks is subdirect in $A_3\times C$; a proper common quotient has order precisely $3$. Consequently its image in $\langle u\rangle$ has index $t=1$ or $3$. Its order is $m'=m/t$, and $H/k$ is cyclic of that order. Complex conjugation acts by inversion, and has order two. If $m$ is even, then $m'$ is even. The determinant of the marking kernel ranges over the squares, and the quadratic field of constants of its two geometric components is $\mathbf Q(\sqrt{p^*})$, $p^*=(-1)^{(p-1)/2}p$. This constant field is genuinely contained in $H$, since the unique quadratic character in the rotation, the Legendre symbol of its determinant, remains visible on the image of odd index $t$. If $m$ is odd the determinant of the kernel is full.

The physical relative character need not be primitive on the *full* deck group after restriction to $G_k$. What is needed at the original point is the following equality. A generator $\sigma$ of $\operatorname{Gal}(H/k)$ can be taken to satisfy $\sigma P=u^tP$. Within the full arithmetic Jacobian use $Z=[d_iP-(j|_{X_i})^*(\infty)]$ on the component $X_i$ of $P$ and zero elsewhere, where $d_i=\deg(j|_{X_i})$. Then $\sigma Z=u^t Z$. The deck $u$ is an arithmetic correspondence over $k$; on all components it comes from right change of the full marking by an element of the normalizer of the kernel. Thus the projector $e_\chi$ commutes with $G_k$ acting on the actual abelian-group points, with coefficients considered as representation scalars. After applying any of the marked modular maps to the modular abelian variety $A_g$, the class $e_\chi Z$ has Galois character $\chi(u)^t=\Omega(\sigma)$ or its inverse according to the pullback convention. The projected rank-zero relation requires exactly finiteness for this restricted character. This proof works when $t=3$, including $m'=1,2$. It also handles the case that $\sigma$ exchanges the two components, since $\sigma D_i=u^tD_i$. In recovering the cusp difference by Manin–Drinfeld one compares cusps in the component of $P$.

## 2. A single dyadic spherical type permits every local character

The conductor $a=f_\Omega$ away from $p$ satisfies $a\ll f$ for all $(z,\kappa)$, with an absolute constant. At $q\ge5$, $q\ne p$, finite projective inertia of order three occurs only at geometric order three or six and is already ramified in the cubic extension of $E[2]$. At geometric order four the generator acts on $E[2]$ as a transposition; $k$ is ramified and projective inertia over $k$ is trivial. At a potential pole projective inertia in the original $p$ rotation is trivial. At $2$ and $3$ projective inertia for a potentially good curve has order at most $24$, and finite order characters of uniformly bounded exponent of the unit groups in the finite list of quadratic local algebras at those primes have uniformly bounded conductor. A potentially multiplicative place again gives trivial projective inertia. The character $\theta$ has order three, so its own dyadic contribution is also bounded. These observations apply when $2$ splits, is inert, or is ramified in $k$.

Use $B_{p,\infty}$ and the *spherical ambient representation at every finite prime away from $p$, including $2$*. In its Brandt column at each $q\ne p$ take the vertex of the lattice with multiplier order $\mathcal O_{a,q}$ and average its translates with the actual character $\Omega_q$. This includes the full $2$-part of $a$; the spherical vector is invariant under the stabilizer of the chosen vertex, whose intersection with $k_q^\times$ consists of the appropriate order units times rational scalars. Globally the column is indexed by the ordinary proper ideal classes of $\mathcal O_a$, with the fixed $p$-unit test of type $\beta_0=\Omega_p$. At $p$ the local torus is the unramified quadratic field, and the quaternionic division unit action of weight $\beta_0$ is the same as in the previous two notes. The full conductor, including wild contributions at $2,3$, determines the class weights. There is no divisibility requirement on $a$ in this construction.

Let $\sqrt D f\le p^{1-\epsilon}$. The oriented optimal-reduction count at $r=n=1$ from the two-wild-places note applies with this $a$ and the full maximal level away from $p$. Its proof uses only the oriented CM axis in the supersingular endomorphism order and the multiplier order. The norm parameter is $Z_0=Da^2$; the nonparallel trace is $-2Z_0+jp$, $0<j<4 Z_0/p$. The count of classes having a nonparallel collision is $O(p^{o(1)}Z_0/p)$, while $h_a\gg\sqrt D a\,p^{-o(1)}$. The tangent orientation excludes the opposite axis and the unique normalized optimal lift identifies identical axes. Thus some oriented class is isolated. Its contribution at the primes away from $p$ is nonzero even when $2$ is split or ramified: an element of the local torus fixing its lattice lies in the order-unit stabilizer times the center. If a ramified torus uniformizer carries the lattice to another one, its translation is counted as a class; any identification within the same oriented global embedding changes the idele by a principal factor, order units and a central idele. All phases of such a factor cancel, including any rotations of order-six or order-four global units. The original toric Riesz vector is nonzero and its support, as a function on the global maximal-order ideal classes with the fixed $p$ type, has size at most $h_a$. [Oriented order-count and integral test at $p$](../notes/2026-12-07-the-two-ramified-cubic-places-of-the-original-bare-two-division-field.md).

We must obtain a *cuspidal* system if $\Omega$ has become quadratic or trivial. A one-dimensional quaternionic automorphic representation with trivial central character factors by the reduced norm through a quadratic or trivial idele character of $\mathbf Q$. Its period on $k^\times$ can have only quadratic or trivial character. For $\beta_0^2\ne1$ the local two-dimensional type already excludes this possibility. For $\beta_0=1$ use the space of functions on the full maximal-order ideal classes. The subspace from norm characters is exactly the constant line: with all finite units spherical the corresponding rational quadratic character is unramified at every finite prime. For $\beta_0=\eta$, the quadratic residue character of $C$, twisting by $\chi_{p^*}\circ\operatorname{nrd}$ identifies the space with the same full maximal-order space. Indeed this twist is unramified outside $p$, and at the $p$ units gives the quadratic character of the residue norm. Its one-dimensional norm subspace is still supported on every ideal class. No sign at the ramified uniformizer is imposed. The maximal-order class number is at least $(p-1)/12$ by the mass formula. In comparison $h_a\ll\sqrt D a\,p^{o(1)}=o(p)$ by the ring-class number formula and the elementary logarithmic upper bound for quadratic $L(1)$. A nonzero column supported on at most $h_a$ classes therefore has nonzero projection to a genuine cuspidal constituent. This argument also applies to the principal toric character. The Jacquet–Langlands transfer is a true weight-two form $g$ with the desired $\mathrm{St}$ or $\mathrm{St}\otimes\eta$ finite type at $p$ in those two exceptional cases. In the other cases the finite type is $W_{\beta_0}=W_{\beta_0^{-1}}$. The toric formula gives $L(g_k,\Omega,1)\ne0$.

If $m'=1$ this central value is $L(g,1)L(g\otimes\chi_k,1)$. If $m'=2$, $H/\mathbf Q$ is a Klein four field: the two rational quadratic characters extending $\Omega$ over $k$ give the two factors. Kato or Nekovář B(a) over $\mathbf Q$ kills the designated Mordell–Weil components in both cases. For $m'>2$ the arguments of the [two-component proof](../notes/2026-12-07-both-determinant-components-in-the-correlated-two-division-conductor-window.md) apply to the actual odd or even dihedral field $H$. If the CM field of $g$ is another imaginary quadratic subfield $k_g$ of $H$, use the real quadratic subfield of $k k_g$ for the two CM Hilbert inductions and apply Nekovář B(c) with a split good auxiliary prime. For $p\equiv5\bmod12$ the field of constants is real, so $k_g$ can be the third quadratic field in $k\mathbf Q(\sqrt p)$; the same Mackey decomposition and local criterion apply to this pair of distinct imaginary quadratics.

## 3. Reading the original mark at a pole

A genuine pole $q>p+1$ has $2p\mid v_q(\operatorname{den}J)$, since the projective $p$-Tate transvection must be trivial and an odd two-adic valuation of the Tate parameter at $q$ would give a transposition ramifying the *same* sign field there. Take the full $2p$-mark and one primitive additive $p$ frequency $b$ at the pole before taking quotients. At $2$ every system supplied in §2 is spherical. The invariants at principal level two of a generic unramified $\mathrm{GL}_2(\mathbf Q_2)$-representation contain the true permutation module on the three lines of $\mathbf F_2^2$, and its two-dimensional standard constituent. In the induced model these invariants are the three functions on the residue lines. The primitive additive $U_2$-functional is nonzero on the standard constituent: the two affine lines are exchanged and their difference has a unit primitive coefficient. In the modular realization the translate of the normalized newform giving the full-width Fourier expansion has first coefficient one; the nontrivial $U_2$-projector subtracts its unit translate and divides by two. Neither its first coefficient nor this finite-group decomposition degenerates at $q>p+1$. Either nontrivial $A_3$ weight of the standard constituent pairs with this functional, by a unit multiple of $\zeta_3-\zeta_3^{-1}$. Thus the *physical* two marking is still the prescribed $z^{\pm1}$ even though the quaternionic test at $2$ was spherical. No residue-field identification between a conductor-$a$ torus lattice and the moving modular curve at the pole is being made. They are two vectors in the same actual global automorphic representation.

Consequently for every $(z,\kappa)$ there is a rank-zero system with the same true finite $p$ type as dictated by $\tau=\theta_p$ and the same primitive frequency $b$. The argument with group translates gives $e_b e_\kappa=0$ on that type. The actual inertial exponent is $B=1-\delta(p^2-1)/12$ up to conjugation, with $\delta\in\{2,4,8,10\}$, since $3\mid e_p$. If $p\equiv5\bmod12$, $v_2(p-1)\ge2$ and the $2$-part of $N$ is $2$; if $p\equiv11\bmod12$, $v_2(p-1)=1$ and $\delta$ is even. In each case $B=1+cN/3\bmod N$ for some $c\in\{0,1,2\}$. Hence the compatible division parameters are $\tau^{\pm1}\kappa^B$ up to inversion for all $\kappa$. On the matched torus weight $\gamma=\eta\tau$ (with $\eta$ quadratic), the two-plane Weil calculation and its order-three Weyl recurrence exclude this simultaneous vanishing. The new argument gives exactly the input to §§3–4 of the [correlated-types proof](../notes/2026-12-07-the-correlated-cuspidal-types-at-a-good-dyadic-twist-and-a-ramified-residual-prime.md), on a single pole and with its original finite groups. Thus $J$ is integral.

For the integral noncube, every $q\ge5$ with $3\nmid v_q(J)$ is either $p$ or contributes to $f$. Hence the radical $A$ in R2042 is bounded by $pf$. For $K\ne\mathbf Q(\sqrt{-3})$, the [fourth-power conductor bound](../notes/2026-12-07-short-eisenstein-ideal-sums-and-the-fourth-power-conductor-product-of-every-noncube.md) gives $DA\gg_\delta p^{4-\delta}$. But $DA\ll p D f\le p(\sqrt D f)^2\le p^{3-2\epsilon}$. For $K=\mathbf Q(\sqrt{-3})$ the integral noncube estimate of R2040 with the other radical trivial gives $p^2\ll A\log^5(2A)$, impossible for $f\ll p^{1-\epsilon}$. This proves (1). Independently of the fourth-power improvement, the earlier R2042 bound gives $\sqrt D f>p^{5/6-\epsilon}$ after integrality. The new use of the integral conductor bound concerns the poles of the rational input: before integrality, the active denominator radical is absent from $f$ and is allowed to be arbitrarily large.


## 完整证明二：相关有限型与同一频率

### The correlated cuspidal types at a good dyadic twist and a ramified residual prime

Let $p>37$, $p\equiv5\bmod12$, be an original nonsplit-normalizer exceptional prime for a non-CM elliptic curve over $\mathbf Q$, with invariant $J$. Suppose its Cartan sign field and its two-division sign field coincide, $K=k=\mathbf Q(\sqrt{J-1728})$, and $2$ is inert in $k$. Assume a local quadratic twist at $2$ has good reduction, and that $\mathbf Q(E[2])/k$ ramifies at $p$. Write $\theta$ for a cubic character of this last $S_3$-field over $k$, $f$ for its full ring-class conductor away from $p$, and $D=|\operatorname{disc}k|$. The first assumption gives good supersingular reduction after that twist, trivial dyadic projective $p$-inertia, and ramified two-division at $2$. These equivalences are proved in the earlier wild-places note. The second assumption forces $3\nmid v_pJ$ by the tame semistability defect at $p>3$ read on $E[2]$; in particular $J$ is a noncube.

For every $\epsilon>0$ and sufficiently large $p$ the following hold:
$$
 \sqrt Df\le p^{1-\epsilon}\quad\Longrightarrow\quad J\in\mathbf Z,
 \qquad \sqrt D f>p^{5/6-\epsilon}.                              \tag{1}
$$
More precisely, for $k\ne\mathbf Q(\sqrt{-3})$, an original rational input cannot satisfy both $\sqrt D f\le p^{1-\epsilon}$ and $Df\le p^{5/3-\epsilon}$. For $k=\mathbf Q(\sqrt{-3})$ the first window already excludes all original inputs. The second assertion of (1) follows since $Df\le(\sqrt D f)^2$. The primitive local test at $p$ will be allowed to move only with the character borne by the same original marking.

## 1. The full family on a single original marked point

Put $F=\mathbf F_p$, $P=\mathbf F_{p^2}$, $C=P^\times/F^\times$, $N=p+1$ and $N_0=N/2$, which is odd. Write $\lambda:G_k\longrightarrow C$ for the actual projective rotation after fixing the original marking. Use every odd-order character $\kappa$ of $C$ and both choices $z=\theta,\theta^{-1}$. The source quotient has level $2p$ and oriented subgroup
$$
 \ker[A_3\times C\longrightarrow\mathbf C^\times,\quad
                     (c,t)\longmapsto z(c)\kappa(t)].
$$
Here $z(c)$ denotes the corresponding faithful two-marking character. The actual relative Galois character is $\Omega=z(\kappa\circ\lambda)$. Inverting both local markings gives the inverse choice. Its order is $\operatorname{lcm}(3,\operatorname{ord}\kappa)$: the dyadic restriction of $z$ has order three while $\kappa\lambda$ is locally trivial at $2$, and multiplying by a cubic character preserves a three-component of order strictly bigger than three. The remaining prime powers are unchanged. Thus its field $H/k$ is cyclic of the full deck degree and $H/\mathbf Q$ is odd dihedral. The subgroup has full determinant, since the odd power $\operatorname{ord}\kappa$ of a Cartan generator lies in its kernel and still has nonsquare determinant, while scalar matrices supply the squares. Each source has the original point over $H$, with its true generator action $\sigma P_0=uP_0$. Fix the original full projective $p$-marking and ordered two-marking *before* passing to any of these quotients.

At a prime $q\ge5$, $q\ne p$, every odd-order projective rotation is unramified unless the geometric inertia of the potentially good curve has order three or six. Both cases already ramify in $\theta$. At a potential pole its projective $p$ inertia is trivial. At $3$ the odd part of the geometric inertia has exponent dividing three; over the finitely many quadratic local completions its conductor exponent is absolutely bounded by the cubing argument of R2079. At $2$, even the whole projective decomposition group on restriction to $k$ is trivial: inertia is scalar, and the square of an outer Frobenius is scalar. Hence $\Omega_2=z_2$ is nontrivial on $\mathbf F_4^\times$, and the actual prime-to-$p$ ring conductor $f_\Omega$ satisfies $f_\Omega\le C f$ with an absolute $C$.

Write $\tau=\theta_p$ as a character of $C$ via the unramified quadratic completion at $p$. This is a nontrivial cubic character. Principal units contribute nothing and the rational uniformizer has trivial image for each anticyclotomic character under consideration: transfer into the rotations is trivial on rotations and reflections of the dihedral quotient. R21 on local units gives, after fixing the Cartan orientation and the reciprocity convention, $\lambda^{12}([x])=[x]^{12}$ in $C$ for all residue units, allowing simultaneous inversion of the identification. Indeed the two linear endpoints in that theorem become inverse characters on $C$. If $\lambda$ on these units has exponent $B$, then $12(B-1)=0\bmod N$. For all **odd-order** $\kappa$ at once we can choose
$$
             B=1+cN/3\pmod {N},\qquad c\in\{0,1,2\}:                \tag{2}
$$
only $B\bmod N_0$ acts on those characters, $\gcd(12,N_0)=3$ and $2$ is invertible modulo three. Thus the true toric character on units, up to inversion, is
$$                      \beta_0=\tau^{\pm1}\kappa^B.                 \tag{3}$$
If the local reciprocity exponent has the opposite orientation, use its inverse inside (3), which gives the same unordered pair of division weights and interchanges the two allowed choices of $\tau$. The parameter $\kappa$ on the geometric $p$-mark is the character of the deck action paired with the indicated $A_3$-weight. This follows by restriction to the kernel of $(c,t)\mapsto z(c)\kappa(t)$; the two factors in the eigendifferential are simultaneously the indicated characters or their inverses. In particular a change of local embedding does not vary $\beta_0$ and $\kappa$ independently. [R21, original local unit formula](R21-twelfth-power-signature-and-cm-twists.md), [original two-marked construction and deck descent](R2079-the-full-two-division-conductor-window-with-original-rotation-cancellation.md).

## 2. The definite torus vector for every compatible pair

Work on $B_{p,\infty}$ with central character trivial. At $2$ use the standard representation of $\mathrm{GL}_2(\mathbf F_2)$ with the $z_2$ unit weight. At $p$ specify only the residue-unit weight $\beta_0=\Omega_p$ of the division algebra, including its inverse if the local representation is two-dimensional. Elsewhere use the actual ring-class translates of the spherical vector. These are precisely the unit tests of the wild-places construction. At $\beta_0^2\ne1$ the transfer has the finite depth-zero cuspidal type $W_{\beta_0}=W_{\beta_0^{-1}}$ of $\mathrm{PGL}_2(F)$. At $\beta_0^2=1$ oddness gives $\beta_0=1$. The two extensions of the trivial unit character in the division group are the two unramified characters trivial on the center. Both transfer to Steinberg up to unramified twist and give the same finite Steinberg type. No choice of an Atkin–Lehner sign is imposed here. At $2$ the standard type excludes any one-dimensional global norm character.

Here the single column already has a nonzero coordinate for *each* test in (3) under $\sqrt D f\le p^{1-\epsilon}$. To spell out the geometric separation, put $a=f_\Omega/2$. Index the column by the oriented classes of $\mathcal O_a$. The units at the two marked places are integrated with their actual characters. There are $h_a\gg \sqrt D\,a\,p^{-o(1)}$ candidate classes. A nonparallel collision of two classes in the same special-fibre endomorphism order gives norm-$Z$ elements $X,Y$ with $Z=Da^2$, $t=\operatorname{Trd}(XY)=-2Z+jp$, $0<j<4Z/p$. This congruence uses one global $p$-adic CM type on the tangent space. Equal oriented axes give the original same class by the prime-to-$p$ normalized optimal lifting; opposite axes cannot agree on the tangent space. For each nonparallel $t$ the number of order-and-class comparisons is at most
$$ p^{o(1)}\sum_{d^2\mid(4Z,4t)}d.$$
This is the all-maximal-orders count of the wild-places note, with $r=n=1$. No Hecke neighbors occur at this stage. Since $d^2\mid4jp$ and $p\nmid d$, summing over the positive $j$ gives $O(p^{o(1)} Z/p)$ rather than any constant contribution per $d$. The ratio to $h_a$ is $\ll \sqrt D\,a\,p^{-1+o(1)}=o(1)$. Thus at least one class is isolated. All stabilizers of its normalized embedding are the true torus units. Their phases cancel by the principal-idèle relation for $\Omega$, including the extra units for discriminants $-3,-4$. The dyadic standard weight and the $p$-unit weight are nonzero there. Hence the actual toric Riesz vector is nonzero. This reasoning is applied for each $\Omega$ at its own $a$, and does not presume a common clean class. [All-maximal-orders count, normalization, and both local weights](../notes/2026-12-07-the-two-ramified-cubic-places-of-the-original-bare-two-division-field.md).

Cai–Shu–Tian's toric formula gives at least one system $g$ with $L(g_k,\Omega,1)\ne0$ in every such pair of types. Nekovář's Theorem A′ makes its two specified $\Omega$-components over $H$ rank zero, unless $g$ has CM by a quadratic subfield of $H$. This subfield can only be $k$. Then $g_k=\psi\boxplus\bar\psi$ and the two factors give nonzero central values of the weight-two CM forms induced from $\psi\Omega$ and $\psi\Omega^{-1}$ (conjugation interchanges the second factor). Their central characters are trivial, since $\Omega$ kills rational idèles. Theorem B(a) over $\mathbf Q$ kills the two corresponding rational Selmer spaces, hence their Mordell–Weil components by induction and restriction. This includes the case where $g$ is spherical rather than Steinberg at $2$. [Nekovář, Theorems A′ and B(a)](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4).

Suppose $q$ is a genuine pole. Then $q>p+1$ and $2p\mid v_q(\operatorname{den}J)$: the projective $p$ Tate transvection is killed, and a nontrivial two-transvection would ramify the common sign field at a Tate place. At the chosen common full marked cusp $v_q(t)\ge1$ for $t=q_E^{1/(2p)}$. Work in one algebraic closure $\mathbb F$ of its residue field. Use $U\subset G=\mathrm{PGL}_2(F)$ for the upper unipotents, $e_b$ for the projector onto one fixed nontrivial character $x\mapsto\zeta_p^{bx}$ of $U$, and $e_\kappa$ for the weight projector of the physical nonsplit Cartan. The original rank-zero relation, applied to all full-level translates before projection onto the physical characters, gives
$$                e_b e_\kappa=0\quad\text{on }W_{\beta_0}
          \quad\text{whenever (3) holds}.                            \tag{4}$$
Use $\mathrm{St}$ when $\beta_0=1$. Concretely one starts with the normal newform of first coefficient one at the full $2p$-level translate. Its reduction in the finite $p$-type is nonzero, with nonzero primitive additive Whittaker coefficient, and the $2$-type is standard. Project away the trivial two-line component if $g$ is $2$-old: the nontrivial unipotent projector extracts $f(z/(2p))$ minus its unit translate divided by $2$, with first coefficient one. The $z_2$-eigenline pairs with this frequency by the difference of two distinct cubic roots, a $q$-unit. At $p$ the finite group algebra projectors divide only $|G|$; for the cuspidal type every nontrivial $U$-weight has multiplicity one, and this is true for Steinberg as well. The reference vector and its $G$-translates span the irreducible finite type modulo $q$ since $q\nmid |G|$. Each projection is integral at the same cusp, and the rank-zero relation makes the Abelian logarithm of the projected original cusp difference vanish. All higher coefficients after division by $n$ have valuation strictly above the first, as $(n-1)v_q(t)>v_q(n)$ for $n\ge2$. Therefore the primitive functional on $e_\kappa$ vanishes on every translate, giving (4). Equivalently one may form the integral Schur projectors on the standard Whittaker model as in the cited two wild-places construction. The rank-zero relation on its specified embeddings follows from $\sigma^iP_0=u^iP_0$ and the two transverse cyclic $2p$-markings, with Manin–Drinfeld for the cusp. All these reductions use the original single full-level cusp, its $p$-frame and its frequency $b$ for every quotient. Inverting $(z,\kappa)$ gives (4) for $\kappa^{-1}$ at the same $b$. The self-dual finite representation has a nondegenerate invariant pairing over $\mathbb F$; taking adjoints then gives $e_\kappa e_{-b}=0$ for every compatible pair. [Finite-type and full-marked integral Whittaker comparison](R2067-clean-ring-class-labels-and-the-two-original-wild-cubic-conductor-windows.md), [simultaneous relative projection at the original cusp](R2079-the-full-two-division-conductor-window-with-original-rotation-cancellation.md).

## 3. Identify the correlated representation and the physical character

All subsequent vector spaces are over the one residue field $\mathbb F$ from the pole. Write $R=\ker(N_{P/F}:P^\times\to F^\times)$ and let $\eta$ be the quadratic character of $C$. Identify $C\simeq R$ by $[s]\mapsto h=s/\bar s$. In particular if $r\in R$ the class $[r]$ goes to $r^2$. This square will be used in identifying the two labels. Choose a symplectic area form on a copy of $P$ and the symmetric norm form on the source copy of $P$. Their tensor product on $\mathcal S=\operatorname{Hom}_F(P,P)$ is symplectic. The finite Heisenberg and Weil representation $\mathcal V$ of this four-dimensional symplectic space has dimension $p^2$, with a primitive additive character of $F$. It is defined and irreducible as a Heisenberg module in characteristic $q>p+1$. Its symplectic action is obtained by reducing the usual Schrödinger formulas, whose denominators divide a power of $2p$ after adjoining Gauss sums of square $ \pm p$.

For $N(a)=\det g$ let $(a,g)$ act by $X\mapsto g X a^{-1}$. Simultaneous rational scalars act identically, and this gives an extension $\mathcal H$ of $G$ by the central group $R=\{(r,1)\}$. The subgroup $T=\{(s,m_s)\}/F^\times$, where $m_s$ denotes multiplication by $s$ on the target, maps isomorphically to the physical nonsplit Cartan in $G$. In coordinates for two transverse target lines the Schrödinger model of $\mathcal V$ consists of functions on $P$. Its upper unipotent acts on $\delta_x$ by the character $x'\mapsto \zeta_p^{cN(x)x'}$ for a fixed $c\in F^\times$. This is the quadratic Schrödinger formula for the shear with the source norm form. Choose $x$ with $cN(x)=-b$ and put $d_x=\delta_x+\delta_{-x}$. The action of $(-1,1)$ on this model is parity; the change of the two-dimensional variable by $-1$ has determinant $1$, so has no quadratic determinant factor. Thus $d_x$ lies in the even $R$-character summands.

Explicitly each $X\in\mathcal S$ is $X(y)=x_0 y+x_1\bar y$. The two summands $\mathcal S_i$ are orthogonal symplectic planes. For example $T$ acts trivially on $\mathcal S_0$ and by the nontrivial norm-one rotation on $\mathcal S_1$, forcing the cross term to vanish, and the total form is nondegenerate. On the two planes the element $(rs,m_s)$ acts by $r^{-1},rh$, respectively. The Weil action is the tensor product of the two plane actions; their tensor covariance gives the same normalization since $\mathrm{SL}_2(F)$ is perfect. The character of the plane action on its norm-one torus is
$$
                 A(r)=N\,\mathbf1_{r=1}-\eta_R(r).
$$
Here $\eta_R(h)=\eta([s])$. This is the rank-one nonsplit torus multiplicity theorem. Its character projector is integral at $q$ and the analogous ranks hold after reduction. [Gurevich–Hadani, Theorem 2.2 and Appendix A](https://people.math.wisc.edu/~sgurevich/YACHA673.pdf#page=5).

For a central character $\psi$ occurring in the even part choose $\beta$ on $C$ such that $\psi(r)=\beta([r])$. Exactly two choices exist, differing by $\eta$. Divide the action on the central summand by $\beta([a])$ at $(a,g)$ to obtain a representation of $G$. To see its *actual* finite type, for $h=s/\bar s\ne1$ evaluate its elliptic trace on $[m_s]$:
$$
 \frac{\beta([s])^{-1}}N\sum_{r\in R}\psi(r)^{-1} A(r^{-1})A(rh)
 =
 \begin{cases}
 -\eta([s])(\beta([s])+\beta([s])^{-1}),&\psi\ne1,\\
 -\eta([s])\beta([s])^{-1},&\psi=1 .
 \end{cases}                                                       \tag{5}
$$
Indeed the two exceptional terms are $r=1,h^{-1}$ and $\psi(h)=\beta([s])^2$. In the Schrödinger model, $R$ acts freely on each nonzero norm fibre and fixes the origin. The nontrivial central summand therefore has dimension $p-1$, one line for each nontrivial $U$-character. The Borel acts transitively on those characters, so the representation is irreducible. The degree-$p-1$ cuspidal character of $\mathrm{PGL}_2(F)$ on a nonsplit element has trace $-(\beta_0+\beta_0^{-1})$, with distinct parameters modulo inversion. Formula (5) identifies exactly $\beta_0=\eta\beta$. When $\psi=1$ the dimension is $p$, the nontrivial $U$-weights are again simple, and the representation is $\mathrm{St}\otimes\eta\beta$; here $\eta$ denotes the nonsquare determinant character on $G$ when used as a twist. One can also see the last identification from the degree and trace: the only alternative containing the $p-1$ nontrivial weights is a cuspidal plus a one-dimensional character. Its elliptic trace would express the sum of two distinct nonquadratic torus characters as a sum of two quadratic-or-trivial characters, which is impossible by character orthogonality, including the identity where each sum is $2$. These characteristic-zero checks identify the same modules modulo $q$ since $q\nmid |G|$, with all roots of orders needed in the finite types preserved. At $\beta_0=1$ this gives precisely untwisted finite Steinberg as supplied in §2.

On the simultaneous weight $\psi,\gamma$ for $R,T$, the *physical* $C$-weight after the same division is $\kappa=\gamma/\beta$. The two choices of $\beta$ replace $(\beta_0,\kappa)$ by $(\eta\beta_0,\eta\kappa)$. Since $N=2N_0$ with $N_0$ odd, exactly one choice makes $\kappa$ of odd order. Fix
$$
                         \gamma=\eta\tau .
$$
Then $\beta_0=\tau\kappa^{-1}$ on all these summands. This includes $\beta_0=1$ when $\kappa=\tau$. In view of (3), the self-dual parameter $\{\beta_0,\beta_0^{-1}\}$ and the physical $\kappa$ are a supplied pair whenever
$$
                 \tau^{-1}\kappa^{1-B}\in\{\tau,\tau^{-1}\}.         \tag{6}
$$
For sufficiency it is enough to use $\beta_0^{-1}$; it is this sufficiency that is used below. If $c=0$ in (2), every such pair is supplied. Otherwise at most one residue of $\kappa$ on the order-three subgroup of $C$ is missing. Indeed $\kappa^{1-B}$ has order dividing three and two distinct values are allowed by (6). Fix $r_0\in R$ of exact order three. On this simultaneous space $\psi(r_0)=\gamma([r_0])/\kappa([r_0])$. As $[r_0]\in C$ also has order three, at most a single $\psi(r_0)$ survives the projectors in (4). After taking adjoints in (4) and summing the actual orthogonal central projectors this gives
$$
 e_\gamma d_x=0\quad(c=0),\qquad
 e_\gamma d_x \text{ belongs to at most one eigenspace of }(r_0,1)
 \quad(c\ne0).                                                     \tag{7}
$$
Here $e_\gamma$ is the projector for $T$ before passage to $G$. Every summand used the same $\delta_x+\delta_{-x}$, upper unipotent and $b$. In particular the inversion in the cuspidal label incurs no new residue-field or cusp comparison.

## 4. A single frequency and the order-three rotation

Use two transverse target lines to form the two Lagrangians $\mathcal L,\mathcal L'$ consisting of maps into the first or second target line, respectively. Every nonzero element of either $\mathcal S_i$ is an invertible map. Consequently $\mathcal L,\mathcal L'$ are graphs of two anti-symplectic linear identifications $J,J':\mathcal S_0\to\mathcal S_1$, with $J-J'$ invertible. Both graphs are preserved by $(r_0,1)$. Use $J$ to identify the two Schrödinger spaces of dimension $p$ as duals, so the Heisenberg model of their direct sum is $\operatorname{End}(V)$ for a one-plane Schrödinger space $V$. In the Weyl convention $W(a)W(b)=\zeta_p^{\langle a,b\rangle/2}W(a+b)$, the two copies act on an endomorphism by left Weyl and inverse right Weyl operators. The action of the graph $\mathcal L$ is Weyl conjugation and has the one-dimensional fixed space of scalar matrices. Thus $\delta_0$ maps to a nonzero scalar times the identity. Translation by $x$ on the first model is a Weyl element of $\mathcal L'$, so $\delta_x$ maps to a scalar times $W(v)$, where $v$ is the difference of its two coordinates after identification by $J$. This difference is injective on $\mathcal L'$ as $J-J'$ is invertible. In particular $v\ne0$. The scalar from multiplying two Weyl elements is quadratic in the coordinates of $x$ and hence *the same* for $-x$; the usual Schrödinger translation on its Lagrangian has no linear scalar. We conclude that $d_x$ corresponds to a nonzero scalar times
$$                        A_v=W(v)+W(-v).                           \tag{8}$$
The action of $T$ on this model is solely through the right plane. The nonsplit torus eigenline for $\gamma$ in the right-dual convention exists and has dimension one, since $\gamma=\eta\tau\ne\eta$ and the same is true for its inverse. Thus $e_\gamma d_x$ corresponds to $A_v$ composed with the projection onto that line. Choose a nonzero vector $\phi$ spanning the selected line in the domain of the operator, taking the inverse character if the right-dual convention requires it. It is an eigenvector for the one-plane rotation $R_0$ induced by $(r_0,1)$, since the graph $J$ intertwines the rotations on both planes and their tori commute. In this endomorphism model $(r_0,1)$ acts by conjugation by the one-plane Weil operator up to a scalar, which has no effect on its eigenspaces. The matrix $A_v$ is invertible: an eigenvalue of $W(v)$ has order dividing the odd integer $p$, so its square cannot be $-1$ in characteristic $q>p+1$. In particular $A_v\phi\ne0$, ruling out the first possibility in (7).

If $e_\gamma d_x$ is an eigenvector for $(r_0,1)$, its image line is $R_0$-stable, and $A_v\phi$ is also a rotation eigenvector. Covariance of the one-plane Weyl operators now gives a cube root $\lambda$ such that
$$
 A_{R_0v}\phi=\lambda A_v\phi,\qquad
 A_{v+R_0v}\phi=\lambda^2 A_v\phi .
$$
Indeed $R_0^2v=-v-R_0v$ and $A_{-w}=A_w$. The vectors $v,R_0v$ form a basis because $p\equiv2\bmod3$ and $R_0$ is a nontrivial order-three rotation. Thus $A=W(v)$ and $B'=W(R_0v)$ satisfy $B'A=\varepsilon A B'$ with $\varepsilon$ a primitive $p$-th root. Let $s$ be the $p$-th root of unity satisfying $s^2=\varepsilon$. Then $W(v+R_0v)=s A B'$. In a Heisenberg basis $Af(n)=z f(n), B'f(n)=f(n+1)$ with $z=\varepsilon^n$, $n\in F$. These two eigenvector relations become, for the coordinates $f$ of $\phi$,
$$
 f(n+1)+f(n-1)=\lambda(z+z^{-1})f(n),\qquad
 s\{z f(n+1)+z^{-1}f(n-1)\}=\lambda^2(z+z^{-1})f(n).
$$
Set $h=\lambda/s$. For $z\ne\pm1$ solve the two equations as $f(n\pm1)=R_\pm(z)f(n)$, where
$$
 R_+(z)=\lambda(z+z^{-1})\frac{h-z^{-1}}{z-z^{-1}},\qquad
 R_-(z)=\lambda(z+z^{-1})\frac{z-h}{z-z^{-1}} .
$$
If $f(n)\ne0$ and neither $z$ nor $\varepsilon z$ is $\pm1$, substitution at $n+1$ yields $R_+(z)R_-(\varepsilon z)=1$. This equation has at most eight roots in $\mathbb F$ after denominators are cleared. Its numerator is not identically zero: at infinity the product has leading term $\lambda^2 h\varepsilon z$, with nonzero coefficient in every allowed characteristic. Together with the four possible exceptional values of $z$, this bounds $|\operatorname{supp} f|\le12$. The first recurrence alone forbids adjacent zeros on the $p$-cycle unless $f$ is identically zero. Thus $|\operatorname{supp} f|\ge(p+1)/2>12$, a contradiction. This eliminates the last possibility in (7) and proves the integral assertion of (1).

## 5. Consequence for an original rational input

Once $J$ is integral, the radical $A$ of the active factor of its cubefree numerator in R2042 divides $pf$ up to absolute factors at $2,3$: every active prime $q\ge5$, $q\ne p$, has an inertia element of order three on $E[2]$. For $k\ne\mathbf Q(\sqrt{-3})$, R2042 gives $DA>p^{8/3-o(1)}$; in this use the $o(1)$ means that every fixed positive exponent loss is allowed for all sufficiently large $p$. This proves the joint exclusion in (1). For $k=\mathbf Q(\sqrt{-3})$ use the earlier same-sign-field integral noncube bound of R2040 with the other radical trivial: $p^2\ll A\log^5(2A)$. Together with $A\ll pf$ and $f\ll p^{1-\epsilon}$ this is impossible for large $p$. This closure permits a small true conductor of the whole two-division field outside $p$ and the attached fields in §§1–2 use the actual individual characters. The argument has used only a good dyadic quadratic twist and the ramified cubic residual character at $p$, in the indicated congruence class of $p$.


## 完整证明三：偶阶两个分量与额外 CM 项

### Both determinant components in the correlated two-division conductor window

Let $p>37$ satisfy $p\equiv11\bmod12$. Keep the original hypotheses and notation of the [correlated-types note](../notes/2026-12-07-the-correlated-cuspidal-types-at-a-good-dyadic-twist-and-a-ramified-residual-prime.md). Thus $K=k$ is the imaginary quadratic two-division sign field, $2$ is inert in $k$, the original curve has a good quadratic twist over $\mathbf Q_2$, and the actual cubic character $\theta$ of $\mathbf Q(E[2])/k$ ramifies at $p$. Write $D=|\operatorname{disc}k|$ and $f$ for its ring-class conductor away from $p$. Then for every $\epsilon>0$, for all sufficiently large $p$,
$$
  \sqrt D\,f\le p^{1-\epsilon}\quad\Longrightarrow\quad J\in\mathbf Z.
                                                                  \tag{1}
$$
In particular $\sqrt D f>p^{5/6-\epsilon}$; more precisely the two bounds $\sqrt D f\le p^{1-\epsilon}$ and $Df\le p^{5/3-\epsilon}$ are incompatible. If $k=\mathbf Q(\sqrt{-3})$, the whole window in (1) excludes an original input. These last consequences make exactly the same use of the integral noncube conductor bound R2042 and the Eisenstein-field bound R2040 as the earlier note. The following proof removes the parity restriction on the character in its finite Weil argument.

## 1. The full unit exponent and the conductor of each actual character

Write $N=p+1$, $T=p^2-1$, $C=\mathbf F_{p^2}^{\times}/\mathbf F_p^\times$, and use its *entire* character group. For each $\kappa$ on $C$ and $z=\theta^{\pm1}$ set $\Omega=z(\kappa\circ\lambda)$ on $G_k$, with $\lambda$ the original projective rotation. As before $2$ has trivial decomposition image under $\lambda|_{G_k}$, while $\theta_2$ is ramified of order three; $\Omega$ has order $m=\operatorname{lcm}(3,\operatorname{ord}\kappa)$ by the full rotation and these two local properties. Write $H/k$ for its class field. Then $H/\mathbf Q$ is dihedral of order $2m$. All of these characters are trivial on rational idèles, including the uniformizers at inert $2,p$.

The character at $p$ has the same local formula as before, this time on the full group $C$. Indeed $p>3$ is potentially good supersingular, and ramification in the cubic subextension of $E[2]$ forces $3\mid e_p$ for the semistability defect. Thus $e_p=3$ or $6$ and the minimal discriminant valuation $\delta$ is $2,4,8$ or $10$. On the fixed local unit orientation R294.2 gives the original inertial exponent $1-\delta T/12$, or its conjugate $p(1-\delta T/12)$, before quotienting by scalars. The latter conjugates to the former on $C$. Because $4\mid N$ and $v_2(p-1)=1$, we have $v_2(\delta T/12)\ge v_2(N)$. The same integer is divisible by every prime power in $N$ except possibly one factor of $3$. Equivalently,
$$
         B\equiv 1+cN/3\pmod N,\qquad c\in\{0,1,2\},
         \qquad \Omega_p=\tau^{\pm1}\kappa^B,\quad \tau=\theta_p.
                                                                  \tag{2}
$$
A simultaneous inversion of the local orientation is harmless since the two division weights and the choices $z$ are both taken. This argument on all of $C$ uses the even value of $\delta$; the twelfth-power relation on its own only controlled the odd part in the earlier note.

The prime-to-$p$ ring conductor of $\Omega$ is $f_\Omega\ll f$ with an absolute implied constant, including for the new even orders. At $2$, $\Omega_2=z_2$. At $3$ the image of inertia of a potentially good elliptic curve, away from residue characteristic, has order at most $24$, and at a potentially multiplicative place the projective $p$-inertia is trivial. Since $k_3$ belongs to a fixed finite list of local fields, all abelian unit characters of this bounded exponent have bounded conductor. At each $q\ge5$, $q\ne p$, a finite inertia of order three or six ramifies in $\theta$. Finite projective inertia of order two can additionally come from geometric inertia of order four. Its generator acts on $E[2]$ as a transposition: a lift in $\mathrm{GL}_2(\mathbf Z_2)$ reducing to the identity would have square congruent to $I\bmod4$, whereas this generator squares to $-I$. Thus $q$ ramifies in $k$, and the inertia over $k$ already has scalar image on $E[p]$. Other finite inertia at these primes is scalar or trivial. The original Tate-place projective inertia is trivial. Every tame conductor occurring in $f_\Omega$ outside $2,3,p$ is therefore already in $f$.

## 2. A divisor on the arithmetic curve and rank zero in the additional CM case

For odd $m$ the source and argument in the preceding note apply verbatim. For even $m$ the determinant image of the true oriented kernel $\ker(z\kappa:A_3\times C\to\mu_m)$ is exactly the squares. The condition for an element in the kernel forces the unique quadratic character of $C$, the Legendre symbol of its determinant, to be $+1$; rational scalar matrices supply every square determinant. The two geometric components are consequently defined over $\mathbf Q(\sqrt{-p})$. The same quadratic character on the original rotation is the quadratic determinant of $E[p]$. Hence $H$ contains the full constant field of the source, with its intermediate quadratic field over $k$ equal to $k(\sqrt{-p})$. The original marked point $P_0$ lies on the arithmetic modular curve over $H$ and a rotation generator $\sigma$ of $H/k$ acts on it by the actual deck generator $u$, permuting the components when $m$ is even.

On each component $X_i$ take $D_i=(j|_{X_i})^*(\infty)$ and write $d_i=\deg(D_i)$. If $P_0\in X_i$, take $[d_i P_0-D_i]$ in that Jacobian and zero in the other component. This defines a class $Z$ in the full Jacobian over $H$, satisfying $\sigma^a Z=u^a Z$ for every $a$, since $\sigma^a D_i=u^aD_i$ and the component degrees agree. After mapping to a fixed true system $g$, finiteness of its $\Omega^{\pm1}$ Mordell–Weil components now gives exactly the same projected torsion relation as before. In replacing $D_i/d_i$ by a cusp one only uses Manin–Drinfeld within the component of $P_0$. All maps from the full $2p$-level marking to $X_0((2p)^2)$ are taken on the *arithmetic* set of components: the transverse cyclic markings construct the composed isogeny and its kernel over the marking field, and the finite group changes of marking act on all components. The global modular map to $A_g$ is defined over $\mathbf Q$. Thus the use of every translate before projecting to the physical $\kappa$ is legitimate. Concretely the even-order projection evaluates the sum of the two component differentials transported to the component of $P_0$ by $u$ with their prescribed $\kappa$-weights; its coefficient on that component is the coefficient of the full group projector. This gives a single integral $e_b e_\kappa=0$ on the actual finite $g$-type at the common pole. In particular one does not need to assume anything about the rank of $g\otimes\chi_{-p}$ merely to transport the component. The order of the finite group acting on these integral types has no prime divisor $q>p+1$.

We give the global rank-zero justification even for the extra CM field produced by the even rotations. The clean optimal embeddings at $a=f_\Omega/2$ and their single actual toric period work exactly as in §2 of the preceding note; the ratio of nonparallel collisions to the class number is $\ll\sqrt D a\,p^{-1+o(1)}$. The unit weight at $p$ can now be the quadratic character $\eta$ of $C$ as well as $1$. Both are Frobenius invariant. They extend to characters of the division group: for $\eta$ take the quadratic character of the residue-field norm, extended by reduced norm, and for $1$ take the trivial character. A second extension in each case changes the unramified sign. Jacquet–Langlands gives the physical finite types $\mathrm{St}\otimes\eta$ and $\mathrm{St}$, respectively, independent of that unramified sign; here the twist on $G=\mathrm{PGL}_2(\mathbf F_p)$ is the quadratic character of determinant. All other parameters are the same regular finite cuspidal types. This gives a true $g$ with $L(g_k,\Omega,1)\ne0$ for each supplied pair.

For non-CM $g$ or for $K(g)\not\subset H$, apply Nekovář's Theorem A′. If $K(g)=k$, use the two rational CM inductions as before. When $m$ is even the dihedral field has only three quadratic subfields, namely $k$, $k_g=\mathbf Q(\sqrt{-p})$, and the real quadratic subfield $F_0$ of $E_0=k k_g$. These are distinct since $p$ is unramified in $k$. It remains to handle CM by $k_g$. Write $V(g)=\operatorname{Ind}_{k_g}^{\mathbf Q}\psi$ in the ordinary weight-one motivic normalization, and form
$$
  V(g)\otimes\operatorname{Ind}_{k}^{\mathbf Q}\Omega
   =\operatorname{Ind}_{E_0}^{\mathbf Q}
                (\psi|_{G_{E_0}}\,\Omega|_{G_{E_0}}).                \tag{3}
$$
This equality follows by the single double coset since $k$ and $k_g$ are distinct quadratics. Over $F_0$ its two summands are the two inductions from $E_0/F_0$ of $\psi\Omega^{\pm1}|_{G_{E_0}}$, choosing the conjugation that fixes $k_g$ on the second coset. Their central $L$-values are both nonzero: induction of either one to $\mathbf Q$ gives (3), and Artin formalism for automorphic induction gives the original Rankin value. Each is a parallel weight-two cuspidal CM Hilbert form over $F_0$. At each real place the algebraic Hecke character has the two unequal weights $1,0$ and each complex conjugate interchanges them, ensuring cuspidality. Each central character is trivial: the determinant on $G_{E_0}$ is cyclotomic and the determinant at a complex conjugation of $F_0$ is $-1$ since that conjugation squares to one and exchanges the inducing lines.

For these forms Theorem B(c) of Nekovář applies. Choose an auxiliary rational prime splitting completely in $E_0$ and in the common coefficient field, outside all conductors. On inertia at a chosen split prime of $F_0$ the two crystalline CM characters are unramified and cyclotomic up to inversion in the cohomological normalization. Thus an inertia element acts by $1$ on one line and by a unit of infinite order on the other, exactly (A1) and (A2) in that theorem. Equivalently one may pass first to principal units deep enough to remove finite characters. Both rational Bloch–Kato Selmer spaces over $F_0$ vanish. Restriction to $F_0$ is injective on the rational Selmer space of (3), and Shapiro for the finite Artin representation in that tensor gives the designated $\Omega^{\pm1}$ Mordell–Weil vanishing (conjugation interchanges the two). This verification uses a real *quadratic* base and the split CM prime; it does not require the odd-degree alternative B(a) over $F_0$. [Nekovář, Theorems A, A′ and B(c)](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4).

## 3. Applying the same frequency to the full set of marked pairs

Use the two-plane Heisenberg representation of the preceding note for the actual pole $q>p+1$. For each central even summand in the $\delta_x+\delta_{-x}$ model, the two extensions $\beta,\eta\beta$ once again give the genuine finite type $W_{\beta_0}$ (Steinberg twisted as above when $\beta_0^2=1$), with $\beta_0=\eta\beta$; the physical character is $\kappa=\gamma/\beta$ at the *same* modular cusp. Here one may take **either** extension rather than seeking an odd-order $\kappa$. All orders have been supplied in §§1–2. Fix $\gamma=\eta\tau$. Then $\beta_0=\tau\kappa^{-1}$. Formula (2) shows that the compatible conditions from the two genuine signs still include $\tau^{-1}\kappa^{1-B}\in\{\tau,\tau^{-1}\}$. Changing the extension by $\eta$ has no effect on this condition because $1-B$ is even for $p\equiv11\bmod12$. Thus the only possible missing space has at most one value of the central character at $r_0$ of order three. The graphs of the two target lines, the identification with $\operatorname{End}(V)$, the rank-one projection and the two Weyl recurrences in §§3–4 of the preceding note are unchanged. They require only $p\equiv2\bmod3$ for the nonsplit order-three rotation, and $q>p+1$. They rule out a pole. This proves (1) on its full stated range.
