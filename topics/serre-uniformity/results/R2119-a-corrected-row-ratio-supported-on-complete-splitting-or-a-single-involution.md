# A row ratio corrected by two all-distinct marks

Use the actual threefolds, field $F=K\mathbf Q(E[2])$, multiplicity basis and weight-eight marked values of the [free-orbit matching theorem](R2119-a-half-power-matching-of-distinct-primes-on-the-free-theta-orbit-at-every-actual-curve.md). For an ordering $a,b,c$ of the three nonzero elliptic two-torsion points put
$$
 R_{a,b}=\frac{s_{(a,a,b)}}{s_{(a,b,a)}},\qquad
 W_{a,b,c}=\frac{s_{(a,b,c)}}{s_{(a,c,b)}},\qquad
 Z_{a,b,c}=\frac{R_{a,b}}{R_{a,c}}W_{b,a,c}W_{c,a,b}.
$$
Use the same polarization in every factor. In the group of the [six orbits](R2119-the-inertia-orbits-of-the-thirty-six-even-divisors.md), write $S$ for the slot swap and $T$ for a simultaneous transposition of the three nonzero labels.

**Theorem (proved).** Each $Z_{a,b,c}$ belongs to $F^\times$, has height $O(h(j(E)))$ and is a unit at all true poles. If $q>7$, $q\ne p$ and $v(Z_{a,b,c})\ne0$ at a place over $q$, either $q$ splits completely in $F$ or the decomposition group is exactly
$$
                         \langle (T,S)\rangle .                   \tag{1}
$$
In this second case the following restrictions hold.

* A product fibre requires supersingular reduction of the original elliptic curve after potential good reduction.
* An indecomposable fibre must be a smooth hyperelliptic Jacobian. Its unique vanishing even label is all-distinct. If the elliptic reduction is ordinary, then $q\ge p^2/4$.

Also every supersingular product supporting **any of the original free ratios** has group (1), with $K$ unramified and inert. Here the assertions concern support. The amount of such support is a separate problem.

## 1. The free ratios

The height argument of §1 of the matching theorem works for all ratios between two individual marks. The [minimum calculation at a true pole, §§1–3](R2119-a-swapped-even-theta-ratio-at-every-true-pole-and-at-infinity.md) used only evenness and the swap for its unit assertion. In particular the upper-characteristic change $\alpha_0\mapsto\alpha_0+\alpha_1$ does not alter the minimum for the all-distinct marks either. Nonvanishing follows from the smooth nonhyperelliptic generic Jacobian. This gives the first assertions.

Assume henceforth nontrivial decomposition group. On an ordinary product the quotient of the two free ratios is a unit by [the exact ordinary valuation formula](R2119-exact-ordinary-swapped-valuation-away-from-complete-splitting.md). On an indecomposable fibre each free ratio is a unit by triviality of the stabilizer of a free mark, since there can be only one vanishing mark.

For a supersingular product supporting a free ratio use [the positive-sign exclusion](R2119-no-positive-sign-supersingular-product-supports-a-swapped-free-ratio.md). The sign is unramified and inert and every lift of arithmetic Frobenius acts by a transposition on $V=E[2]$. Inertia therefore acts on $V$ by even permutations. We exclude an inertia element acting by a three-cycle. On the good geometric elliptic fibre its automorphism $\gamma$ then has order three or six, since the characteristic exceeds three. Replacing by its square if needed gives order three. In isogeny coordinates the action is the same on all three slots. Its permutation of the elliptic factors is trivial. Otherwise three factors are permuted cyclically, hence the three vertical degrees agree and their sum $2p$ is divisible by three, impossible.

