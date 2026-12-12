# R2388 — Smallest simply connected centers realizing the original CM strict groups by congruence points

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-smallest-simply-connected-centers-realizing-the-original-cm-strict-groups-by-congruence-points.md)。以下保留全部证明正文。

# Smallest simply connected centers realizing the original CM strict groups by congruence points

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and $p>37$ a good split prime. Choose a prime $\pi$ over $p$, put $N=p^m$, and write $A=E[\pi^m]$, with scalar character $\psi$. The other CM character is $\bar\psi$, so $A(-1)$ has character $\bar\psi^{-1}$. The strict group $D_m$ of [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md) consists of classes in $H^1(K,A)$ unramified outside the places over $2,3,5,p$ and locally zero at all those places. Complex places cause no condition. Its order is $p^{m(1+s)+\sum_i\min(m,f_i)}$, where $s$ is the corank of the whole usual $\Sha(E/\mathbf Q)[p^\infty]$ and the $f_i$ are the finite exponents in [R2372](../notes/2026-12-12-the-minimum-discriminant-affine-cm-field-tree-has-exactly-p-to-the-usual-corank-infinitely-prolongable-children.md).

There is a simply connected quasi-split semisimple group $H/K$ of dimension
$$
                       \tfrac12\varphi(N)(N^2-1)                         \tag{1}
$$
and a central embedding $A\hookrightarrow H$. This is the least dimension among all simply connected semisimple groups admitting such an embedding. Writing $G=H/A$, the strict group is an actual quotient of arithmetic subgroups of $G(K)$. At every place over $2,3,5,p$ the representatives can simultaneously be required to lie in arbitrarily deep prescribed principal congruence subgroups. At every other finite place they are integral for the same model. There is also a commutative realization in the least-dimensional torus of [R2384](../notes/2026-12-12-the-exact-dimension-of-a-torus-carrying-original-cm-torsion-at-many-primes-and-arbitrary-depths.md), in which the obstruction to using only global torus units lies in the ordinary torus class group.

## The central embedding and its joint minimum

Put $F=K(E[\bar\pi^m])$ and $B=F^{\{1,-1\}}$. The opposite scalar identifies $\operatorname{Gal}(F/K)$ with $(\mathbf Z/N)^\times$. Over $B$ take the quasi-split special unitary group $H_0=\mathrm{SU}_N(F/B)$ for a hermitian space of maximal Witt index. Its center is the kernel of the norm on the restriction of scalars of $\mu_N$ from $F$ to $B$. Geometrically it is $\mu_N$ with the additional inversion action by the quadratic character of $F/B$. On $G_B$, the extra character for $A$ is exactly this quadratic sign, since $\bar\psi^{-1}|_{G_B}$ takes the two values $\pm1$. Choose an isomorphism $A_B\simeq Z(H_0)$. The adjunction for restriction of scalars gives a map
$$
              A\longrightarrow Z(H),\qquad H=\operatorname{Res}_{B/K}H_0 .
$$
On one geometric projection it is the chosen isomorphism, proving injectivity. This yields (1).

In fact fix any finite set of good split $p>37$, without a dyadic restriction, and one orientation per prime. At $p$ prescribe a finite list of lengths $b_{p,i}\ge1$. The minimum absolute dimension for a central embedding of $\bigoplus_{p,i}E[\pi_p^{b_{p,i}}]$ equals
$$
               \sum_{p,i}\tfrac12\varphi(p^{b_{p,i}})
                                         (p^{2b_{p,i}}-1).                \tag{2}
