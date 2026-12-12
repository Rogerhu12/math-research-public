# R2500 — One-place Gaussian point realization and the necessary reduction index and height of any common obstruction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-place-gaussian-point-realization-and-the-necessary-reduction-index-and-height-of-any-common-obstruction.md)。以下保留全部证明正文。

# One-place Gaussian point realization and the necessary reduction index and height of any common obstruction

Let $E=G_a:y^2=x^3-a^2x$ be one of the originals with $a=137,219$, let $K=\mathbf Q(i)$, and let $\ell$ be a good rational prime split in $K$. At one place above $\ell$ put
$$
                     H_\ell=\operatorname{red}_\ell E(K)\subseteq E(\mathbf F_\ell).
$$
The subgroup of the rational residue group is the same for the two choices of place: conjugation permutes the set of all $K$-points. Write $t_p=1$ for $p\equiv1\bmod4$ and $t_p=2$ for $p\equiv3\bmod4$.

The prime from [R2496](../notes/2026-12-12-one-height-bounded-rational-prime-classifies-every-original-finite-depth-throughout-any-finite-study-window.md) classifies both curves' entire finite lift flags throughout its finite study window even if the test asks for a point of $E(K)$ matching each residual class at **only one** place above $\ell$. The choice of the place is immaterial. No compatibility of evaluations at the two places is necessary.

Conversely, at *any* good split auxiliary prime, let $\mathcal B$ be any finite set of odd study primes $p\ne\ell$ for which at least one residual local class on the given original curve cannot be represented by $E(K)$ at that single place. Then
$$
       T_{\mathcal B}=\prod_{p\in\mathcal B}p^{t_p}
                 \quad\text{divides}\quad [E(\mathbf F_\ell):H_\ell].
$$
For sufficiently large $\ell$ this forces
$$
                      \ell\gg_E T_{\mathcal B}(\log(2T_{\mathcal B}))^2 .
$$
The required power of each inert prime and the logarithmic factor come from the true point group. This necessity does not assume any marked Frobenius pattern or Selmer parity. It applies in particular to a common obstruction for positive stages of the genuine finite flags. If the two original curves fail at disjoint subsets, the bound applies to each one's subset separately.

## True Gaussian points at one place

The action of $i$ is the actual automorphism $(x,y)\mapsto(-x,iy)$. Complex conjugation $c$ sends $[i]$ to $[-i]$. For any $U\in E(K)$ the point $U+cU$ is rational, and the anti-invariant point $U-cU$ is $[i]Q$ for the rational point $Q=[-i](U-cU)$. Thus
$$
                          2E(K)\subseteq E(\mathbf Q)+[i]E(\mathbf Q).
$$
The rational group has rank two. Its intersection with $[i]E(\mathbf Q)$ consists of points killed by two, so $E(K)$ has rank four. For every odd $p$ a basis of the rational point group modulo torsion and its two $[i]$ multiples generate $E(K)/p$ outside the finitely many torsion or basis indices. At a split auxiliary place the endomorphisms in $\mathbf Z[i]$ are defined on the reduced curve over $\mathbf F_\ell$. Thus $H_\ell$ is a $\mathbf Z[i]$-submodule.

At a positive stage of the flag R2496 takes a class whose evaluation in the selected CM coefficient is nonzero at $\ell$, while the two rational point generators have zero evaluation in that coefficient. The coefficient projection is $\mathbf Z[i]$-linear over $K$, both for an ordinary selected coordinate and for the whole inert coefficient. Its kernel therefore contains the reductions of the two $[i]$ multiples as well. The selected class cannot be represented by $E(K)$ even at this one place. At a zero stage the entire flag consists of rational point classes. This establishes the strengthened detection statement.

For use at arbitrary split places, failure for a local class modulo $p$ means that
$$
             (E(\mathbf F_\ell)/H_\ell)/p(E(\mathbf F_\ell)/H_\ell)
$$
is nonzero. This is a module over $\mathbf Z[i]/p$. In the inert case that ring is $\mathbf F_{p^2}$, so any nonzero module has at least $p^2$ elements. In the split case at least $p$ are required. Lagrange's theorem and the distinct rational primes give the claimed index divisibility. The same argument works if the local class is specified at a larger finite depth: a nonzero $p$-primary quotient of the residue group modulo $H_\ell$ has nonzero quotient modulo $p$, even when an individual higher-depth class reduces to zero.

## Uniform lower growth of the true point group after reduction

We give the point-height argument over a general fixed number field $L$ in a form that keeps the quantifiers on auxiliary primes explicit. Let $P_1,\ldots,P_r$ be independent points on a fixed elliptic curve over $L$, with a fixed integral Weierstrass model outside finitely many primes. At every remaining degree-one prime $v$ with norm $\ell$ the size $s$ of the reduction of their joint subgroup satisfies
$$
                          s\gg_{L,E,P_1,\ldots,P_r}(\log\ell)^{r/2}.
$$
Indeed choose the least nonnegative $b$ with $(b+1)^r>s$. Two coefficient vectors in $\{0,\ldots,b\}^r$ have the same reduction. Their difference gives a nonzero global point $U=\sum a_jP_j$ reducing to the origin, with $\max|a_j|\le b\le s^{1/r}$. Its abscissa has negative $v$-valuation. The local contribution of this place to its absolute logarithmic height is at least $(\log\ell)/[L:\mathbf Q]$. On a fixed curve $h(x(U))\le2\widehat h(U)+O_E(1)$, and the triangle inequality for the canonical-height norm gives $\widehat h(U)\le C_P b^2$. Rearranging proves the bound, after absorbing the finitely many small norms. This is a pointwise statement, independent of the density of unusual reduction orders.

Apply it to a rank-four subgroup of $E(K)$ above each split $\ell$. It gives $|H_\ell|\gg_E(\log\ell)^2$. Combining this with the required index yields $T_{\mathcal B}(\log\ell)^2\ll_E |E(\mathbf F_\ell)|\le(\sqrt\ell+1)^2$. Also $T_{\mathcal B}\le(\sqrt\ell+1)^2$. Substitution of this latter inequality into the logarithmic factor gives the asserted lower bound in terms of $T_{\mathcal B}$.

There is a further bound in the *particular phase* of R2496. Over the fixed field $F_0=K D_1 D_2$, both original curves identify with $G_5$. Transport their two rational point bases to $G_5(F_0)$ and include their $[i]$ multiples. The resulting eight points are independent: within each original there are four independent points by the conjugation argument, and the two systems have distinct characters of $\operatorname{Gal}(F_0/K)$. The prime in R2496 splits in $F_0$. In its selected ordinary coordinate or its entire inert coefficient all eight evaluations vanish, using the common coordinate choice on the twists. The same index argument, now for this single combined subgroup of $G_5(\mathbf F_\ell)$, forces $\ell\gg T(\log(2T))^4$ in that prescribed phase, where $T=\prod_{p\in\mathcal P}p^{t_p}$. This last bound uses the shared coordinate on the two curves. In a general one-place obstruction the two ordinary missing coordinates could differ. None of these lower estimates counts how many study primes have a nonzero compact original quotient.
