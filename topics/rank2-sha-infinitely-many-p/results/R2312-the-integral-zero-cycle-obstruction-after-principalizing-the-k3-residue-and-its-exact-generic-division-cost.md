# R2312 — The integral zero-cycle obstruction after principalizing the K3 residue and its exact generic division cost

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-integral-zero-cycle-obstruction-after-principalizing-the-k3-residue-and-its-exact-generic-division-cost.md)。以下保留全部证明正文。

# The integral zero-cycle obstruction after principalizing the K3 residue and its exact generic division cost

Fix $k=\mathbf Q$, the non-CM curve $E=389a1$, its origin $O$ and the basis point $P=(0,0)$ used in [R2304](../notes/2026-12-12-every-usual-primary-class-is-the-sole-residue-of-a-degree-three-class-on-one-explicit-k3-double-plane.md). Write $X$ for the smooth K3 quotient of $A=E^2$ by the rotation $r(x,y)=(P-y,x)$, with the isolated quotient singularities resolved. The single boundary curve has normalization $\nu:E\to D\subset X$, and $\nu(O)=\nu(P)=x_0$ is its rational node. We use a sufficiently large study prime $p>3$ satisfying the hypotheses of R2304, with $E[p^\infty]$ having full $p$-adic linear image, and put $n=p^e$. Besides the R2304 local condition $E(\mathbf Q_p)[p]=0$, the excluded finite set of primes is uniform in $e$. Letters $[R]$ denote point cycles and $u(R)=[R]-[O]$. The map $u:E(L)\to\mathrm{CH}_0(E_L)^0$ is a group isomorphism for every field extension $L/k$.

Let $y\in\operatorname{Sel}_{n}(E/k)$, let $\xi$ be its class in the usual $\Sha[n]$, and take the representative $z\in H^3(k(X),\mu_n^{\otimes2})$ constructed in R2304 with sole residue $\beta_\xi$. The choice of the R2304 lift can be arbitrary within that construction. We compute the obstruction to representing $z$ by proper étale cohomology after constant principalization. Over the generic field of the torsor of an exact-order $n$ class we give an integral bound on how often its associated zero-cycle can be divided. The bound does not presume any conjecture on zero-cycles or Chow motives.

## The proper cycle obstruction

For every number field $L/k$ splitting $\xi$, choose $Y\in E(L)$ representing $y|_L$ under the Kummer map $E(L)/n\hookrightarrow H^1(L,E[n])$. Then
$$
 d_2^{0,3}(z_L)=\pm\,s_L(Y),\qquad
 s_L(Y)=\nu_*u(Y)\quad\text{in }\mathrm{CH}_0(X_L)/n.             \tag{1}
$$
Here the coniveau differential is given its usual target $\mathrm{CH}^2(X_L)/n$, and one common sign depends on the choices of residue and localization conventions. In particular $z_L$ belongs to the image of $H^3_{\mathrm{et}}(X_L,\mu_n^{\otimes2})$ if and only if $s_L(Y)$ is zero modulo $n$. An element that maps to zero in the function field is included in this assertion.

We first keep track of the residue on the open curve, before passing to its function field. Put $U=E-\{O,P\}$ and $M=H^1(\overline U,\mu_n)$. The R2304 lift on $U^2$ has geometric boundary at vertical $P$ equal to the image of $y$ in $H^1(k,M)$ under Hochschild–Serre. It was made antisymmetric for exchange of the factors. At vertical $O$ the boundary is the negative. These equalities concern the edge of the residue. Indeed the two geometric residues on $M$ are negatives and the two-factor geometric edge is the chosen symmetric tensor class. The involution $R\mapsto P-R$ acts by $-1$ on all of $M$: it acts so on $E[n]$ and on the puncture quotient, and its order two splits its eigenspaces since $2$ is invertible. It follows that averaging the lift under $r$ preserves the edge at vertical $P$. Equivalently the tensor switch is symmetric on the chosen coefficient, the geometric switch has the extra Koszul minus, and the remaining involution has a second minus on the acted-on factor.

The invariant étale class on $U^2$ descends to its finite quotient by the rotation, including the isolated fixed points. For the finite quotient map, higher direct images of the constant geometric coefficient vanish by proper base change and the cohomology of a finite geometric fiber. Invariants on its direct image recover the constant coefficient because each geometric fiber has one orbit, and the averaging idempotent is exact. The assertion follows on cohomology, after the Tate twist as well. Pull back to $X-D$ on the resolution. Its field restriction is the normalized corestriction $z$ of R2304 by restriction-corestriction, and its residue along $D^\circ=D-\{x_0\}=U$ has edge equal to the image of $y$. The action upstairs is free near this curve and vertical $P$ maps isomorphically to it.

