# R2778 — Small symmetric splitting points on every odd elliptic Selmer covering, including multiplicative reduction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-small-symmetric-splitting-points-on-every-odd-elliptic-selmer-covering-including-multiplicative-reduction.md)。以下保留全部证明正文。

# Small symmetric splitting points on every odd elliptic Selmer covering, including multiplicative reduction

Fix any elliptic curve $E/\mathbf Q$. For each sufficiently large odd integer $n$, let $\pi:X\to E$ be any locally soluble $n$-Selmer covering. There is a point $R$ of degree exactly $n$ over $\mathbf Q$ such that
$$
\operatorname{Gal}(\mathbf Q(R)^{\rm nor}/\mathbf Q)=S_n,\qquad
\operatorname{Tr}_{\mathbf Q(R)/\mathbf Q}\pi(R)=0,\qquad
\hat h(\pi(R))\ll_E n\log(2n). \tag{1}
$$
Here the normal closure acts naturally on the $n$ conjugates and $\hat h$ is the absolute height for $(0)$. In the full usual period-$n$ case the degree is minimal. More generally one may impose integral section congruences at good primes of total modulus $h$, with bound $O_E(n\log(2nh))$, provided the congruences are compatible with the chosen three Frobenius conditions if $S_n$ is requested. This applies to the fixed curve of conductor $389$, including its place of multiplicative reduction, at all sufficiently large prime levels. No condition on the Galois image of $E[n]$ is required.

The split-CM theorem R2774 made the archimedean oscillation bounded by working with a horizontal CM isogeny. Here the oscillation of an arbitrary cyclic isogeny is summed over **all** places. Its bound in terms of the height of the quotient $j$-invariant works uniformly for all curves. We give the local and global height identities to account explicitly for bad reduction.

## Norms of sections and an exact height identity

Let $L$ be the rational degree-$n$ line bundle associated with the covering, so $\pi(P)=[nP-L]$. The rational Picard class defining $L$ is a line bundle because of local solubility and Brauer reciprocity. Choose a rational effective divisor $D_0$ for $L$ by Riemann–Roch, with section $s_0$. List its geometric members with multiplicity. For a number field $F$ use absolute values extending those of $\mathbf Q$ and weights $d_w=[F_w:\mathbf Q_v]/[F:\mathbf Q]$ at places above $v$. Write $\lambda_w$ for the normalized Néron function for the origin on $E$, with the usual product formula for $\hat h$ and mean zero for the invariant canonical measure. One can take the archimedean and Tate product normalizations; at potentially good places the normalization is the good one after base change. All local calculations may be made geometrically.

