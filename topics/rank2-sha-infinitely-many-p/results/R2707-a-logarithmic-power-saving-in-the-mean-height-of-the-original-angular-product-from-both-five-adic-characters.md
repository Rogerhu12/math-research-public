# R2707 — A logarithmic power saving in the mean height of the original angular product from both five-adic characters

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-logarithmic-power-saving-in-the-mean-height-of-the-original-angular-product-from-both-five-adic-characters.md)。以下保留全部证明正文。

# A logarithmic power saving in the mean height of the original angular product from both five-adic characters

Let $q=\pi\bar\pi$ range over the prime indices on the strong ray $\pi\equiv1\bmod720\mathcal O_K$ of the coefficient-$225$ curve, where $K=\mathbf Q(\sqrt{-3})$. Take the genuine norm-one lift $W_q$ of $Z_q^2$ in [the complete angular lift](../notes/2026-12-12-removing-the-six-fifth-place-neighbors-and-cancelling-half-the-height-of-the-complete-angular-lift.md), with $g=1$. Put
$$
                 \beta=\frac{2+\sqrt3}{6}.
$$
For the ordinary absolute logarithmic height and the mean over these primes in $[X,2X]$ we prove
$$
          \mathbb E_X h(W_q)\ll
          \frac{X(\log\log(3X))^\beta}{(\log(2X))^{1-\beta}}.       \tag{1}
$$
This holds on any fixed subfamily of positive lower relative proportion in those intervals. It applies equally to the original global coefficient $Q_q$ of [the two multiplicative differences](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). The essential input is that on the original two theta sections **both** coordinate rotations act nontrivially at five. The large complementary norm can therefore be counted as an integer with a non-genus coefficient, with a logarithmic saving in its unweighted mean.

Write $M=720$, $N=N_{K/\mathbf Q}$. The weight on this ray is the fixed integer table $w(a,b)$, and
$$
                   Q_q=\prod_{Na+Nb=q,\ ab\ne0} b^{w(a,b)}.
$$
To compare heights, sum the defining factors $(a\bar b/(\bar a b))^{w(a,b)}$ of $W_q$ over the twelve right generators of each retained line. The relations $w(b,a)=-w(a,b)$ and $w(\bar a,\bar b)=-w(a,b)$ from the two differences give $W_q^{12}=Q_q^{-4}$, up to inversion if the slopes are reversed. In particular $h(Q_q)=3h(W_q)$. The zero coordinate axes are omitted in both formulas. We use $W_q$ for the previously established estimate on the first shells, and either formula for the other estimates.

## Both finite characters at once

On $\sqrt{-3}\mid a$ the two components of the table before taking its imaginary coordinate transform under $(a,b)\mapsto(za,tb)$ by
$$
          \theta_j(z)\,\theta_j(t)\Omega(t),\qquad j=2,6,
$$
for independent norm-one units at the old places. Here $\theta_j$ has order $j$, its restriction to the fifth norm-one group has the same order, and $\Omega$ has order three and is trivial at five. The opposite stratum is obtained by conjugation and swapping, and the conjugate components in $w$ invert the characters. These are exactly the alternatives proved in [the two angular characters, formula (1)](../notes/2026-12-11-two-angular-characters-of-the-entire-ordinary-table-and-its-exact-possible-valuation-strata.md).

Prescribe the entire ideal part supported at the old primes separately in both slots. Choose a generator for each such ideal, and write the two coordinates as the generator times a unit argument prime to $M$. Expand each table component in characters of the two finite unit groups $(\mathcal O_K/M)^\times$. Independent summation over the six associates in each slot retains precisely the characters trivial on global units. They are finite ray class characters by class number one. All Fourier coefficients are bounded uniformly in the old ideals, since only a fixed finite table and fixed finite groups occur. The strata distinguished at three are preserved by the rotations.

For **each** of the two surviving ray characters $\chi$ the order $d$ of $\chi/\chi^c$ lies in $\{2,6\}$, where $c$ denotes conjugation of ideals. Indeed its value on a unit argument $v$ is its angular value on $v/\bar v$. On norm-one rotations either coordinate character has order dividing six. At five the elements $v/\bar v$ cover the whole order-six norm-one subgroup since $\mathbf F_{25}^\times$ is cyclic, and they can be realized with identity components elsewhere by the Chinese remainder theorem. The two possibilities for the restriction there have exact order two or six. This proves the claim, including when a fixed old ideal divides a coordinate: the rotations are applied to the remaining unit argument and commute with the fixed generator. Vanishing components require no choice of character.

For the coefficients
$$
          r_\chi(n)=\sum_{N\mathfrak a=n,\ (\mathfrak a,M)=1}
                                                   \chi(\mathfrak a)
$$
and each fixed $C>0$, put $f_\chi(n)=|r_\chi(n)|\prod_{v\mid n}(1+C/v)$, with $v$ running over distinct rational primes. The harmonic coefficient estimate of [the large exterior prime, formula (4)](../notes/2026-12-12-the-large-exterior-prime-in-the-full-angular-lift-kills-every-conjugation-invariant-small-cofactor-character.md) gives
$$
          \sum_{n\le x}f_\chi(n)/n\ll(\log(2x))^\beta.
$$
In fact its exponent for even $d$ is $\cot(\pi/(2d))/d$, giving $1/2$ or $\beta$. We will also use
$$
                 \sum_{n\le x}f_\chi(n)
                       \ll x(\log(2x))^{\beta-1}.                   \tag{2}