Over $L$ the étale class $c_1(u(Y)|_U)$ in $H^2(U_L,\mu_n)$ has the same edge up to the common Kummer convention. This follows from the geometric Kummer sequence on $E$ and restriction to $U$. The two classes can differ only by the image of $H^2(L,\mu_n)$ since $H^2(\overline U,\mu_n)=0$. The field residue of $z_L$ is zero by the *exact*, normalized residue result of R2304, and the field image of this line bundle is also zero. Constants inject into $\operatorname{Br}(L(E))$ because $E$ has a rational point. Thus the residue on $D^\circ$ really is the indicated first Chern class, including its constant term.

For clarity, on a smooth surface $B$ the coniveau sequence gives
$$
 H^3_{\mathrm{et}}(B,\mu_n^{\otimes2})\longrightarrow
 H^3_{\mathrm{nr}}(B,\mu_n^{\otimes2})\xrightarrow{d_2}
 \mathrm{CH}^2(B)/n\longrightarrow H^4_{\mathrm{et}}(B,\mu_n^{\otimes2}).
                                                                    \tag{2}
$$
If a field class is represented on the complement of a smooth divisor $J$ and its localization residue in $H^2(J,\mu_n)$ is $c_1(H)$ for a divisor $H$ on $J$, the middle differential is the pushforward of $H$, up to the boundary sign. Here is the coniveau description. Remove the finite support of $H$, extend the étale class across the remaining $J$ by localization, and take its boundary at the removed points. Purity gives a vector of coefficients in $\mathbf Z/n$ on these points. Under the Gysin map to $H^2(J,\mu_n)$ its image is the original residue up to sign, by localization for the nested supports. Since $\operatorname{Pic}(J)/n$ injects into that group, its divisor class on $J$ equals $\pm H$ modulo $n$. Changing the extension or the chosen codimension-two support changes the coniveau representative by the codimension-one divisors of functions, precisely the boundaries in $\mathrm{CH}^2(B)/n$. This is the construction of $d_2$. For general localization and finite cycle maps see [K. Kok and L. Zhou, *Higher Chow groups with finite coefficients and refined unramified cohomology*, Advances in Mathematics 458 (2024)](https://doi.org/10.1016/j.aim.2024.109972).

Apply this calculation on $B=X_L-\{x_0\}$, $J=D^\circ_L$. The target $\mathrm{CH}^2(B)/n$ is the quotient of $\mathrm{CH}_0(X_L)/n$ by $[x_0]$. The proper differential has degree zero modulo $n$, because its étale cycle class vanishes and proper pushforward of that cycle class is its degree. Subtracting the degree at $x_0$ identifies the quotient with the degree-zero summand. This proves (1). Replacing $Y$ by $Y+nY'$ changes $s_L(Y)$ by an $n$-multiple. Replacing by $Y+P$ also leaves $s_L(Y)$ unchanged. These statements follow from the group law on $\operatorname{Pic}^0(E)$ and the identification of the two branches at the node.

## The cross product and all completions

The graph correspondence $q:A\dashrightarrow X$ of the rotation quotient, with pushforward and pullback through a common smooth resolution, satisfies $q_*q^*=4$ on $\mathrm{CH}_0(X)$ and after any extension of constants. Indeed the resolved map is generically finite of degree four between smooth proper surfaces, and birational blowups do not change zero-cycles. Near the boundary the map is everywhere defined, étale of degree four, and its point pullbacks are the actual orbits. Therefore, integrally,
$$
 q^*s_L(Y)=Z(P,Y):=u(P)\boxtimes u(Y)-u(Y)\boxtimes u(P)
           \quad\text{in }\mathrm{CH}_0(A_L).                        \tag{3}
$$
In detail the orbit over $\nu(Y)$ consists of $(P,Y),(P-Y,P),(O,P-Y),(Y,O)$. Subtract its value at $Y=O$ and use $u(P-Y)=u(P)-u(Y)$ in each factor to obtain (3). This remains true at the node. The diagonal pushforward of the principal divisor $[R]+[-R]-2[O]$ shows $2u(R)\boxtimes u(R)=0$. Polarizing gives $u(P)\boxtimes u(Y)+u(Y)\boxtimes u(P)=0$ modulo every odd prime power. Thus (3) is twice the usual decomposable Albanese-kernel symbol modulo $n$. Since four is invertible, (3) also tests divisibility by any power of $p$ on $X$ exactly.

The degree-$\operatorname{ord}(\xi)$ number fields $L$ of [R2308](../notes/2026-12-12-minimal-simultaneous-removal-of-the-k3-residue-and-two-dimensional-coefficients-in-the-top-hasse-principle.md) can be chosen to split completely at $p$ and the bad primes. For each such choice
$$
   s_L(Y)\in\ker\left[\mathrm{CH}_0(X_L)/n\longrightarrow
                        \prod_w\mathrm{CH}_0(X_{L_w})/n\right].      \tag{4}
$$
At $w\mid p$, the local group $E(\mathbf Q_p)/n$ is cyclic under the R2304 nonexceptionality condition $E(\mathbf Q_p)[p]=0$. Its alternating cross product is zero. At bad places distinct from $p$, $E(\mathbf Q_v)/n=0$ for all the sufficiently large study primes in question. At archimedean places multiplication by odd $n$ is onto. At every remaining place $K=L_w$, the curve has good reduction and the residue characteristic is different from $p$. We include the local argument to avoid any assumption on $[L:k]$ or on the residue field. Choose a finite unramified extension $K'/K$ over which $P$ becomes an $n$-multiple, by good reduction and the finite étale division fiber over the valuation ring. The norm $E(K')/n\to E(K)/n$ is onto. The formal kernel is uniquely $n$-divisible and, over finite residue fields, trace is onto: for Frobenius $F$ and extension degree $m$, the isogeny $1+F+\cdots+F^{m-1}$ is onto over the algebraic closure, and a preimage of a point fixed by $F$ is fixed by $F^m$. Norm a lift of a residue-field preimage. Now write $Y=\mathrm{N}_{K'/K}Y'$ modulo $n$ and use the projection formula for the point divisor classes in the cross product. Both terms of (3) vanish modulo $n$. This proves (4).

If (1) vanishes, the field class $z_L$ is represented by the transcendental summand
$$
                      H^1(L,\operatorname{Sym}^2 E[n]).             \tag{5}
$$
Indeed $H^3_{\mathrm{et}}(X_L,\mu_n^{\otimes2})$ identifies via Hochschild–Serre with $H^1(L,H^2(\overline X,\mu_n^{\otimes2}))$, since geometric degrees one and three vanish and the odd-primary arithmetic cohomological dimension is two. At the large primes under consideration the invariant projectors from $A$ and the exceptional divisors split the latter coefficient into the algebraic part $\operatorname{NS}(\overline X)\otimes\mu_n$ and $\operatorname{Sym}^2 E[n]$ as in R2304. Over one fixed field of definition of a set of divisor representatives for a basis of $\operatorname{NS}(\overline X)$, the algebraic summand consists of classes represented by sums of products of divisor classes with constant Kummer classes. Those products vanish in the field. Choose $p$ prime to the degree of the Galois closure of that one fixed field, so restriction detects this vanishing over every $L$. This proves (5) as an image statement. Neither (4) alone nor an adjoint Selmer bound over $\mathbf Q$ gives the necessary vanishing in (1) and (5) over the moving number fields.

## An integral homomorphism over the generic torsor

We now suppose that $\xi$ has exact order $n$, and use its torsor $T$ with twisting convention chosen so that $y$ defines a map $Y:T\to E$ of geometric slope $n$. This is the classical $n$-covering: twist the map $[n]:E\to E$ by the cocycle with values in its translation deck group $E[n]$. Its zero fiber is the finite étale affine $E[n]$-torsor classified by $y$ up to sign. Over $F=k(T)$ the generic $Y$ represents the restricted Kummer class up to the same convention. Define the integral zero-cycle $s_F(Y)=\nu_*u(Y)$ even though $F$ is no longer a number field. Formula (3) holds over $F$.

For every characteristic-zero field $k'$ over $k$ and $F'=k'(T)$, there is a homomorphism
$$
                \mathcal A_T:\mathrm{CH}_0(A_{F'})\longrightarrow E(k')
                                                                    \tag{6}
$$
with the following normalization. If $B\in E(k')$, and $V:T\to E$ has geometric slope $a\in\mathbf Z$, then
$$
              \mathcal A_T(Z(B,V))=-6aB.                            \tag{7}
$$
All constructions commute with separable extension of the constants. The integer $a$ refers to the given $E$-torsor structure on $T$ and is independent of a geometric origin.

Here is the construction. For a class on the generic fiber, take a spread $\mathcal Z\in\mathrm{CH}^2(T\times E_x\times E_y)$, and pass temporarily to an algebraic closure of $k'$. Choose an origin of $T$ there, writing $t:T\to E$ for the induced isomorphism. On $E\times E$ take the Poincaré divisor
$$
           \mathcal P=[\Delta]-[O\times E]-[E\times O].
$$
Intersect $\mathcal Z$ with $\mathcal P_{t,y}$ and push to $E_x$, subtract the push to $E_y$ of its intersection with $\mathcal P_{t,x}$, and take the degree-zero component using the common origin on the two identified copies of $E$. This gives a point of $E(\overline{k'})$.

Every vertical curve in a spread has the form $\{a_0\}\times C$ over the algebraic closure, with $C$ a divisor on $E_x\times E_y$. On it the two intersections use degree-zero divisors with common point parameter $t(a_0)$. The resulting degree-zero pushforwards are $f_C(t(a_0))$ and $f_C^\dagger(t(a_0))$, where $f_C$ is the correspondence on the elliptic Jacobian and $f_C^\dagger$ is its transpose under the principal polarization. This follows directly by applying pullback along one projection of the normalization of $C$ and the norm along the other, interchanging the projections for the transpose. Constant projections give zero on $\operatorname{Pic}^0$. Since $\operatorname{End}_{\overline k}(E)=\mathbf Z$, all these endomorphisms equal their Rosati transpose. Thus vertical terms vanish, so the prescription factors through the generic fiber by Chow localization.

Replacing $t$ by $t+c$ changes $\mathcal P_{t,y}$ by the pullback from $E_y$ of the degree-zero bundle corresponding to $c$; a constant one-dimensional factor does not affect its divisor class. This is the theorem of the square for the normalized Poincaré bundle. The analogous correction from $E_x$ has the same parameter. Applying the projection formula to the pushforward of $\mathcal Z$ to $E_x\times E_y$ yields $f_H(c)-f_H^\dagger(c)=0$, with $H$ its divisor pushforward (zero for components contracted to points). This proves independence of the chosen origin. For a $k'$-rational class every Galois conjugate therefore gives the same output, proving descent to $E(k')$ without presuming a universal degree-one divisor on $T$ defined over $k'$. Intersection, proper pushforward and passage to the generic fiber respect rational equivalence, giving (6).

To compute it, start with $u(B)\boxtimes u(V)$. The first intersection gives $-2aB$: indeed the degree of $\mathcal P$ along $(t,V)$ is $(a-1)^2-1-a^2=-2a$ by the difference map expression for the diagonal, valid also when a map is constant by degree of line-bundle pullback. The constant-$O$ terms in the $y$ variable contribute zero by normalization. For the other intersection the result is $aB$, because the constant $x=B$ gives the pullback under $t$ of the degree-zero bundle corresponding to $B$, and the pushforward under $V$ acts on its Jacobian by $a$. Constant coordinates contribute zero here. This gives $-3aB$. Exchanging $x,y$ negates (6), proving (7). In particular the image on the cycle in (3) is $-6nP$. It follows at once that $s_F(Y)$ is nontorsion. If it belongs to $p^j\mathrm{CH}_0(X_F)$, then $-6nP\in p^j E(k)$; since $P$ is primitive in the free Mordell–Weil group one has
$$
                                  j\le e.                           \tag{8}
$$
This integral upper bound applies to one actual cycle and any possible divisor of it in the whole Chow group. Multiplying the Poincaré divisor by $n$ so that it is defined over $k$ would lose a factor of $n$ in the computation. The vertical cancellation and independence of geometric origin above provide the primitive normalization.

## Exact prices for constant extensions

For $s\ge0$, let $L/k$ be any finite field extension. Suppose
$$
                s_{L(T)}(Y)\in p^{e+s}\mathrm{CH}_0(X_{L(T)}).
$$
Then
$$
                       p^{2s}\mid [L:k].                            \tag{9}
$$
If $y|_L=0$ as a class in $H^1(L,E[n])$, the sharper necessary bound is
$$
                       p^{2(e+s)}\mid [L:k],                        \tag{10}
$$
and this is the exact least possible degree for the two requirements together, for every $e,s$. The additional hypothesis trivializes the finite affine zero fiber; splitting only the genus-one torsor $\xi$ does not assert it.

Write $D_p=k(E[p^\infty])$. By (7) the given divisibility implies that $p^{e+s}C=-6p^eP$ for some $C\in E(L)$. Choose a $p^s$-division point $P_s$ of $P$. Then $C=-6P_s+T'$ for some $T'\in E[p^{e+s}]\subset E(D_p)$. The translations of $G_{D_p}$ on this point are thus those on $P_s$ multiplied by $-6$, a $p$-unit. Keeping the torsion translate is important because $L$ can have $p$-primary torsion.

We recall the elementary full-orbit argument including unequal depths. Reducing $y$ from $E[p^e]$ to $E[p]$ gives a class whose image in $\Sha[p]$ is $p^{e-1}\xi\ne0$. It is independent over $\mathbf F_p$ of the Kummer class of $P$ at $p$, which is nonzero and maps to zero in $\Sha[p]$. Restriction to $D_p$ preserves this independence. Indeed the central element $-I$ in $\operatorname{Gal}(D_p/k)$ acts as $-1$ on $E[p]$, so $H^1(\operatorname{Gal}(D_p/k),E[p])=0$ by the central-element identity and inflation-restriction. On $G_{D_p}$ the two restrictions are homomorphisms. Their combined image modulo $p$ is a $\mathrm{GL}_2(\mathbf F_p)$-submodule of $E[p]^2$. This is a semisimple direct sum of copies of the same absolutely simple natural module with scalar endomorphisms; a proper submodule would give a nonzero scalar linear relation. The reduction image is therefore the full product. Lifting to depths $e,s$, the translation image is an additive subgroup of $E[p^e]\oplus E[p^s]$. It surjects onto its full reduction modulo $p$ and hence is full by Nakayama, also when the two depths differ. For $s=0$ use only the first factor. The same single-factor argument applies to any positive level of the Kummer class of $P$.

Consequently the $G_{D_p}$-orbit of $C$ has size $p^{2s}$. If $y|_L=0$, choose an $L$-point $b$ on the affine zero fiber. The $G_{D_p}$-orbit of $(b,C)$ has size $p^{2(e+s)}$. For any such tuple over $L$, its orbit under the normal subgroup $G_{D_p}$ has size dividing the degree of its field of definition over $k$: the full Galois orbit is a union of equal-sized orbits of the normal subgroup. This proves (9) and (10).

Conversely take $L=k(b,P_s)$ for a point on the finite affine zero fiber and $p^sP_s=P$. The normal-subgroup orbit on the pair already fills the entire product of the two finite affine fibers, so $[L:k]=p^{2(e+s)}$. With $b$ as the $L$-rational origin on $T$, one has $Y(t)=p^e t$. Bilinearity on the two elliptic factors gives
$$
             Z(P,Y)=p^{e+s}Z(P_s,t)\quad\text{over }L(T).
$$
Apply $q_*$ and use $q_*q^*=4$. Since $4$ is prime to $p$, divisibility by $p^{e+s}$ follows on $X_{L(T)}$ as well. This proves sharpness including $s=0$. In fact at $L=k(b)$ the integral divisibility depth of $s_{L(T)}(Y)$ is exactly $e$: taking $s=0$ attains it, and (10) at $s=1$ would require strictly larger degree. At arbitrary transcendental finite covers of $F$, without assuming the extension comes from constants, the ordinary norm and (8) still force $p^s$ to divide the degree if $p^{e+s}$ divisibility is achieved.

For a distinct sharp consequence, take an optimal degree-$n$ field $L$ splitting $\xi$ whose point field is linearly disjoint from the full torsion and marked-point division tower as in R2308, in the range of its disjointness theorem. Over $L(T)$ the upper bound (8) persists with $j\le e$. Indeed if $j\ge e+1$, the point $C=-6P_1+T'$ above would lie in both $E(L)$ and the marked-point division tower. It is not rational over $k$ by its nontrivial $G_{D_p}$-orbit. This distinguishes the degree-$n$ fields splitting $\xi$ from the optimal degree-$n^2$ fields splitting $y$.

The gap at the target prime is now specific. Formula (1) locates the proper-field obstruction in a locally divisible, explicit symbol on a fixed surface over varying number fields. At the generic point there is an integral nonvanishing and a divisibility upper bound exactly at exponent $e$. Constant principalization of the affine lift can attain that exponent, so this estimate alone does not force nonzero reduction modulo $p^e$. A proof of finiteness for infinitely many primary groups would need further arithmetic control of that critical reduction or a bound on the remaining transcendental field classes (5) in the cases where the proper obstruction vanishes.
