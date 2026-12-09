# One supersingular reduction for all thirteen derived Heegner traces and the span of their finite translates

Fix either $E:y^2=x^3+225$ or $E:y^2+y=x^3+x^2-2x$, with conductor $N$, and an independent rational pair $P,Q$. Use the thirteen fixed imaginary quadratic fields $F_i$, the ordinary study primes $p$, and the points $Y_{i,m}\in E(F_{i,m})$ of [the finite-layer theorem](2026-12-09-finite-layer-heegner-points-and-the-usual-primary-groups-of-two-fixed-rank-two-curves.md). Here $F_{i,m}$ is the degree-$p^m$ anticyclotomic layer. The point $Y_{i,m}$ is the full trace of the original conductor-$p^{m+1}$ Heegner point to this layer, using a fixed modular parametrization $\phi:X_0(N)\to E$ sending the cusp at infinity to the origin. The fields are chosen successively with their ramified primes split in every subsequently chosen field. Their odd discriminants are pairwise coprime and prime to $N$. Study primes split in these fields. We allow exclusion of finitely many further study primes, independent of the depths below.

For every $b\ge1$ there is a positive-density set of rational primes $\ell$ inert in all thirteen fields with
$$
 E(\mathbf Q)/p^b \ \xrightarrow{\ \mathrm{red}_\ell\ }\ 
 E(\mathbf F_\ell)/p^b \ \xrightarrow{\ \sim\ }\
 E(\mathbf F_{\ell^2})/p^b \ \simeq\ (\mathbf Z/p^b)^2.             \tag{1}
$$
Both arrows in (1) are isomorphisms. Fix any one of these primes and places above it in the ring class towers. With $D_{i,b}=\sum_{a=0}^{p^b-1}a\gamma_i^a$, the exact test for finite usual $p$-primary group on the two curves becomes
$$
 \exists\, i,b:\quad
  \sum_{a=0}^{p^b-1} a\,\mathrm{red}_\ell(\gamma_i^aY_{i,b})
                    \ne0\quad\text{in } E(\mathbf F_{\ell^2})/p^b.    \tag{2}
$$
At a given $b$, **every** prime supplied by (1) gives the same decision for every $i$, and each summand has the original modular CM marking.

There is also a surjectivity theorem with a different depth quantifier. For each $F_i$ one can choose a single topological generator $\gamma_i$, independently of $\ell$ and $b$. Fix any finite nonempty set $\mathcal S$ of primes from (1), any finite nonempty set of distinct integers $a$ and any lower bound $m_0$. As $m>m_0$ and the Galois conjugate $Y$ of $Y_{i,m}$ vary, the differences of the resulting arrays
$$
             \big(\mathrm{red}_\ell(\gamma_i^aY)\big)_
                         {(\ell,a)\in\mathcal S\times\mathcal A}
$$
span the **whole** product of the groups $E(\mathbf F_{\ell^2})/p^b$. In particular, for any fixed Laurent polynomial $B(X)$ with a coefficient prime to $p$, the values of $B(\gamma_i)Y$ have differences generating the full group at (1), including both independent rational point directions. This applies to $B=D_{i,h}$ for any fixed $h$. The full trace over the intervening $p$-layers needed for (2) is given at the end.

## The common primes

For $p$ large the actions on $E[p^\infty]$ contain every scalar in $\mathbf Z_p^\times$. For the non-CM curve this follows from the open image theorem. For the CM curve the action over its CM field is open in the adelic Cartan, and complex conjugation exchanges the two factors of the split Cartan at the study prime. In both cases $E[p]$ is absolutely irreducible over $G_{\mathbf Q}$, with endomorphism field $\mathbf F_p$, and the central element $-I$ acts on $E[p]$ by minus one. Omit the primes dividing the saturation index of $P,Q$ or the order of the rational torsion.

Let $K_b=\mathbf Q(E[p^{b+1}])$. In the field obtained by adjoining $p^b$-division points of $P,Q$ to $K_b$, the translation subgroup over $K_b$ is all of $E[p^b]^2$. Indeed its image modulo $p$ is a $G_{\mathbf Q}$-submodule of $E[p]^2$. If proper, semisimplicity of this direct sum and the scalar endomorphism field give a nonzero scalar combination of the two Kummer classes vanishing over $K_b$. Restriction on $H^1(\mathbf Q,E[p])$ to $K_b$ is injective by inflation–restriction and the central $-I$ in $\mathrm{Gal}(K_b/\mathbf Q)$. The asserted relation contradicts Kummer injectivity for $P,Q$ modulo $p$. Nakayama on the finite translation lattice now gives the assertion modulo $p^b$.

The whole joint Kummer field is unramified outside $Np$ at finite primes. Over a local ring of good reduction away from $p$, the inverse image of a section under $[p^b]$ is finite étale. Every nontrivial quadratic subfield of the compositum of the $F_i$ is ramified at a private prime of some $F_i$, away from $Np$. Consequently this compositum and the joint Kummer field are disjoint. Lift $(1+p^b)I$ on $E[p^{b+1}]$ and prescribe its displacements on chosen $p^b$-division points of $P,Q$ to form a basis of $E[p^b]$. It acts trivially on $E[p^b]$ itself. Independently prescribe nontrivial Frobenius on all the $F_i$. Chebotarev supplies the asserted positive density, after excluding finitely many primes of bad reduction for the fixed maps and curves.

