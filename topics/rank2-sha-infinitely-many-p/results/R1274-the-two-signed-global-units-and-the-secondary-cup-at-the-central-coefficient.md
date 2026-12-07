# R1274 — Two signed global elliptic units and their secondary cup

**Proved.** Let $E:y^2=x^3+37^3$ and $A:y^2=x^3+8$. For sufficiently large good inert $p$ in the signed control range, and the two actual global systems of elliptic units, the degree-two coefficient of their anticyclotomic cup is nonzero precisely when the original Rubin function of $E$ has order two at the trivial character. This implies finiteness of the entire usual primary group. The first part proves the exact rank-one auxiliary input, the global-to-local equivalence and the two Bockstein comparisons. The second part computes the coefficient with a specified defining system, including the first-order change of a local trivialization, and proves the moving-argument transfer. The comparison with a nonzero fixed quadratic unit still requires nonvanishing of the native coefficient.

## I. Signed systems and the fixed quadratic twist

**Status: proved reductions; the nonvanishing of the original second coefficient remains open.**

Take $K=\mathbf Q(\sqrt{-3})$, $A:y^2=x^3+8$, $E:y^2=x^3+37^3$, and let $\eta$ be the character of $F=K(\sqrt{74})/K$. The construction uses both original Coates–Wiles global elliptic-unit systems. It gives a global test of the second coefficient, with no upper bound on its allowable finite valuation. The [finite-level quadratic-pencil calculation](../notes/2026-12-07-an-abelian-quadratic-descent-and-one-complete-pencil-for-e37-cubed.md) uses a different first input.

Let $p$ be sufficiently large and inert, satisfying the signed-to-usual Selmer control of the original $E$ branch; omit $2,3,37$. Write $\mathcal O=\mathcal O_{K,p}$, $\Phi=K_p$, $\Gamma=\operatorname{Gal}(K_\infty/K)$ for the anticyclotomic $\mathbf Z_p$-extension, $G_n=\Gamma/\Gamma^{p^n}$, $\Lambda=\mathcal O[[\Gamma]]$, $t=\gamma-1$, $\iota([\sigma])=[\sigma^{-1}]$. The class number is one. Each $K_n$ has one prime above $p$ and its completion is the full degree-$p^n$ local anticyclotomic layer.

For $B=A,E$ use the CM orientation of Burungale–Kobayashi–Ota, §§2–3 (the published reference is given below). Their rank-one lattice is $T_B$; $z_{B,n}$ is the genuine norm-compatible system of Proposition 3.1 in $H^1(K_n,T_B^\vee(1))$, including the Coates–Wiles twist. Complex conjugation in their (3.1) sends $z_{A,n}$ to $\widetilde z_{A,n}\in H^1(K_n,T_A)$ and inverts the $\Gamma$ action. The $\mathcal O_K$-linear isomorphism of curves $E\to A$ over $F$ is $(x,y)\mapsto((2/37)x,(2/37)^{3/2}y)$ for a chosen square root; its Galois sign is $\eta$. Hence
$$
 T_A\otimes_{\mathcal O}T_E^\vee(1)\simeq\mathcal O(1)\eta . \tag{1}
$$
The differential scalar at $p$ is a unit. Each inert $p\nmid74$ splits in $F/K$ since $74$ is a square in $\mathbf F_{p^2}$. Choosing a place identifies (1) locally with $\mathcal O(1)$.

## Integral trace of the two global systems

For $S$ containing the archimedean places and those over $2,3,37,p$, take the group-ring cup
$$
 \mathcal C_n=\sum_{\sigma\in G_n}
 \operatorname{Cor}_{K_n/K}\big(\widetilde z_{A,n}\cup
                     \sigma z_{E,n}\big)[\sigma]
 \in H^2(G_{K,S},\mathcal O(1)\eta)[G_n]. \tag{2}
$$
Summation over a fibre of $G_{n+1}\to G_n$ replaces the second input by the restriction of its corestriction. The projection formula then replaces the first by its corestriction as well. Both corestrictions are the previous level's classes. Therefore (2) gives an integral measure $\mathcal C$ with values in a fixed global group, with no division by $p$.

