# R2837 — Simultaneous residual independence at every deep primitive angle and exact residue conductor of the tame moments

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-simultaneous-residual-independence-at-every-deep-primitive-angle-and-exact-residue-conductor-of-the-tame-moments.md)。以下保留全部证明正文。

# Simultaneous residual independence at every deep primitive angle and exact residue conductor of the tame moments

Keep the fixed cubic data over $K=\mathbf Q(\sqrt{-3})$. Take any sufficiently large study prime $p$, split or inert. As in [R2833](../notes/2026-12-13-all-tame-coefficients-of-the-native-wild-measure-are-independent-over-the-field-of-finite-translations-even-at-singular-letters.md) choose any fixed finite product $\Delta$ of tame $p$-power angular quotients at good split primes distinct from $p$. Allow singular letters. Take a further sufficiently large split prime $l\ne p$ away from the list and put $\Gamma=1+l\mathbf Z_l$. For each primitive wild character $\nu$ of conductor $l^m$, let $U_\delta(\nu)$ be the coefficient at $\delta\in\Delta$ of one of the following actual arrays:

* the unaveraged downward sum, projected at $l$ to $\nu$, with or without the common half translation;
* the bare old $\mu_B$ reading of the weight-one form with ideal weights $\Omega\nu$ and the retained tame labels, on the canonical horizontal subgroups, omitting both Euler terms at each marked prime.

Use the same array throughout. Take any fixed finite field $k$ of characteristic $p$ containing the reductions of the fixed coefficient field, arithmetic roots and constants. Fix a finite set $S\subset\Gamma$ and a finite list of distinct finite characters $\kappa$ of $\Gamma$ whose reduced values lie in $k$. Enlarge $k$ if needed. Reduce using the chosen place and identify the prime-to-$p$ roots with their reductions.

**Theorem.** For all sufficiently large $m$, for **every** primitive $\nu$ at that depth, the entire list
$$
              \left(\nu(s)\overline{U_\delta(\nu\kappa)}
                   \right)_{s\in S,\,\delta\in\Delta,\,\kappa}             \tag{1}
$$
is linearly independent over $k$. The threshold can depend on all fixed data. This is a residual assertion at an individual Fourier evaluation, not just independence of series or existence of some primitive unit. It allows the coefficients of a putative relation in this fixed field to depend arbitrarily on $\nu$ and $m$.

In particular, for **every nonzero** angular test $(a_\delta)\in k^\Delta$, including a specified first logarithm at one tame letter, we have for all such $\nu$
$$
        k\left(\sum_\delta a_\delta\overline{U_\delta(\nu)}\right)
                         = k(\mu_{l^{m-1}}).                            \tag{2}
$$
The same conclusion holds after enlarging $k$ once to contain $\mu_l$, which we assume for (2). Thus none of these moments can descend even a single step on the residue tower. This includes the coefficient of the trivial tame label and the full augmentation.

## The last block selected by the residue Frobenius

Write $Q=|k|$, $c=v_l(Q-1)\ge1$, taking $\mu_l\subset k$ throughout. All the $\kappa$ have order dividing $l^c$. Use first the raw downward table. Write $B_{m,\delta}(v)$ for its actual unit-ratio coefficient list on $\Gamma_m=\Gamma/(1+l^m\mathbf Z_l)$. The fixed old unit normalization of [R2825](../notes/2026-12-13-primitive-unit-values-above-arbitrary-split-angular-markings-even-when-the-exterior-prime-divides-the-marking-order.md) is immaterial. Use the convention $U_\delta(\nu)=\sum_v \nu(v)B_{m,\delta}(v)$. Changing to inverse characters changes the shifts as well.

Suppose a relation with coefficients $b_{s,\delta,\kappa}$ holds in (1). On expanding the evaluations and changing variables the coefficient of $\nu(v)$ is
$$
       C(v)=\sum_{s,\delta,\kappa}
                b_{s,\delta,\kappa}\kappa(v/s) B_{m,\delta}(v/s).
