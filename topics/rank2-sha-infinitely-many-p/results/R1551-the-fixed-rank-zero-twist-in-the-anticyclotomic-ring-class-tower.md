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

## 补证：同一单侧类群中的两枚norm理想及真strict行

完整补证原稿见 [来源笔记](../notes/2026-12-09-two-norm-ideals-in-the-same-one-sided-class-group-and-their-evaluation-on-the-strict-mordell-weil-line.md)。以下保留全部证明正文。

# Two norm ideals in the same one-sided class group

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $F=\mathbf Q(\sqrt{-2})$, and $\epsilon=\chi_{-8}$. Fix the rational points $P=(-6,3)$ and $Q=(6,21)$. Use the ordinary prime, CM choice $\pi$, CM character $\alpha$, primitive marked generators and strict local conditions of [the ordinary norm-ideal calculation](../notes/2026-12-09-an-elliptic-unit-and-one-norm-ideal-for-the-ordinary-adjoint-obstruction-at-every-depth.md). Take $p$ sufficiently large and splitting completely in $K(E[2])$. In particular $a_p(E)\not\equiv\pm1\bmod p$. For $N=p^n$, write $S_n=\mathbf Z/N$, $T_n=S_n(\alpha_n)$ and $V_n=K(E[\pi^n])$. Its Galois group is $\Delta\times\Gamma_n$, with $\Delta$ the tame factor and $\Gamma_n$ the wild factor. Denote the Teichmüller character by $\omega$.

Use the anticyclotomic $p^n$-layer $F_n/F$ and its generator character $x$ from [the rank-zero twist calculation](../notes/2026-12-09-strict-classes-on-the-anticyclotomic-ring-class-tower-of-the-fixed-rank-zero-twist.md). Set
$$
 M_n=F V_n,\qquad D_n=F_nV_n,\qquad C_n=\mathrm{Gal}(D_n/M_n).
$$
Then $C_n=\mathbf Z/N$ acts by the chosen anticyclotomic translation. The groups $\Delta$ and $\Gamma_n$ commute with $C_n$, and the involution $\tau$ of $M_n/V_n$ acts by inversion on it. We use a reflection above $\tau$. These descriptions at every depth follow from the disjointness proved there. Let $A_L=\mathrm{Cl}(L)[p^\infty]$, let $U_L=\mathbf Z_p\otimes\mathcal O_L^\times$, and put
$$
 A_n^0=e_\omega A_{V_n}/N,\qquad \Lambda_n=S_n[\Gamma_n].
$$
We use superscripts $+$ and $-$ for the involution $\tau$ on a graded quotient or on $M_n$. These signs are over $K$.

## A norm of an actual quotient of two Robert units

For every $n$,
$$
 e_{\omega,-} A_{M_n}=0,\qquad
 e_{\omega,-} U_{M_n}
      =\mathbf Z_p[\Gamma_n]\,e_{\omega,-}u_n
      \simeq\mathbf Z_p[\Gamma_n].                                    \tag{1}
$$
Here $u_n$ can be chosen to be a norm of an actual Robert value, compatibly under norms in $n$. To prove the class group assertion at $n=1$, the twist $E'=E^\epsilon$ has analytic rank zero over $K$. Indeed both its rational central value and that of its quadratic twist by $K$ are nonzero, since the CM curve has the quadratic self-twist by $K$. The usual $E'[p]$ Selmer group over $K$ is zero for all sufficiently large $p$, by the CM rank-zero theorem. Equivariant unramified characters of $A_{M_1}$ of character $\omega\epsilon$ descend because $[M_1:K]=2(p-1)$. They give strict classes. At $\pi$ the relevant character is nontrivial on inertia. At $\bar\pi$ it is nontrivial on the decomposition group by $a_p^2\not\equiv1$. At the fixed old primes the residual invariants of the twist vanish for sufficiently large $p$. Thus all the classes of primes removed in forming the strict class group disappear after projection. This proves the claimed vanishing at the bottom.

The tame Gras theorem applies to the abelian extension $M_1/K$ and the nontrivial character $\omega\epsilon$. Dirichlet's theorem gives multiplicity one, and there are no $p$th roots of unity because $M_1/K$ is unramified at $\bar\pi$. The Gras index gives an actual generating normed Robert value modulo $p$. Its ray conductor includes $\pi$ and an old prime, since the character ramifies at each. Keep the old marking and the smoothing fixed and thicken only $\pi$ at each level. The wild subextension of $M_n/M_1$ is precisely the wild subextension of $V_n/V_1$ and lies in the enlarged ray field. The repeated-prime norm distribution and the intersections of these ray fields give $N_{M_{n+1}/M_n}u_{n+1}=u_n$ as in the ordinary norm-ideal calculation.

We give the several-prime genus argument used for the rest of the proof. For a cyclic $p$-extension $L/H$ on which $\Delta$ acts commuting with the cyclic group, suppose every ramified finite prime of $H$ has a decomposition group in $\Delta$ on which $\omega$ is nontrivial. Any representation induced from the trivial $\Delta$-action on its inertia subgroup in $\mathrm{Gal}(L/H)$ then has zero $\omega$ component. In particular the global-to-local unit norm obstruction dies in that component, by local reciprocity and the Hasse norm theorem. Also the norm induces
$$
           e_\omega(A_L)_{\mathrm{Gal}(L/H)}
                    \xrightarrow{\ \simeq\ } e_\omega A_H .           \tag{2}
$$
For this last assertion let $\mathcal H$ be the Hilbert $p$-class field of $L$ and abelianize $\mathrm{Gal}(\mathcal H/H)$. The commutator subgroup is exactly $(\sigma-1)A_L$ since its quotient by $A_L$ is cyclic. The kernel of the passage from this abelianization to the Hilbert $p$-class group of $H$ is generated by inertia at the ramified primes of $L/H$. Each such inertia maps injectively to the cyclic group, so its conjugates form a quotient of the indicated permutation module. The $\omega$ component of $\mathrm{Gal}(L/H)$ itself is zero. Artin reciprocity gives (2) with the ideal norm as written.

For $M_n/M_1$ the possible ramification is at primes over $\pi$, with full $\Delta$ stabilizer. Applying (2) and Nakayama gives the class group vanishing in (1). For the unit assertion, a norm-one unit is $g b/b$ for a generator $g$ of $\Gamma_n$. The ideal of $b$ is invariant and differs from an extended ideal by a combination of ramified primes. These terms die after $e_{\omega,-}$, and the extended ideal is principal after projection by the bottom class group vanishing. This proves norm injectivity on the projected unit coinvariants. The norm contains the chosen bottom unit. Nakayama and the full rank $|\Gamma_n|$ given by Dirichlet's theorem now prove (1).

For the second application of (2), namely $D_n/M_n$, only primes over $p$ can ramify. At $\pi$ the group $\Delta$ is in the decomposition group over $KF$. At $\bar\pi$ its intersection with that decomposition group contains the Teichmüller part of $\alpha(\mathrm{Frob}_{\bar\pi})^f$, where $f=1$ or $2$ is the unramified residue degree from $KF/K$. This assertion holds on the whole wild torsion tower since the closed subgroup generated by an element of $\Delta\times\mathbf Z_p$ contains its prime-to-$p$ part. The Teichmüller part is nontrivial by the same $a_p$ condition. Choose a single nonidentity element $h$ in this intersection. The extension $M_n/KF$ is abelian, so $h$ fixes every place above $\pi$ and $\bar\pi$ at all levels.

The actual unit $v_n=h(u_n)/u_n$ is a global norm from $D_n$. At a possibly ramified place $h$ fixes the place and acts trivially on $C_n$, so the two local symbols agree exactly. At every other place unramified local norm surjectivity holds on units. Global cyclic norm reciprocity applies. Moreover $\omega(h)-1$ is a unit, hence $e_{\omega,-}v_n$ is still a generator in (1). With $\sigma_n$ of $x$-coordinate one, choose solutions
$$
 N_{D_n/M_n} w_n=v_n,\qquad
 (w_n)=\mathfrak B_n^{\,1-\sigma_n},\qquad
 d_{F,n}=e_\omega[\,N_{M_n/V_n}N_{D_n/M_n}\mathfrak B_n\,]\in A_n^0. \tag{3}
$$
The ideal equation follows by exactness of the cyclic ideal permutation sequence at norm zero. Whether or not the original $u_n$ is everywhere a norm, (3) only uses the displayed actual quotient. Passage from the $+$ component on $M_n$ to $V_n$ by the ideal norm has inverse extension divided by two.

## Two exact rows and their common quotient

Let $x_n$ be restricted from $\mathbf Q$ to $K$. With a compatible basis of the dual sign twist,
$$
 \eta_{F,n}=\operatorname{cor}_{M_n/K}
      \bigl(\kappa_N(v_n)\otimes1_{\alpha_n^{-1}\epsilon}\bigr)
       \ \text{generates }H^1(K,\mu_N\otimes S_n(\alpha_n^{-1}\epsilon)).
$$
The group is free of rank one. This follows as in the rank-zero twist calculation: both Cartier-dual CM components of $E'/K$ have zero strict residual Selmer group; their global and local invariants vanish; the Euler characteristic for a rank-one representation over an imaginary quadratic field gives rank one in relaxed degree one. The same argument at higher exponents and duality give cyclic groups on either side at every $n$. Reduction of the displayed class to the bottom level is the actual trace of the bottom unit after twisting. Its restriction is a unit times the nonzero $\omega\epsilon$ component of the unit by (1). Norm compatibility before corestriction gives primitivity at every exponent, without division by a wild group order.

