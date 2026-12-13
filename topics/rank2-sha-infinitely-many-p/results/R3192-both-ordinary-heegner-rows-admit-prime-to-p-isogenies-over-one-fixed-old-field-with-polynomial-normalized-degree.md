# R3192 — Both ordinary Heegner rows admit prime-to-$p$ isogenies over one fixed old field with polynomial normalized degree

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-both-ordinary-heegner-rows-admit-prime-to-p-isogenies-over-one-fixed-old-field-with-polynomial-normalized-degree.md)。以下保留全部证明正文。

# Both ordinary Heegner rows admit prime-to-$p$ isogenies over one fixed old field with polynomial normalized degree

Write $A_B,A_C$ for the two primitive ordinary modular quotients in the [global logarithm comparison](../notes/2026-12-13-global-heegner-logarithm-generators-of-the-original-ordinary-division-lattices-using-two-tame-orbits-per-conductor.md). They vary with $p$. There is one fixed old ray field $F_0/K$, $K=\mathbf Q(\sqrt{-3})$, independent of $p$, and, for every sufficiently large $p$ on the retained split ray, actual isogenies
$$
             A_B\ \underset{v_p}{\stackrel{w_p}{\rightleftarrows}}\ A_C
                      \quad\text{defined over }F_0.                     \tag{1}
$$
They have degree prime to $p$, commute with the common diamond and scalar CM actions, and, with $g=\varphi(p-1)$, satisfy
$$
                  \max(\deg w_p,\deg v_p)^{1/g}\ll p^{14}.              \tag{2}
$$
More precisely each composite acts by a pair of algebraic integers in $L=\mathbf Q(\mu_{p-1})$, units at every prime over $p$, with absolute values $O(p^7)$ at every complex embedding. This gives simultaneous finite-place and archimedean control over the fixed field of comparison. The [bounded-exponent 3-depletion](../notes/2026-12-13-a-fixed-degree-three-depletion-splits-both-genuine-ordinary-modular-quotients-into-cm-elliptic-powers-with-uniformly-bounded-isogeny-exponent.md) instead compares each row to $E_1^g$ over a field which may vary with $p$. The two directions in (1) need not compose to rational integer multiplication.

## Rational identification over the old field

Use the same diamond convention in both rows. The two inducing characters on principal ideals $(\beta)$ differ only by the fixed finite old factor $\Omega^{-1}$, with common varying factor $\beta/\omega_p(\beta)$. Enlarge a fixed old ray field $F_0/K$ to kill that old character and its conjugate. The coefficient field in both rows is $L$. Indeed the theta coefficients lie in $K(\mu_{p-1})=L$ since $6\mid p-1$ and the old coefficients here are cubic units. The remaining $p$-diamond group, trivial at all old levels, acts on the marked line through the full $\mu_{p-1}$. Its actual endomorphisms generate $\mathcal O_L$ on each abelian quotient.

For an auxiliary $\ell$ the induced $\ell$-adic representations of $A_B$ and $A_C$, with this coefficient action, agree over $G_{F_0}$: in the component of each embedding of $L$ the same two Hecke characters occur after restriction. By the isogeny theorem this gives an $L$-equivariant rational isogeny over $F_0$. For example the rational space of $L$-commuting homomorphisms tensors to the corresponding $\ell$-adic intertwiner space; invertibility is a nonempty open condition there, hence holds on a rational element. On complex uniformizations from the 3-depletion the geometric central $K$ acts by complex scalars on all factors. Every geometric homomorphism respects this same scalar action. The center is defined over $K$: after passage to a splitting field the descent on $M_g(K)$ for an element of $G_K$ is inner, because all endomorphisms of $E_1$ are already defined over $K$.

Let $S=L\otimes_{\mathbf Q}K=L\oplus L$. On $H_1(A_D,\mathbf Q)$ both summands have dimension one over $L$. For each diamond embedding the two-dimensional complex homology component has one holomorphic and one antiholomorphic line, with opposite actions of the scalar $K$. The common rational isogeny identifies the two homology spaces as rank-one $S$-modules. In that identification *every* $S$-scalar homomorphism between them is defined over $F_0$: it is a common rational isogeny composed with the indicated diamonds and geometric scalar endomorphisms. The analytic map is integral exactly when it maps the full period lattice into the target lattice.

## A bounded saturation and short elements prime to $p$

Let $M_B,M_C$ be the period lattices in this common space and put $\mathcal S=\mathcal O_L\oplus\mathcal O_L$. There is a fixed positive integer $m_0$, independent of $p$, for which
$$
                m_0\mathcal S M_D\subset M_D\subset\mathcal S M_D .
                                                                         \tag{3}
