# R4187 — The first unprojected coefficients of the two original Fermat rows are the logarithms of two explicit independent rational numbers

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-first-unprojected-coefficients-of-the-two-original-fermat-rows-are-the-logarithms-of-two-explicit-independent-rational-numbers.md)。以下保留全部证明正文。

# The first unprojected coefficients of the two original Fermat rows are the logarithms of two explicit independent rational numbers

In the [fixed signed multiplicative vectors of the two genuine unprojected rows](../notes/2026-12-14-an-integral-eta-product-undoes-both-integrations-in-the-actual-fermat-digit-and-transfers-every-denominator-to-its-own-norm.md), the first vectors have the exact values
$$
 \begin{split}
 38\mathcal B_{19}(1)&=-40[2]+9[3]+7[7],\\
 74\mathcal B_{37}(1)&=72[2]+117[3]-50[5]-35[7].
 \end{split}                                                            \tag{1}
$$
Here brackets denote elements of the rational multiplicative group in additive notation. At every sufficiently large inert prime $p$, applying the Fermat quotient to these two rows gives $38a_1(F_{19,p})$ and $74a_1(F_{37,p})$ respectively, with their actual signs. Thus the two input series already have independent constant terms in the rational prime space, before the common integral eta convolution. The two corresponding positive rationals have independent classes modulo $p^b$th powers even over $\mathbf Q(\mu_{p^\infty})$ for every large $p$ and $b\ge1$. Indeed use the valuations at $5,7$, which remain unramified in that tower; the two-by-two minor in (1) is a $p$-unit. Nonvanishing of these two fixed classes over a cyclotomic field does not imply nonvanishing of the moving full convolution under the marked Fermat quotient.

## A simultaneous maximal model for the raw test

Use the definite algebra $B=K+KJ$, $K=\mathbf Q(\sqrt{-3})$, $J^2=-1$, $Jz=\bar zJ$. The order $\mathcal O=\mathcal O_K+\mathcal O_KJ$ is maximal: the reduced discriminant of its displayed norm-orthogonal lattice is three, the discriminant of $B$. Its ideals are principal. For instance in each of the two complex coordinates one can subtract an Eisenstein integer at distance at most $1/\sqrt3$; hence the reduced norm of the error is at most $2/3$, giving the one-sided Euclidean argument. All twelve units of $\mathcal O$ lie in $\mu_6$ or $\mu_6J$, since the reduced norm is $Na+Nb$.

For the fixed old level take raw representatives varying only at $3$. One can do this throughout since the maximal order has one class and the old compact conditions away from $3$ are maximal. Quotients by its finite units cause no change to the residual endpoint functional: the twelve units normalize the unordered pair of marked $K$-lines and fix $L_s$, as shown in the [actual short-correspondence comparison](../notes/2026-12-14-the-two-actual-fermat-colors-remain-independent-under-all-short-hecke-correspondences-and-cannot-generate-the-unit-full-fibre-by-cartan-translates.md). The old projector and all transitions between these $3$-representatives therefore act on the seed $\phi_0(i)L_s$ solely by their ordinary scalar old action; $\phi_0$ is already projected. Equivalently use functions on the prequotient at $3$, take the tensor product with $L_s$, and then use the simultaneous unit invariance. Normalize the scalar passive value to one.

A degree-$q$ neighbor at that point is consequently represented by $h=a+bJ$ of norm $q$ up to left multiplication by the twelve units. Its scalar old factor is the value of the actual $3$-type on the transferred $3$-component $h_3^{-1}$. The local entropy factor on dividing the genuine test is
$$                       \frac{J_0(Na,Nb)}{2q},\qquad
 J_0(A,B)=A[A]+B[B]-(A+B)[A+B].                                       \tag{2}
$$
Indeed the test at norm one uses the endpoint functional directly, so its relative cocycle there is just the original one; the identity endpoint gives zero. If reversed representatives are used instead, $h^{-1}$ may be replaced projectively by its quaternion conjugate. This preserves the unordered norms and (2). The integral cyclic origin is the one fixed by the real phase of the [two-or-four-point comparison](../notes/2026-12-14-the-true-first-inert-fermat-orbit-on-the-fixed-definite-algebra-its-real-square-root-and-two-or-four-old-points-per-color.md). The two horizontal neighbors have a zero norm coordinate and contribute zero to (2). The other $q-1$ directions are taken modulo the free order-three action of $\mu_6/\{\pm1\}$ before summing the actual class group period.