For $y\in S_n^0=H_c^1(K,T_n)$ let $f_y$ denote its unramified Artin character on $V_n$. Denote by $d_{P,n}$ the ordinary ideal of the fixed point $P$ from [the full augmentation calculation](../notes/2026-12-09-the-full-augmentation-quotient-on-the-ordinary-tower-and-the-two-norm-ideals-at-inert-primes.md). With coordinates on the two targets defined by the primitive adjoint generator there and by $\eta_{F,n}$ here, the two evaluations are
$$
       y\longmapsto
       \big(f_y(d_{P,n}),\ f_y(d_{F,n})\big)\ \in S_n^2.              \tag{4}
$$
These are respectively $r_{P,n}\smile y$ and $x_n\smile y$ in the common cup–Artin sign convention. Indeed on $M_n$ the class $x_n$ is the cyclic translation character. Its cup with $\kappa_N(v_n)$ is the class of $N_{D_n/M_n}\mathfrak B_n$ in the ideal class group modulo $N$, by the cyclic norm cochain computation of the ordinary norm-ideal calculation. Pairing with $y$, applying the projection formula, and then taking the ideal norm from $M_n$ to $V_n$ gives the second coordinate of (4). The $\Sigma$-ideal and ordinary $\omega$ components agree, since at every removed prime the tame component in its decomposition group is nontrivial. This also proves independence of all norm-equation choices after projection and reduction. Norm compatibility yields $N_{V_{n+1}/V_n}d_{F,n+1}=d_{F,n}\pmod {p^n}$, using reduction of $x$ and the projection formula on $M_n$ before taking the quadratic norm.

For clarity, with $I=(\sigma_n-1)$ the full corresponding class-group presentation is
$$
 e_{\omega,-}\big(I A_{D_n}/I^2 A_{D_n}\big)
   \simeq ( A_n^0/\Lambda_n d_{F,n})\otimes\epsilon .                 \tag{5}
$$
By (2), multiplication by $\sigma_n-1$ makes this graded quotient the coinvariants modulo norms of ambiguous classes, with the sign twist because $\tau$ inverts $\sigma_n$. Strongly ambiguous ideals contribute $N A_{M_n}$ in the $\omega$ component. The remaining invariant ideals over ramified primes disappear by the same decomposition-group calculation. The quotient of ambiguous by strongly ambiguous classes is obtained from units which are norms of elements, modulo norms of units: the map takes $(w)=\mathfrak B^{1-\sigma_n}$ to $Nw$ and Hilbert 90 gives its kernel. On the projected components the change $\tau:\sigma_n\mapsto\sigma_n^{-1}$ interchanges the sign of this map. Thus the contribution to the $+$ coinvariants whose multiple by $I$ lies in the $-$ graded part is exactly the image of the units $e_{\omega,-} U_{M_n}$. The two successive norms in (3) and (1) identify it with $\Lambda_n d_{F,n}$. Projecting with respect to $\Delta$ commutes with the cyclic action at every step; the sign decomposition is only taken on the indicated quotient.

The common target quotient for the simultaneous test is
$$
 Q_{P,F,n}=A_n^0/(\Lambda_n d_{P,n}+\Lambda_n d_{F,n}),\qquad
 \ker(4)=\operatorname{Hom}_{\Lambda_n}(Q_{P,F,n},S_n(\alpha_n)).    \tag{6}
$$
To verify equality, restriction identifies all of $S_n^0$ with $\operatorname{Hom}_{\Lambda_n}(A_n^0,S_n(\alpha_n))$. Inflation and restriction work through the whole wild level since a central element of the tame factor acts on $T_n$ by a scalar different from one modulo $p$. They work locally at all finite places of $\Sigma$ by the same nontrivial-decomposition argument. The right group in (6) then follows from (4). In (6) one must retain the possibly smaller norm image $B^0_n=e_\omega N_{X_n/V_n}A_{X_n}/N A_{V_n}$ when comparing with the *whole* point-tower graded part, where $X_n=V_n(\pi^{-n}P)$. The part of $Q_{P,F,n}$ coming from that tower is exactly
$$
 B_n^0/\big(\Lambda_n d_{P,n}+(B_n^0\cap\Lambda_n d_{F,n})\big).
$$
Its residual quotient in $Q_{P,F,n}$ is $A_n^0/(B_n^0+\Lambda_n d_{F,n})$. In particular no containment of $d_{F,n}$ in $B_n^0$ is required.

## Evaluation on the known strict Mordell–Weil direction

Take compatible local coefficients $a_P,a_Q\in\mathbf Z_p$ for the Kummer classes of the two points relative to a generator of the free local formal Kummer lattice at $\pi$. They are proportional to the two formal elliptic logarithms with a common nonzero scale. Put $e=\min(v_p(a_P),v_p(a_Q))$ and $(l_P,l_Q)=p^{-e}(a_P,a_Q)$. The class
$$
                         y_0=l_Q r_P-l_P r_Q
$$
is strict. At $\pi$ the two local classes cancel in the integral lattice. At $\bar\pi$ the finite local condition on $T_\pi$ is zero by the unramified nonanomalous character, and the other finite local images of the fixed points are zero for large $p$.

Represent both ideals in (4) by products of primes away from $\Sigma$. Before applying $e_\omega$, use (3) and the point norm formula to determine such representatives. Norm solutions may first be multiplied by norm-one elements to have valuation zero everywhere above $\Sigma$: in each orbit the valuations have sum zero and are cyclic differences, so use weak approximation followed by Hilbert 90. Then remove any invariant prime factors of the chosen $\mathfrak B$ in these orbits. The two raw Frobenius coordinates on the common division field $V_n(p^{-n}P,p^{-n}Q)$ are taken using the $\pi$-component in each Kummer character. Use the same basis as in the point norm formula. Write them as $(r_P(\mathfrak d),r_Q(\mathfrak d))$ for the unprojected ideal representative. Applying $e_\omega$ does not change their $\omega$ evaluations. The two entries of (4) on $y_0$ are now
$$
 \left(-l_P\, r_Q(\mathfrak d_{P,n}),\
        l_Q\,r_P(\mathfrak d_{F,n})-l_P\,r_Q(\mathfrak d_{F,n})\right).
                                                                         \tag{7}
$$
The first Kummer coordinate of the first raw vector is exactly zero: the actual representative $\mathfrak d_{P,n}$ is an ideal norm from the very cyclic field cut out by $r_P$. At every unramified prime the norm residue degree annihilates its Frobenius in that field. For the second ideal the norm is from the ring class extension, so this particular vanishing argument does not apply to $r_P(\mathfrak d_{F,n})$.

The two combinations in (7) are intrinsic. A principal change of representative can change the two individual evaluations, since the individual Kummer characters can ramify at $\pi$. Their change is in the local line generated by $(a_P,a_Q)$, by global reciprocity and the preceding local finite-condition calculation. Thus pairwise independence of the two norm constructions does not supply a nonzero determinant on two unramified Mordell–Weil rows. Over $\mathbf Q_p$ the strict known Mordell–Weil space is one-dimensional. For any actual strict rows $y_1,y_2$ the determinant is precisely $f_{y_1}(d_{P,n})f_{y_2}(d_{F,n})-f_{y_2}(d_{P,n})f_{y_1}(d_{F,n})$. Establishing a rank bound for (6) or a fixed critical-value formula for either nontrivial entry of (7) requires an additional arithmetic input.

## 补证：Thirteen fixed rank-one twists detect the strict Mordell–Weil line

完整补证原稿见 [来源笔记](../notes/2026-12-09-thirteen-fixed-rank-one-twists-detect-the-strict-mordell-weil-line-by-anticyclotomic-heights.md)。以下保留全部证明正文。

# Thirteen fixed rank-one twists detect the strict Mordell–Weil line by anticyclotomic heights

Let $E/\mathbf Q$ be $y^2=x^3+225$, with $P=(-6,3)$ and $Q=(6,21)$. These points span the rank-two rational Mordell–Weil group over $\mathbf Q$. There are thirteen fixed imaginary quadratic fields $F_i$ and nontorsion points $S_i\in E(F_i)^-$ with the following property. Each twist $E^{\epsilon_i}$ by the quadratic character of $F_i$ has analytic rank one and finite Tate–Shafarevich group. For every sufficiently large good ordinary study prime $p$, let $h_i$ be the anticyclotomic height on $E(F_i)$, using any nonzero coordinate on the anticyclotomic $\mathbf Z_p$-extension of that field. Then
$$
 \operatorname{rank}_{\mathbf Q_p}
 \left( h_i(P,S_i),\,h_i(Q,S_i)\right)_{1\le i\le13}=2.                 \tag{1}
$$
In particular, with $\ell_P=\log_E P,\ \ell_Q=\log_E Q$ in the common differential $dx/(2y)$, there is an $i$ such that
$$
                 \ell_Q h_i(P,S_i)-\ell_P h_i(Q,S_i)\ne0.               \tag{2}
$$
The fields and points are chosen before $p$. The index that works in (2) can depend on $p$. The primes in the statement include those inert in any selection of the auxiliary $F_i$. For the comparison with the integral study setup we keep $a_p(E)\not\equiv\pm1\bmod p$, as in [the strict ring class construction](../notes/2026-12-09-strict-classes-on-the-anticyclotomic-ring-class-tower-of-the-fixed-rank-zero-twist.md). The height and its detection here are rational over $\mathbf Q_p$.

