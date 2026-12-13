# R3012 — Two arbitrary conductor residues cannot cover the real Heegner quotient and the original Selmer dimension increases its residual spread

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-two-arbitrary-conductor-residues-cannot-cover-the-real-heegner-quotient-and-the-original-selmer-dimension-increases-its-residual-spread.md)。以下保留全部证明正文。

# Two arbitrary conductor residues cannot cover the real Heegner quotient and the original Selmer dimension increases its residual spread

Keep the fixed curves $A:y^2=x^3+225$, $C:y^2=x^3+25$ and the positive-proportion family of split conductors $q\asymp X$, $p=P^+(q-1)>X^\beta$, $2/3<\beta<0.6759$, of [the common two-curve construction](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md). Put $n=p-1$, $M=\mathbf Q(\sqrt{-3},\mu_p)$ and $H=M^+$. Let $Z$ be [the actual real quotient of the two Heegner point traces](../notes/2026-12-13-one-real-heegner-point-quotient-generates-the-square-root-of-the-relative-usual-tate-shafarevich-order-ideal-at-all-large-coefficient-places.md). The $n$ places of $H$ over $q$ give $n$ projective reductions in the canonically identified prime field $\mathbf F_q$. Write $\pi$ for the unique place of $H$ above $p$, $b=v_\pi Z$ for its integral valuation and $\mathfrak G$ for the gcd of the Fitting ideals over $\mathcal O_M$ of the two usual groups $\Sha(J_W/K)$, $W=A,C$, in [the global height estimate](../notes/2026-12-13-a-global-height-bound-for-the-real-heegner-point-quotient-including-the-common-auxiliary-sha-divisor-and-projective-coincidence-depths.md).

**Theorem.** Let $r_1,r_2\in\mathbf P^1(\mathbf F_q)$ be any two residues, chosen after inspecting all reductions. Write $D$ for the number of conductor places where $Z$ avoids both. With $\gamma=\log p/\log q$, for large retained pairs,
$$
 \frac{2D}{n}\ \ge\
      \left(\gamma-\frac23\right)\frac b n
       +\frac{\log N\mathfrak G}{2n\log q}
       +\frac{(1/2-\eta)\log\log q-O_{\beta,\eta}(1)}{\log q}
             \qquad(\eta>0).                                         \tag{1}
$$
In particular $D\gg_\beta n\log\log q/\log q+b$ and
$$
             b\ \ge\ \frac12\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q).
                                                                        \tag{2}
$$
The residual targets have no height, field-of-definition or integrality restriction on their characteristic-zero lifts. The places counted in (1) may include components where one of the two conductor-primary groups is nonzero.

There is also a labeled result for common empty components. For every $\sigma\in\operatorname{Gal}(H/\mathbf Q)$ with $\sigma Z\ne Z$, the two reductions of $Z,\sigma Z$ differ at at least
$$
 z+\frac{\log N\mathfrak G}{2\log q}
     +\gamma b+
        \frac n{\log q}\big((1-\eta)\log\log q-O_{\beta,\eta}(1)\big)  \tag{3}
$$
places where both conductor-primary components for the first label vanish. Here $z$ counts the labels positive for both curves. In (3) the second label need not be common empty. A generator of the cyclic Galois group always gives such a comparison.

## The order-prime contribution for distinct conjugates

The actual $p$-integral Heegner quotient has augmentation zero in the cyclic integral group ring. Its primitive value thus has positive $\pi$-valuation. The fixed old scaling and the angular root of unity used to make it real are units here at large $p$. More precisely the [unsquared original Selmer Pfaffian on the point lattice](../notes/2026-12-12-the-unsquared-selmer-pfaffian-in-the-actual-two-source-heegner-point-lattice-at-short-split-conductors.md) identifies its local ideal with the Pfaffian of the minimal integral alternating presentation of size $\dim\operatorname{Sel}_p(A/\mathbf Q)$. Its entries lie in the maximal ideal; at primitive specialization each lies in the uniformizer ideal. Each Pfaffian monomial has half the size of the matrix, proving (2). The local coefficient extension from $H$ to the chosen CM completion is unramified or split and preserves integral valuations.

