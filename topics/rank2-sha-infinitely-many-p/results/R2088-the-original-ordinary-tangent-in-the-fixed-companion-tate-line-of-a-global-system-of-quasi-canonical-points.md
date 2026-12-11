# R2088 — The original ordinary tangent in the fixed companion Tate line of a global system of quasi-canonical points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-original-ordinary-tangent-in-the-fixed-companion-tate-line-of-a-global-system-of-quasi-canonical-points.md)。以下保留全部证明正文。

# The original ordinary tangent in the fixed companion Tate line of a global system of quasi-canonical points

Keep $K=\mathbf Q(\sqrt{-3})$, the fixed fine curve $X$, the marked CM center $P_0$, and the maps $f_i:X\to E=E_1$ of [the fixed elliptic power](../notes/2026-12-11-full-kummer-rank-of-the-individual-quasi-canonical-cm-points-in-one-fixed-elliptic-power.md). They take $P_0$ to zero. The two fixed algebraic differentials are
$$
            \omega_S=\sum_i c_{S,i}f_i^*\omega_E,\qquad S=C,V.          \tag{1}
$$
Enlarge the fixed Galois field $F$ to contain all maps, old CM and coefficient data, and an isomorphism or old isogeny to the marked CM elliptic curve. Arrange good reduction of $E$ at every finite prime of $F$, possible for potential-good CM reduction after a fixed finite extension (first pass to a fixed torsion level giving semistability). Work on the strongly split ray with $p$ splitting completely in $F$, taking the connected $\pi$ and $\rho=\bar\pi$ as in [the full ordinary return](../notes/2026-12-11-the-ordinary-tangent-as-the-norm-logarithm-of-one-fixed-weight-two-form-at-its-marked-cm-point.md); $p=\pi\rho$. Remove fixed denominators and isogeny primes. Fix $v_0\mid\pi$ and evaluate the coefficients of (1) there when making global $\mathbf Z_p$-linear combinations. A separately indexed $v\mid\pi$ denotes its own embedding on coefficients.

Write $T_\pi,T_\rho$ for the rank-one Tate modules of $E/F$ and $\Psi_\pi,\Psi_\rho$ for their characters. Fix generators when identifying rank-one lines. Put
$$
  \vartheta=\Psi_\pi/\Psi_\rho,\quad [\bar\vartheta]=\text{Teichmüller lift of }\bar\vartheta,\quad
  \ell(a)=\log(a^{p-1})/\log(1+p),\quad T_+=(1+p)^{1/(p-1)}-1.         \tag{2}
$$
The field $F_n$ of the full primitive marked $p^n$ orbit is cut out by $\vartheta\bmod p^n$. Indeed the mixed cyclic subgroups of the fixed CM source in its two CM lines have labels $(j,1)$ up to a common unit, so Galois acts by their character ratio. The dual to the canonical cyclic quotient of the quasi-canonical lift gives these subgroups. The fine fixed marking distinguishes the children. The orientation in (2) is fixed by inertia at $v_0$, which acts on the Serre–Tate label by the positive cyclotomic character. The strong old ray preserves the marking after the CM identifications. Inertia maps onto all of $(\mathbf Z/p^n)^\times$. Denote by $\sigma_a$ the element multiplying the label by $a$. The entire marked orbit reduces to $P_0$ at either kind of prime above $p$: at the opposite orientation the axes interchange, and the two horizontal quotient identifications still preserve all old marks.

## The integral point towers

Fix compatible primitive roots and put $X_{i,n}=f_i(P_{\zeta_{p^n}})\in E(F_n)$, $X_{i,0}=0$. Write $e=(p-1)^{-1}\sum_{a\in\mu_{p-1}}a^{-1}\sigma_a$ on the $p$-adic completions. The whole old CM quotient of (1) has weight-two $T_p$ eigenvalue $\pi+\rho$: its constituents are finite twists of the character of $E$ and its conjugate, and $p$ splits in the field killing them. The old degeneracies commute with $T_p$ and the diamond at $p$ is trivial. The sum over the $p+1$ cyclic isogenies acts as this eigenvalue on the homomorphisms from $J$, by the corresponding identity on differentials in characteristic zero. On the maps based at $P_0$ the difference can be a point constant independent of the input; $e$ kills it.

