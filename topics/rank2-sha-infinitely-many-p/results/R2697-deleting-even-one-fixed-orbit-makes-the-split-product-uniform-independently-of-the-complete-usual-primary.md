# R2697 — Deleting even one fixed orbit makes the split product uniform independently of the complete usual primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-deleting-even-one-fixed-orbit-makes-the-split-product-uniform-independently-of-the-complete-usual-primary.md)。以下保留全部证明正文。

# Deleting even one fixed orbit makes the split product uniform independently of the complete usual primary

Use the split integer table for $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $C:y^2=x^3+25$, at $K=\mathbf Q(\sqrt{-3})$, as in [the fixed table and starred product](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md). Thus at a split prime $q=\pi\bar\pi$ with a marked prime ideal and primary generator we use
$$
             Z_q=\prod_{j\in\mathbf F_q^\times} j^{w_q(j)},\qquad
             Z_q^*=Z_q^{a_q(A)-\delta_q-\bar\delta_q}.
$$
Put $l_p=\frac12\log_p|\Sha(A/\mathbf Q)[p^\infty]|$, with $l_p=\infty$ for an infinite group. These lengths are integral when finite for large $p$.

There are infinitely many distinct **fixed rational primes** $r_1,r_2,\ldots$ and a fixed nonzero integer $w$ with the following properties. Fix any initial segment of length $d\ge1$. There is one old ray progression of $\pi$, independent of $p$ and the depth, on which $w_q(r_i)=w$ for every $i\le d$. Discard finitely many $q$ so the orbits
$$
                 \mathcal D_i=\{r_i,-r_i,r_i^{-1},-r_i^{-1}\}\bmod q
$$
are disjoint and of size four. Let $Z_{q,i}^*$ be the part of the genuine starred product contributed by $\mathcal D_i$ alone, retaining the same star exponent. For $J\subset\{1,\ldots,d\}$ let $Z_q^{*,J}= Z_q^*/\prod_{i\in J} Z_{q,i}^*$ be the result of deleting those orbits.

Take any sufficiently large study prime $p$ of either type, $h\ge1$ and $m=p^h$. Intersect the old progression with
$$
                       \pi\equiv -1+p^h\bmod p^{h+1}\mathcal O_K .      \tag{1}
$$
This is a positive-density progression of degree-one prime ideals. It has $v_p(q-1)=h$, and all three reductions are regular at $p$. Take the order-$m$ logarithm $\ell_q$ defined by raising to $(q-1)/m$ and identifying the result with $\mathbf Z/m$ via a primitive $m$-th root at a prolongation. Use uniform prolongations for element distributions. The joint distribution on this progression is
$$
 \boxed{\quad(\ell_q(Z_q^*),\,\ell_q(Z_{q,1}^*),\ldots,\ell_q(Z_{q,d}^*))
        \ \text{uniform on }\
       p^{\min(h,l_p)}(\mathbf Z/m)\ \times\ (\mathbf Z/m)^d .\quad}    \tag{2}
$$
One may use the raw products throughout. The order assertions below are independent of any prolongation.

Consequently **every nonempty deletion** gives the full order $p^h$ in the $p$-part on relative density $1-1/p$, even in the fiber where the full product has trivial $p$-part. In particular a single fixed deletion gives unbounded $p$-power orders for every sufficiently large $p$ unconditionally. The missing full-product assertion has an exact joint probability formulation. For every nonempty $J$, the probability that the products on the deleted set and on its complement *both* have prime-to-$p$ order is
$$
                             p^{-h-(h-l_p)_+}.                         \tag{3}
$$
The two marginal probabilities are always $p^{-h}$, even for an infinite original primary. The desired infinitude for this curve is equivalent to strict inequality in (3) below $p^{-h}$ at some depth for infinitely many distinct $p$.

## Fixed active directions

By [the marker calculation at eighty-nine, section on the fixed marker](../notes/2026-12-11-one-fixed-marker-at-eighty-nine-and-a-primitive-integer-numerator-at-every-depth-on-a-positive-density-semigroup.md) choose one large $q_0$ with generator $\pi_0\equiv1\bmod720\mathcal O_K$ and $Z_{q_0}\ne1$. Choose $j_0$ with $w_{q_0}(j_0)=w\ne0$. Necessarily $1+j_0^2\ne0$, since $w_q(-j)=w_q(j)$ and $w_q(1/j)=-w_q(j)$. Take distinct arbitrarily large rational primes $r_i\equiv j_0\bmod q_0$ with $r_i\equiv11\bmod12$ by Dirichlet. Exclude the fixed bad places of the compact semiabelian point used below. In particular each $r_i$ is inert in $K$, and divides no $1+r_j^2$ including when $j=i$.

For this initial segment take
$$
                  L=720\prod_{i=1}^d(1+r_i^2),\qquad
                  \pi\equiv\pi_0\bmod L\mathcal O_K .                \tag{4}
$$
The residue is a unit by the choice of $j_0$. Apply (5) of [the short periodic directions](../notes/2026-12-12-every-split-angular-product-from-periodic-directions-of-norm-at-most-the-square-root-of-three-halves-times-the-prime.md) to $x=r_i$. It applies at $q_0$ as well: the reciprocal identity there needs $q_0\nmid 1+r_i^2$ and $q_0\nmid r_i$, with no size bound on $r_i$. This proves $w_q(r_i)=w$ on (4). Thus the four factors before starring give precisely $r_i^{4w}$; the two minus signs cancel. This construction fixes all directions independently of any subsequent study prime.