Put $d=[\mathbf Q(Z):\mathbf Q]$. The place $p$ is totally ramified in $H/\mathbf Q$: inertia on the full cyclotomic factor, with $K$ fixed, maps onto $\operatorname{Gal}(H/\mathbf Q)$. Consequently $b$ is a positive multiple of $n/d$. The height of $1/Z$ includes at least $(b/n)\log p\ge(\log p)/d$ from its pole over $p$. By the global height bound $h(1/Z)=h(Z)\le\frac14\log q+O(1)$. As $\gamma>2/3+o(1)$ this excludes $d=1,2$.

For each $\sigma$ moving $Z$, use integral primitive projective coordinates in every completion. At $\pi$ the coincidence length of $Z$ and $\sigma Z$ is at least $b$, since both have valuation $b>0$. At the $n$ conductor places the coincidence length is at least the indicator that their projective residues agree. The product formula for the wedge of these two points gives
$$
 \frac1n\#\{w\mid q:\widetilde Z_w=\widetilde{\sigma Z}_w\}
  +\gamma\frac b n+\frac{\log N\mathfrak G}{2n\log q}
 \le \frac12-\frac{(1/2-\eta)\log\log q-O_{\beta,\eta}(1)}{\log q}. \tag{4}
$$
Here their heights are equal, and twice the global height bound supplies exactly the displayed common ideal contribution. By the [individual conductor estimates](../notes/2026-12-13-an-exact-global-toric-norm-for-the-auxiliary-tate-shafarevich-group-and-three-quarters-empty-components-at-its-ramified-conductor.md), applied on this same family to both curves, there are at least $n/2+z+(n/(2\log q))(\log\log q-O_\beta(1))$ common empty places. Subtracting (4) proves (3).

## Counting unordered colors through ordered pairs of different conjugates

Fix a place of $H$ over $q$ and reduce the $d$ different conjugates of $Z$ there. All conductor places split completely, so this produces the same empirical measure as the $n$ reductions, each conjugate being counted $n/d$ times in the latter. Write $m_t$ for the multiplicity of $t\in\mathbf P^1(\mathbf F_q)$ among the $d$ reductions. The fraction
$$
               C=\frac{\sum_t m_t(m_t-1)}{d(d-1)}                    \tag{5}
$$
equals the average of the first term in (4) over all nonidentity automorphisms of the degree-$d$ field $\mathbf Q(Z)$, lifted to $H$. Indeed at a fixed nonidentity ratio the first term averages the ordered pairs with that ratio, and ranging over the ratios runs once over all different ordered pairs of conjugates. This count remains valid when different conjugates acquire the same residue. Thus (4) holds with its first term replaced by $C$.

For a multiset of $d$ elements of only two colors, the minimum of (5) is attained with balanced multiplicities. For even $d$ it is $1/2-1/(2(d-1))$, and for odd $d$ it is $1/2-1/(2d)$. For $d\ge3$ either minimum is at least $1/2-2/(3d)$, with the extremal even case $d=4$. Recolor the entries outside the two target colors into those colors. Changing one entry can change at most $2(d-1)$ ordered pairs. The proportion changed is $D/n$, so
$$
                C\ \ge\ \frac12-\frac{2}{3d}-\frac{2D}{n}.
$$
Since $1/d\le b/n$, combining this inequality with (4) gives (1). In deriving its asymptotic consequence choose a fixed number strictly between $2/3$ and $\beta$ as a lower bound for $\gamma$ for all sufficiently large conductors.

The lower bound ties the multiplicity of any pair of conductor residues to the vanishing depth at the different, totally ramified order prime. A positive or increasing spread is compatible with positive extra original Selmer dimension. A global upper bound on this same spread forcing minimal depth for infinitely many order primes is still required.
