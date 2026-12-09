# R1551 — 固定秩零扭曲在反圆周环类塔上的严格二层

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-strict-classes-on-the-anticyclotomic-ring-class-tower-of-the-fixed-rank-zero-twist.md)。以下保留全部证明正文。

# A strict Selmer injection into the ring class tower of the fixed rank-zero twist

Let $E:y^2=x^3+225$, let $F=\mathbf Q(\sqrt{-2})$, let $\epsilon$ be the quadratic character of $F$, and let $E'=E^\epsilon$. The curve $E'$ has the model $y^2=x^3-1800$, and its complex central value is nonzero by [the fixed-twist certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). Thus $E'(\mathbf Q)$ and its Tate–Shafarevich group are finite by the rank-zero theorem. We use this fixed second curve over the finite layers of the anticyclotomic $\mathbf Z_p$-extension of $F$.

Take a sufficiently large good $p$. At a split ordinary prime of the CM field $K=\mathbf Q(\sqrt{-3})$, impose $a_p(E)\not\equiv\pm1\pmod p$. For example this holds outside a finite set among the primes splitting completely on $E[2]$. Indeed $4$ then divides $\#E(\mathbf F_p)$, and the Hasse bound reduces the two excluded congruences to the two odd integers $\pm1$. At primes inert in $K$ one has $a_p=0$. Write $N=p^n$, $T=T_pE$, $T'=T\otimes\epsilon$ and $T_n=T/NT$, $T'_n=T'/NT'$. Put
$$
 b=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty].
$$