It follows that every elliptic projector in the isogeny coordinates has entries commuting with $\gamma$, hence in the single quadratic subfield $\mathbf Q(\gamma)$ of the quaternion algebra. The intersection with the geometric endomorphism ring of the elliptic fibre is the maximal order of discriminant $-3$. Moreover the marked Cartan on $E[p]$ is the reduction of this order. Indeed $\gamma$ commutes with the nonsplit operator by the positive inertia sign, and is nonscalar modulo $p$ by its trace and determinant. The integral involution argument in [the exact product test, §1](R2119-an-exact-criterion-for-every-ordinary-product-in-the-marked-threefold.md) applies inside this matrix subalgebra, just as for the Frobenius centralizer in [the supersingular test, §2](R2119-frobenius-fixed-projections-and-the-supersingular-product-test.md). Away from $p$ after two-gluing use matrices in this order with $p$ inverted, and at $p$ use its free rank-one elliptic Tate module and the conjugation-stable signed graph. Thus conjugation followed by the vertical sign permutes the projectors. The [ordinary free-mark calculation, §§1–2](R2119-unequal-swapped-theta-valuations-on-ordinary-products.md) only uses this containment and involution, so the odd discriminant rules out every free zero. This contradiction proves triviality of the inertia image on $V$ and establishes (1) for the original supersingular product matches.

## 2. The all-distinct correction on products

If the decomposition group contains a three-cycle with positive sign, the two all-distinct factors in $Z$ have opposite valuations. Indeed $(b,a,c)$ and $(c,b,a)$ are cyclically related, as are their swaps. A pure swap also rules out any nonzero swap valuation. Thus for a nonzero contribution of the correction there is no pure swap and the projection to the label permutations is injective and has no three-cycle. The nontrivial group must have order two. It remains to exclude its generator $(T,1)$ on a product.

In the ordinary case the local action belongs to the units of the CM order modulo two as in the ordinary valuation formula. The order must have even discriminant because its units modulo two contain a transposition. On a triple, §2 of the ordinary free-mark calculation shows that the three planes, after reordering, have generators reducing to the three axes over the residue field of the dual-number ring. Oddness on plane $i$ requires its label to be zero or the unique nonzero nilpotent label $N$, by evaluation on the vector with $N$ in slot $i$. Thus an all-distinct mark cannot be odd on two planes. On a $1+2$ product the elliptic plane is fixed by $S$ pointwise, since the conjugation of the order is trivial modulo two and the generator has the form $(1,y,y)$. The two swapped marks therefore vanish together or neither vanishes. If their valuations differ, the exceptional one among the six vanishing marks is unique by the first normal derivative argument of §3 there. But a simultaneous transposition cannot fix an all-distinct mark.

In the supersingular case choose a lift with nonidentity action $T$ on $V$, possible since otherwise all lifts and their quotients would be trivial. It has positive sign. If all elliptic projectors are fixed by this Frobenius, the centralizer order has discriminant $-4q$ since $\Pi$ is nonscalar modulo two. The same argument just given applies in that order. If Frobenius exchanges two projectors then the remaining projector is dependent by the positive-sign centralizer argument. In §1 of the positive-sign exclusion, with $T$ nonidentity, the fixed plane $P$ and the three labels $\xi+P^\times$ are fixed pointwise by $S$. None of these three labels can be all-distinct. All other vanishing all-distinct labels must be odd on $P$, which is a swap-stable condition. They have equal orders by the exchange of the two mixed conormal lines in [the supersingular bound, §3](R2119-a-half-level-bound-at-every-supersingular-product-with-unequal-swapped-valuations.md). In using these arguments no free zero is required. The nonidentity of $T$ was supplied by the group hypothesis. This proves the product assertions.

## 3. Indecomposable fibres

The all-distinct stabilizer table gives precisely (1) in the nonsplit case. It remains to justify the size bound in ordinary reduction. Choose a lift of arithmetic Frobenius of negative sign, using inertia to change the sign if necessary. The induced degree-$q$ elliptic endomorphism on the good geometric fibre is relative Frobenius followed by an isomorphism as in §0 of the supersingular bound. Its characteristic polynomial has integral trace $a$ of absolute value at most $2\sqrt q$, by positivity of the elliptic degree form. On $p$-torsion it anticommutes with the marked operator, hence $a\equiv0\bmod p$. In ordinary reduction the trace is nonzero, since its differential equals that of the dual isogeny, which is separable of degree $q$. Thus $p\le2\sqrt q$, as claimed.