We record the scalar at $3$ to distinguish the norm shapes within one color for $q=37$. Put $\delta=\sqrt{-3}$. The old local Jacquet–Langlands representation of conductor exponent three is trivial on $1+3\mathcal O_3$: the conductor is one more than the least index $j$ for which $1+\mathfrak P^j$ acts trivially and $\mathfrak P^2=3\mathcal O_3$. See [Martin, *The basis problem revisited*, §2](https://kimballmartin.github.io/papers/basis-prob.pdf). At norm $1\bmod3$ exactly one of $Na,Nb$ is a $3$-unit. By the left or right normalizer $J$ we may put the unit entry first. On the old $3$-toric line the normalizer sign is $+1$ by the nonzero passive period. Right multiplication by a local $K_3$-unit then gives $1+tJ$, with $t\in\delta\mathcal O_{K,3}$. The same test applies after taking the inverse, which preserves the two norm shapes. If $\delta^2\mid t$ the scalar is one. Otherwise its residue modulo $3$ is $\pm\delta$, and these two residues have the same scalar. Indeed conjugation by $\delta$ changes the sign on $J$. Right multiplication by $\delta$ is allowed by toric invariance; on the left the rational quaternion $\delta$ is integral and a unit away from $3$, so acts trivially on the old scalar away from that place. Thus in this second case the scalar is a single number $b$.

The eigenvalue of $f_0$ at $19$ is $-7$: the primary generator is $(-7+3\delta)/2$ up to conjugation, with norm $19$ and congruent to one modulo $3$. On the two horizontal directions the scalar is one. All eighteen other norm pairs at $19$ have their nonunit-at-$3$ coordinate of $\delta$-valuation exactly one, as listed below. Hence $2+18b=-7$, giving $b=-1/2$. We have proved that the scalar is one if the norm divisible by $3$ is divisible by nine, and $-1/2$ otherwise, for each direction used below.

## The two real cubic colors

Under a split identification at $q$ the matrix of $h$ may be taken as
$$ \begin{pmatrix}a_1&b_1\\-b_2&a_2\end{pmatrix}, $$
where subscripts indicate the embeddings of $K$ into the two split components. In kernel slope coordinates an off-axis direction has parameter $-b_1/a_1$. Interchanging the two axes or reversing the convention inverts the cubic character. The rational $J$ takes a slope to its negative inverse. Since $-1$ is a cube, the color containing the cubes is exactly the real central color for this origin. Starting from a different outgoing neighbor translates the cubic character; its prescribed real phase cancels that translation. Both $19$ and $37$ have $\mu_6$ in the group of cubes, so unit multiples of the two entries have the same cubeness. For the inverse pair of nonreal colors the norm shape is unchanged by the normalizer. Thus the signed contribution of a shape is its number of central classes minus its number of classes in *one* of the two noncentral colors, times its old scalar and (2).

At $19$ the only unordered positive norm pairs are $\{3,16\}$ and $\{7,12\}$. This and the list at $37$ follow by testing $1\le A\le q/2$ with the Eisenstein norm criterion (every prime $2\bmod3$ has even exponent). For the first pair the entries are unit multiples of $\delta$ and $4$. In $\mathbf F_{19}$ the two values of $\delta$ are $\pm4$, so all six directions of this shape are cubes. The other twelve directions are the remaining two colors. For the count use the six units on each entry and the twelve left units: for the first pair each norm has six representatives, giving $2\cdot6\cdot6/12=6$ directions. The split norm $7$ has twelve representatives, giving twelve for the second pair. Dividing by three gives two classes in each color. The old scalar is $-1/2$ on both shapes. We obtain
$$
                \mathcal B_{19}(1)
                  =\frac{-J_0(3,16)+J_0(7,12)}{38}.
$$

At $37$ the count is as follows. In the two right columns the counts refer to classes after the order-three quotient.
  
| Unordered norm pair | Old scalar | Central classes | Classes in each noncentral color |
| --- | ---: | ---: | ---: |
| $1,36$ | $1$ | $2$ | $0$ |
| $12,25$ | $-1/2$ | $2$ | $0$ |
| $9,28$ | $1$ | $0$ | $2$ |
| $16,21$ | $-1/2$ | $0$ | $2$ |

Indeed the first ratio is a unit times $6$ or $1/6$; since $6^2=-1\bmod37$, it is a cube in the group of order $36$. The second ratio is a unit times $5/(2\delta)$ or its inverse, and $\delta=\pm16\bmod37$, so it too is a cube. These give twelve directions, the full group of cubes. Each of the remaining shapes has twelve directions because the split prime seven divides respectively $28$ and $21$ exactly once. The normalizer exchanges the two noncentral colors within each shape, giving the remaining entries. In particular the scalar totals in the three colors are all one, agreeing with $(a_{37}(f_0)-2)/9=(11-2)/9$.

It follows that
$$
 \mathcal B_{37}(1)=
 \frac{2J_0(1,36)-J_0(12,25)-2J_0(9,28)+J_0(16,21)}{74}.
$$
Expanding prime divisors in these two expressions proves (1). The common subtracted terms involving $[19]$ or $[37]$ cancel by the actual signed class masses. At any sufficiently large study prime, the two ordinary $p$-adic logarithms of the cleared bases in (1) are also linearly independent over $\overline{\mathbf Q}$ by the $p$-adic Baker–Brumer theorem: their prime valuations give multiplicative independence, hence rational independence of their logarithms. The first-digit test still requires the *whole* convolution of norm slots $1,4,\ldots,(p+3)/2$ at that study prime.
