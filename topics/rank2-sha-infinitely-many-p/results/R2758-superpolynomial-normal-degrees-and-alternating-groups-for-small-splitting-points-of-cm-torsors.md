# R2758 — Superpolynomial normal degrees and alternating groups for small splitting points of CM torsors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-superpolynomial-normal-degrees-and-alternating-groups-for-small-splitting-points-of-cm-torsors.md)。以下保留全部证明正文。

# Superpolynomial normal degrees and alternating groups for small splitting points of CM torsors

Fix a CM elliptic curve $E/K$ with its endomorphisms defined over $K$ and everywhere good reduction. A single finite extension achieves both conditions for any fixed CM elliptic curve over a number field. Consider primes $p$ inert in the CM field outside the fixed exceptional set of R2754. Let $X/K$ be an everywhere locally soluble torsor of exact period $n=p^m$, $m\ge1$. In any prescribed degree-$n$ line bundle choose a degree-$n$ point $R$ satisfying the pair-height bound (1) of R2750. Write $M$ for the normal closure of $K(R)/K$.

**Theorem.** For every fixed $a>0$, uniformly over all these torsors, linear systems and choices of $R$ satisfying the bound, one has for all sufficiently large $n$
$$
[MK^{\rm ab}:K^{\rm ab}]>n^a. \tag{1}
$$
The threshold depends only on $E,K,a$. This holds also for $m\to\infty$ at a single admissible $p$.

For $m=1$, outside a set of rational primes of relative density zero among the inert primes, the group of $M/K$ is $A_p$ or $S_p$ in its natural degree-$p$ action. In particular the degree of the small point stays $p$ over the maximal solvable extension of $K$. Over that extension the normal closures obtained at any collection of distinct such primes are jointly linearly disjoint with groups $A_p$. These are statements about the chosen small points; they impose no restriction on larger-height splitting points unless the same height hypothesis is available.

## Many independent small differences in any prime-power orbit

Let $\Omega=\{R_1,\ldots,R_n\}$ be the set of conjugates, and let $G=\operatorname{Gal}(M/K)$, acting faithfully and transitively on $\Omega$. By R2754, $R_i-R_j$ is non-torsion for every $i\ne j$. By R2750 and transitivity, each row satisfies
$$
\sum_{j=1}^n\hat h(R_i-R_j)\le\tfrac12\log n+C_{E,K}.
$$
Take a positive $B_n=O_{E,K}(\log(2n))$ which bounds the right side. Join $i$ to $j$ when $i\ne j$ and $\hat h(R_i-R_j)\le4 B_n/(n-1)$. For each vertex at most $(n-1)/4$ other vertices fail this inequality. Thus the graph is connected for $n\ge3$, since each vertex has degree at least $3(n-1)/4$.

Let $k_0=\operatorname{End}^0(E)$ and let $W$ be the $k_0$-span of all the differences in $E(M)\otimes\mathbf Q$. Differences indexed by edges already span $W$, by addition along paths. The action of $G$ on $W$ is $k_0$-linear and faithful. Indeed an element acting trivially has $R_{gi}-R_i$ constant modulo torsion for all $i$. Their sum is zero because $g$ permutes the orbit. Hence the constant is zero modulo torsion and R2754 forces $gi=i$ for every $i$.

For $r=\dim_{k_0}W$ we obtain
$$
n\le |G|<3^{4r^2}. \tag{2}
$$
To see this, on the underlying $2r$-dimensional rational representation take the sum of the translates of any full integral lattice. The finite group preserving this lattice injects modulo $3$ into $\mathrm{GL}_{2r}(\mathbf F_3)$. The congruence kernel has no nontrivial torsion: for a matrix $I+3^b U$ with $b\ge1$ and $U\not\equiv0\bmod 3$, taking a power prime to $3$ leaves its depth $b$ unchanged, and cubing raises its depth by exactly one. This proves (2). In particular, for every fixed $t$, sufficiently large orbits have $t$ differences $Q_1,\ldots,Q_t$ independent over $k_0$ and all satisfying
$$
\hat h(Q_j)\le4B_n/(n-1). \tag{3}
$$

## A relative height lower bound on a fixed power of the curve

Use the CM relative Lehmer theorem of Carrizosa on the fixed power $A=E^t$ with the fourth power $\mathcal L$ of the symmetric product polarization. The theorem applies over $K^{\rm ab}$, as specified immediately following Theorem 0.2 of her 2008 announcement and proved in the 2009 paper. Independence of the $Q_j$ over $k_0$ ensures that $Q=(Q_1,\ldots,Q_t)$ lies in no torsion translate of a proper abelian subvariety of $E^t$: such a translate would yield a nonzero endomorphism row taking $Q$ to torsion. The product height is $4\sum_j\hat h(Q_j)$.