$$
The $Q$-power Frobenius fixes $C(v)$ and has orbit on $\nu$ equal to all $\nu^{1+l^c j}$, since $l$ is odd. Fourier inversion on $\Gamma_{m-c}$, of order prime to $p$, gives
$$
                  \sum_{t\bmod l^c}\xi^t
                      C(v(1+l^{m-c}t))=0
                       \qquad\text{for every }v,                       \tag{3}
$$
where $\xi=\nu(1+l^{m-c})$ is primitive of order $l^c$. Here $m\ge2c+1$ ensures the additive parametrization and constancy of all $\kappa$ on these fibers. For each prefix $v\bmod 1+l^{c+1}\mathbf Z_l$ the coefficients
$$
                    b_{s,\delta}(v)=
                    \sum_\kappa b_{s,\delta,\kappa}\kappa(v/s)
$$
are fixed. We will obtain full column rank of the corresponding last-block sums in (3) **inside every prefix**. This forces all these coefficients to vanish, and then all the original coefficients by character independence on the prefix group.

## The local vector and the prescribed prefixes

Use $F^+$ of R2825 and the new local function at $l$
$$
               F_\xi(x)=\sum_{t\bmod l^c}\xi^t F^+(x n(t/l^c)).
$$
This function is nonzero. If zero, varying the argument by diagonal units gives the same assertion for every primitive additive frequency by sphericity of $F^+$. Fourier inversion gives invariance by $n(1/l)$, contradicting strong approximation and the old norm-one eigencharacter as in R2825. This eigencharacter persists on $F_\xi$. Its support has positive sign. Moreover a nonzero value exists on some norm fiber at a common sufficiently fine level, and one may adjust its norm freely away from $l$ within the positive sign by torus units up to nonzero scalar. At $l$ central units adjust its norm by any unit square.

The true weighted last-block sum of the list $B$ is the sum with $F_\xi$ replacing $F^+$. Indeed for $g_m$ of R2825 the conjugate of $\operatorname{diag}(1+l^{m-c}t,1)$ by $g_m$ is $n(t/l^c)$ times a diagonal unit on the right. The six tame identifications still hold. The only difference from the row argument of R2833 is the possible restriction on the unit determinant at $l$. We detail how to respect it.

Partition the shifts $s^{-1}$ into the rational classes of R2833, removing rational ratios at $l$ by global multiplication and reindexing the tame representatives. In a class the resulting functions are
$$
                 (H_\xi(x a_{d_i}e_i))_{1\le i\le r},                   \tag{4}
$$
where $H_\xi$ includes the other tame downward labels, $a_{d_i}$ have distinct vectors of away split displacements, and $e_i$ are fixed rotations. Individual fixed old factors are units. On any norm fiber on which $F_\xi$ is nonzero, the differences of the rows in (4) span $k[\Delta]^r$.

To verify this last claim first augment in $\Delta$. The resulting functions are obtained by applying the nonzero Laurent product $\prod_{q}(a_q(B)-X_q-X_q^{-1})$ to distinct apartment translates of $F_\xi$. For clarity about the norm restriction, the split endpoint proof of R2833 works on the full collection of fibers with the given $l$-unit square class of the norm, **using the normalized finite idele representative**. Translation at a different split place can change this square class through division by a positive rational. In the endpoint induction the coefficient of the furthest occupied exponent must therefore be considered on the correspondingly translated fiber. We give the justification that it cannot disappear.

At $l$ the function $F_\xi$ actually has a nonzero value on **both** unit square classes. At a fresh split prime $r$ away from all levels, it is a Hecke eigenfunction with eigenvalue $a_r(B)$. Choose $r$ a nonsquare modulo $l$ with $a_r(B)\ne0\bmod p$. Such primes exist by prescribing a generator of a degree-one prime of $K$ equal to one at the old conductor and modulo $p$, and with nonsquare norm modulo $l$, by the ray class prime theorem. Then $a_r(B)\equiv2\bmod p$. The Hecke sum at a nonzero value gives a nonzero value with the other square class. All remaining norm adjustments are by old torus units, spherical units and central units. This proves the assertion on all positive norm fibers for $F_\xi$.

