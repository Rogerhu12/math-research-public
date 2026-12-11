# Nearly linear disjoint matchings without any height or denominator restriction

**Proved.** In the [two-matching theorem](R2119-two-disjoint-nearly-square-root-matchings-for-every-original-exceptional-point.md) one can replace **both** lengths by $\lceil p^{1-\epsilon}\rceil$ and require **all** chosen primes $q>p^{1-\epsilon}$ as well as $m>p^{1-\epsilon}$. Here $0<\epsilon<1$ is arbitrary and fixed. All the distinctness conditions, the two separate parities, the local signs, and the assertion for any positive-proportion subfamily remain in force. In particular this applies without a height hypothesis to integral and nonintegral invariants alike.

More precisely, in the two height sums of [the arithmetic identities](R2119-the-two-separate-arithmetic-height-identities-on-the-original-graph-surfaces.md), any prescribed sets of $O(p^{1-\epsilon})$ primes and $O(p^{1-\epsilon})$ primitive norms can be removed at once with $o(H)$ loss per slope outside $o(p)$ slopes. The estimates on the number of exceptional slopes are uniform in the removed sets. The improvement comes from bounding the **total depths** on each of the two kinds of removed sets, in place of discarding every slope they touch.

## 1. Capacity of a single primitive norm

Use $H=h(J)$ and let $\mathcal A$ be all the slopes satisfying the two simultaneous archimedean bounds in [the complex estimate](R2119-simultaneous-archimedean-bounds-for-the-two-separating-products-at-every-height.md). Its complement has size $o(p)$. By the height identities and nonnegativity, for each $\alpha\in\mathcal A$,
$$
                  \sum_q t_{\alpha,q}\log q\ll H,                    \tag{1}
$$
using the sum of the two dyadic quantities up to a bounded error. Here and below $p\ll H$ for sufficiently large $p$ as in the complex estimate. For every fixed $\nu>0$ and **every** primitive norm $m$,
$$
            \sum_{\alpha\in\mathcal A}
                 \ \sum_{q:\,m_{\alpha,q}=m}t_{\alpha,q}\log q
                              \ll_\nu p^\nu H .                       \tag{2}
$$

To see this, first take $m\le c_0 p^2$ with $c_0=2^{-16}201^{-20}$. The estimate on the supremal depth in (1) of [the truncated projector theorem](R2119-extracting-primitive-lifts-from-deep-polarized-splittings-over-truncated-valuation-rings.md) applies unchanged:
$$
                  \sum_q s_{q,m}\log q
                        \ll (1+\log p)\frac{\sqrt m}{p}(H+\log p).
$$
Indeed the proof of that particular estimate needs only the rectangular range for $m$ and $q^{20}m$ at $q\le201$. These are at most $p^2/2^{16}$ by the choice of $c_0$. It takes a supremum at each prime, without needing uniqueness of the integral line. The restriction $2\sqrt m<p$ used later for a line count in that proof would also hold here.

For *any* $m<p^2$ the total number of slopes using it anywhere is at most $O_\eta(p m^{-1/2+\eta})$ by (2) of the two-matching theorem, which counts the signed ternary representations without reference to a prime. Multiply this by the last display for $m\le c_0p^2$. For larger $m$ the count itself is $O_\eta(p^{2\eta})$, so use (1) for each slope. Taking $\eta=\nu/4$ absorbs the logarithm and proves (2) throughout. There are no norms $m\ge p^2$.

## 2. Capacity of a single rational prime

At every fixed prime $q$ we likewise have
$$
                 \sum_{\alpha\in\mathcal A} t_{\alpha,q}\log q
                                   \ll_\nu p^\nu H .                  \tag{3}
$$
The terms of size at most $4\log p+\log4$ total $O(p\log p)$ since there are $p+1$ slopes. All terms of larger size at this prime have just one primitive norm, by the commutator assertion of the truncated projector theorem. They therefore satisfy (2) together. This gives (3), including at $2,3,p$. In particular the dyadic parts of the two height identities can be deleted for the price of (3) and $O(p)$ in total.

## 3. Uniform deletions and selection

Take $\nu=\epsilon/2$. By (2)–(3) the total loss over $\mathcal A$ from either prescribed set, or both, is $O_\epsilon(p^{1-\epsilon/2}H)$, allowing the fixed cardinality constants. Thus at most $O_\epsilon(p^{1-\epsilon/4})$ slopes in $\mathcal A$ lose more than $p^{-\epsilon/4}H$ up to a fixed factor. The two remaining height sums still have asymptotics $H/3$ and $H/2$ off $o(p)$ slopes.

Initially remove $2,3,p$, all primes at most $p^{1-\epsilon}$ and all norms at most $p^{1-\epsilon}$. Add every used prime and norm to its respective forbidden set after each choice. Their cardinalities stay $O(p^{1-\epsilon})$ through the two lists. At every step the unused fourfold labels still number at least $cp-o(p)$ in the specified family, so some unused label has positive remaining height for the desired parity. Choose one incidence there. The last section of the two-matching theorem associates an optimal CM order and a characteristic-zero graph to each choice, with the primitive norm determined by the discriminant. Hence no discriminant repeats even between the two lists. This proves all the assertions.
