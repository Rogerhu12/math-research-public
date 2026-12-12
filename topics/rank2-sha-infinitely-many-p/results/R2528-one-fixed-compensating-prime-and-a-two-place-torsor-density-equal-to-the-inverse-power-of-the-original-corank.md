# R2528 — One fixed compensating prime and a two-place torsor density equal to the inverse power of the original corank

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-compensating-prime-and-a-two-place-torsor-density-equal-to-the-inverse-power-of-the-original-corank.md)。以下保留全部证明正文。

# One fixed compensating prime and a two-place torsor density equal to the inverse power of the original corank

Use the two rank-two curves $E_1=G_{137}$, $E_2=G_{219}$, with $K=\mathbf Q(i)$, and any finite nonempty study window $\mathcal P$ outside the fixed exceptions. There is one good rational prime $a$, independent of all unknown Selmer ranks, such that for both curves and all $p\in\mathcal P$ the finite group $E_i(\mathbf F_a)[p^\infty]$ is $(\mathbf Z/p)^2$ and the two rational point generators map onto it. Fix any such prime.

For $p\in\mathcal P$ take moving rational primes $\ell\ne a,p$ with $\ell\equiv3\bmod4$ and $\ell\equiv-1\bmod p$. The group $H^1(\mathbf Q_\ell,E_i)[p]$ is one-dimensional over $\mathbf F_p$. Call $\ell$ successful for this curve if some rational $E_i$-torsor, locally soluble away from $a,\ell$, has local order exactly $p$ at $\ell$. Its global period may be any $p$-power. The relative natural density of successful primes in this simple arithmetic progression is **exactly**
$$
                               p^{-\delta_{i,p}},\qquad
        \delta_{i,p}=\operatorname{corank}_{\mathbf Z_p}
                                \Sha(E_i/\mathbf Q)[p^\infty].
$$
If the usual primary is finite, every such good $\ell$ succeeds. Otherwise parity gives density at most $p^{-2}$. In particular density exceeding $1/p$ is sufficient and necessary for the original finiteness. Only two rational places are allowed to lack local points, and the first place is identical for the whole finite window.

One can additionally require both places to have local order exactly $p$, after restricting the progression to primes where the old rational points have nonzero reduction modulo $p$ at $\ell$. This last restriction has relative density $1-p^{-2}$ for either specified curve and does not change its success proportion. For each chosen nonzero local value at $\ell$, the required value at $a$ is uniquely determined by the two rational point pairings.

## Choice of the fixed prime

Split $a$ in $F_0=K\mathbf Q(\sqrt{685},\sqrt{1095})$ and impose CM linear Frobenius $1+p$ modulo $p^2$ on every $G_5[p^2]$ simultaneously. This is possible by the open CM image after deleting the fixed exceptions; the two original quadratic twists then have the same linear action. The group $E_i(\mathbf F_a)[p^\infty]$ has exponent $p$ and rank two by the elementary divisors of Frobenius minus one. The simultaneous first-layer Kummer evaluations of the two rational generators of each original can be prescribed to be a basis independently. Indeed the central $-1$ at each study prime gives injective restriction even to the common *second*-division field, while the two independent twist characters separate the originals. The rational residual two-dimensional representation gives the full matrix algebra. The integral and finite-field versions of this argument are in [R2476](../notes/2026-12-12-the-exact-independent-distribution-of-original-period-realization-by-whole-quadratic-point-groups.md) and [R2480](../notes/2026-12-12-one-fixed-rank-one-point-tests-both-original-gaussian-curves-at-every-study-prime-in-a-finite-set-with-summable-error.md). Chebotarev produces a positive-density set of choices for $a$. Only linear torsion and true rational points are used in this step.

## The dual condition after allowing the compensation

