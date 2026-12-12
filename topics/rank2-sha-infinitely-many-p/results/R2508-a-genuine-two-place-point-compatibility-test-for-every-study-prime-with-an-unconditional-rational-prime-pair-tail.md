# R2508 — A genuine two-place point compatibility test for every study prime with an unconditional rational-prime-pair tail

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-genuine-two-place-point-compatibility-test-for-every-study-prime-with-an-unconditional-rational-prime-pair-tail.md)。以下保留全部证明正文。

# A genuine two-place point compatibility test for every study prime with an unconditional rational-prime-pair tail

Keep the two rank-two Gaussian curves $E_i=G_{137},G_{219}$, $K=\mathbf Q(i)$ and $F_0=K\mathbf Q(\sqrt{685},\sqrt{1095})$. Choose an ordered pair of rational auxiliary primes split in $F_0$, with one of the two degree-one $K$-places above each. Densities use independent prime choices up to a common bound and uniform place labels. Equivalently average the four labelled values for every rational prime pair; this gives a canonical observable on actual unlabelled rational pairs. A single orientation at either prime can matter for a two-place comparison.

Fix one original curve and a sufficiently large study prime $p$, split or inert. For a prime ideal $\mathfrak p\mid p$ of $K$ write $k=\mathbf Z[i]/\mathfrak p$, $Q=|k|$ and use the corresponding CM component of the mod-$p$ reductions. At the two selected places take the image of the true point group $E(K)$ in the product of these two residual components. Say there is a compatibility defect in this component if the image is strictly smaller than the product of its two separate projections. Thus at least one pair of individually attainable reduction values cannot be obtained with the same true point.

For every sufficiently large $\mathfrak p$, the exact defect probability is
$$
                             r(Q)=\frac{Q+1}{Q^4}.
$$
For either curve separately these events are independent over all the slots in any finite window, including the two slots over one split rational study prime. The exact density of pairs with *no* defect anywhere above rational primes $p>Y$, for $Y$ beyond the fixed exceptions, is the actual infinite product
$$
                       \prod_{\mathfrak p\mid p,\ p>Y}(1-r(N\mathfrak p)).
$$
The density of at least one such tail defect is asymptotic to $1/(2Y^2\log Y)$ as $Y\to\infty$. Ordinary study primes are included without requiring that both of their torsion coordinates be rational at either auxiliary prime. This is a residual point-compatibility statement, allowing the individual point subgroup to meet deeper powers of the maximal ideal.

## The two true point rows

Choose two rational generators modulo the fixed saturation index. By Gaussian conjugation and the action of $[i]$ their $\mathbf Z[i]$-span gives $E(K)$ modulo $p$, as shown in [R2500](../notes/2026-12-12-one-place-gaussian-point-realization-and-the-necessary-reduction-index-and-height-of-any-common-obstruction.md). The local residual $\mathfrak p$-component is nonzero exactly when its CM Frobenius $\alpha$ is $1$ in $k^\times$, an event of probability $1/(Q-1)$. In that case the local target is one-dimensional over $k$ and the images of the two rational generators form a uniform row vector in $k^2$ in a choice of target basis. The joint residual translation theorem in [R2480](../notes/2026-12-12-one-fixed-rank-one-point-tests-both-original-gaussian-curves-at-every-study-prime-in-a-finite-set-with-summable-error.md) gives independence between vector coordinates on the rational sources and between distinct slots. The fixed split phase makes the two original curves' linear actions agree with $G_5$; this paragraph treats one curve at a time.

If one local target is zero or either row vanishes, the joint image equals the product of its projections. Otherwise the joint map is given by the two nonzero rows. The separate images are each $k$, and the joint image is a proper line precisely when the two rows are proportional. Conditional on both places being active, there are $(Q^2-1)(Q-1)$ such ordered row pairs out of $Q^4$. Multiplying by $(Q-1)^{-2}$ proves the stated factor. The line and proportionality are independent of the choices of target bases.

Now take any residual first Selmer subspace defined over $\mathbf Q$ containing the rational points, of quotient dimension $h_p$ over $\mathbf F_p$. It can be the image of any finite higher Selmer group or of the compact usual Selmer group. Conditional on the compatibility defect, every value in this slot of every such class is locally represented at each place separately. The probability that each class can also be represented on that slot by one true point at both places is exactly
$$
                                    Q^{-h_p}.
