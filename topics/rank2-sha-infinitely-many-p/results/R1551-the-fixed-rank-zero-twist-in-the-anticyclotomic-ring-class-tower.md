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