The canonical isogeny sends $t$ to $t^{p/\rho^2}$. The Serre–Tate lifting equation uses the two CM components, and the connected $[\pi]$ has the Frobenius direction with exponent $\pi/\rho$, of valuation one. By duality the other $p$ neighbors solve $t_{\rm child}^{p/\rho^2}=t$, the diamond from $[p]$ acting trivially on this ray. From label $j$ at level $n\ge1$ the canonical neighbor at level $n-1$ has label $\rho^{-2}j$, and the children at level $n+1$ have labels $j'\equiv\rho^2j\bmod p^n$. This gives, after applying $e$,
$$
   {\rm Tr}_{n+1/n} X_{i,n+1}
     =(\pi+\rho)\sigma_{\rho^{-2}}X_{i,n}
                       -\sigma_{\rho^{-4}}X_{i,n-1}.                   \tag{3}
$$
Retain the unit direction by setting
$$
   X'_{i,n}=\sigma_{\rho^{2n}}X_{i,n},\qquad
   Y_{i,n}=\rho^{-n}e\bigl(X'_{i,n}-\rho^{-1}X'_{i,n-1}\bigr).         \tag{4}
$$
The $p$-adic scalars act on the $\pi$-adic completion, where $\rho$ is a unit. The trace of an inflated point contributes $p$ at each wild step, and $\pi+\rho-p/\rho=\rho$. Thus $\operatorname{Tr}_{n+1/n}Y_{i,n+1}=Y_{i,n}$ integrally.

Their Kummer classes give global $z_i\in eH^1_{\rm Iw}(F_\infty/F,T_\pi)$ unramified away from $p$. Use $\Lambda=\mathbf Z_p[[T]]$, with $\sigma_a$ specializing to $[a\bmod p](1+T)^{\ell(a)}$. Shapiro's convention for the left action on these point classes gives the specialized coefficient
$$
                 T_\pi\otimes\big([\bar\vartheta](1+T)^{\ell(\vartheta)}\big)^{-1}. \tag{5}
$$
Indeed an $\eta$-eigenvector on restriction becomes invariant after the twist $\eta^{-1}$. At $T=0$ the residual line is $E[\rho]$. At $T=T_+$ the *entire integral* representation (5) is $T_\rho$ since $[\bar\vartheta](1+T_+)^{\ell(\vartheta)}=\vartheta$. At $T=0$ before reduction the additional twist of $T_\rho$ is the principal-unit character $\langle\vartheta\rangle$.

## Exact comparison in a rank-one local Iwasawa module

At $v\mid\pi$ the residual line of (5) is $E[\rho]$, unramified with nontrivial Frobenius, while its Tate dual is $E[\pi]$, with nontrivial inertia. Indeed $p\nmid\#E(\mathbf F_p)$: the group has rational 2-torsion, and the Hasse interval allows no positive multiple of $p$ other than $p$ for all sufficiently large $p$. Thus residual $H^0$ and $H^2$ vanish, and residual $H^1$ has dimension one by the local Euler formula over $F_v=\mathbf Q_p$. It follows that the actual local Iwasawa complex on this tame component has $H^1$ free of rank one over $\Lambda$ and no other cohomology. Here one uses local Galois cochains with the rank-one free tautological $\Lambda$-representation, equivalently derived Shapiro with corestriction. This perfect local complex has derived reduction the usual complex of the residual character. Over the complete local ring take a minimal free representative: its terms modulo the maximal ideal have zero differential, hence the only term is one copy in degree one. This argument also identifies the integral specializations of the local module with actual local $H^1$. At $v\mid\rho$ the same argument applies, with residual line and Tate dual exchanging their ramified and unramified roles.

Put $z_S=\sum_i c_{S,i}(v_0)z_i$ for $S=C,V$. At $v_0$ the class $\operatorname{loc} z_V$ generates that free module over $\Lambda$. In the tame specialization, (4) gives $\rho^{-1}\sigma_{\rho^2}eX_{V,1}$, with the lower point killed. Its logarithm has valuation $1/(p-1)$ by [the exact reference Abel–Gauss evaluation](../notes/2026-12-11-the-shifted-ordinary-quotient-as-abel-logarithms-of-one-actual-family-of-cm-divisors-on-a-fixed-jacobian.md), division by $p-1$ and the two indicated units preserving that value. The finite field of the orbit has ramification index $p-1$. A $\pi$-division point of this formal point in the local group would be formal because connected $[\pi]$ has trivial geometric kernel on the special fiber. Every formal point has logarithm of valuation at least $1/(p-1)$ by the integral differential bound $a/(p-1)-v_p(a)\ge1/(p-1)$. Thus the indicated point is primitive in the local $\pi$-completion. The same reasoning on the completion follows by taking limits, or by the closedness of multiplication by $\pi$ in the compact local group. Restriction at this tame step identifies the eigenspace integrally, since $p-1$ is invertible. The finite-level Kummer sequence and Nakayama now prove the assertion.