For $s=f s_0$ a nonzero section with effective geometric divisor $D'$, set
$$
\log\|s\|_w(T)=\log|f(T)|_w-\sum_{R\in D_0}\lambda_w(T-R)
=\ell_w(s)-\sum_{S\in D'}\lambda_w(T-S). \tag{2}
$$
The second equality for a constant $\ell_w(s)$ follows from the rule for principal divisors in the Néron function. Differences of points in $X$ are taken on $E$. The singularities cancel in the usual way at poles and the norm extends continuously, with value zero at zeros of $s$. This formula gives a common metric for all sections, in particular the triangle inequality for sums. Put $\|s\|_{\sup,w}=\sup_T\|s\|_w(T)$ over the geometric local points, equivalently their analytic space.

Evaluate (2) at one algebraic $T$ avoiding the two supports with $\pi(T)$ torsion, which is possible since this set is infinite. After taking a common splitting field, the global sum of $\log|f(T)|$ is zero. For each $S$ we have $\hat h(T-S)=\hat h(\pi(S))/n^2$. Hence, with
$$
B_0=n^{-2}\sum_{R\in D_0}\hat h(\pi(R)),
$$
we obtain exactly
$$
\sum_w d_w\ell_w(s)=n^{-2}\sum_{S\in D'}\hat h(\pi(S))-B_0. \tag{3}
$$
The sum has the same value over any field of definition of $s$ by Galois invariance of its divisor and the local functions. For arbitrary $s$, $\ell_w(s)$ is the mean of $\log\|s\|_w$, by the normalized translation-invariant measure; in particular $\ell_w(s)\le\log\|s\|_{\sup,w}$.

## The full theta basis and its total local oscillation

Take $F$ to be the compositum of $\mathbf Q(E[n],\pi^{-1}(0))$ and a fixed Galois field for split semistable reduction. It is Galois, with degree $O_E(n^6)$, and unramified outside the fixed set of bad and auxiliary primes and the primes dividing $n$. Indeed at a good place prime to $n$, the local lift comes from a point and the division map extends to a finite étale map on the good model. The different bound for a local extension above $\ell$, applied over $\mathbf Q_\ell$, gives
$$
\log\operatorname{rd}(F)\le
\sum_{\ell\ {\rm ramified}}\log\ell+\sum_{\ell\ {\rm ramified}}v_\ell([F:\mathbf Q])\log\ell
\ll_E\log(2n). \tag{4}
$$
For the second sum it matters that the same degree is used for all primes.

Choose a cyclic subgroup $C\subset E[n]$ of order $n$, and $Z\in\pi^{-1}(0)$. Just as in R2774, the $n$ coset divisors $D_U=Z+U+C$ for $U\in E[n]/C$ determine a basis of lines of sections $s_U$ over $F$. They all belong to $|L|$ because $n$ is odd and the elements of $C$ sum to zero. Their independent characters under the theta group of $C$ follow from the perfect Weil pairing between $C$ and $E[n]/C$. The first sum on the right of (3) is zero for each of these sections.

Set $E'=E/C$ and use the map $X_F\to E'_F$ given by subtracting $Z$ and taking the quotient. The distribution formula gives
$$
\sum_{S\in D_U}\lambda_w(T-S)
=\lambda_{E',w}\big((T-Z)\bmod C-U\bmod C\big). \tag{5}
$$
Both sides are the normalized local potential of the same divisor; their difference is constant by isogeny functoriality, and its mean vanishes because the canonical probability measure pushes forward to the canonical measure. This normalization works on the Tate skeleton as well as at complex and good places.

At a finite good place for $E'$ its normalized local function is nonnegative. At a split multiplicative place the Tate expression is the sum of a nonnegative intersection term and
$\frac12 B_2(r)\log^+|j(E')|_w$, $r\in\mathbf R/\mathbf Z$, where $B_2(r)=r^2-r+1/6$ on $[0,1]$. Hence its lower bound is $-\log^+|j(E')|_w/24$. At a complex place, in a reduced lattice parameter $\tau$, the product expansion of the normalized Green function gives the lower bound $-C(1+\operatorname{Im}\tau)$. For example its Bernoulli term is bounded below by $-(2\pi\operatorname{Im}\tau)/24$; the remaining negative logarithms are bounded below uniformly by bounding each product factor above and summing a convergent geometric series, with the finitely many initial factors bounded individually. The standard $j$-expansion on the reduced fundamental domain gives $\operatorname{Im}\tau\ll1+\log^+|j(E')|$. Isogenous elliptic curves are simultaneously potentially good or potentially multiplicative. We may use the finite-place expressions after local base change, with unchanged normalized absolute values.

It follows from (2), (5) and Pazuki's isogeny inequality for the absolute logarithmic $j$-height that
$$
0\le\sum_w d_w\big(\log\|s_U\|_{\sup,w}-\ell_w(s_U)\big)
\ll 1+h(j(E'))\ll_E\log(2n). \tag{6}
$$
The last inequality is uniform in the cyclic subgroup, even for a non-CM curve. Individual archimedean fibers or multiplicative fibers need not have small oscillation.

## From geometric norms to a rational section with prescribed reductions

At each rational good finite prime, $X$ has a local rational point and the model is smooth proper. Formula (2) for the good local function is the metric of the integral line bundle of the horizontal closure of $D_0$: the origin potential is the usual intersection with the origin, and its value at the generic Gauss point is zero. The supremum of a section is attained at that point. After any finite local extension the supremum norm of an $F$-section at such a place therefore lies in $|F_w^\times|$. The norm ball of radius one is the familiar integral section lattice. At bad primes simply use the balls of radius one for the geometric supremum norms. Together these balls give a full integral lattice in the rational section space.

Here are the scalar estimates in the presence of the bad primes. For each $F$-section $s_U$ write $a_w=\log\|s_U\|_{\sup,w}$. To make $c s_U$ integral at every finite $w\mid\ell$, take $c$ in the fractional ideal with exponents $\lceil e(w/\ell)a_w/\log\ell\rceil$. At all primes of good reduction these exponents were already integers. Thus the logarithm of the fractional ideal norm, divided by $[F:\mathbf Q]$, differs from $\sum_{w\text{ finite}}d_wa_w$ by at most $\sum_{\ell\text{ bad for }E}\log\ell$. Minkowski's theorem applied to this ideal with archimedean radii inversely proportional to $\exp a_w$ gives a nonzero $c$ with finite section norms at most one and
$$
\max_{w\mid\infty}\log\|c s_U\|_{\sup,w}
\le \tfrac12\log\operatorname{rd}(F)+\sum_w d_w a_w+O_E(1)
\le -B_0+O_E(\log(2n)). \tag{7}
$$
This incorporates (3), (4), and (6).

Use the integral $\mathbf Q$-basis $b_j$ of the field (integral elements spanning as a vector space) from R2774, with all conjugates bounded by $C\operatorname{rd}(F)$. All traces $\operatorname{Tr}_{F/\mathbf Q}(b_jc s_U)$ still have finite norms at most one. They span the rational section space by nondegeneracy of the field trace and the independence of the theta basis. Taking $n$ independent traces increases the archimedean bound in (7) by at most $\log[F:\mathbf Q]+\log(C\operatorname{rd}(F))=O_E(\log(2n))$. This gives $n$ rational spanning vectors in the integral lattice with common log supremum bound $-B_0+O_E(\log(2n))$.

Any residue class modulo $h$ in this lattice has a representative with archimedean radius at most $hn$ times that of the spanning vectors, by rounding rational coefficients modulo integer multiples of $h$. If a reduction is prescribed as nonzero, the representative is nonzero. At good places the local section spaces surject onto those on the smooth special fibers by $H^1$ vanishing for the positive degree line bundle. A lattice is the intersection of its local lattices, so Chinese remaindering imposes the specified reductions. For the output section $s$,
$$
\sum_w d_w\ell_w(s)\le -B_0+O_E(\log(2nh)).
$$
Equation (3) now gives $\sum_{S\in D'}\hat h(\pi(S))\ll_E n^2\log(2nh)$.

As in R2774, choose three sufficiently large fixed good primes and prescribe squarefree reductions of types $(n)$, $(1,n-1)$ and $(2,n-2)$. They exist uniformly in the line bundle for large $n$, since the group trace of a degree-exactly-$d$ finite-field point can be prescribed for all sufficiently large $d$. The first two cycles force two-transitivity, and the third has an odd power that is a transposition. The normal closure is $S_n$. All $n$ conjugates therefore have the same absolute image height, giving (1). The trace vanishes because the zero divisor is linearly equivalent to the actual line bundle for $\pi$.

This construction applies also to the trivial torsor. A large symmetric point field and a small image alone therefore do not distinguish a nonzero usual class. The theorem provides a uniform point bound and local control at the fixed non-CM curve as well as in the CM case.

## Sources

- [R2774, the theta-character basis, short integral elements of a number field and the Frobenius congruences](../notes/2026-12-12-a-short-rational-basis-of-cm-covering-sections-and-small-symmetric-splitting-fields-with-prescribed-frobenius.md).
- F. Pazuki, [*Modular invariants and isogenies*](https://arxiv.org/abs/1611.01094), Theorem 1.1.
- J. H. Silverman, *Advanced Topics in the Arithmetic of Elliptic Curves*, Chapter VI, for normalized local heights and their Tate and archimedean product formulas.
- R. de Jong, [*Explicit Arakelov geometry*](https://pub.math.leidenuniv.nl/~jongrsde/publications/thesis.pdf), Chapter 5, for normalized Green functions of isogenous complex elliptic curves; W. Gubler, [*Local and canonical heights of subvarieties*](https://numdam.org/item/ASNSP_2003_5_2_4_711_0/), for functorial canonical local heights.