Let $F_\infty/F$ be the anticyclotomic $\mathbf Z_p$-extension and $[F_n:F]=p^n$. This is the pro-$p$ direction in the ring class tower at $p$. Fix complex conjugation $c$ and a topological generator $\gamma$ of $\Gamma=\operatorname{Gal}(F_\infty/F)$. Set $J_n=F_n^{\langle c\rangle}$. It is a degree-$p^n$ field with a specified real embedding. Use the strict Selmer condition of zero localization at all the places over the fixed set $\Sigma=\{2,3,5,p,\infty\}$, and impose the unramified condition elsewhere. The following injections hold at every $n$:
$$
 (\mathbf Z/p^n)^b\ \hookrightarrow\
 \operatorname{Sel}_{\rm str}(J_n,E'[p^n]),                         \tag{1}
$$
$$
 (\mathbf Q_p/\mathbf Z_p)^{1+2b}\ \hookrightarrow\
 \operatorname{Sel}_{\rm str}(F_\infty,E[p^\infty])[(\gamma-1)^2].
                                                                        \tag{2}
$$
Here the infinite-layer group can be defined by restriction and direct limit over $F_n$. In (2) the construction gives $b$ pairs of length two and at least one further invariant direction. The base curve in (1) has rank zero over $\mathbf Q$. The extension in (1) only involves a ring class character of the fixed field $F$.

## The compact obstruction with a fixed rank-zero target

Write $H_c^i$ for compactly supported Galois cohomology of $\mathbf Z[\Sigma^{-1}]$, formed with the usual Tate-modified complex at infinity. For both curves the invariants in the residual representation at every finite place of $\Sigma$ vanish. At the bad places this follows from potential good reduction and finiteness of $E(\mathbf Q_v)[p^\infty]$ for any fixed $v\ne p$, with only finitely many possible $p$. The same argument applies to $E'$. At $p$ the formal group has no rational $p$-torsion for $p>3$, and the conditions imposed above exclude rational $p$-torsion after reduction for either curve. Thus $H_c^1$ identifies with the kernel of the finite localizations. The same vanishing holds for every $p^n$. The $p$-adic local finite subgroup has rank one for $T$, and the image of any nontorsion rational point spans it rationally. At the fixed good primes outside $\Sigma$ the unramified subgroup gives the usual finite condition.

Let $M=H_c^1(\mathbf Q,T)$. The compact Kummer exact sequence, together with the preceding localization statement, gives
$$
 \operatorname{rank}_{\mathbf Z_p}M=1+b.                              \tag{3}
$$
Here $E(\mathbf Q)$ has rank two. The ordinary Mordell–Weil term is included before imposing strictness. The compact usual Selmer group has rank $2+b$, and its image at $p$ has rank exactly one. At fixed $v\ne p$ its image is zero for sufficiently large $p$. The strict group is free. Reduction $M/NM\longrightarrow H_c^1(\mathbf Q,T_n)$ is injective by the exact sequence for multiplication by $N$.

For the rank-zero twist, the usual $E'[p]$ Selmer group is zero for sufficiently large $p$. Its strict subgroup is therefore zero. By induction or the compact coefficient exact sequence the strict group is zero at every finite exponent and at the integral exponent. The relaxed group $H^2(\mathbf Q_\Sigma/\mathbf Q,T'_n)$ also vanishes: Poitou–Tate identifies its everywhere locally trivial part with the dual of the zero strict group for the Cartier dual $T'_n$, and local $H^2$ vanishes by the invariants just checked and the Weil pairing. In degree one the global Euler characteristic for the odd rank-two representation gives $H^1(\mathbf Q_\Sigma/\mathbf Q,T'_1)$ of dimension one. Vanishing of $H^0,H^2$ for all finite coefficients gives a free rank-one $\mathbf Z/N$-module in degree one at every $n$, for example by induction and surjectivity under every reduction. Poitou–Tate now gives
$$
 H_c^1(\mathbf Q,T'_n)=0,\qquad
 H_c^2(\mathbf Q,T'_n)\simeq\mathbf Z/N,\qquad
 H_c^2(\mathbf Q,T')\simeq\mathbf Z_p.                              \tag{4}
$$
For the last assertion one can either take the inverse limits of the finite duality sequences or apply duality to the discrete relaxed group of the dual Tate module. The transition maps in degree two are surjective, as follows also from $H_c^3(\mathbf Q,T'_1)=0$.

The quotient of $G_{\mathbf Q}$ on $F_\infty$ is $\Gamma\rtimes\langle c\rangle$, where $c$ acts by inversion. The coordinate of $\gamma$ in $\gamma^t c^i$ defines a global $1$-cocycle $x$ with values in $\mathbf Z_p(\epsilon)$. Thus $x(c)=0$ and $x(\gamma)=1$. The extension is unramified outside $\Sigma$. On $U=T'\oplus T$ put the action
$$
 g(a,b)=\bigl(\epsilon(g)\rho(g)a+x(g)\rho(g)b,\ \rho(g)b\bigr),
$$
where $\rho$ is the action on $T$ and we have chosen a generator of the rank-one sign lattice. Its compact cohomology boundary is
$$
 \partial_x:M\longrightarrow H_c^2(\mathbf Q,T'),\quad y\longmapsto x\smile y .
$$
The cup product here is the product of an ordinary cohomology class with a compactly supported one. In the mapping cone the local primitives of $y$ provide the local primitives of its cup product. For example $x_v\smile d t_v=-d(x_v\smile t_v)$. No local vanishing of the character $x$ at $p$ enters. Equivalently this is the functorial connecting homomorphism of a short exact sequence of compact complexes.

Let $D=\ker\partial_x$. It is a saturated submodule of $M$ of rank $d\ge b$ by (3) and (4). Each member of $D$ has a unique compact lift to $H_c^1(\mathbf Q,U)$, since $H_c^1(\mathbf Q,T')=0$. These lifts are additive and integral. On $G_{J_n}$ one has $x\equiv0\bmod N$, because its image in $\operatorname{Gal}(F_n/\mathbf Q)$ lies in the chosen reflection subgroup. The first coordinate of a lifted cocycle therefore gives an ordinary cohomology class with values in $T'_n$ there. It is strict at every place above $\Sigma$, by restriction of the compact complex followed by projection onto the split summand. This description on fields also works using the finite compact kernel of the boundary, whose lift is again unique by (4).

## Disjointness at all depths and the actual kernel

Let $L_n=F\,\mathbf Q(E[p^n])$. Then
$$
                         F_\infty\cap L_n=F.                           \tag{5}
$$
For completeness, the two inertia groups at a split good ordinary $p$ over $K$ act through the two full separate factors of the split Cartan: the formal CM component has the full cyclotomic inertia and the other component is unramified. At an inert good prime the formal CM module has height one over $\mathcal O_{K,p}$ and its Lubin–Tate inertia is the full nonsplit Cartan. Consequently over $\mathbf Q$ the image is the Cartan together with the CM involution. The quadratic characters of this group are the CM sign, the quadratic determinant character and their product. In the split case the two quadratic characters of the Cartan must agree on the factors under the involution. In the inert case there is just one quadratic character of the Cartan, which is the quadratic residue character of its norm. The quadratic determinant field ramifies at $p$, so $F$, of discriminant $-8$, belongs to none of these possibilities. Hence $F$ and $\mathbf Q(E[p^n])$ are disjoint. The element acting as conjugation on $F$ and trivially on $\mathbf Q(E[p^n])$ centralizes $\operatorname{Gal}(L_n/F)$, whereas it acts by inversion on $\operatorname{Gal}(F_\infty/F)$. The intersection, a pro-$p$ extension with both actions, is trivial for $p$ odd. This proves (5).

Let a class $y\in D/ND$ give zero first coordinate on $G_{J_n}$. On $G_{L_n}$ the two coefficient representations are trivial. Write $z$ for the first coordinate of the lift on this subgroup. Put $H=G_{L_n F_n}$. On $H$ the restriction of $z$ is an ordinary homomorphism, and it is zero because the image on $G_{J_n}$ was cohomologically zero. For $g,h\in G_{L_n}$ the formula for the lifted cocycle gives
$$
             z([g,h])=x(g)y(h)-x(h)y(g).
$$
The commutator belongs to $H$. By (5) there exists $g$ with $x(g)=1\bmod N$. It follows that $y|_{G_{L_n}}=a x$ for $a\in T_n$. Equivariance under the full rational Galois group forces $a\in H^0(\mathbf Q,T'_n)=0$. Finally restriction on $H^1(\mathbf Q,T_n)$ to $G_{L_n}$ is injective: the kernel is inflated from $\operatorname{Gal}(L_n/\mathbf Q)$ and the central element acting by $-I$ on $E[N]$ and trivially on $F$ kills this group by Sah's lemma. Since $M/NM$ injects and $D$ is saturated, the starting class was zero. This proves (1). The proof also shows the first coordinate remains injective on restriction from $J_n$ to $F_n$, and to $F_\infty$, by using $H=G_{L_nF_\infty}$ and integral commutators in $\ker x$. The full group $G_{L_n}$ has abelian anticyclotomic quotient even at infinite depth.

## The two successive augmentation coefficients

Identify $T'$ with $T$ over $F$. On $G_{F_n}$ the cocycle $z$ gives a strict class of $E[p^n]$ which we denote by $z_y$. The conjugation action of $\gamma$ on this cohomology gives
$$
            (\gamma-1)z_y=-\operatorname{res} y,\qquad
            (\gamma-1)\operatorname{res} y=0.                        \tag{6}
$$
For the sign, use $(\gamma z)(h)=\rho(\gamma)z(\gamma^{-1}h\gamma)$ and the formula for $U$. The remaining term involving $z(\gamma)$ is a coboundary. The base restriction on all of $M/NM$ is injective. Indeed a class vanishing on $G_{F_nL_n}$ is on $G_{L_n}$ a multiple $a x$, and the same equivariance and Sah argument shows it vanishes rationally. At infinite depth an identical argument applies to continuous homomorphisms $\operatorname{Gal}(F_\infty L_n/L_n)\to T_n$. Complex conjugation has sign $+$ on the base restrictions and $-$ on the first coordinates with the chosen identification $E'_F=E_F$. Alternatively independence of the two groups follows by applying $\gamma-1$ and the just-proved injectivity. Their direct sum therefore contains $1+b+d$ independent copies of $\mathbf Z/N$. The inclusions into the discrete Tate module are compatible as $n$ varies by using the same integral compact lifts. The target has no new $E[p]$ over $F_\infty$, by (5) and the residual action. Consequently the injections remain injective on passing to $E[p^\infty]$ and to the direct limit. This proves (2).

In particular if the dual fine Selmer group in this direction is torsion over $\mathbf Z_p[[\Gamma]]$, the length at the augmentation prime is at least $1+2b$. This last comparison uses only the actual subgroups constructed above. An upper bound for the length as $p$ varies, or for the $-$-part of the kernel of $(\gamma-1)^2$ along infinitely many $p$, would address the original rational group. The known rank-zero theorem supplies the center (4) over $\mathbf Q$ and by itself gives neither of those bounds over the ring class tower.

## Exact control and the remaining class group at the first layer

Write $\mathcal A_N=\operatorname{Sel}_{\rm str}(F_\infty,E[N])$ and $t=\gamma-1$. The preceding assertions admit an exact upper comparison with compact obstructions:
$$
 \big(\mathcal A_N[t^2]\big)^- \simeq
 \ker\big(H_c^1(\mathbf Q,T_n)\xrightarrow{\partial_{x,n}}H_c^2(\mathbf Q,T'_n)\big),
 \qquad
 \big(\mathcal A_N[t^2]\big)^+ \simeq H_c^1(\mathbf Q,T_n).           \tag{7}
$$
All signs here use the untwisted $E$ over $F$. To see this integrally, note first that the residual invariants of $E$ over every finite completion $F_v$ at $\Sigma$ vanish for all primes being considered. At $p$ the auxiliary extension is unramified of degree at most two. For ordinary reduction the residue eigenvalue $a_p$ has neither its first nor its second power equal to one modulo $p$. At supersingular reduction the formal Lubin–Tate torsion has nontrivial tame inertia, which remains over an unramified quadratic extension, and the reduction over the field of degree two has $(p+1)^2$ points. At a fixed old place $v$ one excludes the finite set of primes that can divide the local torsion. The same applies to the twist, which is trivial over $F$. Upon passage to any local pro-$p$ subextension of $F_\infty/F$ the invariants still vanish. Indeed any new invariant subspace of $E[p]$ is stable under a finite $p$-group, and a nonzero such subspace has a nonzero invariant vector. Globally the same vanishing follows from (5). At infinity we use Tate-modified cohomology and $p$ is odd.

Inflation–restriction now identifies $H^1$ with the invariants upstairs, both globally and at all finite places needed to test strictness. For $U_n=U/NU$ it gives
$$
 H_c^1(\mathbf Q,U_n)=
       \bigl(\mathcal A_N\oplus\mathcal A_N\bigr)^{\Gamma\rtimes\langle c\rangle}
$$
where the right side has the triangular action on coefficients. In terms of the ordinary $\Gamma$-action on each entry, the invariant pairs satisfy
$$
          c z=-z,\quad c y=y,\quad t y=0,\quad t z=-y .
$$
Thus the invariant pairs are parametrized by $\mathcal A_N[t^2]^-$ with the upper coordinate as parameter. Its image under $-t$ is exactly the compact kernel by (4) and the exact sequence of $U_n$. For the other sign, if $t^2z=0$ and $cz=z$ then $c(tz)=-tz$ because $c\gamma c=\gamma^{-1}$. But $\mathcal A_N[t]^-=H_c^1(\mathbf Q,T'_n)=0$ by the same control and (4). Hence $tz=0$, giving the second equality of (7). Since $\gamma^{p^n}$ acts trivially on $\mathcal A_N[t^2]$, the full group in (7) descends to $F_n$. Taking the reflection-fixed subgroup with the stated twist descends its minus part further to $J_n$.

At exponent $p$ the unresolved upper bound can be located in an explicit tame representation. Set $D=F_1\mathbf Q(E[p])$ and $C=\operatorname{Gal}(D/F_1)$. Its order is prime to $p$ by the CM calculation above. Let $A^\Sigma_D$ be the class group of $D$ modulo the classes of the primes above the finite places in $\Sigma$. Then
$$
 \operatorname{Sel}_{\rm str}(F_1,E[p])=
       \operatorname{Hom}_{\mathbf F_p[C]}
            (A^\Sigma_D/pA^\Sigma_D,\ E[p]).                          \tag{8}
$$
Indeed all the positive cohomology of $C$ and of its local decomposition groups with $p$-primary coefficients vanishes. Global class field theory then identifies a class with precisely the homomorphism from the class group with the indicated primes split. The dihedral action in (7) descends to (8) using the disjointness (5). In particular the dimension of its reflection-minus subspace annihilated by $(\gamma-1)^2$ is at least $b$. A bound of at most one for this specified subspace at infinitely many $p$ gives $b=0$ there whenever the usual corank is even.

The scalar $p$-rationality of $F$ concerns the trivial character of this tame cover. Indeed $F$ has class number one, finite unit group of order two and, at unramified $p>3$, no $p$th roots of unity in its local fields over $p$. The usual class field exact sequence therefore has torsion-free maximal abelian pro-$p$ quotient unramified outside $p$, and Leopoldt holds for $F$. Its maximal pro-$p$ group unramified outside $p$ is free, as are its open subgroups above the layers $F_n$. See [Gras, Section 1](https://www.numdam.org/articles/10.5802/pmb.35/) for the freeness criterion. Formula (8) requires the nontrivial residual CM representation of $C$ on $E[p]$. Its dimension is two and its central scalar $-I$ acts by $-1$. Thus scalar freeness alone places no bound of one on the subspace singled out in (8).