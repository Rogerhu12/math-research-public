# A growing matching on completely split primes above height exponent five fourths

Use any sequence of actual exceptional pairs with $p\to\infty$, $H=h(j(E))$, $F=K\mathbf Q(E[2])$, and the original swapped free ratios $R_\lambda=R_{a,b}$ with a common fixed choice of distinct nonzero labels. Let $d_{\rm match}$ denote the maximum matching between the retained profiles of [the free-ratio theorem](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md) and rational primes $q>7$, $q\ne p$, **splitting completely in $F$**, with a nonzero valuation at some place above each matched prime.

**Theorem (proved).** If $t=\liminf(\log_p H-1)>1/4$, allowing infinity, then
$$
       \liminf\frac{\log(1+d_{\rm match})}{\log p}
                 \ \ge\ \min\{1/2,\,2t/3,\,2t-1/2\}.              \tag{1}
$$
In particular $H\ge p^{5/4+\epsilon}$ for fixed $\epsilon>0$ forces a positive power of $p$ distinct completely split matches. At $t\ge3/4$ the full half-power exponent is obtained. All the matched primes are potentially good, with product or smooth hyperelliptic special fibre. There is no assumption on integrality, on the number of poles, or on the class group.

## 1. A family separated in logarithmic space

Fix $1/4<u<1/2$ with $u<t$ and a second exponent
$$
                   0<\kappa<\min\{u,2(t-u)\}.
$$
Use [the long-depth family](R2119-many-even-minima-and-long-free-theta-depths-in-the-actual-negative-genus.md). Take $k=\lfloor p^\kappa\rfloor$ profiles from that family with successive depths separated by at least $\lceil(\log p)^2\rceil$. This is possible by the quarter-integer depth lattice and $p^{o(1)}$ bound for each depth multiplicity from [the unrestricted matching theorem, §1](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md). For every nonzero signed combination $U=\prod R_i^{e_i}$ with $e_i\in\{0,2,-2\}$ we have
$$
                         h(U)\gg_u Hp^{-u}.                       \tag{2}
$$
Indeed one can choose the same angular two-torsion $a+b$ at the places of that theorem. If the archimedean height is at least $H/2$, the first active small logarithm dominates all the others. Thus $U\ne1$ and $|U-1|\le\exp(-c Hp^{-u})$ there, by the depth lower bound $\gg p^{1-u}$. Otherwise at each true pole the valuation of $U-1$ at a selected place equals the least active depth times $-v_q(j)/p$ by the distinct depths and $q$ odd. Summing these contributions and using the finite height proportion again gives $h(1/(U-1))\gg Hp^{-u}$ since $[F:\mathbf Q]\le12$. The same height inequality holds in the archimedean case. Now $h(1/(U-1))\le h(U)+\log2$ and $Hp^{-u}$ tends to infinity.

For every $x\in F^\times$ use the logarithmic vector with coordinates $d_v\log|x|_v$ at the places of $F$, with normalized local degree weights. Its $\ell^1$ norm is $2h(x)$. Write $x_i$ for these vectors of $R_i$, each of norm $O(H)$ by §1 of the unrestricted matching theorem. Split the coordinates into three sets:

1. finite places above the completely split primes allowed in the matching,
2. archimedean places and places over $2,3,5,7,p$,
3. all remaining places.

The second set has bounded cardinality. For every vector the third set has entries bounded absolutely by $32d_v\log p$, all zero except over $q<p$ by [the nonsplit mass theorem](R2119-a-uniform-logarithmic-mass-bound-for-all-nonsplit-product-primes.md). The coordinatewise maxima over **all** these vectors therefore have sum $O(p)$ on the third set, since $\sum_{v\mid q}d_v=1$.

## 2. Random signs and packing after projection

For independent uniform signs $\epsilon_i$, the expected absolute value of a coordinate of $\sum_i\epsilon_i x_i$ is at most the square root of the sum of squares of the corresponding entries. Thus on the third set the expected $\ell^1$ norm is at most $C p\sqrt k$. At least $2^{k-1}$ choices have third-set norm at most $2C p\sqrt k$. By our choice of exponents,
$$
                       p\sqrt k=o(Hp^{-u}).
$$
Two different choices among these give vectors at distance $\gg Hp^{-u}$ by (2). After dropping the third set the same separation holds with a smaller constant, by the triangle inequality. All the projected vectors have norm $O(kH)$.

If the projected span has real dimension $d$, packing balls of radius a small constant times $Hp^{-u}$ in its induced norm gives
$$
                   2^{k-1}\le(1+C'kp^u)^d,
             \qquad d\gg k/\log p .
$$
This uses only volume scaling in the finite-dimensional span. The first set alone therefore has rank at least $d-O(1)$. Its matrix differs from the valuation matrix by nonzero row scalars. A nonsingular minor, followed by a nonzero term of its determinant and retaining at most one place over each rational prime, supplies at least $(d-O(1))/12$ matches.

We may take the supremum of $\min(u,2(t-u))$ over the indicated open range of $u$. The two lines meet at $u=2t/3$. If this is below $1/4$ take $u$ tending down to $1/4$, and if above $1/2$ take $u$ tending up to $1/2$. This gives (1).