## Choosing the fields and their negative points

The newform of $E$ has trivial nebentype and functional sign $+1$. Apply part (i) of the introductory theorem of Bump–Friedberg–Hoffstein with the prime divisors of its level in the prescribed split set. It supplies a negative fundamental discriminant $D$ with $L(E^{\chi_D},s)$ having a simple zero at $s=1$. To obtain thirteen distinct fields, at each step add one ramified prime from every previously chosen quadratic field to the prescribed split set. The new field differs from each of them. The Gross–Zagier–Kolyvagin rank-one theorem for the twists gives the asserted rank and finiteness. Choose a nontorsion rational point on each twist and transport it to a point $S_i^0\in E(F_i)$ with $c_i S_i^0=-S_i^0$, where $c_i$ is the nonidentity automorphism of $F_i$. See [Bump–Friedberg–Hoffstein, Invent. Math. 102 (1990), pp. 543–544](https://wstein.org/papers/bib/bump-friedberg-hoffstein-nonvanishing.pdf#page=3).

Write $L$ for the compositum of the fields. The $S_i^0$ are independent in $E(L)\otimes\mathbf Q$ because their thirteen nonzero components belong to pairwise distinct quadratic characters of $\operatorname{Gal}(L/\mathbf Q)$. This argument only needs the characters to be distinct.

## One algebraic group and fixed points compact at every finite place

Use the principal polarization of $E$. For $R=P,Q$ let $G_R$ be the restriction of the Poincaré biextension to $E\times\{R\}$. Its extension class in $E^\vee$ is $R$ in this convention. Form the fiber product
$$
 1\longrightarrow T=\mathbf G_m^2\longrightarrow
 G=G_P\times_E G_Q\xrightarrow{\pi}E\longrightarrow0.                 \tag{3}
$$
It has dimension three and is defined over $\mathbf Q$. Its torus coordinates keep the labels $P,Q$.

For each $i$ there is an algebraic point $\gamma_i\in G(F_i)$, compact at every finite place, such that $c_i\gamma_i=-\gamma_i$ and $S_i=\pi\gamma_i$ is a nonzero integral multiple of $S_i^0$. Here compact means that the point lies in a compact subgroup of the local group. To see this, first lift $S_i^0$ to any $g\in G(F_i)$, using $H^1(F_i,T)=0$. Outside finitely many places $g$ is integral in a common smooth group model and belongs to the compact group of integral points. At a remaining place $w$ choose a compact open subgroup $U_w$ of $G(F_{i,w})$. Its image in $E(F_{i,w})$ is open, since $\pi$ is smooth, and has finite index by compactness of $E(F_{i,w})$. After one common multiple $m$ we can write $mg=t_w+u_w$ with $t_w\in T(F_{i,w})$ and $u_w\in U_w$. At the other places take zero torus valuations. The two finite lists of valuations of the $t_w$ define fractional ideals of $F_i$. After multiplication by the class number they are principal. Correct the corresponding multiple of $g$ by the negatives of the two global torus elements generating these ideals. At every exceptional place the remaining torus coordinates are units, hence compact; adding a compact open subgroup still gives a compact subgroup. At every other place the correction is a pair of units and preserves compactness. Subtract the conjugate of the resulting point. The difference is compact at every finite place and projects to $2m h_{F_i} S_i^0$. This gives all the required marks once and for all.

Let $\Gamma\subset G(L)$ be the group generated by the $\gamma_i$. Its projection to $E(L)$ has rank thirteen and the map on $\Gamma$ has zero kernel. If a connected algebraic subgroup $H\subset G_{\overline{\mathbf Q}}$ surjects onto $E$, then $H=G$. In fact, if $(H\cap T)^0$ were a proper subtorus, an integral character $(a,b)\ne(0,0)$ trivial on it would push (3) out to an extension with class $aP+bQ$. The map from $H$ into that extension descends through the connected torus kernel to a lift of an isogeny onto $E$. Pullback by this isogeny splits the extension. Its class would be torsion, contrary to the rational independence of $P,Q$. For a disconnected proper subgroup the projection is therefore finite. It follows that $\Gamma$ meets every proper algebraic subgroup in rank zero.

## The logarithms span the full local Lie algebra

At every finite place $v$ of $L$, the group $\Gamma$ lies in a compact subgroup of $G(L_v)$, by taking the sum of compact subgroups for its finitely many generators. Apply Waldschmidt's finite-place inequality (6.1) in §6(a) of *Sous-groupes analytiques de groupes algébriques*. In his notation $d=\dim G$, $\rho=2$ for a non-linear group, and
$$
 \mu=\inf_{H\subsetneq G}
   \frac{\operatorname{rank}_{\mathbf Z}(\Gamma/(\Gamma\cap H))}
        {\dim(G/H)}=\frac{13}{3}.
$$
The last equality uses $H=0$ as well as the subgroup argument above. His inequality bounds the $L_v$-dimension of the span of the logarithms from below by $d\mu/(\mu+\rho)=39/19>2$. Thus
$$
             \operatorname{span}_{L_v}\{\log_G\gamma_i\}
                         =\operatorname{Lie}(G)\otimes L_v.             \tag{4}
$$
The nonarchimedean statement is explicitly made following (6.1) on p. 653. Its compactness hypothesis explains why the lifts above were chosen globally before applying the theorem. See [Waldschmidt, Ann. of Math. 117 (1983), pp. 652–653](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/AnnMaths117-1983.pdf#page=27).

## Reading the actual anticyclotomic height at every auxiliary splitting type

Fix a good ordinary $p$ outside the finite ramification set of $L$ and choose $v\mid p$ in $L$. For $R=P,Q$ let
$$
 \lambda_{R,p}:\operatorname{Lie}(G)(\mathbf Q_p)\longrightarrow\mathbf Q_p
$$
be the projection to $\operatorname{Lie}G_R$ followed by the differential of the ordinary local Poincaré splitting for the local logarithm normalized by its usual derivative on principal units. The restrictions of these two forms to $\operatorname{Lie}T$ are respectively the first and second coordinate. They are defined over $\mathbf Q_p$. Their base changes are the same differentials over every $F_{i,w}$ above $p$. Indeed the good ordinary formal Poincaré trivialization is unique and commutes with base change. Equivalently, the unit-root Hodge splitting specifies the same rigidification on the restricted extension. The local height for a character with differential $\tau:F_{i,w}\to\mathbf Q_p$ is obtained by applying $\tau$ to this $F_{i,w}$-linear form on logarithms of compact points. To apply the formal trivialization when $R$ itself lies outside the formal group, first multiply $R$ into it and divide the resulting functional by that integer, using the second biextension law. The choice of the local logarithm on a uniformizer has no effect on a compact subgroup. These assertions also follow from the construction of the rigidification in [Iovita–Werner, §1, including the comparison with Mazur–Tate 1.9, 1.11.6 and 5.11.2](https://arxiv.org/abs/math/0209362).

Choose an anticyclotomic idele class character $\rho_i$ with image a lattice in $\mathbf Q_p$ and kernel giving the anticyclotomic extension. Fix the Artin and height sign conventions uniformly. The global pairing at $(R,S_i)$ is the sum of the local $\rho_i$-splittings on the projection of the same $\gamma_i$ to $G_R$. Changing a lift adds the global character on a principal idele, which is zero. For $w\nmid p$ each local splitting on $G_R(F_{i,w})$ is a continuous homomorphism and kills compact subgroups. In fact a compact local group has an open pro-residue-characteristic subgroup, and its finite quotient has no nonzero homomorphism to $\mathbf Q_p$. The archimedean characters are trivial. This leaves precisely the places over $p$. The anticyclotomic character has a nonzero differential at these places: otherwise it would be everywhere unramified and factor through a finite class group. For the global and local conventions see [Mazur–Stein–Tate, §§2.1, 2.7 and 2.9](https://www.wstein.org/papers/pheight/pheight.pdf).

* If $p$ splits in $F_i$, identify both completions with $\mathbf Q_p$ via $w=v|_{F_i}$ and conjugation. The differentials of $\rho_i$ are opposite. The two local points are also opposite, since $c_i\gamma_i=-\gamma_i$. Their height contributions add. Writing the differential at $w$ as $a_i$ times the identity gives $h_i(R,S_i)=2a_i\lambda_{R,p}(\log_G\gamma_i)$.
* If $p$ is inert in $F_i$, let $k=F_{i,w}$ and let $\sigma$ be its nonidentity local automorphism. The differential $\tau_i:k\to\mathbf Q_p$ is anti-invariant, kills the rational line, and is nonzero on $k^-=\ker\operatorname{Tr}_{k/\mathbf Q_p}$. Both $\lambda_{R,p}(\log_G\gamma_i)$ belong to $k^-$, by the rationality of $\lambda_{R,p}$ and the negative sign of $\gamma_i$. On this one-dimensional $\mathbf Q_p$-line $\tau_i$ is multiplication by the same scalar $a_i=\tau_i(t)/t\in k^\times$ for each $R$, where $t\ne0$ is any element of $k^-$. There is one local contribution, giving $h_i(R,S_i)=a_i\lambda_{R,p}(\log_G\gamma_i)$.

Put $b_i=2a_i$ or $a_i$ respectively, and view the marked field in $L_v$. The pair of entries in row $i$ is exactly $b_i(\lambda_{P,p},\lambda_{Q,p})(\log_G\gamma_i)$. In addition, $z_E=d\log_E\circ d\pi$ is zero on the torus and nonzero on the elliptic quotient. Hence $(\lambda_{P,p},\lambda_{Q,p},z_E)$ is a basis of the dual three-dimensional Lie algebra. Equation (4) gives the stronger rank statement
$$
 \operatorname{rank}_{L_v}
 \big(h_i(P,S_i),\,h_i(Q,S_i),\, b_i\log_E S_i\big)_{i}=3.             \tag{5}
$$
In particular the first two columns are independent. Their entries lie in $\mathbf Q_p$, proving (1). This proof permits the logarithmic normalizations and the third entries to vary with the fields. The single row factor $b_i$ is precisely what permits joint comparison of the first two entries in the inert case.

## Strict compact cup products and the remaining Selmer dimension

Let $V=V_pE$ and enlarge $\Sigma$ to contain the finitely many ramified primes of the chosen fields together with all bad places, $p$ and infinity. Work over $\mathbf Q_p$. Use the compact class
$$
            y_0=\ell_Q\,\kappa(P)-\ell_P\,\kappa(Q)
               \in H_c^1(\mathbf Z[\Sigma^{-1}],V).
$$
The elliptic logarithm identifies the local finite subspace at $p$ with the one-dimensional tangent space, so its localization is zero. At the other finite places the elliptic Kummer maps of local points vanish with rational coefficients. The invariant space of $V$ at each of these places is zero, since the torsion subgroup of an elliptic curve over a fixed nonarchimedean local field is finite. Thus $y_0$ has an unambiguous compact lift. It is nonzero by independence and by injectivity of the local elliptic logarithm modulo torsion on each individual point.

The dihedral anticyclotomic coordinate gives $x_i\in H^1(\mathbf Q,\mathbf Q_p(\epsilon_i))$. On $G_{F_i}$ it is $\rho_i$ under class field theory. The negative point defines $s_i\in H_f^1(\mathbf Q,V\otimes\epsilon_i)$ with restriction $\kappa(S_i)$, using the chosen identification over $F_i$. Under a common cochain and Weil-pairing orientation one has
$$
 2\,\langle x_i\smile y_0,s_i\rangle_{\rm PT,\mathbf Q}
      =\pm\left(\ell_Q h_i(P,S_i)-\ell_P h_i(Q,S_i)\right).            \tag{6}
$$
Here the compact source in degree two is paired with ordinary global degree one. To check the identity, restrict first to $F_i$. The compact cone maps to the Greenberg Selmer cone by the zero local condition mapping into the ordinary one. Its dual is the map from the dual Selmer cone to relaxed cohomology. Both maps commute with the connecting morphism of the anticyclotomic group ring modulo the square of augmentation, because they are maps of the corresponding short exact coefficient diagrams. On the compact cone this connecting morphism is cup with the additive character, including the primitives at the local places. On the ordinary cone its Poitou–Tate pairing with a usual Selmer class is the ordinary height by the Bockstein construction. Good ordinary reduction gives the unit-root height and there is no exceptional-zero local invariant with rational coefficients: the unit Frobenius eigenvalue cannot be one, by the Weil bound on its complex absolute value. The comparison on Mordell–Weil points is the Mazur–Tate pairing above, up to the common orientation. Finally restriction on both factors multiplies the global trace by $[F_i:\mathbf Q]=2$. See [Nekovář, *Selmer complexes*, §§0.16 and 11.3–11.4](https://www.numdam.org/item/AST_2006__310__R1_0/) and [Balakrishnan–Besser, comparison of heights on elliptic curves](https://arxiv.org/abs/1201.6016).

It follows that the common kernel of the thirteen actual compact boundaries on the original strict Selmer group has trivial intersection with its strict Mordell–Weil line. Moreover, modulo that line the common kernel injects into $V_p\Sha(E/\mathbf Q)$. More explicitly, let $M=H_c^1(\mathbf Z[\Sigma^{-1}],V)$. Its strict local condition is contained in the usual one, and the kernel of $M\to V_p\Sha$ is exactly $\mathbf Q_p y_0$. Thus the restriction of $M\to V_p\Sha$ to the common kernel is injective. At least one fixed pair among the thirteen gives a nonzero minor of (1) for infinitely many ordinary study primes, by finite pigeonhole. The rank-one twists are auxiliary. The argument detects a Mordell–Weil class on the fixed rank-two curve and supplies no upper bound for the dimension of $V_p\Sha$ as $p$ varies.


## 补证：A classical anticyclotomic boundary with kernel equal to the original rational Tate–Shafarevich module

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-classical-anticyclotomic-boundary-whose-kernel-is-the-rational-tate-module-of-the-original-tate-shafarevich-group.md)。以下保留全部证明正文。

# A classical anticyclotomic boundary whose kernel is the rational Tate module of the original Tate–Shafarevich group

Let $E:y^2=x^3+225$ and use the fixed fields, points and semiabelian group $G$ of [the thirteen-twist construction](../notes/2026-12-09-thirteen-fixed-rank-one-twists-detect-the-strict-mordell-weil-line-by-anticyclotomic-heights.md). Write $P=(-6,3)$, $Q=(6,21)$, $V=V_pE$ and $V_p\Sha=T_p\Sha(E/\mathbf Q)\otimes_{\mathbf Z_p}\mathbf Q_p$. The negative point $S_i$ on $E/F_i$ is the image of a nontorsion rational point on the analytic-rank-one twist $E_i=E^{\epsilon_i}$. Let $x_i\in H^1(\mathbf Q,\mathbf Q_p(\epsilon_i))$ restrict to a nonzero coordinate $\rho_i$ on the anticyclotomic $\mathbf Z_p$-extension of $F_i$. Fix a finite set $\Sigma$ containing the archimedean place, $p$, all primes of bad reduction and those ramifying in these fields. All cohomology groups below are over $\mathbf Z[\Sigma^{-1}]$ or the corresponding ring over a number field, with rational $p$-adic coefficients and the usual Tate modification at infinity. Denote $M=H_c^1(\mathbf Z[\Sigma^{-1}],V)$.

For every sufficiently large good $p$, one of the thirteen compact boundaries
$$
 \partial_i=x_i\smile-:M\longrightarrow H_c^2(\mathbf Z[\Sigma^{-1}],V\otimes\epsilon_i)
$$
is surjective and the usual Kummer quotient restricts to an isomorphism
$$
                  \ker\partial_i\ \xrightarrow{\ \sim\ }\ V_p\Sha.       \tag{1}
$$
The map is induced by inclusion of strict classes in the usual Selmer group. For the ordinary study primes the original height calculation gives the required nonzero evaluation. The argument with local Tate-module splittings below establishes the same detection at supersingular primes. No integral index bound is used in (1).

## The quotient and its one-dimensional target

At any nonarchimedean place the invariants of $V$ and of $V\otimes\epsilon_i$ vanish. Indeed the elliptic-curve torsion over that fixed local field has finite $p$-primary part. Thus $M$ is the strict kernel of localization. For a place away from $p$, both the rational local finite condition and the rational local $H^1$ are zero, by local duality and the local Euler characteristic. At $p$, the finite local condition on $V$ has dimension one and is spanned by the Kummer class of $P$, whose logarithm is nonzero. The global Kummer exact sequence therefore gives
$$
 0\longrightarrow \mathbf Q_p y_0\longrightarrow M
   \longrightarrow V_p\Sha\longrightarrow0,\qquad
 y_0=(\log_E Q)\kappa(P)-(\log_E P)\kappa(Q).                          \tag{2}
$$
For surjectivity, first lift a Tate-module class to the usual rational Selmer group. Its localization is finite. Subtract the unique required multiple of $\kappa(P)$ to kill that localization. The kernel consists of the one relation between the two independent global points under the local logarithm.

For $V_i=V\otimes\epsilon_i$ the usual rational Selmer group is the line generated by the class $s_i$ of $S_i$, since $E_i$ has rank one and finite Tate–Shafarevich group. Its nonzero local elliptic logarithm at $p$ implies $H_c^1(V_i)=0$. The self-duality $V_i^*(1)\simeq V_i$ and global duality give $H^2(V_i)=0$. The global Euler characteristic gives $\dim H^1(V_i)=1$, using $H^0(V_i)=0$ and the one-dimensional minus space for complex conjugation. Thus evaluation against $s_i$ identifies $H_c^2(V_i)$ with $\mathbf Q_p$. These calculations do not require any finiteness hypothesis for the original curve.

## A local splitting on the strict line at either reduction type

Use the same two-parameter algebraic extension $1\to\mathbf G_m^2\to G\to E\to0$ and the same thirteen points $\gamma_i$ constructed in the linked note. They are compact at every finite place, conjugation negates each $\gamma_i$ over its field, and it projects to $S_i$. Their logarithms span $\operatorname{Lie}(G)\otimes L_v$ for every finite place $v$ of the compositum $L$ above $p$. This is the algebraic-group part of that proof and applies at both reduction types.

Put $(a,b)=(\log_E Q,-\log_E P)$. Push out the rational Tate-module sequence for $G$ by the linear map $(a,b):\mathbf Q_p(1)^2\to\mathbf Q_p(1)$. The resulting extension $0\to\mathbf Q_p(1)\to W\to V\to0$ has class $y_0$ under the Weil identification, up to a common sign if one reverses the Poincaré convention. Indeed, dualizing the Tate realization of the 1-motive $[\mathbf Z^2\to E^\vee]$ gives the Tate module of $G$. Taking compatible division points of $P,Q$ in that 1-motive gives its two Kummer cocycles. Since $y_0$ is strict, $W$ splits at every finite place in $\Sigma$. Its projection to $\mathbf Q_p(1)$ in that splitting is unique because $\operatorname{Hom}_{G_v}(V,\mathbf Q_p(1))=0$. The composite with $V_pG\to W$ at $p$ is a morphism $l:V_pG\to\mathbf Q_p(1)$ of local Galois representations. Its restriction to the torus is $(a,b)$.

There is one linear form $\lambda:\operatorname{Lie}(G)_{\mathbf Q_p}\to\mathbf Q_p$ describing its Kummer map over every finite extension of $\mathbf Q_p$. To see this concretely, at a good prime the two Poincaré extensions extend over $\mathbf Z_p$ using the sections of the dual abelian scheme. The kernels of multiplication by $p^n$ on this semiabelian scheme form a $p$-divisible group. Multiply $l$ by a power of $p$ so it preserves the integral Tate modules. Tate's full faithfulness extends this homomorphism of generic fibers to the $p$-divisible groups over $\mathbf Z_p$. On their connected formal groups it gives a homomorphism into $\widehat{\mathbf G}_m$, with differential $p^k\lambda$ for the power $p^k$ chosen above. In particular $\lambda$ restricts to $(a,b)$ on the two torus tangent lines. For a compact local point $g$, take a nonzero multiple in the formal group and compatible division points there. Functoriality of the Kummer cocycle shows that $l_*\kappa(g)$ is in the rationalized local units, with logarithm $\lambda(\log_G g)$. Undo the multiple and $p^k$ in rational cohomology. The construction commutes with local field extension since both the formal homomorphism and its differential are defined over $\mathbf Z_p$ after the indicated scaling. See [Tate, *p-Divisible Groups*, §§2, 4](https://www.math.purdue.edu/~tongliu/teaching/598/p-divisible.pdf).

## The local trace in the global compact boundary

Over $F_i$ the global Kummer class $\kappa(\gamma_i)$ maps to a lift $\widetilde s_i\in H^1(F_i,W)$ of $\kappa(S_i)$. In the unique local splittings of $W$, write $t_w$ for the torus coordinate of $\widetilde s_i$ at $w$. The cup product and global duality give
$$
 2\langle\partial_i y_0,s_i\rangle_{\mathbf Q}
                 =\pm\sum_{w\in\Sigma_{F_i}}\rho_{i,w}(t_w).            \tag{3}
$$
Here a local Kummer class in $H^1(F_{i,w},\mathbf Q_p(1))$ is evaluated by local reciprocity. To check the formula, represent the strict extension $y_0$ by its global extension cocycle and its local splitting cochains in the compact cone. The connecting cup with $\kappa(S_i)$ is zero in ordinary global degree two because $\widetilde s_i$ is a lift. Subtract the global nullhomotopy supplied by the torus cochain of that lift. The compact degree-two representative is now the image of the local degree-one cocycles obtained by projecting the lift in the designated local splittings, namely $(t_w)_w$, with the common cone sign. Pairing this image with $\rho_i$ is the sum of the local reciprocity evaluations. A different global lift changes it by a global Kummer class, which contributes zero to this sum. Associativity of cup and the Weil pairing identify the global pairing with the restriction of the left side, whose trace is multiplied by $[F_i:\mathbf Q]=2$. Away from $p$ the compact point $\gamma_i$ has rational Kummer class zero, because the compact local group there is pro-residue-characteristic up to finite index.

At a split $p$ in $F_i$, the two marked local projections of $\gamma_i$ are negatives. The two local anticyclotomic functionals are opposite and on units are nonzero multiples of the ordinary logarithm. Thus the sum in (3) is $2a_i\lambda(\log_G\gamma_i)$ with $a_i\ne0$. At an inert $p$ the local logarithm of $t_w$ is in the negative line of the unramified quadratic local field since $\gamma_i$ is negative and $\lambda$ is defined over $\mathbf Q_p$. Anticyclotomic reciprocity on units is a nonzero linear functional on precisely that line: the global ideal class group is finite, so some $p$-adic inertia must have infinite image, and the conjugation relation and transitivity give this at the marked place. Consequently (3) vanishes exactly when $\lambda(\log_G\gamma_i)=0$, also in the inert case. Exclude the finitely many primes ramified in the fixed fields. Since the logarithms span three dimensions and $\lambda$ is nonzero on the torus, some index satisfies $\partial_i y_0\ne0$. By (2), projection to $V_p\Sha$ then identifies $\ker\partial_i$ with that quotient: for any lift $m\in M$ subtract $(\partial_i m/\partial_i y_0)y_0$ in the one-dimensional target. A different lift gives the same strict class in the kernel. This proves (1). Which individual field works can depend on the study prime. Whether the vector space on either side of (1) is zero for infinitely many $p$ remains the original finiteness issue.


## 补证：A rank-one Robert norm ideal and the full class-group quotient dual to the original rational Sha

完整补证原稿见 [来源笔记](../notes/2026-12-09-a-rank-one-robert-norm-ideal-and-the-full-graded-class-group-dual-to-the-original-rational-sha.md)。以下保留全部证明正文。

# A rank-one Robert norm ideal and the full graded class group dual to the original rational Sha

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, an ordinary study prime $p$, and a choice $\pi\mid p$ of $K$. The coefficients of $T_\pi E$ are $\mathbf Z_p(\alpha)$, and $T_{\bar\pi}E=\mathbf Z_p(1)(\alpha^{-1})$. Take the thirteen fixed imaginary quadratic fields $F_i$ of [the height calculation](../notes/2026-12-09-thirteen-fixed-rank-one-twists-detect-the-strict-mordell-weil-line-by-anticyclotomic-heights.md). We keep $a_p(E)\not\equiv\pm1\bmod p$ and discard finitely many primes depending on these fields and the original bad places. Write $V_n=K(E[\pi^n])$, $N=p^n$, $S_n=\mathbf Z/N$, $\operatorname{Gal}(V_n/K)=\Delta\times\Gamma_n$, and $\omega=\alpha|_\Delta$. Let $A_L$ denote the $p$-primary ideal class group of a number field $L$. In the notation below an ideal class may be projected to its $p$-part. The marked original strict class is an integral nonzero multiple or rational rescaling of $(\log_E Q)\kappa_\pi(P)-(\log_E P)\kappa_\pi(Q)$, chosen primitive in the strict Mordell–Weil lattice. Denote it by $y_0$.

There is an $i$, depending on $p$, such that the same analytic-rank-one auxiliary curve $E_i=E^{\epsilon_i}$ supplies a norm ideal $d_{i,n}\in e_\omega A_{V_n}/N$ for every $n$. Its Frobenius evaluation by the original $y_0$ has order $p^{\max(0,n-k_p)}$, with a finite integer $k_p$ independent of $n$. We also identify the rational dual of the *entire* corresponding specialized first augmentation quotient with $V_p\Sha(E/\mathbf Q)$. The individual Robert element suffices over $\mathbf Q_p$. The proof keeps all ambiguous unit norms at each finite exponent.

## A nonzero class from the direct weighted transfer

Fix $i$ temporarily, set $\epsilon=\epsilon_i$ and $\psi=\alpha\epsilon$ as a $p$-adic character of $G_K$. Then $V'_n=K(E_i[\pi^n])$ is cut out by $\psi\bmod N$. Use the active local place $\bar\pi$ for the Katz measure of $E_i$. In Agboola's notation the *starred* torsion tower is now $V'_n$, and the character $\psi^*$ of that tower is our $\psi$. Let $B$ be the marked orbit of a point of exact conductor $\mathfrak f_i$ of the CM character of $E_i$. With a generator $w$ of $T_\pi E_i$ take the norm-coherent sequence
$$
          u_n=\theta_B\big(-\mathrm N(\mathfrak f_i)^{-1}w_n\big)
                        \in \mathbf Z_p\otimes\mathcal O_{V'_n}^{\times}
$$
of Robert units, after a single fixed scalar clearing any denominator of the sequence. The power and the choice of $w$ are kept at every depth. Use compatible $\mathbf Z_p$-coordinate bases for the character $\psi$ and its inverse. Define
$$
          z_n=\operatorname{cor}_{V'_n/K}
                \big(\kappa_N(u_n)\otimes1_{\psi_n^{-1}}\big)
            \in H^1(K,\mu_N\otimes S_n(\psi_n^{-1})).                  \tag{1}
$$
Norm compatibility before corestriction makes these the reductions of a single integral class $z$. No division by the order of the wild part of $\operatorname{Gal}(V'_n/K)$ occurs here.

We verify directly that $z\otimes\mathbf Q_p\ne0$. Equations (7.3) and (7.5) of Agboola, with the interchange of places permitted in Remark 1.2, identify
$$
 \lim_n\sum_{\sigma\in\operatorname{Gal}(V'_n/K)}
                      \psi(\sigma)^{-1}\log_{\bar\pi}(\sigma u_n)
$$
up to the fixed nonzero scaling with the Katz value on the conjugate branch divided by the Euler factor $1-\psi^*(\mathfrak p)/p$ in his notation. This factor is nonzero by the Weil absolute value. At a finite exponent use any lifts of the character values modulo $p^n$ in the sum. Here all $V'_n$ are unramified at the active place and logarithms of local units are $p$-integral, so the error at depth $n$ is in $p^n\mathcal O$ and does not affect the limit. The ordinary rank-one theorem of Rubin makes the Katz value nonzero: it is a nonzero period factor times the square of the logarithm of a nontorsion rational point of $E_i$. If $z$ were torsion, first multiply the sequence by a nonzero power of $p$ killing it. Upon restriction to $V'_n$, the Kummer product of the conjugates of $u_n$ with exponents $\psi_n(\sigma)^{-1}$ would be a $p^n$-th power for every $n$. At $\bar\pi$ each such power of a local unit has logarithm in $p^n\mathcal O$. This would give zero for the displayed limit. This argument uses the directly transferred units, independently of descriptions of Rubin's higher derived classes. See [Agboola, §7, Theorem 7.1(a,c), and §§1–2 for the two towers](https://arxiv.org/pdf/0907.4391#page=24) and [Bertolini–Darmon–Prasanna, Theorem 1 and its account of Rubin's formula](https://www.math.mcgill.ca/darmon/pub/Articles/Research/52.BDP2/bdp-pjm.pdf#page=3).

In fact $z\otimes\mathbf Q_p$ is a nonzero scalar multiple of $\kappa_{\bar\pi}(S_i)$, in the twist coordinates. The usual Selmer group for $E_i$ over $K$ consists rationally of the Mordell–Weil group: the CM quadratic self-twist is isogenous, so rank-one Gross–Zagier–Kolyvagin over $\mathbf Q$ applies to both rational quadratic components over $K$. The $\pi$-component is a single line with nonzero localization at $\pi$. Consequently its strict group is zero. Poitou–Tate duality gives $H^2(K,\mathbf Q_p(1)(\psi^{-1}))=0$. The imaginary quadratic Euler characteristic and vanishing of invariants give dimension one for its *relaxed global* $H^1$. This group already contains the nonzero Kummer class $\kappa_{\bar\pi}(S_i)$. Thus no unknown non-finite local component of (1) needs to be removed.

## The cyclic norm and its Frobenius evaluation

Let $F_{i,n}/F_i$ be the degree-$N$ layer of its classical anticyclotomic $\mathbf Z_p$-extension, with integral coordinate $x_i$ normalized by a chosen topological generator. Put $M_n=F_iV_n$, $D_n=F_{i,n}V_n$, $C_n=\operatorname{Gal}(D_n/M_n)$, and let $\sigma_n\in C_n$ have coordinate one. The fields $V_n,V'_n$ sit in $M_n$ and $[M_n:V'_n]=2$: over $K$ the characters $\epsilon$ and $\alpha_n$ are independent, since $\epsilon$ has a ramified prime away from the fixed conductor of $E$ and $p$. The quadratic kernel is diagonal in these two factors. The extension $KF_{i,n}/K$ is dihedral, with abelianization of order two. Indeed $K$ and $F_{i,n}$ are disjoint over $\mathbf Q$, because $F_i$ is its only quadratic subfield and $K\ne F_i$. Thus $V_n$ is disjoint from $KF_{i,n}$ over $K$, $C_n$ is cyclic of order $N$, and $\operatorname{Gal}(V_n/K)$ commutes with it.

Choose a single $h\in\Delta\setminus\{1\}$ fixing all places over both $p$-adic places in $M_n/KF_i$ at every level. At $\pi$ the whole tame group fixes the places. At $\bar\pi$ the decomposition group contains the Teichmüller part of $\alpha(\operatorname{Fr}_{\bar\pi})^f$ for $f=1$ or $2$, the residue degree of $KF_i/K$. This Teichmüller part is nontrivial by $a_p(E)^2\not\equiv1\bmod p$ and belongs to the closed subgroup generated by that Frobenius. Put $v_n=h(u_n)/u_n$ in $M_n$. At possibly ramified places of $D_n/M_n$ the local Artin symbols of $h(u_n)$ and $u_n$ agree since $h$ fixes the place and centralizes $C_n$. At the other places, units are local norms. The cyclic Hasse norm theorem gives solutions
$$
  N_{D_n/M_n}w_n=v_n,\qquad
  (w_n)=\mathfrak B_n^{\,1-\sigma_n},\qquad
  d_{i,n}=e_\omega[\,N_{M_n/V_n}N_{D_n/M_n}\mathfrak B_n\,]
                        \pmod N.                                      \tag{2}
$$
For completed units the same construction is applied multiplicatively modulo $N$. Represent $u_n$ by an ordinary unit modulo $N$ before taking $h-1$. The local norm argument then gives a literal global norm. Replacing a representative by an $N$-th power or changing a norm solution changes no evaluated class: the former is the norm of a base element, the latter is a Hilbert-90 difference, and the remaining invariant ideal factors over ramified primes vanish after $e_\omega$. For an unramified invariant prime orbit its norm has exponent $N$. At a ramified orbit the nontrivial $\Delta$ stabilizer above kills its projected class. These assertions also show that (2) commutes with simultaneous level norm modulo $p^n$, by sending the chosen generator at level $n+1$ to $\sigma_n$.

The transfer from $M_n/K$ of the twisted Kummer class of $v_n$ equals $2(\psi(h)-1)z_n$. Indeed inclusion followed by corestriction from $M_n$ to $V'_n$ gives two, and moving $h$ across the corestriction of the inverse-character tensor gives $\psi(h)$. For any strict $\pi$-component $y$ over $K$, let $f_{y,n}$ be its unramified Artin character on $V_n$ modulo $N$. The cyclic cup/ideal formula and the projection formula now give
$$
 f_{y,n}(d_{i,n})=
 \pm\big\langle x_i|_K\smile y,\ 2(\psi(h)-1)z\big\rangle_{\!K}
                                                        \pmod {p^n}.   \tag{3}
$$
Use the same integral bases on both sides. At fixed old places augmenting $\Sigma$ poses no problem: discard finitely many $p$ for which a good fixed Frobenius acquires invariant eigenvalues modulo $p$, and use the nontrivial inertia at bad places for this curve. The primes over $p$ are removed by the decomposition argument above. Formula (3) uses precisely the construction for a unit norm in [the two-ideal calculation](../notes/2026-12-09-two-norm-ideals-in-the-same-one-sided-class-group-and-their-evaluation-on-the-strict-mordell-weil-line.md), by identifying $x_i|_{M_n}$ with the cyclic character of $D_n/M_n$. The norm to $V_n$ comes from pairing with the restriction of $y$ from that field. This step does not require any generator assertion about the entire unit lattice of $M_n$.

The $\pi$-projection of restriction from $\mathbf Q$ identifies the original rational strict group with the strict group of the $\pi$-component over $K$. Indeed restriction to $K$ identifies global and local groups over $\mathbf Q$ with their involution invariants, and the involution interchanges the two CM summands. The same statement holds for the twisted degree-two targets. For a restricted pair from $\mathbf Q$, the cross-pairings between the $\pi$ and $\bar\pi$ components are equal by conjugation, while the same-component pairings vanish by the Weil pairing. The two equal contributions add to twice the original rational trace. Therefore a nonzero pairing in the thirteen-twist theorem is nonzero on the single pair $y_\pi,\kappa_{\bar\pi}(S_i)$ over $K$. Choose its field $F_i$ from [the exact compact kernel](../notes/2026-12-09-a-classical-anticyclotomic-boundary-whose-kernel-is-the-rational-tate-module-of-the-original-tate-shafarevich-group.md). Equation (3) on the primitive $y_0$ is the reduction of a fixed nonzero integral $p$-adic number, with valuation $k_p$. This proves the asserted order at every layer.

## The full first augmentation quotient after specialization

Write $I_n=(\sigma_n-1)$ and let the minus sign refer to the reflection of $M_n/V_n$ acting on $I_n A_{D_n}/I_n^2 A_{D_n}$. In particular the sign changes once on multiplication by $\sigma_n-1$. Form the two honest finite quotients
$$
 B_n=(e_\omega A_{V_n}/N)\otimes_{S_n[\Gamma_n],\alpha_n} S_n,\qquad
 H_n=(e_{\omega,-}(I_n A_{D_n}/I_n^2 A_{D_n})/N)
                   \otimes_{S_n[\Gamma_n],\alpha_n} S_n.
$$
All transitions are ideal norms. Multiplication by $\sigma_n-1$ and ideal norms identify $H_n$ with $B_n$ modulo images of all norms of ambiguous classes, as in (5) of the two-ideal calculation. For completeness, the kernel of multiplication on the coinvariants is the image of the invariant classes. The norm identifies the $\omega$ coinvariants with $e_\omega A_{M_n}$: cyclic abelianization of the Hilbert $p$-class extension gives the norm map, and the intervening inertia permutation modules die by the $\Delta$ stabilizers. The plus part passes to $V_n$ by norm, with inverse extension divided by two. An invariant class has a representative with $\mathfrak B^{1-\sigma_n}=(w)$, so $Nw$ is a norm unit. Strongly ambiguous ideals give $N$-multiples or ramified-prime terms already removed. Hence the other relations are exactly the images of (2) for all norm units, with the same norm and sign conventions. Specialization is right exact. In particular the class $d_{i,n}$ is among the relations, without requiring that it generate all of them at finite exponent.

Let $B=\varprojlim B_n$ and $\mathcal H=\varprojlim H_n$. One has $B_n=B/p^nB$. Indeed norms identify the $\omega$ coinvariants of $A_{V_m}$ with $e_\omega A_{V_n}$ for $m\ge n$ by the same cyclic abelianization at the single ramified place. In the inverse limit the kernel is the corresponding augmentation ideal: preimages under multiplication by its cyclic generator form nested nonempty compact solution sets. After quotienting by $\gamma-\alpha(\gamma)$ and $p^n$ this identifies precisely with $B_n$, since $\alpha^{p^{n-1}}$ is trivial modulo $p^n$ on the wild group. This also gives compact finite generation over $\mathbf Z_p$ by $B/pB$ finite. The maps $B_n\to H_n$ are norm-compatible surjections, so $B\to\mathcal H$ is a surjection of compact groups. An integral unramified functional on $B$ is an integral strict $\pi$ class: at finite level this is restriction to $V_n$ and equivariant descent via a central tame element acting nontrivially on $T_n$; the decomposition-group argument at every place of $\Sigma$ imposes the strict local condition. Taking inverse limits identifies $\operatorname{Hom}(B,\mathbf Z_p)\otimes\mathbf Q_p$ with the rational strict $\pi$-group.

The rational functional defined by $y$ factors through $\mathcal H$ exactly when $\partial_i y=0$. For the forward direction, all $d_{i,n}$ vanish in $H_n$ and their norm-compatible classes give an element of $B$. Equation (3) then forces the boundary to be zero, since $z$ spans the whole rational dual target. Conversely, choose an integral multiple of $y$ such that its compact boundary vanishes integrally. This is possible because its rational boundary vanishes. For every $n$ the reduction thus pairs to zero with the twisted transfer of *every* norm unit in the ambiguous-class calculation, by (3) with that arbitrary unit. The resulting integral functional on $B_n$ kills all the defining relations of $H_n$, and passage to the limit gives the asserted factorization. We obtain the induced identification
$$
             \operatorname{Hom}_{\mathbf Z_p}(\mathcal H,\mathbf Q_p)
                         \ \simeq\ V_p\Sha(E/\mathbf Q).                \tag{4}
$$
Homomorphisms here are continuous. For the same $i$ the line spanned by the compatible $d_i$ in $B\otimes\mathbf Q_p$ is the full rational kernel of $B\otimes\mathbf Q_p\to\mathcal H\otimes\mathbf Q_p$, since its annihilator is already the single compact boundary kernel. This identifies a nonzero Mordell–Weil evaluation on actual ideals and retains the remaining class group explicitly. An upper bound for (4) strong enough to imply finiteness of the original primary group at infinitely many varying study primes is still needed.


## 补证：Joint logarithmic independence and a fixed family of nondegenerate rank-three mixed heights

完整补证原稿见 [来源笔记](../notes/2026-12-09-simultaneous-logarithmic-independence-of-the-cyclotomic-and-auxiliary-anticyclotomic-heights.md)。以下保留全部证明正文。

# Simultaneous logarithmic independence of the cyclotomic and auxiliary anticyclotomic heights

Let $E$ be $y^2=x^3+225$, $K=\mathbf Q(\omega)$ with $\omega^2+\omega+1=0$, and $\delta=1+2\omega$. Write $P_1=(-6,3)$ and $P_2=(6,21)$. Fix a good ordinary prime $p>5$ and an embedding $\overline{\mathbf Q}\hookrightarrow\mathbf C_p$. All logarithms use $\log_p(p)=0$ and the elliptic differential is $dx/(2y)$.

Take any finite collection of distinct imaginary quadratic fields $F_i\ne K$ unramified at $p$ and any nontorsion $S_i\in E(F_i)^-$. The [fixed twists of analytic rank one](../notes/2026-12-09-thirteen-fixed-rank-one-twists-detect-the-strict-mordell-weil-line-by-anticyclotomic-heights.md) supply such points. Write $b_0$ for the ordinary cyclotomic height pairing over $\mathbf Q$ and $b_i$ for the ordinary anticyclotomic height pairing over $F_i$. Throughout, $b$ is the symmetric polarization with $b(X,X)=h(X)$ of the quadratic height $h$ in Mazur–Stein–Tate §2.7. For $b_0$ take the cyclotomic idele character with differential the identity at $p$. For $b_i$ an arbitrary nonzero coordinate on the anticyclotomic extension is allowed. At the place selected by the embedding define $\beta_i$ as follows.

* At split $p$ the differential at the selected place is $a_i$ times the identity. Set $\beta_i=2a_i$.
* At inert $p$ the differential $\tau_i$ is anti-invariant on $F_{i,p}$. Choose any nonzero $t_i\in F_i^-$ and set $\beta_i=\tau_i(t_i)/t_i$.

In the second case $\beta_i$ is independent of $t_i$, since the negative local space is a rational $p$-adic line. These scalars are nonzero by class field theory: a $\mathbf Z_p$-extension with zero differential on all units above $p$ would be everywhere unramified. They are the row factors of the thirteen-twist theorem.

Let $\mathscr L$ be the $\overline{\mathbf Q}$-span in $\mathbf C_p$ of $1$ and the logarithms of nonzero algebraic numbers. One may enlarge it by the algebraic linear coordinates of the logarithms of algebraic points of abelian varieties in their logarithm domains, using bases of invariant differentials over $\overline{\mathbf Q}$. Only finite linear combinations are used. In $\mathbf C_p/\mathscr L$ the following $3+2n$ elements are linearly independent over $\overline{\mathbf Q}$:
$$
 b_0(P_1,P_1),\quad b_0(P_1,P_2),\quad b_0(P_2,P_2),\qquad
 \beta_i^{-1} b_i(P_1,S_i),\quad \beta_i^{-1} b_i(P_2,S_i)
 \quad(1\le i\le n).                                                  \tag{1}
$$
In particular both heights in every auxiliary row are nonzero and their quotient is transcendental over $\overline{\mathbf Q}$, for any normalization of that row. The independence of the three entries of the cyclotomic matrix is an assertion about linear relations. Its determinant is quadratic.

## The CM theta functions and their extension classes

Put $A=E^{2+n}$, let $Y=(P_1,P_2,S_1,\ldots,S_n)$, and put $x=mY$ for a positive integer $m$ sufficiently divisible for all the formal calculations below and for the required Néron component conditions. The cyclic group generated by $x$ is Zariski dense in $A$. In fact $P_1,P_2$ are independent over $K$ by rational independence and conjugation. Over $K$, the $S_i$ belong to pairwise distinct nontrivial quadratic characters: $\epsilon_i\ne\epsilon_K$ and $\epsilon_i\epsilon_j$ is even whereas $\epsilon_K$ is odd. The nonzero $S_i$ give independent $K$-lines in these characters. A proper abelian subvariety containing a multiple of $x$ would give a $K$-linear relation among these coordinates by Poincaré reducibility.

Write $z=\log_A x$ and $D_0=[(0,15)]+[(0,-15)]$. For the three pairs $(1,1),(1,2),(2,2)$ and the $2n$ pairs $(j,2+i)$ define, with $s_{\pm}(Z)=Z_k\pm Z_l$ for the indicated pair $(k,l)$,
$$
 D_{kl}=s_+^*D_0-s_-^*D_0,\qquad
 \Theta_{kl}(v)=\frac{\theta_0(v_k+v_l)}{\theta_0(v_k-v_l)},\qquad
 \theta_0(u)=\wp(u)\sigma(u)^2,\quad \theta_0(0)=1.
$$
For a diagonal pair $s_-$ is zero and its rigidified pullback is trivial. The sigma function is the normalized ordinary CM germ in the additive coordinate; its weight-two correction vanishes by the action of $\mu_3$. The normalized germs $\Theta_{kl}$ are even, are invariant under simultaneous multiplication by $\omega$, and have value one at zero. Their cube functions are algebraic over $\overline{\mathbf Q}$ in rigidified rational sections. For off-diagonal pairs these facts, with the dual extension convention and duplication rational function, are established in [the mixed-height proof](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md). Pullback by the diagonal gives the same facts for $(j,j)$. In particular $\theta_0(2u)/\theta_0(u)^4$ has a removable value $1$ at $u=0$.

For each pair take the $\mathbf G_m$-extension of $A$ of class $e_{kl}=-\phi_{D_{kl}}(x)$. Under the product principal polarization, the common sign convention gives
$$
 e_{kl}=-4(x_l{\bf e}_k+x_k{\bf e}_l).
$$
This also gives $-8x_k{\bf e}_k$ for a diagonal pair. These $d=3+2n$ points of $A^\vee$ are $K$-linearly independent up to torsion. Looking in the first two coordinates and taking the distinct $S_i$ components first kills all $2n$ rectangular coefficients. Looking at the independent $P_1,P_2$ components in the remaining symmetric two-by-two matrix kills its three coefficients. This calculation concerns the original points of the extensions, regardless of any local choice of height.

## A relation among theta values and the character lattice

Let $G$ be the fiber product of the $d$ extensions over $A$, with kernel $T=(\mathbf G_m)^d$ and torus tangent basis $t_{kl}$. Put $H_{kl}=\log_p\Theta_{kl}(z)$. The simultaneous local lift $c_z(v)$ has torus coordinates
$$
 \frac{\Theta_{kl}(z+v)}{\Theta_{kl}(z)\Theta_{kl}(v)}
$$
in the same rational sections. The rigidified cube identity makes $c_z$ an analytic homomorphism on a common small neighborhood. For each pair
$r_{kl}=\Theta_{kl}(2z)/\Theta_{kl}(z)^4$ is a nonzero algebraic number by duplication. Thus $a=(x,(r_{kl})_{kl})$ and $b=([\omega]x,(1)_{kl})$ are algebraic points of $G$. If $v_0=\log_G c_z(z)$, their logarithms are respectively $v_0-2\sum H_{kl}t_{kl}$ and $\omega v_0+\sum H_{kl}t_{kl}$. In particular
$$
             \log_G b-\omega\log_G a=\delta\sum H_{kl}t_{kl}.           \tag{2}
$$
The common multiple $m$ can be increased to put every point involved in its logarithm domain.

Suppose $\sum c_{kl}H_{kl}\in\mathscr L$ for algebraic $c_{kl}$, not all zero. Extend the functional $t_{kl}\mapsto c_{kl}$ algebraically from $\operatorname{Lie}T$ to $\operatorname{Lie}G$. Apply the $p$-adic analytic subgroup theorem to the point $(a,b,u_1,\ldots,u_t,1,B_*)$ in $G^2\times\mathbf G_m^t\times\mathbf G_a\times C$, where the $u_j$ and the point $B_*$ of the product $C$ of the finitely many auxiliary abelian varieties encode the assumed relation. Divide the $u_j$ by algebraic rational powers of $p$ to make them units. Use the algebraic Lie subspace given by the graph of $[\omega]$ on the two abelian projections of $G$ and by the one scalar relation supplied by (2), including the indicated auxiliary logarithms. The logarithm of the point is nonzero since $z\ne0$. The theorem yields a connected subgroup whose Lie algebra satisfies these equations and which contains a positive multiple of the point. See [Fuchs–Pham, Theorem 2.2](https://arxiv.org/pdf/1502.00768).

The abelian image $Z$ of this subgroup in $\operatorname{graph}[\omega]\times C$ surjects onto $A$ by density of the multiples of $x$. Denote the surjection by $q$. The two $d$-tuples of extension classes on $Z$ are $q^*e_{kl}$ and $q^*(\bar\omega e_{kl})$. Pullback on $\operatorname{Pic}^0$ by $q$ has finite kernel, by factorization into a quotient with connected fibers and an isogeny. Hence these $2d$ classes are $\mathbf Q$-independent modulo torsion. The identity component of the kernel over $Z$ is the product of a subtorus $T'$ and an additive group of dimension at most one. Any character of $T^2\times\mathbf G_m^t$ killing $T'$ extends trivially across the additive factor. Pushout along this character splits after pullback by the isogeny from the abelian quotient of the subgroup to $Z$. Its class is therefore torsion. The independence just established forces all its first $2d$ exponents to vanish. Consequently $T'$ contains the first $2d$ full torus coordinates. Their tangent space violates the assumed scalar relation as soon as some $c_{kl}\ne0$. This proves the required independence of all $H_{kl}$ modulo $\mathscr L$.

## Exact passage from the theta germ to the global heights

Use [Mazur–Stein–Tate, §§2.6–2.7](https://www.wstein.org/papers/pheight/pheight.pdf#page=10) for the full idele class character. For any off-diagonal pair write $R=Y_k$, $S=Y_l$, and let $\eta_w=\sigma(z_k+z_l)/\sigma(z_k-z_l)$ at a place $w$ above $p$. The difference of the two quadratic heights of $m(R+S)$ and $m(R-S)$ equals $4m^2 b(R,S)$. Its value at places above $p$ in the sigma formula is $\sum_{w\mid p}\rho_w(\eta_w)$; the other contributions are minus the idele characters of the ratios of the local denominators. Let $J$ be the fractional ideal whose valuations away from $p$ are those of these denominator ratios, and whose valuation at each $w\mid p$ is $-\operatorname{ord}_w\eta_w$. If $h$ is the class number, take $(D)=J^h$. Global reciprocity gives exactly
$$
              4m^2h\, b(R,S)=
                        \sum_{w\mid p}\rho_w(\eta_w^h D).               \tag{3}
$$
Every argument on the right is a unit by construction, so only the differential of the local character is used. This step also covers nonzero uniformizer values of either local anticyclotomic character. For an anticyclotomic pair, conjugation in $F_i$ exchanges the two points in the height difference and makes the two denominator ratios inverse. Thus $J^c=J^{-1}$ and $D^cD=1$: this product is the positive rational norm of $D$ and has trivial ideal. The unit on the right of (3) is anti-invariant multiplicatively, including at the single inert completion. For split $p$ the two contributions add and for inert $p$ the anti-invariant differential acts on the logarithm by $\beta_i$. For a rational pair and the cyclotomic character there is one place and the differential is the identity, so set $\beta=1$ in this case. In both cases
$$
  \frac{8m^2}{\beta}b(R,S)
   =\log_p\Theta_{kl}(z)
       -\log_p\left(\frac{x_E(m(R+S))}{x_E(m(R-S))}\right)
       +\frac{2}{h}\log_p D .                                         \tag{4}
$$
The two $x_E$ values are finite and nonzero by independence and our choice of formal neighborhood. For a diagonal pair use the height of $2mR$ and $h(0)=0$. Formula (3) then uses $\eta=\sigma(2z_k)$ and the denominator ideal of the single point. In (4) the rational function term is $\log_p x_E(2mR)$, and $\Theta_{kk}(z)=\theta_0(2z_k)$. The same factor $8m^2$ follows from $h(2mR)=4m^2 b(R,R)$. This proves (1).

For fixed $p$, BFH allows arbitrarily many of the $F_i$ to be chosen with $p$ split as well. The height kernel in the rational two-dimensional Mordell–Weil space for each such field is a genuine line of transcendental slope. The thirteen-point dimension inequality further shows that at most twelve distinct fields can give the same line: any thirteen such rows have rank two. For this fixed-prime application its dimension argument uses the ordinary height and logarithm at the good prime and the unramified auxiliary fields. The integral class-group comparison and its further exclusions play no role. These statements concern exact $p$-adic slopes. The universal-norm interpretation requires the separate arithmetic input ensuring a nonzero Mordell–Weil universal-norm line in the tower; see [Balakrishnan–Çiperiani–Mazur–Rubin, Introduction](https://arxiv.org/abs/2409.00891). The argument supplies no bound for the Tate–Shafarevich quotient of the strict Selmer group by itself.

## A fixed family with a nondegenerate mixed regulator of rank three

Choose thirty-seven distinct imaginary quadratic fields of the fixed rank-one type, using the prescribed local conditions of Bump–Friedberg–Hoffstein. They are chosen before the study prime. For every sufficiently large ordinary study $p$, outside the fixed ramification set, one of the fields has the following simultaneous properties. Set
$$
 H=(b_0(P_j,P_k))_{1\le j,k\le2},\qquad
 v_i=(b_i(P_1,S_i),b_i(P_2,S_i))^{\mathsf t},\qquad
 Q_i=(v_i)_2P_1-(v_i)_1P_2\ \in E(\mathbf Q)\otimes\mathbf Q_p .
$$
Then
$$
 v_i^{\mathsf t}\operatorname{adj}(2H)v_i\ne0,\qquad \log_E Q_i\ne0.  \tag{5}
$$
Indeed (1) implies $b_0(P_1,P_1)\ne0$, so the adjugate is a nonzero symmetric matrix and its isotropic directions comprise at most two projective lines. The second expression vanishes on one projective line because the two logarithms of the basis points are nonzero. No one direction contains thirteen of the $v_i$ by the rank-two conclusion of the thirteen-field theorem applied to that subset. Every $v_i$ is nonzero by (1). Thirty-seven fields therefore avoid the union.

On $F_i$ use the pulled-back cyclotomic idele character $\rho_0\circ N_{F_i/\mathbf Q}$ and the anticyclotomic character $\rho_i$ already used in $v_i$. The full space $E(F_i)\otimes\mathbf Q_p$ has basis $P_1,P_2,S_i$, by the rational rank two and the rank one of the twist. For the single character $\rho_0\circ N+t\rho_i$ its actual height matrix in this basis is
$$
 \begin{pmatrix}2H&t v_i\\ t v_i^{\mathsf t}&b_{\mathrm{cyc},F_i}(S_i,S_i)\end{pmatrix}.
$$
Functoriality under extension gives the factor two; conjugation kills the cyclotomic off-diagonal block and the two anticyclotomic same-sign blocks. Its determinant is
$$
 \det(2H)b_{\mathrm{cyc},F_i}(S_i,S_i)
             -t^2 v_i^{\mathsf t}\operatorname{adj}(2H)v_i .
$$
By (5) at least one of $t=1,2$ gives a nonzero determinant. Each such character has open image in a lattice of $\mathbf Q_p$ and cuts out a genuine $\mathbf Z_p$-extension. Thus a fixed finite list of fields supplies a nondegenerate ordinary height on the complete rank-three Mordell–Weil group, simultaneously with a nonzero formal logarithm in (5). No prior nondegeneracy of the rank-two cyclotomic regulator and no finiteness assumption on the primary Tate–Shafarevich group enters this argument. A height on the complete Selmer group would also have to account for its quotient by the Mordell–Weil space.