At the chosen $p$-place apply the local invariant. Since the invariant commutes with corestriction, the result at each level is exactly the group-ring pairing (2.11) of Burungale–Kobayashi–Ota. Their (3.14) gives $\operatorname{loc}_p z_B=\mathscr L_B v_{\epsilon(B)}$; the sign is minus for $A$ and plus for $E$. The local change of curve transports the actual signed lines: it commutes with all field traces and changes the dual-exponential coordinate by a nonzero constant, preserving the vanishing conditions of (1.2) at every character of either parity. It is an integral isomorphism, so a transported minus basis is still a basis. By Lemma 3.15 its mixed pairing with the plus basis is a $\Lambda$-unit $b$. With the group-ring orientation in (2), translating the first input by $\tau$ multiplies the sum by $[\tau]$, and translating the second multiplies it by $[\tau^{-1}]$. Complex conjugation has already inverted the action on the first input. Thus
$$
 \operatorname{inv}_p\operatorname{loc}_p\mathcal C
 =b\,\iota(\mathscr L_A)\,\iota(\mathscr L_E). \tag{3}
$$
The actual scalar $b$ depends on the signed bases and orientations. Only its unit property enters below.

The two independent rational points of $E$ give $\mathscr L_E\in t^2\Lambda$ by the original signed rank bound in [R1231, The two original directions](../results/R1231-two-native-inert-directions-and-one-low-coefficient.md), together with [R1249](../results/R1249-the-entire-global-second-elliptic-unit-class-at-every-precision.md). The curve $A$ is Cremona 576a1, LMFDB 576.e4. Its exact analytic rank one is proved below, independently of the displayed database approximation; see also [its model and data](https://www.lmfdb.org/EllipticCurve/Q/576/e/4). The supersingular formula of Theorem 1.1 of Burungale–Kobayashi–Ota gives $\mathscr L_A(1)\ne0$: it includes the square of the logarithm of a non-torsion rational point and a nonzero local normalization. Here $1$ means the trivial character. Since $\iota(t)=-t/(1+t)$,
$$
 \operatorname{inv}_p\operatorname{loc}_p[t^2]\mathcal C
 =b(1)\mathscr L_A(1)[t^2]\mathscr L_E. \tag{4}
$$

Both degree-one rational local cohomology groups vanish away from $p$. After a finite extension giving good reduction, the representations are unramified of weight one. Their invariants and those of their Cartier duals have no eigenvalue one, and the local Euler characteristic gives vanishing. Restriction followed by corestriction multiplies by the extension degree, which is invertible over $\mathbf Q_p$. Thus the rational localizations of (2) away from $p$ vanish at every level. On restriction to $F$ the two $p$-invariants are opposite by the $\eta$ action. The Kummer sequence for $\mathbf G_m$, finiteness of the $S$-ideal class group of the fixed field, and the Brauer invariant exact sequence embed $H^2(G_{F,S},\mathbf Q_p(1))$ in the tuples of local invariants at $S$ with sum zero. Restriction to $F$ is injective on our twisted group. Consequently the rational global class $[t^2]\mathcal C$ is nonzero precisely when $[t^2]\mathscr L_E$ is nonzero. By control, such nonvanishing implies finiteness of the usual $\Sha(E/\mathbf Q)[p^\infty]$. No converse concerning $\Sha$ is required.

## Two Bocksteins of the same fixed unit

Let $\varepsilon=43+5\sqrt{74}$, of norm $-1$ in $\mathbf Q(\sqrt{74})$. Its Kummer class has rational character $\eta$, since the nontrivial automorphism of $F/K$ sends it to $-1/\varepsilon$. Take nonzero additive characters $d_{\rm cyc},d_{\rm ac}$ of the cyclotomic and anticyclotomic $\mathbf Z_p$-extensions of $K$. The cup of $\varepsilon$ with $d$ is the Bockstein $\beta_d(\varepsilon)$ of this first-order deformation up to sign. Its local invariants vanish away from $p$ because the extensions are unramified there and $\varepsilon$ is a unit.

Local reciprocity on $\mathcal O_\Phi^\times$ identifies $d_{\rm cyc}$ with a nonzero multiple of $\operatorname{Tr}_{\Phi/\mathbf Q_p}\log_p$, and $d_{\rm ac}$ with a nonzero linear functional on the trace-zero line killing the rational line. This follows from the local logarithm, the action of complex conjugation, and total ramification of the anticyclotomic extension. The invariant of the local Bockstein is evaluation on $\varepsilon$ under the same reciprocity convention. For $(74/p)=1$ the local image of $\varepsilon$ lies in $\mathbf Q_p$, with nonzero logarithm since it is not a root of unity. Hence the cyclotomic Bockstein is nonzero and the anticyclotomic one is zero. For $(74/p)=-1$, local Frobenius sends $\varepsilon$ to $-1/\varepsilon$, and its nonzero logarithm has trace zero; the roles reverse. At the two $p$-places the local values are opposite.

The nonzero Bockstein spans exactly the anti-invariant rational line supported at $p$ that contains (4), after scalar extension to $\Phi$. To prove the requested horizontal statement by this route requires nonvanishing of the coefficient of (4) on this line for infinitely many $p$. One-dimensionality does not determine that coefficient. A change of the two CM characters to $(\chi_{\rm cyc}\eta,1)$ would put the first input in an Artin unit and the second in additive Galois characters. Interpolation on a single principal branch retains the order-$p^2-1$ Teichmüller character, and the split Artin branch moreover has a vanishing unramified Euler factor. Neither issue is removed by the cohomology comparison (4).

## An elementary strict certificate for the auxiliary analytic rank

The analytic-rank-one input for $A$ does not require accepting a numerical approximation in a database. Its discriminant is $-2^{10}3^3$. Tate's algorithm at $2$ reaches the $I_0^*$ cubic $T^3+1$, separable modulo $2$; at $3$, replace $x$ by $x+1$, obtaining $a_2=a_4=3,a_6=9$ and $v_3(b_8)=2$, the type III case. The conductor exponents are respectively $10+1-5=6$ and $3+1-2=2$, so $N=576$. Both local Euler factors are $1$. The point $P=(1,3)$ has $2P=(-7/4,-13/8)$; Nagell–Lutz therefore proves that $P$ is not torsion.

Write $L(A,s)=\sum a_n n^{-s}$ and $c=2\pi/\sqrt N=\pi/12$. CM by $\mathbf Q(\sqrt{-3})$, together with the Euler factors at $2$ and $3$, implies $a_n=0$ unless $n\equiv1\bmod6$. Indeed a prime congruent to $5$ modulo $6$ can occur to an odd exponent only in a zero coefficient. Hasse and the Euler recurrences give $|a_n|\le d(n)\sqrt n\le2n$. Put $S=\sum a_n e^{-cn}/n$. Since $1/4<c<1/3$,
$$
 S\ge e^{-c}-\frac{2e^{-7c}}{1-e^{-6c}}
 >\frac23-\frac8{15}=\frac2{15}.
$$
Here $e^{3/2}>4$ and $e^{7/4}>5$ follow already from their first four Taylor terms. If the functional-equation sign were $+1$, the Mellin split at $1$ would give $L(A,1)=2S>0$; the analytic-rank-zero theorem would force $\operatorname{rank}A(\mathbf Q)=0$, contradicting $P$. Thus the sign is $-1$, $L(A,1)=0$, and differentiation of the same Mellin identity gives
$$
 L'(A,1)=2\sum_n\frac{a_n}{n}E_1(cn),\qquad
 E_1(x)=\int_x^\infty e^{-t}\frac{dt}{t}.
$$
Since $e^{-t}\ge1-t$ for $0<t<1$,
$$
 2E_1(c)>2(\log3-2/3)>2/3.
$$
The last inequality uses $\log3>1$, which follows from $e<3$. The complete tail over $n\equiv1\bmod6,n\ge7$ satisfies
$$
 \left|2\sum_{n\ge7}\frac{a_n}{n}E_1(cn)\right|
 \le \frac{4e^{-7c}}{7c(1-e^{-6c})}<\frac{64}{105}.
$$
Consequently **$L'(A,1)>2/35>0$**. This proves exact analytic rank one. Only the accepted analytic-rank-zero theorem, the functional equation, and the elementary coefficient bounds are used; no finite numerical rank list is an input.

Reference for the signed formulas: Ashay A. Burungale, Shinichi Kobayashi and Kazuto Ota, *p-adic L-functions and rational points on CM elliptic curves at inert primes*, Journal of the Institute of Mathematics of Jussieu 23 (2024), 1417–1460, Theorem 1.1, Proposition 3.1, formula (2.11), and Lemma 3.15; [published full text](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7F847A218FE1F6DBB390CC0279089C34/S147474802300021Xa.pdf/padic_lfunctions_and_rational_points_on_cm_elliptic_curves_at_inert_primes.pdf).


## II. The secondary cup with its defining system

We compute the rational second coefficient of the [two signed global elliptic units](../notes/2026-12-07-the-two-original-signed-elliptic-units-and-a-fixed-quadratic-bockstein.md) as a triple Massey product with zero indeterminacy. A separate finite-level identity transfers the complete angular symbol on a Gaussian Weil fibre to a class on the punctured elliptic curve.

## The canonical secondary class

Keep either pair $(K,A,E,F,\eta)$ of the [signed-cup note](../notes/2026-12-07-the-two-original-signed-elliptic-units-and-a-fixed-quadratic-bockstein.md) and its [Gaussian companion](../notes/2026-12-07-a-nonzero-ordered-gaussian-elliptic-unit-boundary-on-the-same-tensor.md). Thus $K$ is imaginary quadratic of class number one, $p$ is a sufficiently large good inert prime, $p$ splits in $F/K$, and the two rational curves are quadratic twists over $K$. Use the original compatible signed classes on the anticyclotomic tower. The curve $A$ has analytic rank one and $E$ has at least two independent rational points. Write $V_A,V_E$ for the chosen one-dimensional CM factors over $\Phi=K_p$, and pair $V_A$ with $V_E^\vee(1)$ into $D=\Phi(1)\eta$. Put $G=G_{K,S}$, $t=\gamma-1$, and $\ell(g)=\log_\gamma(g|_{K_\infty})\in\mathbf Z_p$.

The global elliptic-unit class of $E$ is divisible by $t$. Indeed the argument of [the global power test, (4)](../notes/2026-12-07-the-full-second-anticyclotomic-elliptic-unit-at-every-integral-depth.md) only needs the usual base Selmer corank to be at least two. The independent rational points remain independent over the CM field: apply complex conjugation to a CM-linear relation and separate its two rational components. The local finite condition has CM dimension one. Restriction injects the base strict Selmer group into the invariant infinite-level strict group, since the residual CM inertia character is nontrivial. [Agboola–Howard, Proposition 3.3](https://web.math.ucsb.edu/~agboola/papers/bisi_mrl_2005.pdf) equates the characteristic ideals of the strict dual and the relaxed rank-one module modulo the elliptic-unit submodule. Its localization at $(t)$ gives the asserted divisibility for every individual smoothing. In the normalized elliptic-unit convention a fixed rational smoothing prime $r$ prime to $6pf$ changes the class by a factor whose augmentation is $r^2$ minus a Frobenius character of complex absolute value $r$, invertible in the rational completed local ring at $t=0$. Complex conjugation changes $t$ to $-t/(1+t)$, preserving divisibility. All divisions in this section can be made in the rational completed local ring. Put $z_E=tZ$. The base class $B_0=Z|_{t=0}$ is strict, since the actual signed localization of $z_E$ has order at least two. Its localizations away from $p$ vanish as well. Put $A_0=\widetilde z_A|_{t=0}$ with the same complex-conjugate orientation as in the signed cup. Its localization at $p$ is finite and nonzero by [Burungale–Kobayashi–Ota, Theorems 1.1 and 1.2, Prop. 3.1 and (3.14)](https://doi.org/10.1017/S147474802300021X). Nonzero fixed smoothing factors may be retained throughout.

Represent $\widetilde z_A$ by the Iwasawa cocycle $A(t)$ with scalar action $(1+t)^{-\ell(g)}$, and $\iota Z$ by $B(t)$ with scalar action $(1+t)^{\ell(g)}$. The cup with coefficient multiplication has trivial action on the resulting group-ring variable. At each finite level its coefficient at $[\sigma]$ is $\operatorname{Cor}(\widetilde z_{A,n}\cup\sigma Z_n)$. Indeed restrict the two Shapiro modules to the layer. At index $[h]$ in the inverse-action module the restricted component is $h^{-1}\widetilde z_{A,n}$, and at index $[(h')^{-1}]$ in the direct-action module it is $(h')^{-1}Z_n$. In the product the index $h/h'=\sigma$ selects $h^{-1}(\widetilde z_{A,n}\cup\sigma Z_n)$; summing over the cosets gives the restriction of the displayed corestriction. Restriction is injective for rational coefficients at each finite level by restriction–corestriction, and the integral Shapiro formula itself is the coset transfer. This fixes the orientation of the completed pairing:
$$
             \mathcal C=\iota(t)[A(t)\smile B(t)].
$$

Use inhomogeneous cochains with $df(g,h)=g f(h)-f(gh)+f(g)$. Write $A=A_0+t A_1$ and $B=B_0+t B_1$ to first order. The cocycle conditions give
$$
      dA_1=\ell\smile A_0,\qquad dB_1=-\ell\smile B_0.
$$
For the pointwise correction $\widehat A_1(g)=A_1(g)+\ell(g)A_0(g)$ one gets $d\widehat A_1=-A_0\smile\ell$. In the cup formula the action on the second argument contributes $\ell(g) A_0(g)\otimes gB_0(h)$ at first order. The full coefficient is therefore
$$
       M=\widehat A_1\smile B_0+A_0\smile B_1.                       \tag{1}
$$
Its differential is zero by the cup rule. Also $[A_0\smile B_0]=0$: its localization vanishes at every place and the localization on $H^2(G,D)$ is injective. For the latter assertion restrict to $F$, take the $\eta$-part, apply the Kummer sequence and finiteness of the fixed $S$-class group, and use Brauer–Hasse–Noether. Since $\iota(t)=-t+t^2+O(t^3)$,
$$
                         [t^2]\mathcal C=-[M].                         \tag{2}
$$
Locally if $B_0=du$, subtract $d_{(1+t)^{\ell}}u$ from $B(t)$. Then (2) at $p$ is $-[A_0\smile B'_1]$, where $B'_1(g)=B_1(g)-\ell(g)g u$. In particular a choice of mere local primitive without its first-order correction need not compute (2).

In fact the Massey set for $(A_0,\ell,B_0)$ with the convention (1) is a singleton. Its indeterminacy consists of the sums of $H^1(G,V_A)\smile B_0$ and $A_0\smile H^1(G,V_E^\vee(1))$. The first is zero by strictness and global injectivity just used. For the second take any $y\in H^1(G,V_E^\vee(1))$ and the Kummer class of a nontorsion rational point of $E$ in $H^1(G,V_E)$. The sum of the local invariants of their cup in the untwisted $\Phi(1)$ is zero. Outside $p$ the $H^1$ groups vanish, by potential good reduction, weight one and the local Euler characteristic. Since there is only one $p$-place of $K$, the two classes annihilate each other at $p$. The first generates the one-dimensional Bloch–Kato finite line there (its elliptic logarithm is nonzero). The orthogonal complement is precisely the dual finite line by local Tate duality. Thus $y$ is locally finite. At $p$ the actual quadratic isomorphism of the two curves identifies their finite conditions, so $A_0\smile y$ has zero local invariant as well. Global injectivity in the twisted target now gives zero. This proves the assertion about all defining systems, including ones unrelated to the Iwasawa lifts.

Consequently vanishing of the actual strict class $B_0$ forces (2) to vanish, since for $B_0=0$ one may choose a zero primitive in this singleton. For a nonzero $B_0$ the two original lifts give an exact cohomological formula, but its value need not follow from the dimension of the target line.

## The complete finite-angle trace on the punctured curve

Here work on the Gaussian $C:y^2=x^3-x$. Set $F_1=U_A$, $F_2=U_E$ as in the [ordered-boundary construction](../notes/2026-12-07-a-nonzero-ordered-gaussian-elliptic-unit-boundary-on-the-same-tensor.md); throughout this section resolve their coefficient-valued formal products on integral coordinates and extend bilinearly. Their divisors are disjoint, away from $O$, and supported on old torsion of order dividing $7\cdot11\cdot340$. Let $N=p^m$, $\zeta$ primitive in $\mu_N$, and $\mathcal F_\zeta$ be the full set of primitive $Y\in C[N]$ with $e_N(Y,iY)=\zeta$ in a fixed orientation. Work over a field of definition $k$ of the tame rows and $\zeta$. Opposite points occur in pairs, so the monic polynomial
$$
             f_\zeta(X)=\prod_{\{\pm Y\}\subset\mathcal F_\zeta}
                         (X-x(Y))
$$
has divisor $\sum_{Y\in\mathcal F_\zeta}[Y]-|\mathcal F_\zeta|[O]$ when evaluated at $X=x$. Sums with transfers below use one term per closed point.

Let $w_\xi$ be the weights of a nontrivial angular character on a finite group of CM rotations modulo $N$, with $\sum w_\xi=0$. Choose $\kappa_\xi\in\mathbf Z[i]$ congruent to $\xi$ modulo $N$ and to $1$ modulo $7\cdot11\cdot340$. These endomorphisms fix each old marked point and are automorphisms on $C[N]$. Finite pushforward on Milnor $K_2$ gives the following rational-function-field class:
$$
 X_\zeta=\sum_\xi w_\xi[\kappa_\xi]_*\{f_\zeta(x),F_1\}.
$$
For an admissible divisor $D$ write $X(D)$ for the sum of its specialized symbols with their multiplicities and residue-field transfers. Then
$$
 \sum_\xi w_\xi\sum_{Y\in\mathcal F_\zeta}^{\rm closed}
   \operatorname{Cor}_{k(Y)/k}\{F_1(Y),F_2([\kappa_\xi]Y)\}
                    =-X_\zeta(\operatorname{div}F_2).                  \tag{3}
$$
Apply the residue reciprocity law for the triple $\{f_\zeta(x),F_1,[\kappa_\xi]^*F_2\}$. The first term gives the sum on the left and an $O$ term independent of $\xi$. At each point in $\operatorname{div}F_1$ the symbol of $f_\zeta$ and $[\kappa_\xi]^*F_2$ is again independent of $\xi$, since all old points are fixed. Both contributions drop out in the sum over $w_\xi$. Finally the residue at the pullback of $\operatorname{div}F_2$ is the sum of the transferred specializations of $\{f_\zeta,F_1\}$ there. Compatibility with finite pushforward gives the right side with the displayed sign. The supports in this computation are disjoint as $p$ is prime to the old level, the original tame divisors are disjoint and the rotations fix all their marks.

The total residues of $X_\zeta$ away from primitive $N$-torsion vanish. Indeed the old and $O$ residues of each summand are unchanged by $[\kappa_\xi]_*$. At a primitive point $Q$ the residue of the $\xi$-summand is supported on $[\kappa_\xi]\mathcal F_\zeta$, equivalently $e_N(Q,iQ)=\zeta^{\mathrm N\kappa_\xi}$. It depends only on $F_1([\kappa_\xi]^{-1}Q)$ and the common tame-symbol orientation. Hence changing CRT lifts changes $X_\zeta$ by an unramified class on $C$. For any such class $X$, its evaluation on $\operatorname{div}F_2$ vanishes by reciprocity for $\{F_2\}\cdot X$. Thus (3) canonically depends on the punctured-curve class modulo unramified classes. These pushforwards and their residue compatibilities are those of [Rost, *Chow groups with coefficients*, §§1–2](https://www.math-bielefeld.de/~rost/chow.html).

Formula (3) retains all independently weighted argument values on the moving finite fibre. Formula (2) uses the strict derived global elliptic-unit class and the deformation direction. Identifying the tower of transferred classes in (3), after the genuine Coates–Wiles twists, with a defining system for (1) would require matching the signed localizations, norms and the order of the augmentation derivative. No nonzero global value of (2) has been extracted by (3).

## A same-curve compact-support identity for the native second coefficient

Write $V=V_E^\vee(1)$. Choose the place of $F$ above $p$ used to trivialize $\eta$. Transport $A_0$ locally to the dual $V_E$ under the actual isomorphism of curves, and choose a nontorsion rational point $P$ of $E$. Its Kummer class in $V_E$ has nonzero localization generating the finite $\Phi$-line. Write $\operatorname{loc}_p A_0=\lambda_p\operatorname{loc}_p P$ under that identification; $\lambda_p\in\Phi^\times$.

Use compactly supported cochains with differential $d_c(b,u)=(db,\operatorname{loc}b-du)$. The strict $B_0$ has a unique compact-support lift $\widetilde B_0$ since $H^0(K_v,V)=0$ at every finite place and the rational Tate complex at a complex place is zero. At each finite $v\in S$ choose $u_v$ with $du_v=B_{0,v}$. The compact Bockstein $\beta^c_\ell$ is the connecting map for multiplication by $t$ on the deformation with scalar action $(1+t)^{\ell(g)}$ modulo $t^2$. Lift the cocycle to $(B(t),(u_v))$. Its differential divided by $t$ gives
$$
 \beta^c_\ell\widetilde B_0
       =[(0,(B'_{1,v})_v)]\in H_c^2(G,V),\qquad
 B'_{1,v}(g)=B_{1,v}(g)-\ell(g)g u_v.                               \tag{4}
$$
The global coordinate is zero because $B(t)$ is the actual lift. For the ordinary degree-one cocycle of $P$, the cup into the compact-support cone has local component $-\operatorname{loc}_v P\smile B'_{1,v}$, as follows directly from the differential $d_c$ and the product rule. Use $\operatorname{inv}_c(0,(b_v))=\sum_v\operatorname{inv}_v b_v$ for the top compact-support invariant. No finite place other than $p$ contributes, since $H^1(K_v,V)=0$ there. Comparing with (2) proves
$$
 \operatorname{inv}_p\operatorname{loc}_p[t^2]\mathcal C=
       \lambda_p\,\operatorname{inv}_c\bigl(P\smile
                        \beta^c_\ell\widetilde B_0\bigr).              \tag{5}
$$
Thus the original two-curve cup has a same-curve relaxed/strict Bockstein height. Formula (5) defines the pairing directly on cochains, independently of any choice of a de Rham splitting or local signs for geometric heights. A simultaneous reversal of the compact-support invariant and boundary convention changes their two signs together.

The point subspace already contains $B_0$ without a finiteness hypothesis. To see this, let $P,Q$ be the two independent rational points, mapped now into $V$ via polarization with its CM conjugation. If $B_0\ne0$ then $z_E\notin t^2$ in the relaxed global module. The strict main-conjecture bound $\operatorname{ord}_t z_E\ge s_K-1$ above gives $s_K=2$, where $s_K$ is the CM dimension of the usual Selmer space over $K$. Thus this space is spanned by the two Kummer classes, and its strict subspace is their localization kernel. If $B_0=0$ the same containment holds directly. Writing $l_P,l_Q$ for the images of the two points in the same one-dimensional local finite line in any basis, one therefore has $B_0=c_p(l_P Q-l_Q P)$ for a unique $c_p\in\Phi$. Formula (5) retains this scalar. The fixed-unit boundary alone does not evaluate it.