Exclude $p$ dividing $L$, the $r_i$, $2w$, or the fixed exceptional data. Equations (1) and (4) are compatible by the Chinese remainder theorem and have the asserted density by the ray class theorem. The old CM characters take the trivial finite multiplier on the $720$ ray, and $\delta_q=1$ there. Hence all torsion actions at $m$ on the three curves are the scalar $-1$, the three group orders are $4\bmod p$, and the star exponent and $a_q(B)-2$ are both $-4\bmod m$. Also $q\equiv1-2p^h\bmod p^{h+1}$, giving the exact valuation.

## The full-product coordinate

By (8) of the fixed table calculation,
$$
             \ell_q(Z_q)=
                 (2d_0/k)(a_q(B)-2)c(p)\, H_q\quad\bmod m.            \tag{5}
$$
The scalar apart from $c(p)$ is a unit. The fixed signed coefficient has valuation $l_p$ by [the adelic comparison](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md). Here $H_q$ is the compact Poincaré reading of $P_2,\sqrt{-3}P_1$ for $P_1=(-6,3)$ and $P_2=(6,21)$, in the convention of [the point pairing, (1)–(3)](../notes/2026-12-11-the-split-point-derivative-and-the-elliptic-theta-logarithm-in-the-fixed-mordell-weil-pairing.md). Multiplying the simultaneous logarithm convention by a common unit does not change (5).

We recall why $H_q$ itself is uniform here, paying attention to additional ray conditions. Use the semiabelian extension $G_Y$ of $A$ by $\mathbf G_m$ classified by $Y=\sqrt{-3}P_1$ via the principal polarization, with the fixed compact lift $D$ of $X=uP_2$ for a fixed clearing integer $u$. Over the field of all $p$-power torsion of $A$, the joint division image of $X,Y$ is $(T_p A)^2$ for sufficiently large $p$. For detail, the two points are independent over $\mathcal O_K$ modulo torsion and span a sublattice of fixed finite index there by rank two and the CM conjugation decomposition. Modulo $p$ the restriction of Kummer classes to the torsion kernel is injective on their span by the scalar $-1$ and the central-element cohomology lemma. Over the full torsion field the same argument applies: $-1$ is central and has no fixed residual vector. The joint image is stable under the full Cartan from the CM character. For inert $p$ this makes it a vector subspace over $\mathcal O_K/p$; for split $p$ it decomposes into the two coordinate subspaces. A proper image in either case would give a nonzero linear dependence of the corresponding Kummer classes. The full Cartan is available from inertia at the study places. Lifting the additive image by Nakayama gives the assertion.

Over this torsion field the division image for $X,Y,D$ including $G_Y[p^\infty]$ has central kernel $\mathbf Z_p(1)$: in compatible division coordinates the commutator pairing on the two elliptic coordinates is
$$
                   e(x',y)-e(x,y')
$$
with $e$ the Weil pairing in additive notation. See [the relative Lie group and the Frobenius reading, §§3–4](../notes/2026-12-11-the-fixed-linear-symbol-at-eighty-nine-and-its-full-distribution-on-the-central-galois-group.md). This group computation uses just the joint elliptic surjectivity and perfectness of the pairing, so applies to both types here. The full center is obtained by commutators. Adjoining any abelian ray data over $K$ thus still leaves every central translation available over the torsion field and the elliptic divisions.

With (1) fixed, Frobenius minus one is invertible on $A[m]$ and zero on $\mu_m$. Hence the torus maps isomorphically to $G_Y[m]/(\operatorname{Fr}-1)G_Y[m]$. In that quotient the Kummer coordinate of $D$ is $u H_q$, up to the common orientation unit: multiply the reduced point by $\#A(\mathbf F_q)$ to move it into the torus and divide by this unit modulo $m$. Translating a Frobenius lift by the center adds every element of $\mu_m$ once with equal multiplicity. This proves uniformity by Chebotarev, even with the finite elliptic division actions fixed. Equivalently the same argument uses the semiabelian Kummer calculation of the relative Lie group cited above. This proves the first marginal of (2) via (5).

## The separate orbit coordinates

Use a finite governing field containing the ray conditions, $\mu_m$, and the semiabelian division data just used at $m$. It is unramified at all $r_i$, since the ray modulus and $p$ are prime to each $r_i$, and the fixed points and group extend with good reduction there. At a good place of residue characteristic prime to $m$, the torsion and the divisions of integral points are finite étale. Adjoin $m$-th roots of the $r_i$. For each $i$ all the other radicals are unramified at $r_i$, while the polynomial $X^m-r_i$ is Eisenstein at every such place of the previous unramified compositum. This gives the full relative group $(\mu_m)^d$ with independent coordinates.

For a fixed Frobenius on the governing field, each lift therefore gives the vector of $m$-th power residues of the $r_i$ with the uniform product law. Indeed its action on the $m$-th root of $r_i$ is multiplication by the reduction lift of $r_i^{(q-1)/m}$, since the residue field below has size $q$ and Frobenius fixes $\mu_m$. The actual orbit contributions are these coordinates raised to the power $4w$ before starring and $-16w\bmod m$ after starring. Both powers are units. This proves (2) including independence. Chebotarev gives the stated natural distributions: averaging the prolongation within each conjugacy class gives the uniform element law on the conditioned ray fiber. The higher-degree prime ideals of $K$ have prime-ideal density zero here.

The sum of the coordinates indexed by any nonempty $J$ is uniform and independent of the total. Subtracting it from the total preserves this independence with the total. Vanishing of both the sum and the difference is exactly vanishing of the sum and of the total, giving (3). In particular if the original primary is infinite, the two separate readings are exact negatives at **all** depths on these fibers, although both are individually uniform. This also illustrates why nontriviality of a long partial product, even with all but four of the true directions retained, cannot by itself settle the complete-product problem.