Now a relation among distinct translates on one positive fiber can be transported to all positive fibers by the same Hecke operator at a fresh $r$ and by the local unit adjustments. More explicitly the fresh Hecke operator has the same nonzero eigenvalue on every term, and all its neighbors have the opposite square class. A vanishing relation on the original square class therefore vanishes on the other as well. At split displacement places the adjusting diagonal units commute with translations and leave the augmented vector fixed. Hence the endpoint induction on the full positive component applies. This proves independence of the augmented rows on the given fiber. Norm-one rotations at the marked places then give the full module by nilpotence of the augmentation ideal of $k[\Delta]$, exactly as in R2833. The old norm-one scalar gives the same span for differences.

Apply [Burungale–He–Tian–Ye, Theorem 4.1](https://arxiv.org/pdf/2508.19706) to (4) with the remaining inequivalent tame representatives at $l$, as in R2833. The points $g_m$ escape on the same local orbit. Varying one representative on its norm fiber gives differences spanning its class summand. Choose enough copies to prescribe an entire invertible minor and do this for **each** prefix at once. For a prescribed row in a prefix multiply the list of left labels by one common principal unit in that prefix. The copies can be chosen mutually inequivalent, since each prefix is uncountable and the rational subgroup countable. All the norm conditions are available: the ratios of these extra units are squares locally, and the preceding argument allows the respective positive norm fibers for every tame representative and class. This prescription uses only finitely many possible norm tuples and finitely many primitive $\xi$, so one threshold on $m$ suffices.

The single adelic unit produced by the theorem rotates the angular columns in every row together and gives a common old scalar. Its tame part at $l$ permutes the tame summands. Its wild part translates the prefixes **bijectively**, preserving a full-rank minor in every prefix. Hence the actual last-block sums have the asserted rank. This proves (1) for the downward table by (3). A common coherent half translation multiplies the list by one nonzero scalar depending on $\nu$, additional factors $\kappa$ of the translating unit in $k^\times$, and a fixed permutation.

## Bare values and the degree

Write $R=k[\Gamma]_{\rm fin}$, so a finite collection of shifts is an element of $R$. Any fixed nonzero element of $R$ evaluates nontrivially at all deep primitive $\nu$. In fact the fixed distinct shifts are then distinct modulo $1+l^{m-c}\mathbf Z_l$, so the Frobenius argument of (3) separates every term. Thus any fixed finite list of rational expressions over $R$ with nonzero denominators is defined for all sufficiently deep primitive evaluations.

At the primitive character $\nu$, the bare readings, multiplied by $\bar b_l^{\,m}\prod_{q\in\Sigma}\bar b_q^\circ$ in the arithmetic-root notation of [R2829](../notes/2026-12-13-one-scalar-for-all-split-conductors-including-mixed-orders-wild-powers-and-singular-deletions.md), give the $D$-array of (2) of R2833 with the wild coordinate evaluated. On the downward side use $T'_m$ before regularization. This is the full-support comparison and its missing-letter correction, including the singular letters. The factor at $l$ is common to the entire list and is a $p$-unit. Projecting off any tame letter on the bare side multiplies the smaller array by the double deletion in R2833. Over $\operatorname{Frac}R$ this is invertible after adjoining the other finite labels, because the augmented polynomial uses an infinite-order split Frobenius in $\Gamma$. Consequently the corrected table is obtained from the bare table by a square matrix over $\operatorname{Frac}R$, independent of $m$ after the common factor. It is invertible: a left kernel, after clearing denominators, would violate (1) for the downward table. Substituting $\nu\kappa$ just acts on this matrix by $[v]\mapsto\kappa(v)[v]$. Thus any fixed nonzero relation on the bare side gives, by clearing fixed denominators, a nonzero finite relation of type (1) on the downward side. Since the original coefficient field and list are fixed and finite, the same threshold suffices for every relation. This proves (1) on the bare side.

Finally $k(\mu_{l^{m-1}})/k$ is cyclic of $l$-power degree when $\mu_l\subset k$. A nonidentity member of its order-$l$ subgroup sends $\nu$ to $\nu\kappa$ for a nontrivial character of order $l$. It acts on the actual array by that substitution, since all fixed coefficients are defined over $k$. By (1) it cannot fix any nonzero test as in (2). This proves (2).

The argument gives no transfer from this growing residue field to the single trivial character. In particular the logarithmic moment on the **original** group still has to be controlled there.