We can consequently divide the two local classes before making any specialization. Their ratio, with scalar extension to the unramified coefficient ring used for the Igusa frame if desired, satisfies
$$
       \frac{\operatorname{loc}_{v_0} z_C}{\operatorname{loc}_{v_0} z_V}(T)
        =\frac{L_C^J(T)}{L_V^J(T)}
        =\frac{I_C(U_-(T))}{I_V(U_-(T))},\qquad
                      U_-(T)=(1+T)(1+p)^{-1/(p-1)}-1.                 \tag{6}
$$
To verify (6), specialize at any finite wild character $\chi$ of order $p^{n-1}$ with the tame character of exponent one. The reduced point expression for both Kummer classes uses $|\Delta_n|^{-1}\sum_j\eta(j)^{-1}\sigma_j$, $\eta(a)=[a\bmod p]\chi(\ell(a))$, at finite level $\Delta_n=(\mathbf Z/p^n)^\times$. This follows from finite Shapiro after inverting $p$, or directly by splitting the group algebra into characters and applying the indicated idempotent; changing from a normalized projection to evaluation contributes a common scalar to both. The lower term in (4) vanishes on this primitive character, also for $n=1$ because the tame character is nontrivial. The factor $\rho^{-n}$ and the multiplier $\eta(\rho^{2n})$ are common. Taking the two elliptic logarithms now gives the ratio of the actual Abel readings with coefficients $\eta(-j)^{-1}$. Their sign and the Gauss sum divided by $p^n$ are the same in both readings. The denominator is nonzero by the unit property of the original reference. This proves the first equality at every finite wild character, hence throughout the bounded disk by Weierstrass preparation over the complete unramified discrete valuation ring. The second equality is the shifted comparison already established for the original physical quotient. In particular no global Heegner-hypothesis result for a prime-to-CM-field-discriminant level is needed; the point recursion and the finite logarithms identify this particular scalar.

Since $I_C(0)=0$, (6) gives an integral division by $T-T_+$ in the *local* free module, and the specialization is
$$
 \left.\frac{\operatorname{loc}_{v_0}z_C}{T-T_+}\right|_{T=T_+}
        =(1+p)^{-1/(p-1)}\frac{A_p}{I_V(0)}
                          \operatorname{loc}_{v_0}z_V(T_+)
                          \quad\text{in }H^1(F_{v_0},T_\rho).          \tag{7}
$$
Here $A_p=I_C'(0)$ is the original ordinary scalar, and $\operatorname{loc}_{v_0}z_V(T_+)$ is an integral basis. The equality is in the full Tate line and detects exact nonvanishing as well as its first digit.

## The fixed tangent matrix at every companion place

Choose an algebraic local parameter $s$ at $P_0$ over $F$ and put $a_i=(f_i^*\omega_E/ds)(P_0)\in F$. For every $v\mid\pi$ normalize the one-dimensional $H^1(F_v,T_\rho)$ by the local reference made with $c_{V,i}(v)$. Then
$$
         \operatorname{loc}_v z_i(T_+)
         =\frac{a_i(v)}{\sum_j c_{V,j}(v)a_j(v)}
                    \sum_j c_{V,j}(v)\operatorname{loc}_v z_j(T_+).    \tag{8}
$$
For this identity repeat the finite-character argument with numerator $f_i^*\omega_E$ at the place $v$, retaining the same denominator and choosing its coefficients at $v$. It applies to the fixed regular forms since their Serre–Tate expansions and based primitives give exactly the same finite Fourier inversion. At $T=T_+$ the shifted argument is zero, so the numerator is the mass on $\mathbf Z_p^\times$ of that differential. This mass is the $p$-depleted form evaluated at the marked canonical lift: project its Serre–Tate expansion onto units, equivalently remove $p$-multiple Fourier indices by the canonical $V_pU_p$ operation. For every form $g_i$ in the fixed space, its depleted $q$-expansion is
$$
        g_i-(\pi+\rho)V_pg_i+pV_p^2g_i .
$$
This follows from the weight-two $T_p$ expansion with trivial old diamond on this ray. At $P_0$, $V_p$ scales a weight-two form by $\rho^{-2}$, since $[\pi]$ identifies the canonical quotient and the transported generator is $\rho$ times the initial differential. The mass is therefore $(1-1/\rho)(1-\pi/\rho^2)g_i(P_0)$, with a common unit converting the Igusa to the chosen algebraic frame. Both Euler factors are units, including the first by nonanomalousness. They cancel between both readings. Formula (8) follows, with nonzero denominator at all the indicated places after fixed exclusions. This calculation does not assume the reference made with the coefficients at $v_0$ is a basis at another $v$.