$$
A product of the groups just constructed gives the upper bound. For the lower bound, split an arbitrary simply connected semisimple group over $\overline K$ into its simply connected simple factors, and partition them into $G_K$-orbits $O$. In characteristic zero the only simple root systems with center divisible by $p\ge5$ are of type $A_{k-1}$ with $p\mid k$. Their center is $\mu_k$ and the action of diagram automorphisms is through sign. These facts follow from the weight lattice modulo the root lattice, or from transpose-inverse for the nontrivial diagram automorphism. Inner automorphisms act trivially on the center. See [Conrad, Reductive group schemes](https://math.stanford.edu/~conrad/papers/luminysga3smf.pdf).

On an orbit of type $A_{k-1}$ project the $p$-part of the source to a single factor and let its image have order $p^{a_{O,p}}$. Conjugate factors have the same kernel on the $p$-source: every element of $G_K$ acts there by one scalar unit, simultaneously on all lengths, and every subgroup is stable under such a scalar. Thus the image on the entire orbit is cyclic of this same order. If $a=a_{O,p}>0$, then $p^a\mid k$, and the stabilizer of the chosen factor acts on the untwisted image through sign. Surjectivity of $\bar\psi\bmod p^a$ forces
$$
                            |O|\ge\varphi(p^a)/2.
$$
Since $k$ is a multiple of the product of the nontrivial $p^{a_{O,p}}$, its square minus one is at least the sum of $p^{2a_{O,p}}-1$ over these primes. Consequently the dimension $|O|(k^2-1)$ is at least the sum of the corresponding terms in (2) with $a_{O,p}$ instead of $b_{p,i}$. For each fixed $p$ the source embeds in a sum of cyclic groups of exponents $a_{O,p}$. Applying $p^{j-1}$ and then taking the subgroup killed by $p$ proves $\#\{O:a_{O,p}\ge j\}\ge\#\{i:b_{p,i}\ge j\}$ for all $j$. Summing against successive differences of the increasing weight $\varphi(p^j)(p^{2j}-1)/2$ proves (2). The argument permits arbitrary forms and independent splitting fields for the factors.

## Actual points at every prescribed congruence depth

Return to one $A$ and write $S$ for the finite places over $2,3,5,p$. The CM division fields are unramified outside $S$. The quasi-split unitary factors admit reductive models outside $S$ by using the unramified quadratic algebra and a unimodular quasi-split hermitian form there. Restriction of scalars along the finite étale model of $B$ and quotient by the finite étale central subgroup $A$ give models $\mathcal H\to\mathcal G$ over $\mathcal O_{K,S}$. One can use an antidiagonal hermitian matrix with unit entries for the construction over $B$.

Write $q:H\to G$ for the central isogeny and $\delta$ for its connecting homomorphism. At each $v\in S$ choose any compact open subgroup $U_v\subset qH(K_v)$; such subgroups exist arbitrarily deep since a characteristic-zero isogeny has open image. Put
$$
 \Gamma_G=G(K)\cap\Big(\prod_{v\notin S,\ v\text{ finite}}\mathcal G(\mathcal O_v)
                                      \times\prod_{v\in S}U_v\Big),\qquad
 \Gamma_H=\{h\in H(K):q(h)\in\Gamma_G\}.
$$
Then there is an exact sequence
$$
                         \Gamma_H\xrightarrow{q}\Gamma_G
                             \xrightarrow{\delta} D_m\longrightarrow0.    \tag{3}
$$
The image is contained in $D_m$ by the integral connecting maps outside $S$ and the choice of $U_v$. Centrality makes $\delta$ a homomorphism and identifies its kernel.

For surjectivity use $H^1(K,H)=1$. This follows by Shapiro and the Hasse principle for simply connected semisimple groups, with the local theorem at finite places and no real places over $B$. Thus a given $y\in D_m$ is $\delta(g)$ for $g\in G(K)$. At every $v\notin S$ its unramified localization comes from $H^1(\mathcal O_v,A)$, and $H^1(\mathcal O_v,\mathcal H)=1$ by smoothness, Hensel's lemma and Lang's theorem for the connected special fiber. It follows that $gq(h_v)$ is integral for some $h_v\in H(K_v)$. Take $h_v=1$ wherever $g$ is already integral. At $S$ the localization is zero, so there are $h_v$ with $gq(h_v)=1$. The conditions $gq(h)\in\mathcal G(\mathcal O_v)$ outside $S$ and $gq(h)\in U_v$ on $S$ define a nonempty open subset of $H(\mathbf A_{K,f})$. Strong approximation off infinity applies to $H$, since each factor over $B$ has noncompact complex points. A single $h\in H(K)$ meets the open set. The element $gq(h)\in\Gamma_G$ maps to $y$. This proves (3) for each choice of all levels. References are [Harder, Galoiskohomologie halbeinfacher Gruppen](https://gdz.sub.uni-goettingen.de/download/pdf/PPN37721857X_0070/PPN37721857X_0070.pdf) and [Platonov, Strong approximation](https://doi.org/10.1070/IM1969v003n06ABEH000838).

In particular $[\Gamma_G:q\Gamma_H]<p^{3m}$ at one depth implies $s=0$, by the formula above and even parity of $s$. For $s=0$ this inequality holds at all sufficiently large depths. Shrinking the congruence levels at the places in $S$ leaves the index exactly the same.

## An alternative least-dimensional torus and its ideal obstruction

Keep $F$ as above and let $\sigma$ generate its cyclic group over $K$. Put $n=p-1$ and
$$
            P(X)=\prod_{j=0}^{m-1}\Phi_{np^j}(X),\qquad M=\mathbf Z[X]/P(X).
$$
Let $T$ be the torus with cocharacter lattice $M$ on which $\sigma$ acts by $X$. Since the displayed factors divide $X^{\varphi(N)}-1$, this is a lattice with cyclic action. It has rank $\varphi(p-1)p^{m-1}$. Choose an integer $z$ lifting $\bar\psi^{-1}(\sigma)\bmod p^m$ and primitive modulo $p^2$; when $m=1$ this specifies the lift. Take $|z|>1$. Each $\Phi_{np^j}(z)$ has valuation one at $p$ by the odd-prime lifting-the-exponent formula, so $v_p(P(z))=m$. The actual endomorphism $\tau=X-z$ is an isogeny of $T$, with cocharacter cokernel $\mathbf Z/P(z)$, $\sigma$ acting by $z$. The kernel on the torus has geometric Galois module equal to this cokernel twisted by $(1)$: on torsion this follows by applying $\tau$ to $M\otimes\mathbf Q/\mathbf Z(1)$ and using its inverse on $M\otimes\mathbf Q(1)$. Consequently the entire $p$-part of $\ker\tau$ is isomorphic to $A$. The minimum torus dimension for this task follows from R2384 for the single slot.

Every strict $y$ now comes from $T(K)/\tau T(K)$. Indeed its image in $H^1(K,T)$ is everywhere locally trivial. At $S$ use strictness; at the remaining places the unramified class extends across the integers, where the smooth torus model has vanishing $H^1$. A torus split by a cyclic extension $F/K$ has $\Sha^1(K,T)=0$. For completeness global duality identifies its dual with $\Sha^2(K,M^*)$ for $M^*=X^*(T)$. Restrict such a locally trivial class to $F$. The lattice becomes trivial and $H^2(F,\mathbf Z)=H^1(F,\mathbf Q/\mathbf Z)$ has no nonzero class locally trivial everywhere, by Chebotarev. Inflation-restriction in degree two, using $H^1(F,M^*)=0$, puts the original class in $H^2(\operatorname{Gal}(F/K),M^*)$. At a finite inert place of the cyclic extension the same inflation is injective from this entire finite-group cohomology, again by vanishing of continuous $H^1$ of a trivial lattice. Local triviality finishes the proof. See [Harari–Szamuely, Arithmetic duality theorems for 1-motives, Theorem 0.2](https://pagine.dm.unipi.it/tamas/1motiv.pdf). Exactness for $\tau$, using $A$ as the primary direct summand of its kernel, gives the stated rational points.

Let $I(T)=\bigoplus_{v\text{ finite}}T(K_v)/T(K_v)^c$, where the superscript means maximal compact subgroup. The local quotients are free abelian; for example use the valuation map after passing to a splitting field, whose kernel is precisely the maximal compact. Let $U(T)=\ker(T(K)\to I(T))$ and $C(T)=I(T)/\operatorname{div}T(K)$, the finite torus class group. A representative $t$ for $y$ satisfies $\operatorname{div}t\in\tau I(T)$. This follows at $S$ from the local roots. Elsewhere use an integral representative of the local boundary class by the fppf Kummer sequence for the isogeny of unramified tori and $H^1(\mathcal O_v,\mathcal T)=1$. This reasoning still applies at a residue prime dividing the prime-to-$p$ part of $P(z)$.

The isogeny is injective on $I(T)$ since it has an isogeny inverse up to an integer and $I(T)$ is torsion-free. Taking the class of the unique quotient divisor $\operatorname{div}t/\tau$ gives the exact sequence
$$
 0\longrightarrow U(T)/\tau U(T)\longrightarrow
 \{t\in T(K):\operatorname{div}t\in\tau I(T)\}/\tau T(K)
                    \longrightarrow C(T)[\tau]\longrightarrow0 .
$$
A class in the right group has an ideal representative $i$ with $\tau i=\operatorname{div}t$, which proves surjectivity. A principal $i$ gives the unit kernel. The global units have no $p$-torsion in this torus since $F$ does not contain $\mu_p$. Rationally their underlying space is $(M_{\mathbf Q}\otimes(\mathcal O_F^\times\otimes\mathbf Q))^{\operatorname{Gal}(F/K)}$: Dirichlet's theorem gives the regular representation minus the trivial character for the units of $F$, and $M_{\mathbf Q}$ has no trivial character. Thus the eigenvalues of $X$ on torus units are all the roots of $P$, each once. The $p$-part of $|U(T)/\tau U(T)|$ is precisely $p^m$. We obtain the necessary condition
$$
                     |C(T)[\tau]|_p\ge p^{ms+\sum_i\min(m,f_i)},         \tag{4}
$$
where $|\,\cdot\,|_p$ denotes order of the $p$-primary subgroup. Equation (4) concerns the class group of a particular optimal-dimensional torus and comes with an actual group map from all strict classes. The unit length $m$ in the ordinary division-field Artin calculation was already determined in R2152. A horizontal upper bound below $p^{2m}$ on the left side for some $m=m(p)$ would give the requested finiteness at those primes by parity. Neither strong approximation nor the central dimension calculation provides that upper bound.
