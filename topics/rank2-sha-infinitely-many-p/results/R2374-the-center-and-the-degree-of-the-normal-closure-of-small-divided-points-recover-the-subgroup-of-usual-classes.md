# R2374 — The center and the degree of the normal closure of small divided points recover the subgroup of usual classes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-center-and-the-degree-of-the-normal-closure-of-small-divided-points-recover-the-subgroup-of-usual-classes.md)。以下保留全部证明正文。

# The center and the degree of the normal closure of small divided points recover the subgroup of usual classes

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and put
$$
 F=K^{\rm ab},\qquad
 F_0=F\bigl(\{R\in E(\overline{\mathbf Q}):[d]R\in E(K)
                    \text{ for some }d\ge1\}\bigr).                    \tag{1}
$$
The field $F_0$ is fixed throughout. In particular it does not use any new Selmer classes. At each sufficiently large good split study prime choose one of the two CM prime ideals once and for all. For $n_i$ supported on these primes take a CM generator $\alpha_i$ of norm $n_i$ using the chosen factors at their indicated exponents, and put $\beta_i=\bar\alpha_i$. Take arbitrary usual classes $z_i\in\Sha(E/\mathbf Q)[n_i]$, any lifts $y_i\in\operatorname{Sel}_{n_i}(E/\mathbf Q)$ and write $Z=\langle z_i:1\le i\le t\rangle$. Different exponents, dependent classes, old lifts of zero, and repetitions are allowed. Coherence of the slot at each prime is part of this statement.

From [the small Weil fiber theorem](../notes/2026-12-12-small-weil-fibers-for-every-usual-class-and-the-minimum-degree-needed-to-put-several-of-their-points-in-a-solvable-extension.md), choose simultaneous torsion-translated scalar fibers for these data. Let $Q_i$ be any one of their points, and let $R_i$ be any preimages satisfying $[\beta_i]R_i=Q_i$. Let $N/F_0$ be the normal closure of $F_0(R_1,\ldots,R_t)$. Then
$$
 \begin{split}
    [F_0(Q_1,\ldots,Q_t):F_0]&=\prod_i n_i,\\
    [F_0(R_1,\ldots,R_t):F_0]&=\left(\prod_i n_i\right)|Z|,\\
    |\operatorname{Center}(\operatorname{Gal}(N/F_0))|&=|Z|,\\
    0<\widehat h(R_i)&\ll_E n_i^{-1/2}\log(2n_i).
 \end{split}                                                           \tag{2}
$$
With compatible identifications of the chosen torsion groups with subgroups of $\mathbf Q/\mathbf Z$, the center is the dual of $Z$. It is the entire odd-order direct factor contributed by simultaneous division, and acts by actual elliptic torsion translations. The least degree $[D:F_0]$ of a finite extension for which all chosen $R_i$ lie in the maximal solvable extension of $D$ is $\prod_i n_i$. Thus the ratio between their ordinary point-field degree and this minimum is exactly $|Z|$.

All assertions of (2) also hold over a finite replacement for $F_0$ described below. At $n_i=p^m$ one may choose any finite Selmer generating set whose images span $\Sha(E/\mathbf Q)[p^m]$. The order of the resulting center is precisely $|\Sha(E/\mathbf Q)[p^m]|$, independent of the lifts and of any redundant entries. If $r_p$ is the divisible corank, the ratio of the orders at $m+1$ and $m$ is eventually $p^{r_p}$ by the structure of a cofinitely generated $p$-primary group. This gives a criterion on actual degrees and centers over the single fixed field (1).

The construction of intrinsic Selmer translation fields and their use in point quotients already appears in [R2222](../notes/2026-12-12-a-solvable-mixed-point-quotient-with-precisely-the-original-divisible-directions-at-an-ordinary-prime.md) and [R2224](../notes/2026-12-12-integral-point-saturation-independent-abelian-conductor-relations-and-a-uniform-height-threshold.md). [R2211](../notes/2026-12-12-a-common-northcott-field-for-the-integral-detection-of-all-elliptic-weil-chatelet-classes.md) constructs fields with arbitrarily large height gaps in prescribed period splittings. Here the height of the divided point tends to zero, and a normal closure of those points has the exact finite usual subgroup as its dual center.