At every $v\mid\rho$ the whole localization of each $z_i$ is zero. Indeed all the orbit points are formal about $P_0$ there and $[\pi]$ is a formal automorphism. Their $\pi$-primary Kummer classes vanish at each finite level. The integral point construction is unramified at the other finite primes because $E/F$ has good reduction there and $\pi$-division is étale. These properties persist on specialization.

With a chosen embedding at $v_0$, the matrix in (8) has rows $(\sigma a_i)_i$ for $\sigma\in\operatorname{Gal}(F/K)$ up to individual nonzero scalars. Its rank in characteristic zero, and also modulo all sufficiently large strongly split $p$ with the unit frames, is
$$
                              r=\dim_K\operatorname{span}_K\{a_i\}.   \tag{9}
$$
Indeed $F\otimes_K\overline{\mathbf Q}\simeq\prod_\sigma\overline{\mathbf Q}$ is precisely the matrix of embeddings; reduction only excludes finitely many denominators and a fixed nonzero minor. Thus the simultaneous kernel is the base change of the fixed space of $K$-linear combinations of the $f_i$ ramified at the mark, in the sense that their pulled-back differential vanishes there. A null combination at one chosen place need not be in this simultaneous kernel. For the original coefficient vector this is tested by the fixed finite set of equalities $\sum_i c_{C,i}\sigma(a_i)=0$ for all $\sigma$. When one is nonzero, the original tame class already has nonzero global residual Kummer image at all sufficiently large strongly split $p$ (at the place corresponding to that equality), although the chosen row at $v_0$ is zero.

## Strict classes, the genuine class group, and global division

At $T=0$ modulo $p$, restriction to $F_1$ identifies the corresponding $e$-projected Kummer classes with global classes in $H^1(F,E[\rho])$ by the character ratio and prime-to-$p$ descent. Their localizations at the places over $p$ are the reductions of (8), since $T_+\in p\mathbf Z_p$. For rows in the simultaneous kernel, the resulting residual class is everywhere unramified and trivial at every place over $p$. Such classes are precisely the subgroup
$$
   \operatorname{Hom}_{\operatorname{Gal}(F(E[\rho])/F)}
       \!\left(\operatorname{Cl}(F(E[\rho]))/
                   \langle[\mathfrak q]:\mathfrak q\mid p\rangle,\ E[\rho]\right). \tag{10}
$$
Indeed the field cutting out the residual line has degree prime to $p$. Restriction, inflation and local descent at each prime identify these conditions with homomorphisms from the unramified class group that kill every Frobenius over $p$. The extension is unramified away from $p$. The same degree argument gives the converse. This is a class-group condition on the actual signed divisor and its fixed old coordinates.

At the characteristic-zero companion specialization $T=T_+$ each simultaneous null combination gives a genuine global class in $H^1(F,V_\rho)$, unramified away from $p$ and with zero restriction at every place above $p$, where $V_\rho=T_\rho\otimes\mathbf Q_p$. In particular it belongs to the usual Bloch–Kato Selmer group. Its intersection with the rational Mordell–Weil Kummer image is exactly the kernel of all local logarithms at the places over $\rho$ on $E(F)\otimes_{\mathcal O_K,\rho}\mathbf Q_p$. The ordinary $\pi$ places contribute zero on that image, since $\rho$-division there is étale and the formal directions have unit $\rho$ action. The usual Kummer exact sequence maps the quotient into the $\rho$-adic rational Tate module of $\Sha(E/F)$. For example, on any fixed summand with finite $\rho$-primary Tate–Shafarevich group and at most one $K$-line in the *whole* Mordell–Weil space of that summand generated by a non-torsion algebraic point, the strict space is zero: that point's logarithm at a $\rho$ place is nonzero. For an idempotent over a larger coefficient field the corresponding assertion needs injectivity of the actual simultaneous logarithm on that projected line.

If the central specialization of a global combination $z$ vanishes, the exact coefficient sequence for multiplication by $T-T_+$ gives $z=(T-T_+)z^{(1)}$ in global Iwasawa cohomology, rationally if the vanishing is rational. In fact $H^1_{\rm Iw}/(T-T_+)\hookrightarrow H^1(F,T_\rho)$ by the long exact sequence; in the torsion-free global coefficient range the lift is unique when $H^0(F,T_\rho)=0$, as is the case here. The local specialization of this divided class for the original combination is exactly (7). Conversely the known local division at $v_0$ alone does not prove that global vanishing. The central class or its derived class has not been identified here with a specified fixed non-torsion point. Formula (7) identifies the precise global system and the local arithmetic specialization where the remaining nonvanishing is required.