For such $\ell$, the Frobenius minus identity on $T_pE$ is $p^b$ times an invertible matrix. The square of Frobenius minus identity has the same property since $p>2$. Thus $E(\mathbf F_{\ell^2})[p^\infty]=E(\mathbf F_\ell)[p^\infty]=E[p^b]$. The two Frobenius displacements compute the finite-field Kummer images of the reductions of $P,Q$, proving (1). For any fixed $F_i$ the inert ideal $(\ell)$ is generated by a rational integer prime to every $p$-power conductor, so its Artin symbol over $F_i$ is trivial in all ring class layers. The Heegner points reduce to supersingular points over $\mathbf F_{\ell^2}$. The raw trace test (2) now follows from [the integral difference theorem](2026-12-09-integral-differences-of-unstabilized-heegner-points-and-traces-in-the-original-rational-mordell-weil-group.md), in particular its inclusion of $D_{i,b}Y_{i,b}\bmod p^b$ in the rational group.

## The full tame trace and independent finite translates

Fix one of the fields and call it $F$. Put $G=\mathrm{Gal}(F[p^\infty]/F)$, where the union is over the ring class fields of conductor $p^j$. Let $\Delta=G_{\mathrm{tors}}$. Excluding the fixed divisors of $h_F$, the tower of quotient $G/\Delta\simeq\mathbf Z_p$ has the indexing used above. At each level $p^{m+1}$ the reduction of $\Delta$ acts as the full kernel of descent to $F_m$. Put $M=\operatorname{rad}(|d_F|)$. Let $\Delta_1$ be generated by the Frobenius elements of the ramified primes of $F$ away from $p$. This is the geometric part of $\Delta$ in Cornut's construction. It is essential to take its trace before using simultaneous reduction.

Let $\beta_d:X_0(NM)\to X_0(N)$ be the degeneracy maps for $d\mid M$. The fixed morphism $\phi'=\sum_{d\mid M}\phi\circ\beta_d$ computes the **unweighted full** $\Delta_1$-sum on the corresponding CM lifts. It is nonconstant. Indeed Cornut's Lemma 4.3 gives a finite kernel for the sum of pullbacks of these degeneracy maps on the product of Jacobians, and the diagonal of $\phi^*$ is nonzero. Choose representatives $\mathcal R$ of $\Delta/\Delta_1$. Summing the conjugates of $\phi'(H'(A))$ over $\mathcal R$ is exactly the $\Delta$-trace of $\phi(H(A))$. Here $A$ ranges through cyclic $p$-power subgroups of a fixed complex elliptic curve with CM by $\mathcal O_F$ and the same chosen $N$-orientation. At fixed ring conductor the resulting Heegner pairs of this orientation are ring class conjugates. For high conductors these sums are therefore conjugates of the actual $Y_m$. These identifications and the integral (unnormalized) degeneracy sum follow from [Cornut, §§4.1–4.2, Lemmas 4.2, 4.3 and 4.5](https://webusers.imj-prg.fr/~christophe.cornut/papers/mcinv.pdf).

Let $H$ be the Artin image in $G$ of ideles with trivial $p$-component. The principal-unit factors away from $p$, indeed all maximal compact units there, act trivially in this ring class tower. It follows that $H$ is countable, the image of the group of prime-to-$p$ fractional ideals. Cornut's Lemma 4.5 gives $H\cap\Delta=\Delta_1$. Choose a lift $\gamma$ of a topological generator in $G/\Delta$ such that $\gamma^e\notin H\Delta$ for every nonzero integer $e$. The excluded set is countable since multiplication by a nonzero integer is injective on $\mathbf Z_p$ and $\Delta$ is finite. Thus the finite set of all $\gamma^a\rho$, with $a\in\mathcal A$ and $\rho\in\mathcal R$, consists of representatives of distinct cosets modulo $H$. Cornut's Theorem 3.1 gives simultaneous surjectivity to *all* tuples of supersingular points of $X_0(NM)$ at these entries and the chosen finite set of inert primes. One can insist that the ring conductor exceeds any fixed bound. Indeed there are only finitely many oriented points at bounded conductor. Add one further inert prime to Cornut's product, chosen so large that its supersingular locus has more elements than this finite set of points, and impose a value there outside their reductions. This adjustment leaves all the other entries unrestricted.

For each $\ell$ the differences of $\phi'$ on supersingular points of $X_0(NM)(\mathbf F_{\ell^2})$ span $E(\mathbf F_{\ell^2})/p$. This is Cornut's Proposition 4.4, with coefficient prime equal to $p$, trivial tame character and $p\nmid\varphi(NM)\#\pi_0(\ker(\phi_*))$. The latter excludes only fixed primes. Its geometric input is [Ihara's main theorem, in particular MT2](https://mathweb.tifr.res.in/Documents/Publications/Studies/SM_07.pdf#page=178). Taking two of the simultaneous tuples that differ just at $(\ell,a,\rho=1)$ shows that the span of the actual traced arrays contains every such difference on this single coordinate. Taking all coordinates gives surjectivity modulo $p$, and Nakayama gives the stated span modulo $p^b$. Evaluation by any coefficient vector with a unit entry surjects onto the single-coordinate group at every $\ell$.

## The additional trace in the finite-Sha test

At $m\ge h\ge1$ one has in the group ring modulo $p^h$
$$
 D_m\equiv D_h\sum_{c=0}^{p^{m-h}-1}\gamma^{cp^h}.
$$
The second factor is the actual trace from $F_m$ to $F_h$. Writing $A_0=1$, $A_1=a_p(E)$ and $A_{j+1}=a_p(E)A_j-pA_{j-1}$, the Heegner trace relation gives for $m>h$
$$
 \operatorname{Tr}_{F_m/F_h}Y_m
       = A_{m-h}Y_h-A_{m-h-1}Y_{h-1}.
$$
Here the chosen points form the compatible conductor sequence in the integral difference theorem. Thus a fixed polynomial $D_h$ applied at arbitrary higher conductors has full reduction span without giving that span after this additional trace. The latter is exactly the operation occurring in (2). An upper bound on its cancellation at varying study primes would advance the original finiteness problem.