## Precisely the old characters disappear over the fixed field

All elliptic torsion is rational over $F$ by CM. The group $\operatorname{Gal}(F_0/F)$ is abelian: an automorphism on every division of a fixed old point is measured by a translation in the torsion, and these translations separate the automorphisms. Fix one of the large primes $p$ and a slot $\lambda$ above it. Use a generator of $T_\lambda E$ to identify $E[\lambda^\infty]$ as an abstract group with $\mathbf Q_p/\mathbf Z_p$, compatibly at all levels. Cohomology over $F$ at each finite level is now a group of characters. Restriction from $K$ to $F$ on $H^1(K,E[\lambda^m])$ is injective. Its kernel inflates from the abelian quotient $\operatorname{Gal}(F/K)$, which contains a scalar acting on the coefficient module by a unit $u$ with $u-1$ invertible; Sah's lemma kills that cohomology. At a good split prime connected inertia supplies the scalar in one component while acting trivially on the other.

Modulo torsion $E(K)$ has CM rank two. For all $p$ outside a fixed finite set choose two $K$-rational points generating the full localized CM lattice, for instance a fixed pair giving a finite-index CM sublattice. For each slot the two old Kummer characters modulo $p$ are independent over $F$. Otherwise a nonzero combination would have zero Kummer class already over $K$ by injectivity and so would be $\lambda$-divisible in $E(K)$, contrary to the lattice basis. The combined translation image on both slots modulo $p$ is stable under $\operatorname{Gal}(F/K)$ and its projections onto the two copies of $\mathbf F_p^2$ are surjective by this argument. The slots have distinct scalar characters. Acting by an element which distinguishes them, and subtracting one scalar multiple of the identity, splits any invariant subspace into its two components. Thus the entire residual image has dimension four. The closed integral image on all $p$-power divisions of these two points is the full product of the two $\mathbf Z_p^2$ translation groups by reduction modulo $p$ and Nakayama. Torsion points have all their divisions already in $F$. The excluded finite index of the CM lattice introduces no $p$-power changes. The primary parts for distinct primes in the abelian translation group are independent.

A character in $H^1(F,E[\lambda^m])$ vanishing on the absolute group of $F_0$ and obtained from a $\lambda$-class over $K$ is consequently a linear combination of the two old $\lambda$-characters at thickness $m$. In fact it factors through the $p$-component of $\operatorname{Gal}(F_0/F)$, on which it is a linear combination of the four old coordinate characters modulo $p^m$. The restriction of a class defined over $K$ is equivariant for the scalar of its own slot. The coordinates from the other slot vanish in the combination, by choosing an element for which the two scalar actions differ by a unit modulo $p$. The remaining two coordinates are exactly the indicated finite-level old characters. Conversely all old characters vanish over $F_0$. Adding higher divisions to (1) never kills another character at a lower level.

Projection of a rational Weil–Châtelet class to a single CM slot loses no order or relations at odd $p$. Restriction identifies rational $p$-primary cohomology with the conjugation invariants over $K$, by restriction and corestriction for a degree-two extension. The CM components over $K$ are exchanged by conjugation. Projection from invariants to either component is injective, and its inverse is the sum with its conjugate. For usual classes the same statement follows by local restriction and corestriction. The finite Kummer sequence identifies the kernel of passage to the Weil–Châtelet group with $E(K)/[\lambda^m]E(K)$, using a generator of the ideal in the isogeny. This is the old subgroup just determined. The projection of the full multiplication Kummer map differs from the isogeny Kummer map by the complementary CM factor, a unit in that slot, and has the same old subgroup.

