# R2583 — One quadratically visible half-index reads both principal slopes up to a growing prime bound

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-quadratically-visible-half-index-reads-both-principal-slopes-up-to-a-growing-prime-bound.md)。以下保留全部证明正文。

# One quadratically visible half-index reads both principal slopes up to a growing prime bound

Let $C=s_{225}$ be the physical degree-$90$ section for $A:y^2=x^3+225$ in its additive Néron coordinate, $u_n=C^{(n)}(0)$, and fix the integral multiplier $D$ of [the norm-one factorial theorem](../notes/2026-12-12-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md). Keep its good primes, omitting a fixed finite set $S$. For each retained $p$ put $e_p=p-\chi_{-3}(p)$ and $t_p=v_p(F_p'(0))$, allowing infinity. A finite $t_p$ is equivalent to finiteness of the whole usual $\Sha(A/\mathbf Q)[p^\infty]$.

At a positive six-divisible weight $n$ remove the universal first layer from the actual integer derivative:
$$
 \begin{split}
 L(n)&=\prod_{p\notin S,\ e_p\mid n}p^{1+v_p n},\\
 I_0(n)&=\prod_{\substack{p\notin S\ {\rm inert}\\p+1\mid n}}
  p^{\,v_p(n!)-v_p((p\lfloor n/(p+1)\rfloor)!)},\\
 B_n&=\frac{D u_n}{I_0(n)L(n)}\in\mathbf Z .
 \end{split}                                                       \tag{1}
$$
Only one original coefficient occurs in (1). The integer $B_n$ still contains the additional divisibility forced by a vanishing principal slope.

For $Y$ large, prescribe finite depths $a_p\ge1$ for all $p\le Y$ outside $S$, and put
$$
 G_Y=\prod_{p\le Y,\ p\notin S}p^{a_p},\qquad
 H_Y=\sum_{p\le Y,\ p\notin S}(a_p-1)\log p .
$$
There exists an ordinary prime $q>Y$ having all the following properties. It belongs to the density-$1/32$ [quadratic genus seed](../notes/2026-12-10-quadratic-genus-characters-and-the-index-two-window-of-the-original-hankel-grid.md), so $q\equiv1\bmod12$, the actual quadratic central value is nonzero, and at $n=(q-1)/2$ the derivative $u_n$ is a $q$-unit. Moreover
$$
 \log q\ll \frac{Y\log\log Y}{\log Y}+H_Y,\qquad
 q\nmid B_n,\qquad
 \boxed{\quad\gcd(|B_n|,G_Y)=\prod_{p\le Y,\ p\notin S}p^{\min(t_p,a_p)}.\quad}  \tag{2}
$$
The moving seed remains visible at the same individual coefficient that records all these foreign principal slopes. For example, assign $a_p=1+\lfloor Y^{1/3}\rfloor$ for $p\le Y^{1/3}$ and $a_p=1$ otherwise. Then $q=\exp(o(Y))$ and
$$
 \lim_{Y\to\infty}
 \frac{\log\big(G_Y/\gcd(|B_{(q-1)/2}|,G_Y)\big)}{\lfloor Y^{1/3}\rfloor}
     = \sum_{\substack{p\notin S\\ t_p<\infty}}\log p                         \tag{3}
$$
in the extended reals. The formula is valid for any choices of the witnessing primes.

## Simultaneous principal weights at low conductor cost

We use the elementary bound
$$
 \log\operatorname{lcm}_{p\le Y}\{p-1,p+1\}
       \ll \frac{Y\log\log Y}{\log Y}.                                   \tag{4}
$$
Primes $r\le Y/(\log Y)^2$ contribute $O(Y/(\log Y)^2)$ from their first powers by Chebyshev's bound. The combined contribution from additional prime powers is $O(\sqrt Y(\log Y)^2)$. For larger $r$ dividing $p\pm1$ write $p=ar\mp1$ with $a\le 2(\log Y)^2$. Outside bounded exceptions $a$ is even. The two-linear-form upper-bound sieve gives
$$
 \#\{r\le (Y+1)/a:r,\ ar\mp1\ {\rm prime}\}
       \ll \frac{Y}{a(\log Y)^2}\frac{a}{\varphi(a)}
$$
uniformly here. Indeed the forbidden residues at an odd prime are two away from $a$ and one on its prime factors; the usual dimension-two upper sieve and the divisor-function bound on the squarefree remainder give the estimate for both signs, just as in [the fixed-progression sieve](../notes/2026-12-10-published-average-bounds-suffice-for-the-fixed-progression-and-many-conductors-per-study-prime.md). Multiplying by $\log(Y+1)$ and summing uses $\sum_{a\le z}1/\varphi(a)\ll\log(2z)$. This proves (4).

Take $M$ divisible by $12$ and by all $2e_pp^{a_p-1}$ under consideration, using their least common multiple. If needed also include $2^{\lceil\log_2(2Y)\rceil}$ to guarantee $M>Y$. This costs $O(\log Y)$ in its logarithm. By (4),
$$
 \log M\ll Y\log\log Y/\log Y+H_Y .
$$
The genus seed can be realized by a prime $q\equiv1\bmod M$ of size polynomial in $M$. Here it matters that the bound involves conductors over a fixed field. Let $L_0/\mathbf Q$ be the fixed two-Kummer field in the genus seed. Its maximal abelian subfield is $K=\mathbf Q(\sqrt{-3})$. Choose a seed element $g\in\operatorname{Gal}(L_0/\mathbf Q)$ above the identity on the two-torsion, with its two translations independent. It fixes $K$, so $(g,1)$ is compatible in $\operatorname{Gal}(L_0\mathbf Q(\zeta_M)/\mathbf Q)$. Write $J=L_0^{\langle g\rangle}$, a fixed field. The subgroup over $J$ in the compositum is abelian as it embeds in $\langle g\rangle\times(\mathbf Z/M)^\times$; it contains $(g,1)$. All its character conductor norms are $O_{L_0}(M^{[J:\mathbf Q]})$. Indeed each finite character extends to the ambient finite abelian product, and thus is the product of a fixed-field character and the base change of a Dirichlet character modulo $M$. Their conductor ideals divide a fixed ideal times $M\mathcal O_J$. The [Thorner–Zaman least-prime theorem, Theorem 1.1](https://msp.org/ant/2017/11-5/ant-v11-n5-p04-s.pdf) applied to the conjugacy class of $(g,1)$ now gives $q\ll_{L_0}M^{O_{L_0}(1)}$. This also verifies $q>Y$ for the chosen $M$.

Consequently $e_p\mid n$ and $r_p=1+v_p n\ge a_p$ for every retained $p\le Y$. By the [true half-index unit theorem](../notes/2026-12-12-one-half-index-hermite-unit-is-equivalent-to-the-nonzero-quadratic-twist-central-value.md), $u_n$ is a $q$-unit. At this place $e_q=q-1$ does not divide $n$, so (1) is a $q$-unit as well.

## The exact truncated valuation

At a marked $p$ the rank-zero reference derivative has the exact valuation removed by $I_0(n)$ in the inert case and is a unit in the ordinary case. By the [true principal weight interpolation](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md), after division by that reference the valuation is the valuation of $F_p(T)$ with $v_p T=r_p$. This is the marked-prime computation in the norm-one factorial theorem. The power series has integral coefficients, constant zero and first coefficient of valuation $t_p$. Hence
$$
 v_p(B_n)=t_p\ \text{ if } t_p<r_p,\qquad
 v_p(B_n)\ge r_p\ \text{ if } t_p\ge r_p.                            \tag{5}
$$
These bounds also show integrality in (1), since the unmarked denominator factors are units. Truncating (5) at $a_p$ gives (2). For the depths of (3), $H_Y=O(Y^{2/3})$. If the successful set is finite, eventually all its primes lie below $Y^{1/3}$ and contribute $(1+\lfloor Y^{1/3}\rfloor-t_p)\log p$ through the quotient in (3); the other primes contribute zero. For an infinite successful set one may retain any fixed finite subset for a lower bound and then increase it. This proves (3).

## Comparison with the actual small central value

Fix $d>0$ clearing the period normalization and put
$$
 b_q=d\sqrt q\,L(A^{(q)},1)/\Omega_A^+ .
$$
The half-index unit theorem gives a nonzero integer $b_q$ with $|b_q|\ll q\log q$. For the first-depth choices $a_p=1$ let $S_Y$ be the squarefree divisor $\gcd(|B_{(q-1)/2}|,G_Y)$. The prime factors of $S_Y$ are exactly the tested places with nonunit slope, counting a zero slope as nonunit. One has
$$
 \log\frac{S_Y}{\gcd(S_Y,|b_q|)}
   =\sum_{\substack{p\le Y,\ p\notin S\\t_p\ge1}}\log p+O(\log q)
   =\sum_{\substack{p\le Y,\ p\notin S\\t_p\ge1}}\log p+o(Y).          \tag{6}
$$
In particular, if only finitely many retained whole usual primaries are finite, then $S_Y/\gcd(S_Y,|b_q|)=\exp((1+o(1))Y)$, exceeding every fixed power of $q$. Almost all the tested logarithmic prime mass then divides this one normalized original derivative while avoiding its nonzero quadratic central value integer. Conversely an upper bound of $(1-\epsilon)Y$ for the left side of (6) along an unbounded sequence would give $\gg_\epsilon Y/\log Y$ distinct unit principal slopes below those $Y$. A bound strictly below $Y/2$ by a fixed proportion on the sum restricted to split test primes would give the corresponding ordinary result. The half-index comparison by itself controls $b_q$ at $q$; (6) records the additional foreign-prime comparison needed to obtain such an upper bound.