Fix one of the curves and write $S$ for its original compact usual Selmer module, a free $\mathbf Z_p$-module of rank $2+\delta$. Its completed rational points form a saturated rank-two submodule. Since the target at $a$ is killed by $p$ and the rational points map onto it, evaluation on $S/pS$ at $a$ is onto with kernel of dimension $\delta$, disjoint from the residual rational point subspace. Write this kernel as $T$. The image modulo $p$ of the **integral** kernel of evaluation at $a$ is exactly $T$ since evaluation factors through $S/pS$. As usual $S/pS$ embeds in the residual Selmer group: the local compact Kummer condition is saturated, as recalled in R2480.

For $y_\ell\in H^1(\mathbf Q_\ell,E)[p]$, finite Poitou–Tate and stabilization of the finite Selmer images say that a global $p$-primary torsor with local values $y_a,y_\ell$ and zero elsewhere exists precisely if the sum of the two local Tate pairings annihilates $S$. This is the two-place version of [R2344](../notes/2026-12-12-unbounded-global-period-removes-every-finite-selmer-error-from-the-one-place-torsor-density.md). In detail $y_a$ is automatically killed by $p$, by the choice of $a$ and local duality, and the two local values only test the residual Selmer image from each higher global level. These images stabilize at $S/pS$. A single finite global exponent $p^{1+c_p}$ suffices for all moving $\ell$ at this prime $p$, taking $p^{c_p}$ to kill the finite quotient of the primary by its divisible subgroup. For a finite window the product of the individual prime-power bounds is a composite period bound.

By perfect local duality at $a$, some $y_a$ exists to compensate the functional from $y_\ell$ if and only if that functional vanishes on $T$. Its value is then unique: prescribe its pairings with the two local rational point images to be the negatives of the respective pairings at $\ell$. Since Frobenius at the moving $\ell$ has trace zero and determinant $-1$ mod $p$, the ordinary local residual quotient has dimension one. Thus some, equivalently every, nonzero $y_\ell$ is attainable precisely when the reduction of the whole $T$ at $\ell$ is zero. If at least one rational point image there is nonzero, then $y_a$ is nonzero, and both prescribed local values have order $p$.

## Exact frequency and a composite moving period

At an inert moving $\ell$ with $\ell\equiv-1\bmod p$, the full translation dual of $T$ varies uniformly in its one-dimensional unramified target, conditional even on a fixed linear Frobenius lift class. Coboundaries vanish on passing to the cokernel of Frobenius minus one. These are precisely the unramified evaluations used in [R2488](../notes/2026-12-12-all-finite-selmer-depths-on-a-fixed-density-half-family-of-inert-primes-and-the-sharp-three-place-coverage-threshold.md). The probability of zero on every member of $T$ is $p^{-\delta}$. The old rational point subspace is complementary to $T$, yielding the independent nonzero-old-point probability and the everywhere assertion when $\delta=0$.

The same proof is simultaneous in $\mathcal P$ and in the two original curves. In the progression $\ell\equiv3\bmod4$, $\ell\equiv-1\bmod\prod_{p\in\mathcal P}p$, the marks for the individual curve-prime pairs have the independent translation laws above after conditioning on the linear data, and those laws do not depend on these data. For a fixed curve the density of a **single actual torsor** with local period exactly $\prod_{p\in\mathcal P}p$ at $\ell$ and locally soluble away from $a,\ell$ is
$$
                             \prod_{p\in\mathcal P}p^{-\delta_{i,p}}.
$$
When all marked directions exist, sum the individual primary torsors. Conversely their primary components are individually admissible. For the choice of at least one curve at each study prime, the product factors become $p^{-\delta_{1,p}}+p^{-\delta_{2,p}}-p^{-\delta_{1,p}-\delta_{2,p}}$.

Clark and Sharif's two-place constructions impose very different point data: in their Section 3.4, conditions (SC2') and (SC5') force old points to be locally divisible and both support primes to split in the full division field. They supply no lower proportion on the present progression with an old-point basis at the fixed compensating place. See [Clark and Sharif, Sections 3.4–3.6](https://public.csusm.edu/ssharif/Research/ClarkSharif2009.pdf). Producing sufficiently many two-place torsors with this fixed compensating prime for infinitely many study primes remains the global input.