Restrict the projected $y_i$ to the absolute group of $F_0$ and put them in the compatible character groups with values in $\mathbf Q/\mathbf Z$. The subgroup generated is isomorphic to $Z$. Indeed at each $p$ embed the varying levels into the highest level by inclusion of coefficient torsion. The inclusions preserve Weil–Châtelet images, and are injective on characters over $F$ and $F_0$. The old-character calculation identifies every relation after killing old points. Distinct primes separate by primary decomposition. Multiplying a generator by the individual unit furnished by $\alpha_i$ at a prime leaves its cyclic subgroup unchanged: on the local coefficient group this action is multiplication by an ordinary $p$-adic unit. One integer realizes all prescribed local units modulo the prime powers in one $n_i$. Thus the characters
$$
         b_i=[\alpha_i]\operatorname{pr}_{\beta_i}(y_i)|_{F_0}          \tag{3}
$$
have the same generated subgroup, up to the resulting unit changes on generators. Let $C/F_0$ be their common splitting field. Evaluation pairs $\operatorname{Gal}(C/F_0)$ perfectly with the span of these characters, proving $[C:F_0]=|Z|$ by finite abelian group duality.

## Division on the independent permutation fibers

Let $M_F/F$ be the common splitting field of the undivided fibers and write $\mathcal G$ for its faithful permutation group on the labeled point sets. The small-fiber theorem gives
$$
              A=\prod_i A_{n_i}\ \subseteq\mathcal G
                     \ \subseteq\prod_i S_{n_i}.
$$
Since all $n_i>10$, one has $[\mathcal G,\mathcal G]=A$, and the abelianization has exponent at most two. The extension $F_0/F$ is abelian and can have a $2$-primary part. After base change to $F_0$ the remaining permutation group $G$ still contains $A$ and has the same two properties. Write $M=F_0 M_F$. The intersection $C\cap M$ is trivial over $F_0$: it is an abelian extension of odd order contained in a Galois extension whose group has abelianization of exponent at most two. Therefore
$$
            \operatorname{Gal}(CM/F_0)=\operatorname{Gal}(C/F_0)\times G .
                                                                         \tag{4}
$$

For the value of each translated fiber the exact isogeny Kummer identity from the small-fiber theorem is
$$
                   \kappa_{\beta_i}(Q_i)=b_i|_{F_0(Q_i)} .             \tag{5}
$$
All coefficient torsion is fixed over $F_0$, so equality of classes in (5) is equality of characters. For every automorphism fixing $Q_i$ its translation on any chosen $R_i$ is exactly the value of (3) on that automorphism. In particular each $R_i$ and all its translates by $\beta_i$-torsion belong to $CM$. The orbit of the tuple $(Q_i)$ has size $\prod_i n_i$, since $A$ is independently transitive. Above this tuple the stabilizer acts on $(R_i)$ through the full group $\operatorname{Gal}(C/F_0)$, acting by the list of translation characters. Surjectivity follows from (4), since an element in the first factor fixes all undivided points. Faithfulness is the definition of $C$. This gives the two degree formulas in (2).

Any normal field containing the $R_i$ contains the full splitting field $M$ of their images. Over $M$ the chosen division points jointly generate $CM$, by (5) and disjointness. Hence $N=CM$. The center of $G$ is trivial since a central element would centralize the natural $A_{n_i}$ on each labeled fiber, whose centralizer in $S_{n_i}$ is trivial. Formula (4) identifies the center as stated. It acts by genuine translations even for a class of order strictly less than its coefficient level.

All the $Q_i$ have degree $n_i>1$ over $F$ and therefore are nontorsion. The bound in (2) follows from $\widehat h(Q_i)=(\deg[\beta_i])\widehat h(R_i)=n_i\widehat h(R_i)$ and the uniform bound for the small fibers. If the $R_i$ are contained in a solvable extension of a finite $D/F_0$, so are their images $Q_i$. Intersecting the group of the splitting field after extending the base to $D$ with $A$ gives a subgroup projecting properly into every $A_{n_i}$, since a full projection would act transitively and nonsolvably on that fiber. Every proper subgroup has index at least $n_i$. Thus $[D:F_0]\ge\prod_i n_i$. Conversely $D=F_0(Q_1,\ldots,Q_t)$ attains equality and $DC/D$ is abelian and contains the $R_i$, by (5).