For every fixed $\delta>0$, the cited theorem yields
$$
\hat h_{\mathcal L}(Q)\ge c_{E,K,t,\delta}\,
[K^{\rm ab}(Q):K^{\rm ab}]^{-1/t-\delta}. \tag{4}
$$
Indeed the zero-dimensional orbit of $Q$ over $K^{\rm ab}$ is a competitor for the obstruction index, of codimension $t$ and degree $[K^{\rm ab}(Q):K^{\rm ab}]$. The logarithmic factor in Carrizosa's theorem is absorbed into the fixed loss $\delta$. Since $K^{\rm ab}(Q)\subseteq MK^{\rm ab}$, (3) and (4) give a lower bound for the left side of (1) of order at least
$$
\left(\frac{n}{\log(2n)}\right)^{1/(1/t+\delta)}.
$$
For a prescribed $a$, choose an integer $t>a$ and then a positive $\delta$ with $1/(1/t+\delta)>a$. Dimension, polarization and $\delta$ have thus been fixed before varying $n$. This proves (1).

## The prime-degree groups and their simultaneous behavior

Take $n=p$. The classification of transitive permutation groups of prime degree, as given in §1 of Jones–Zvonkin, leaves the following possibilities, apart from finitely many exceptional degrees:
- a subgroup of the affine group of a line over $\mathbf F_p$;
- $A_p$ or $S_p$;
- a projective group of natural degree $p=(q^d-1)/(q-1)$ with a prime power $q$ and $d\ge2$.

The affine case has order at most $p(p-1)$, which (1) excludes for every sufficiently large admissible $p$. Of the projective possibilities with $p\le x$, those with $d\ge3$ number $O(\sqrt x\log(2x))$: one has $q^{d-1}\le x$ and $d\le1+\log_2 x$. For $d=2$ and $p$ odd, $q=p-1$ is an even prime power, so there are only $O(\log(2x))$ choices. The prime number theorem for the two splitting types in the fixed imaginary quadratic field shows the claimed relative density zero. All assertions hold whenever the torsor exists at the prime in question.

Write $K^{\rm sol}$ for the compositum of finite solvable Galois extensions of $K$. In the remaining cases the normal subgroup $\operatorname{Gal}(MK^{\rm sol}/K^{\rm sol})$ equals $A_p$: it must contain the perfect group $A_p$, and the sign subfield, if present, is solvable. This group is transitive, so the small point still has degree $p$. Distinct $A_p$ are nonisomorphic nonabelian simple groups for these large primes. Induction proves joint linear disjointness over $K^{\rm sol}$, since a product of the already occurring simple factors has no quotient isomorphic to the next one.

In these same cases all ordered pairs $i\ne j$ lie in a single $G$-orbit. Thus every difference has the identical height, necessarily positive and at most $(\tfrac12\log p+C_{E,K})/(p-1)$. In fact the point differences span a copy of the standard $(p-1)$-dimensional $k_0$ representation. The difference map from the augmentation subspace of $k_0^\Omega$ is nonzero by R2754. The subspace is absolutely irreducible for a doubly transitive group in characteristic zero, since the permutation character has self inner product two. This gives the assertion and, for example, identifies the stabilizer of an ordered difference as the stabilizer of its ordered pair even after passing modulo torsion.

The original minimal-degree Hriljac point can have small absolute height and a small field discriminant while its normal closure has the growth (1). The resulting large alternating quotients alone impose no upper bound on the original usual Selmer corank.

## Sources

- [R2750, Hriljac sections and the canonical heights of all their conjugate differences](../notes/2026-12-12-hriljac-sections-of-small-canonical-height-and-the-local-splitting-of-their-minimal-degree-fields.md).
- [R2754, exclusion of every nontrivial torsion difference in the minimum degree](../notes/2026-12-12-the-square-degree-of-torsion-difference-orbits-and-relative-lehmer-bounds-for-minimal-splitting-points.md).
- M. Carrizosa, [*Problème de Lehmer et variétés abéliennes CM*](https://www.numdam.org/item/CRMATH_2008__346_23-24_1219_0/), Theorem 0.2; [*Petits points et multiplication complexe*](https://doi.org/10.1093/imrn/rnp042), IMRN **2009**, 3016–3097.
- G. A. Jones and A. K. Zvonkin, [*Groups of prime degree and the Bateman–Horn conjecture*](https://arxiv.org/abs/2106.00346), §1; R. M. Guralnick, [*Subgroups of prime power index in a simple group*](https://doi.org/10.1016/0021-8693(83)90190-4), Journal of Algebra **81** (1983), 304–311.
