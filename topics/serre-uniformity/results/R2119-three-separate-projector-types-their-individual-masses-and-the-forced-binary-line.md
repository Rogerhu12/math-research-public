# Three separate projector types, their individual masses and the forced binary line

**Proved.** In the [unconditional matching theorem](R2119-nearly-linear-disjoint-matchings-without-any-height-or-denominator-restriction.md), one may impose **three** simultaneous lists of length $\lceil p^{1-\epsilon}\rceil$ with all the same cross-list distinctness and size conditions. For a splitting projector with lower entry $F$ on the original $E^2$ (using $q_\alpha^\dagger e q_\alpha$ for the quotient isogeny $q_\alpha$), distinguish the following three types via the original binary marking.

| Action of $F$ on $E[2]$ | Trace parity | Sum of splitting depths times $\log q$ per typical slope |
|---|---|---|
| zero | even | $(1/12+o(1))H$ |
| nonzero nilpotent | even | $(1/4+o(1))H$ |
| rank-one idempotent | odd | $(1/2+o(1))H$ |

Here $H=h(J)$, and one may discard any prescribed $O(p^{1-\epsilon})$ primes and as many primitive norms, with the asymptotics holding outside $o(p)$ slopes as before. The sums in the table can be taken over $q\nmid 6p$. The zero type forces $4\mid k(p-k)$ and $F/2$ to be an integral endomorphism. In the nilpotent type the full local Galois group fixes the nonzero binary point of $\operatorname{im} F=\ker F$, and the optimal quadratic order on the pure line has **even** discriminant. The idempotent type retains the local sign agreement and the odd discriminant $1\bmod8$.

## 1. The binary planes

On the special fibre $F\bmod2$ has determinant zero because $k(p-k)$ is even. Its characteristic polynomial gives precisely the three alternatives, unchanged on passing to the complementary projector. At an even-trace splitting the factor planes are interchanged by binary exchange. The vanishing diagonal theta characteristic is the odd-odd characteristic in the original ordered planes exactly for the zero type. Indeed the odd-odd refinement recovers its planes as the two triples of nonzero vectors on which its value is one. Therefore its being the original odd-odd refinement means the splitting planes are exactly the original two planes in the marked binary space. The projector there is the original coordinate projection, in either order, precisely when $F$ acts as zero by its matrix formula
$$
                    \begin{pmatrix} k&F^\dagger\\ F&p-k\end{pmatrix}
                         \pmod 2 .
$$
In this case factoring through $[2]$ proves the divisibility assertions. Otherwise at even trace the mark is one of the other three diagonal characteristics (equal even-even refinements), giving the nilpotent type.

The actual Weil equivariance from [R1846, §2](R1846-original-polarized-Cartan-graphs-and-decomposable-reduction.md) states that the local action on $F$ preserves it or takes it to $F^\dagger$. These have the same action on the binary module at even trace. Thus a nonzero nilpotent forces its unique image line to be invariant under the whole decomposition group, and over $\mathbf F_2$ its nonzero point is fixed. Furthermore the optimal order $\mathcal O$ contains $F$. Reduction on binary torsion induces an injection of $\mathcal O/2\mathcal O$ into endomorphisms of the binary module since $\mathcal O$ is saturated in the geometric endomorphism ring. If the discriminant were odd, this algebra would be étale, which is impossible for a nonzero nilpotent. The idempotent assertions are those of the [two-matching theorem](R2119-two-disjoint-nearly-square-root-matchings-for-every-original-exceptional-point.md).

## 2. Separating one diagonal factor

Write $S_0=\theta_{(\mathrm{odd},\mathrm{odd})}^8$ in the original binary marking and $S_1=F_\alpha/S_0$. Both descend separately: the odd refinement is unique on its binary plane, and exchange preserves the odd-odd pair. The weights after elliptic pullback are $8$ and $24$, respectively. The complete divisor argument of [the height identities](R2119-the-two-separate-arithmetic-height-identities-on-the-original-graph-surfaces.md) therefore applies separately. More explicitly, over odd residue characteristic the multiplicity is eight times the splitting depth for the zero type in $S_0$ and for the nilpotent type in $S_1$, with only the fixed vertical constants as there. At two the positive parts of the two valuations and that of $T_\alpha$ sum to $8t_{\alpha,2}+O(1)$ by their bounded negative parts and the product identity with $\chi_{10}^4$.

In the cusp chart of [the even product](R2119-a-power-sized-even-trace-matching-from-the-height-at-all-cusps-and-cyclotomic-logarithms.md) one of the two diagonal constants starting at order $1/4$ in the $p$-th root of the Tate parameter is precisely the odd-odd one. Thus each of $S_0,S_1$ has order two. Their leading coefficients are units away from $2p$ by the same sine and cosine factors, and their absolute log sizes at infinity are $O(y/p+\log p)$ for $y=\operatorname{Im}\tau\ge C p\log p$. In the remaining range they each have modulus at most $p^{O(1)}$ by the Gaussian sum bound. The simultaneous lower estimate on their product in [the archimedean theorem](R2119-simultaneous-archimedean-bounds-for-the-two-separating-products-at-every-height.md) then gives absolute log sizes $o(H)$ for both off $o(p)$ slopes.

For $S=S_0,S_1$ use $S^3/\Delta_E^{w/4}$ as in the height identities. The denominator correction to the right side of (1) there becomes $-(2/p)\log B$; all other terms have the same form with the new $w$. The resulting depths including their nonnegative dyadic parts are therefore
$$
                 (w/96+o(1))H
$$
off $o(p)$ slopes, giving the first two entries of the table. The last entry is unchanged.

The estimates (2) and (3) of the nearly linear matching theorem bound the sum across **all** types when removing a prime or a norm. The same averaging argument therefore permits the deletions in the statement, including removal of the dyadic terms. Select the three lists successively as in that theorem, adding all used primes, labels and norms to the excluded sets after each step. The bounds apply equally for three lists since the sizes of these sets are still $O(p^{1-\epsilon})$. This proves the claim with $q,m>p^{1-\epsilon}$ in each list.