$$
Indeed each additional class gives an independent uniform pair of $k$-values, and it has probability $1/Q$ of lying in the fixed line. At an ordinary prime these are tests in the indicated integral CM projection; at an inert prime it is the whole residual group. The joint pattern of residual defects invisible to this Selmer subspace thus has independent factors $r(Q)Q^{-h_p}$ across the slots of one curve. In particular its absence in the whole tail has the infinite product with these factors subtracted from one.

## An unconditional tail for common group-order divisors

For this passage to actual prime-pair densities it is enough to prove a uniform tail independent of every Kummer extension. A defect, visible or invisible, requires $p$ to divide both residue group orders. On the fixed family they agree with those of $G_5$ at the respective primes. For a rational auxiliary prime $\ell$ in that family there is a Gaussian prime $\pi_\ell$ of norm $\ell$ with
$$
                    \#G_5(\mathbf F_\ell)=N(\pi_\ell-1).
$$
This is the CM Frobenius norm formula. If a rational study prime divides that order, at least one Gaussian prime divisor $\mathfrak p\mid p$ divides $\pi_\ell-1$. Set $q=N\mathfrak p$, equal to $p$ or $p^2$. To upper-bound the number of such $\ell\le X$ we may count *all* Gaussian primes of norm at most $X$ congruent to one modulo either ideal above $p$, ignoring the original auxiliary conditions and allowing all choices of associates.

When $p\le(\log X)^4$, the Gaussian Brun–Titchmarsh bound for the fixed field gives an upper bound $O(X/(p\log X))$ for this count, also for inert $p$ using the stronger norm $p^2$. For instance use [Pollack, Lemma 2.5, deduced from Hinz–Lodemann, Theorem 4](https://www.pollack-math.net/titchmarsh-final.pdf). For all larger $p$, elements of the coset $1+\mathfrak p$ in the disk of radius $\sqrt X$ number $O(X/q+\sqrt{X/q}+1)$ by counting on the rotated square lattice of spacing $\sqrt q$. The same upper bound with $q$ replaced by $p$ works for either type of study prime. Hasse gives $p\le4X$ whenever the local order is divisible by $p$.

For ordered prime pairs the number with $p$ dividing both orders is bounded by the square of the respective one-place bounds, with an absolute factor to allow both ideals. The use of a square does not require that the same ideal over $p$ divide the two Frobenius differences. For $Z<p\le(\log X)^4$ the total normalized by $(X/\log X)^2$ is $O(\sum_{p>Z}p^{-2})$. For the larger primes the unnormalized sum is at most a constant times
$$
       X^2\sum_{p>(\log X)^4}p^{-2}
            +X\sum_{p\le4X}p^{-1}+\pi(4X)
            =o((X/\log X)^2).
$$
This proves that the limiting upper relative density of a common divisor $p>Z$ tends to zero with $Z$, also after restricting each auxiliary prime to the fixed positive-density family and counting the place labels. Repeated auxiliary primes have zero limiting density. Truncation of every stated product is now justified. For the tail asymptotic use the prime number theorem in progressions: the two slots of each split prime contribute $2p^{-3}(1+O(1/p))$, and the inert terms are $O(p^{-6})$.

## A fixed-family horizontal criterion

For a finite window, weight the invisible compatibility defect at a single chosen slot per rational $p$ by $1/r(Q)$. Its expected contribution is $Q^{-h_p}$. If the compact subspace is used then $h_p=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. At the original curves every positive $h_p$ is at least two, so the discrepancy between the sum of these expectations and the number of true finite usual primaries is at most $\sum_{p\ {\rm in\ window}}p^{-2}$. This covers both splitting types and arbitrarily sparse success sets. In any finite window the compact expectation is also the supremum over finite common descent depths, since the finite lift images decrease and eventually attain the compact dimension. Thus all statements may be expressed using true finite descents, on a single fixed prime-pair family with a uniform large-prime tail. The proof does not give unboundedness of the weighted expectations.