## What the center fixes in the actual point lattice

For a single factor take one division point $R_{ij}$ above each of the $n_i$ roots $Q_{ij}$, in the field $N$. The sum of all $Q_{ij}$ is $O$ by the divisor of $f_i-a_i\xi_i$, whose poles are $n_i[O]$. The sum of the $R_{ij}$ is therefore torsion. A central element in (4) fixes all $Q_{ij}$ and translates each $R_{ij}$ by the same value of $b_i$, by (5) at each conjugate root. In particular all differences $R_{ij}-R_{ik}$ already belong to $E(M)$. Choices among the division points change these statements only by rational torsion in $F_0$.

Let $H_i=\widehat h(R_i)$. In the real point space modulo torsion, two-transitivity gives common diagonal and off-diagonal entries for the canonical Gram form of an orbit; the zero sum determines the second entry. Independent transitivity between factors and the same zero sum make different factors orthogonal. Explicitly,
$
  \langle R_{ij},R_{ik}\rangle=
  \begin{cases}H_i&j=k,\\-H_i/(n_i-1)&j\ne k,\end{cases}\qquad
  \langle R_{ij},R_{hk}\rangle=0\quad(i\ne h).
$
Here equality of norms and pairwise products holds even if the chosen individual lifts differ by torsion from actual Galois conjugates. All within-factor nonzero differences in $E(M)$ have height precisely $2n_iH_i/(n_i-1)$. Their rational span in factor $i$ is a standard representation of $A_{n_i}$ of dimension $n_i-1$. Multiplication by a nonreal CM root of unity provides a second copy disjoint from it: an intersection would identify the two simple rational modules and make that endomorphism preserve the first, whereas its equivariant endomorphism algebra is $\mathbf Q$. The latter follows, for example, from two-transitivity by computing the commutant on the permutation module as the span of the identity and the all-ones matrix. The standard representations from different factors remain nonisomorphic under the direct product. Thus the ordinary finite version of the undivided normal closure already has Mordell–Weil rank at least $2\sum_i(n_i-1)$ and contains the indicated small differences. Its point differences are present irrespective of $|Z|$; adjoining the individual divided points supplies the central factor measured in (2).

## Finite fields of definition

Let $B/K$ be the finite abelian scalar and cyclotomic field used in the small-fiber construction. Enlarge it by all $E[p^{m_p}]$, where $m_p=\max_i v_p(n_i)$, obtaining a finite abelian field $B_1/K$. Adjoin to $B_1$ the $\lambda^{m_p}$-divisions of the two old CM lattice generators in the selected target slot for each $p$, and call the resulting finite field $B_0$. All the required coefficient groups are now trivial over $B_0$. Restriction from $K$ to $B_1$ is injective on the selected finite coefficient groups by the same scalar argument, since $B_1$ contains their fields of definition. On restriction from $B_1$ to $B_0$, precisely the old characters in the specified slots are killed: its translation group and the old constituents are already full on restriction to $F$. Explicitly, at $p$ the group on the two old divisions is freely generated over $\mathbf Z/p^{m_p}$ with rank two. Every character of this group of level at most $m_p$ is obtained from the old coordinates at that level. The preceding proof now works over $B_0$: the undivided permutation group contains $A$ by comparison with $F_0\supset B_0$, and the odd abelian disjointness and point calculations are identical. Thus the order $|Z|$ can also be read from a normal closure of finite number fields.

For a single original class of order $e$ one divided point of height $O_E(n^{-1/2}\log(2n))$ has degree exactly $ne$ over the field of all old divisions, and its normal closure has center of order $e$. For the infinite-prime problem a bound on these central factors, uniform in thickness for infinitely many study primes, remains to be proved.
