# Published average bounds suffice for the fixed progression, with many conductors per study prime

**Proved.** The [large study-prime comparison](2026-12-10-many-rank-one-cartan-quotients-with-distinct-large-study-primes-and-no-short-rational-local-relation.md) with its stated exponents holds with classical published inputs alone. No recent preprint estimate on shifted primes is needed. Moreover there is $\eta=\eta(d)>0$ such that we can keep $\gg_d X/\log X$ of those pairs with
$$
          X^{0.67}<p\le X^{1-\eta}
$$
and, for every retained $p$, at least $X^{\eta/2}$ distinct retained conductors $\ell$. We may do this after any further deletion of $o_d(X/\log X)$ pairs. There are still $\gg_d X^{0.67}/\log X$ different $p$.

## The average estimate with room to spare

Use the fixed residue $-1$. We use the published almost-all-**integer**-moduli upper bounds of Fouvry and Baker–Harman as given in G. Harman, *Prime-Detecting Sieves* (2007), Ch. 8, Table 8.1 and Theorem 8.4; see also S. V. Konyagin, C. Pomerance and I. E. Shparlinski, [*On the Distribution of Pseudopowers*, Canad. J. Math. 62 (2010), 582–594, (3.7) and proof of Lemma 3.3](https://doi.org/10.4153/CJM-2010-020-4). In the average inequality for $k\asymp X^t$,
$$
 \pi(X;k,-1)\le (C(t)+\epsilon) X/(\varphi(k)\log X)
$$
with $O_{\epsilon,A}(X^t/\log^A X)$ exceptions, it suffices on the first five successive intervals starting at $1/2$ to take the following slightly rounded **upper** bounds:
$$
\begin{array}{c|ccccc}
 \text{right endpoint}&.515&.530&.540&.550&.560\\ \hline
 \text{bound}&1.23&1.83&2.26&2.67&2.89 .
\end{array}
$$
Use the nondecreasing bounds up to the indicated right endpoint. From $.56$ to $.6$ discard the nonpositive logarithmic correction on the part up to $4/7$, leaving $14/(12-13t)$; from $.6$ to $.67$ use $8/(3-t)$. Both are convex, so their trapezoidal sums are upper bounds. The entire integral is at most
$$
 .015(1.23+1.83)+.01(2.26+2.67+2.89)
 +.02(2.97+3.34)+.035(3.34+3.44)<.49 .
$$
This check uses neither any fine numerical integration nor the final shifted-prime exponent in those works.

Apply these bounds on dyadic blocks to $k=dp$ as in the large study-prime comparison; use fixed arbitrarily short strips around endpoints and the ordinary Brun–Titchmarsh inequality there if necessary. The fixed multiplier $d$ changes the exponent by $O_d(1/\log X)$. In a block $k\asymp Q$ the exceptions contribute $O_{d,A}(X/\log^{A-1}X)$ including the log weight. The nonexceptional bound uses exactly $\varphi(dp)=\varphi(d)(p-1)$ when $p\nmid d$. Hence the large-modulus contribution up to $X^{.67}$ costs strictly less than $.5X/\varphi(d)$. The prime power, small-modulus, height and analytic-rank arguments of that comparison now apply unchanged.

## Many conductors on each remaining fiber

For $p>X^{1-\eta}$ we need $g=(\ell+1)/p\le2X^\eta$. Take $0<\eta<1/10$. For each even $g$ the upper-bound sieve on $n(gn-1)$, $n\le Y=(X+1)/g$, gives
$$
 \#\{n\le Y:n,gn-1\text{ both prime},\ n>X^{1-\eta}\}
       \ll \frac{Y}{\log^2 Y}\frac{g}{\varphi(g)}
$$
uniformly. To recall the uniformity, sieve by primes $r<Y^{1/20}$ with level $Y^{1/2}$, using the dimension-two upper-bound sieve (e.g. H. Halberstam and H.-E. Richert, *Sieve Methods*, 1974, Chs. 2–5). The number of forbidden residues is two off $g$, one on $g$. The product of local densities is $\ll(g/\varphi(g))/\log^2Y$ by Mertens, since $1-2/r\le(1-1/r)^2$. The dimension upper bound is uniform by comparison with the two-residue sieve at odd primes. Squarefree remainder errors are at most $2^{\omega(m)}$ per modulus, so even fixed divisor-function weights cost $Y^{1/2+o(1)}$. Odd $g$ contributes nothing here.

Here $\sum_{g\le Z}1/\varphi(g)\ll\log(2Z)$ by inserting $g/\varphi(g)=\sum_{a\mid g}\mu^2(a)/\varphi(a)$ and using the convergent Euler product $\sum_a\mu^2(a)/(a\varphi(a))$. Summing the sieve bounds therefore costs $O((\eta+1/\log X)X/\log X)$ with an absolute constant. Choose $\eta$ small enough in terms of the positive starting constant. Among $p\le X^{1-\eta}$, fibers smaller than $X^{\eta/2}$ together cost at most $X^{1-\eta/2}$. This proves both counts by the previous bound on each fiber. The argument works after the claimed deletions.

At a single retained $p$ the different cyclic degree-$p$ fields over $K$ cut out by these characters are jointly linearly disjoint: inertia at each $\ell$ maps onto its cyclic quotient and trivially to all the others. This gives many independent fields witnessing the same residual comparison. It does not imply independence of the images of their relative Tate–Shafarevich groups.
