# Uniform density-one lower bound for the subgroup of all original local norm values

**Theorem (proved).** For all but $O(B^3/\log X)$ primes in $(X,2X]$, every supersingular elliptic curve over $\mathbf F_p$ has joint orbit-product order exceeding $B\ge1$ at level thirteen, for $X$ sufficiently large. Use the functions and line products of [the squared logarithm theorem](R2119-squared-logarithmic-norm-order-at-the-single-original-level-thirteen.md). The proof also works at any fixed auxiliary prime $r\ge13$ with constants depending on $r$.

## Integer obstruction for each order

For each possible partition of the fourteen lines into Frobenius orbits of sizes one and two, use the labeled functions $U_i$ on the fixed full curve over $k=\mathbf Q(\mu_{13})$ as in [the relation lattice proof](R2119-logarithmic-norm-order-on-the-thirteen-new-negative-free-part.md). The function $U_1$ has a zero or pole at every cusp, since the individual orders are proportional to $13,-1,\ldots,-1$ with just one positive order. Fix $m\ge1$. The noncuspidal solutions of $U_1(P)^m=1$ in characteristic zero make up finitely many Galois orbits over $k$, with
$$
        \sum_{P\ {\rm representatives}} [k(P):\mathbf Q]\ll m .
$$
Moreover $h(j(P))$ and all $h(U_i(P))$ are bounded absolutely by fixed-function height comparison since $h(U_1(P))=0$. For each representative choose $i$ such that $U_i(P)^m\ne1$. Such an $i$ exists by the canonical complex bound in [the level thirteen proof](R2119-a-growing-integral-eisenstein-quotient-on-the-level-thirteen-free-standard-part.md).

Put into $D_m$ the absolute norms of the numerator ideals of all the chosen nonzero $U_i(P)^m-1$ over their fields $k(P)$, taking the product over the finitely many partitions as well. Then
$$
      \log D_m\le\sum [k(P):\mathbf Q]\big(mh(U_i(P))+\log2\big)
                 \ll m^2 .
$$

## Divisibility and counting

For any sufficiently large prime $p$ admitting even one supersingular witness of joint order dividing $m$, choose a labeling and the corresponding partition. The special point lifts to a characteristic-zero point with $U_1^m=1$ by the finite flat lifting argument in [the single-level theorem](R2119-any-one-fixed-full-auxiliary-level-detects-growing-original-norm-order.md), lifting the root of unity first. Equivalently the equation $U_1^m-1$ is nonzero on the geometric special fiber as a function and the divisor through the witness is horizontal. Thus $p\mid D_m$. Indeed every $U_i^m-1$ vanishes at that reduction, in particular the one chosen for its orbit. All functions are defined over $k$, so taking a conjugate representative only changes the prime above $p$.

The number of primes in $(X,2X]$ with some joint order at most $B$ is therefore at most
$$
            (\log X)^{-1}\sum_{m\le B}\log D_m\ll B^3/\log X .
$$
Taking $B=X^{1/3}/\log X$ and summing over dyadic intervals proves the claimed density assertion by the prime number theorem. For every actual exceptional curve at such a level $p$, [the local descent](R2119-logarithmic-norm-order-on-the-thirteen-new-negative-free-part.md) and [the thirteen-new theorem](R2119-growing-norm-order-on-the-actual-thirteen-new-negative-free-part.md) transfer this lower bound up to an absolute factor to the modulus on the genuine global free part. In particular the prime count where even one actual exceptional input has this modulus at most $B$ is $O(B^3/\log X)$, by applying the first claim with a constant multiple of $B$. Thus on a density-one set the product of required prime powers is at least $p^{1/3-o(1)}$. No claim about the existence of actual exceptional inputs at any of these primes is made.