$$
For a direct proof, $f_\chi$ is nonnegative multiplicative and $f_\chi(v^e)\le(1+C/2)(e+1)$. Chebyshev's bound implies $\sum_{v^e\le y} e\log(v)f_\chi(v^e)\ll_C y$, the terms $e\ge2$ contributing $O_C(\sqrt y\log^3(2y))$. Expand $\log n$ over the exact prime powers of $n$, drop the remaining coprimality condition, and obtain $\sum_{n\le x}f_\chi(n)\log n\ll_C x\sum_{u\le x}f_\chi(u)/u$. For $n>\sqrt x$ divide by $\tfrac12\log x$. The complementary sum is at most $\sqrt x\sum_{u\le x}f_\chi(u)/u$. This gives (2).

## First shells above the cutoff

Take $Y=X/(\log X)^{12}$ and $H=2X/Y$. For an exterior split prime $\ell>Y$ write $(\ell)=(\rho)(\bar\rho)$. Only its first shell occurs. In the $b$-coordinate, factor $b=\rho t$ or $\bar\rho t$ with $Nt=m\le H$; the complementary $a$ has norm $n=q-\ell m>0$. Formula (2) of the large exterior prime, expanded in both variables, bounds the absolute contribution for a fixed pair of norms by a constant times a finite sum of
$$
            |r_\chi(m/NI)|\,|r_\psi(n/NJ)|.                        \tag{3}
$$
Here $I,J$ run over the possible old ideal parts of $(t),(a)$ with integral norm quotients. The exterior difference gives the bounded additional factor $\chi(\rho)-\chi(\bar\rho)$. Equivalently one can apply the estimate separately to its two terms. Every $\chi,\psi$ used in (3) satisfies (2). Both coordinate choices obey the same assertion.

For fixed positive $m,n$ the number of prime pairs $\ell,q=\ell m+n$ in the specified ranges is at most
$$
          \ll \frac{X}{m(\log X)^2}\prod_{v\mid 10mn}(1+C/v),
$$
uniformly for $m\le H$. This is the two-form interval sieve in formula (5) of the large exterior prime; the interval length is $\asymp X/m$ and its logarithm is comparable with $\log X$. Multiply by $\log(2X)$ for the height weight and divide by the number $\asymp X/\log X$ of primes in the base ray. Because the estimate is positive we may forget the ray in bounding the numerator. The resulting mean is bounded by the product of the two sums
$$
 \left(\sum_{I\ {\rm old}}\frac1{NI}
      \sum_{\chi}\sum_{d\le H/NI}\frac{f_\chi(d)}d\right)
 \left(\sum_{J\ {\rm old}}\sum_{\psi}
      \sum_{u\le 2X/NJ}f_\psi(u)\right).                           \tag{4}
$$
The singular factors at primes dividing $M$ cost a fixed constant. The first bracket is $O((\log(2H))^\beta)$ by convergence of the old ideal reciprocal sum. For $NJ\le\sqrt X$, (2) bounds the second bracket by $O(X(\log(2X))^{\beta-1})$. For larger $NJ$ use (2) without its saving and $\sum_{NJ>\sqrt X}(NJ)^{-1}\ll X^{-1/4}\sum_{J\ {\rm old}}(NJ)^{-1/2}$. Thus (4) has the order claimed in (1).

## Higher shells and small first shells

For the first shells at $\ell\le Y$, the signed harmonic estimate (7) of [the double-logarithmic mean height](../notes/2026-12-12-a-double-logarithmic-mean-height-for-the-complete-angular-lift-by-exact-harmonic-weight-cancellation.md) gives total mean $O(\sqrt{XY}(\log X)^4+Y)\ll X/(\log X)^2$. The bounded axis corrections are included. We reduce the previous linear error for *higher* shells as follows.

At $\ell\le X^{1/4}$ every signed depth contributes $O(\sqrt X)$ by formula (4) of the complete angular lift, and there are at most $\log(2X)/\log\ell$ depths. Their weighted sum is $O(X^{3/4}\log(2X))$. For larger $\ell$, at every depth $k\ge2$ forget the signs and the condition that $Na+Nb$ be a prime. There are $O(X)$ complementary nonzero coordinates and $O(X/\ell^k)$ nonzero coordinates divisible by a given prime ideal power above $\ell$ of exponent $k$. The latter follows by writing the coordinate as its generator times an Eisenstein integer of norm at most $2X/\ell^k$; if $\ell^k>2X$ there are none. There are only boundedly many choices of entries and orientations, and all exponents of the table are bounded. Consequently division by the number of base primes bounds their weighted mean by
$$
      \ll X\log X\sum_{\ell>X^{1/4}}\log\ell\sum_{k\ge2}\ell^{-k}
                    \ll X^{3/4}(\log(2X))^2.
$$
Together with (4) this proves (1). Inert and ramified places give zero height for norm-one elements; on these prime shells the retained coordinates are units above $q$.

The estimate concerns the full global representatives on the same strong ray where [the exterior-prime lower bound](../notes/2026-12-12-many-large-split-prime-divisors-of-each-genuine-angular-lift-on-density-one-exterior-avoidance-subrays.md) gives height at least a constant times $q/\log q$ on suitable subfamilies. It leaves open whether their reductions at their respective primes acquire infinitely many distinct prime factors in their orders.