$$
Indeed the 3-depletion isogenies with composites $[c]$, for bounded $c$, imply $c\mathcal O_K M_D\subset M_D$ by transporting the scalar endomorphisms of $E_1^g$. Also $3\mathcal S\subset\mathcal O_L\otimes\mathcal O_K$ in the stated product convention, by solving for the two idempotents with denominator dividing the discriminant of $K$. Combine with the integral diamond action and take a common multiple over the finitely many $c$. Each component of $\mathcal S M_D$ is then a fractional $\mathcal O_L$-ideal, after a choice of the two common $L$ bases.

For any fractional ideal $I$ of this cyclotomic $L$ there is $x\in I$ generating $I$ locally at **all** primes over $p$ and satisfying
$$
                  \max_\sigma|\sigma x|\ll g^3\sqrt{p-1}\,
                                     {\rm N}(I)^{1/g}.                  \tag{4}
$$
Here the implicit constant is absolute. Minkowski's convex body theorem applied to the product of complex disks gives a nonzero $x_0\in I$ with $\max|\sigma x_0|\le C|\mathrm{disc}(L)|^{1/(2g)}{\rm N}(I)^{1/g}$. The cyclotomic discriminant gives $|\mathrm{disc}(L)|^{1/g}\le p-1$. The $g$ elements $\zeta_{p-1}^i x_0$, $0\le i<g$, are a basis for $x_0\mathcal O_L$ and have the same archimedean bound. Their fundamental parallelepiped supplies representatives for all classes of $I/x_0\mathcal O_L$ of size at most $g$ times this bound. These representatives and the $g$ basis elements generate $I$. Choose $g$ among them spanning $I/pI$ over $\mathbf F_p$.

Because $p$ splits completely in $L$, the condition that a combination of these last $g$ elements generate $I$ locally everywhere above $p$ is the nonvanishing of a product of $g$ nonzero linear forms on $\mathbf F_p^g$. There is a nonzero value with each coefficient in $\{0,\ldots,g\}$, since $g<p$ and reduction on that Cartesian grid is injective on polynomials of degree at most $g$ in each variable, by successive univariate interpolation. Summing $g$ terms with these coefficients proves (4).

For either component, let $I_B,I_C$ be its two saturated ideals. Apply (4) to $I_C I_B^{-1}$ and $I_B I_C^{-1}$ to find $\alpha,\beta$ giving maps of the saturated lattices in opposite directions and inducing local isomorphisms at $p$. The product is integral, a unit everywhere over $p$, and
$$
                   \max_\sigma|\sigma(\alpha\beta)|
                                     \ll g^6(p-1)\ll p^7 .              \tag{5}
$$
Do this in both components. By (3), $m_0\alpha$ and $m_0\beta$, now understood as pairs, give actual opposite homomorphisms on the two original abelian varieties. They induce isomorphisms on their integral $p$-adic lattices for $p\nmid m_0$. They are the $F_0$ maps (1). Their composite has the asserted bound by (5). The rational determinant of its action on homology is the product of the absolute norms of its two component scalars, because both modules have $L$-rank one. This determinant equals the degree and is $O(p^7)^{2g}$. Each positive integral factor $\deg w_p,\deg v_p$ is at most their product. This proves (2).

## Heights and the chosen differential

For any diamond-invariant polarization on $A_C$ let $\widehat h_C$ denote its canonical height, and use the pullback polarization for $\widehat h_B$ under $w_p$. Then
$$
           \widehat h_C(w_pP)=\widehat h_B(P),\qquad
           \widehat h_B(v_pR)\ll p^{14}\widehat h_C(R).                 \tag{6}
$$
Indeed Rosati sends a diamond root of unity to its inverse, and restricts on the geometric center $K$ to complex conjugation. On $S=L\oplus L$ it therefore acts by complex conjugation on each component. For the composite endomorphism the eigenvalues of its Rosati norm are the squared archimedean absolute values in (5), with the fixed saturation factor. Diagonalization of the positive height pairing on the finite-dimensional real span of $S R$ gives (6). Diamond-invariant polarizations exist by summing the finite diamond orbit.

In particular one can place both actual global point rows in one quotient over the fixed old comparison field, with no $p$-primary isogeny factor and with (6) for these compatible height choices. The pullback of the marked $C$ eigenform differential is a nonzero algebraic multiple of the marked $B$ differential by $L$-equivariance and the one-dimensional eigenline. The $p$-integral isogeny preserves the Néron differential lattices after local base change. Recovering the comparison of the two newform-normalized differentials still requires their relative scalar. More fundamentally, the original index compares two local logarithm modules, and does not assert that the corresponding global points are divisible in the common modular quotient.
