# The two ramified ideal contributions in characteristic two

**Lemma (proved).** Fix an imaginary quadratic field $K$ ramified at two. Let $p\equiv3\bmod4$ be sufficiently large and inert in $K$. Use the maximal order, class representatives, graphs, $T$, $c_i$, $\kappa$ and normalized norm ratios of [the three-index lemma](R2119-three-fixed-hecke-indices-separate-the-whole-ideal-class-sum.md). Use the nontrivial dyadic residue line $\eta$ of [the Hurwitz class module](R2119-the-two-residue-characters-and-ramified-cm-embeddings-on-the-hurwitz-order.md), and its dual on the right. Write $\Theta$ for a ring character at order conductor $p$, with
$$
 |\ker\kappa|\ll_K\log^2 p,\qquad
 \Theta(t_{\mathfrak p_2})=1 .
$$
Here the second argument is the ideal idèle of the prime over two, with trivial components elsewhere. Equivalently the class at two has trivial label, also when $\mathfrak p_2$ is principal. For a fixed bounded odd positive integer $D$, use labels on each side consisting of the $D$th power of the odd part of $c_i\kappa(x)$ and the **original** two-part as an indicator index. Take $\xi$ of order $(p-1)/2$ on $\mathbf F_p^\times$ and use the radial coordinate $\xi(r_g(x))$ or its inverse.

In the two-sided maximal-order pairing below, omit the normalizer graphs. Then for at least one of three fixed odd Hecke indices prime to $2\operatorname{disc}K$ the matrix between (left label, radial coordinate) and (right label, radial coordinate) has rank $\gg_K p$ in characteristic two. The start weights use the first power of the odd label on the left, the inverse first power on the right. Equivalently they may be absorbed into progression starts congruent to one modulo $D$ as in [the sampling proof](R2119-linear-rank-from-sampling-the-principal-series-exponent-on-two-angular-sets.md). All assertions allow a bounded set of steps fixed after choosing the three graph lists.

## 1. Integral normalization

Put $H=R^\times/\{\pm1\}$, $w=|\mathcal O_K^\times/\{\pm1\}|$. In the homogeneous principal models of dual types take the invariant dot product divided by four on the two opposite $H$-lines of type $\eta^{\pm1}$. This is integral on the lattices of functions integral at every direction, and descends to the reductions. Indeed the normal Klein four subgroup acts freely on the directions: every involution lifts to a norm-one quaternion squaring to $-1$, with no eigenline modulo $p$. The product of two function values is well defined on directions and constant on every such orbit. The divided pairing is just the sum over orbit representatives.

Use full $H$-sums with dyadic character as in the Hurwitz class module, divided by $w$ for each class of the maximal base order. This is an orbit sum with no denominator, since the unit group of the embedded quadratic order fixes the angular terms. More precisely, use the odd part of the full label as a characteristic-zero root of unity and the two-part as a zero-one indicator. Both are invariant under the units, since $\Theta$ is a ring character at conductor $p$ and is trivial on units away from $p$. At two every quadratic unit reduces to one. At class $i$ the stabilizer is the conjugate of the units by $b_i^{-1}$.

Insert $T_n$ for an odd $n$ prime to $p$. Expanding gives the factor
$$
                             \frac{12}{4w^2}=\frac3{w^2}
$$
per norm-$n$ representative modulo signs, before summing directions. In fact the left unit sum cancels against the common isometry action and the right sum completes the list of norm representatives from the right ideals. In addition to the two angular weights and the radial power, retain the dyadic residue factors. They are the opposite class factors $\eta(u_{i,2})$ and $\eta(u_{j,2})^{-1}$, $u_i=b_i^{-1}t_i$, and a factor $\eta(y_2)$ or its inverse according to graph convention. This follows by multiplying the residue coordinates in the class map: the representative of each norm ideal contributes its local unit at two or its inverse, and the unit completing the representative multiplies this same residue. In particular at $i=j$ the class factors cancel, and replacing $y$ by a conjugate under an element of odd division valuation inverts the remaining factor. We use just these convention-independent properties. At $p$ the variable change is $x=b_i x_{\rm old}$, $g=b_j y b_i^{-1}$, as in [the full class pairing, §3](R2119-the-irreducible-singular-support-alternative-over-every-fixed-nonsplit-dyadic-cartan-field.md).

For a graph outside the normalizer the left and right base units act freely together on representatives modulo signs. Indeed coincidence would put a noncentral element in the intersection of two distinct quadratic subalgebras. The $w^2$ contributions agree after change of direction by a unit, including radial value, both labels, and the dyadic weights. Group these contributions **over characteristic zero**, cancelling the entire $w^2$. In particular there is no division by two on a reduced off-normalizer coefficient, even for $K=\mathbf Q(i)$.

## 2. Choice and count

Apply the simultaneous congruence construction in §1 of the three-index lemma, imposing also that $\beta$ reduce to a generator of $\mathbf F_4^\times$ at two. This is compatible with all its odd-prime conditions. Such a quaternion is outside the normalizer: quadratic units have residue one, and the antilinear plane has reduced trace zero, whereas the residue trace of a generator is one. There are three choices with pairwise disjoint bad split supports as there.

Equality of the compressed labels is equality of the full labels raised to $D$, since $D$ is odd. The shift count and lifting in §§2–3 of that lemma therefore apply with kernel of size $O_K(\log^2 p)$. They do not use evenness of the step. For one of the three choices, outside $o(p)$ directions every competitor for the selected edge has an exact rational identity with stable ideals. This comparison already uses **both** labels and needs no equality test on the radial coordinate. In particular the identification of a radial value with its negative in the underlying field produces no new identities. All identity shifts preserve the normalized norm ratio.

At odd ramified primes the moved line condition excludes odd valuation as in §4 there. Thus we have the ordinary $w^2$ identities from units, and the second set of $w^2$ identities at two. When $\mathfrak p_2$ is nonprincipal, $w=1$ and this second representative is $b_i^{-1}\beta b_i$ at $i=j$ the class of $\mathfrak p_2$. Its class label is one by hypothesis. When $\mathfrak p_2=(\pi)$, take $\pi\beta\pi^{-1}$ and its unit translates. Here $\kappa(\pi)=1$ by the principal idèle identity and the hypothesis at two. Both conjugators have norm two, preserve the Hurwitz order and act by Frobenius on its residue field. Hence after the exact orbit cancellation of §1 the two contributions together are the selected angular weight times
$$
                         3\big(\eta(\beta)+\eta(\beta)^{-1}\big)=-3 .
$$
This is a unit at two.

Finally the nonconstant normalized norm ratio has at most two directions per value, and applying $\xi$ merges at most two values. With a fixed list of graphs, each radial block is of bounded size, and $\gg_K p$ distinct blocks contain the surviving entries. This proves the lemma.

## 3. Restoring the normalizer terms

Two sufficient conditions make the omitted part zero in the reduced pairing. First, if the two odd angular characters on the **local** torus differ up to inversion, the ordinary character sum vanishes exactly. Restricting to a fibre of a two-power character leaves the odd part of the torus unrestricted. Second, if $8\mid |\ker\kappa|$, each nonempty summation over directions for a normalizer graph has constant terms on fibres of size divisible by eight, since a normalizer acts by translation or translated inversion and has constant radial coordinate. This suffices even before cancelling the possible $w^2=4$. The two arguments use the integral lifts of §1 and apply to all indicator pairs.
