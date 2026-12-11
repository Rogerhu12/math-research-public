# R2098 — Exact growth of the exterior denominator cost and differential transcendence of the ordinary series

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-exact-growth-of-the-exterior-denominator-cost-and-differential-transcendence-of-the-ordinary-series.md)。以下保留全部证明正文。

# Exact growth of the exterior denominator cost and differential transcendence of the ordinary series

Use the rational series of [the first ordinary denominator](../notes/2026-12-11-a-fixed-rational-power-series-with-decaying-complex-coefficients-and-the-first-denominator-at-each-ordinary-study-prime.md), with fixed positive integer $b$, and the norm-one numbers $Q_i$ of [the two multiplicative differences](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). To specify the choices, let $\lambda=\sqrt{-3}$, $K=\mathbf Q(\lambda)$, and
$$
 G_i=\prod_{d\mid i}Q_{i/d}^{\,2(\mu*\mu)(d)},\quad
 e(i)={\rm lcm}_{t\mid i,\ t\ {\rm prime}}(t-1),\quad
 M_i=\prod_{d\mid i}G_d^{e(d)},\quad
 B_i=\frac{M_i-M_i^{-1}}{2b\lambda}.
$$
Here $e(1)=1$. Consider either sign in
$$
                 P(X)=\exp\left(\pm\sum_{i\ge1}\frac{B_i}iX^i\right)
                       =\sum_{i\ge0}a_i X^i .
$$
Let $D(x)$ be the least common denominator in lowest terms of the $a_i$ up to $x$. Write $H(x)$ for its part on the strong study ray $\mathcal P$ of [the complete ordinary denominator sequence](../notes/2026-12-11-the-entire-ordinary-denominator-sequence-and-its-analytic-factorial-blocks.md), with all the same finite exclusions. Let $D_{\rm ext}(x)=D(x)/H(x)$.

For each sign we have
$$
 \boxed{\displaystyle
    \log D_{\rm ext}(x)=x^{2+o(1)},\qquad
    \log H(x)=x\,\sum_{\substack{p\in\mathcal P\\ t_p<\infty}}
                 \frac{p\log p}{(p-1)p^{2+t_p}}+o(x).}             \tag{1}
$$
Here $t_p=v_p(\Lambda_p^*)$, finite on this ray precisely for the finite usual primaries. The second formula is the exact ray result (8) in the complete ordinary denominator sequence. We prove the first without any assumption about those primaries. In fact a single progression of exterior primes in the moving range $[x/2,x]$ supplies the exponent two, and both $P$ and its inverse are **differentially transcendental** over $\mathbf C(X)$. These assertions show the cost of including all denominator primes when studying the much smaller ray contribution in (1).

## 1. A moving first exterior prime

Let $A_0$ be $144$ or $48$ selected as in [the unit-support calculation, (2)](../notes/2026-12-11-many-independent-finite-logarithmic-coefficients-on-the-unit-support-of-the-ordinary-limit-form.md), with the corresponding $a_0^*\in\{12,4\lambda\}$ of norm $A_0$. This notation for $a_0^*$ denotes the first coordinate of a quaternion. For every sufficiently large rational prime
$$
                        l\equiv 1-A_0\bmod720
$$
and every choice $\beta$ of a generator of a prime over $l$, the old weight satisfies $w(a_0^*,\beta)\ne0$. These primes split in $K$, and their progression is invertible and disjoint from the study ray. Use $n=l+A_0$. Then
$$
      \min\{i:v_l(a_i)<0\}=n,\qquad
                   v_l(a_n)=-72\,e(n)\,|w(a_0^*,\beta)|.           \tag{2}
$$

Indeed a nontrivial contribution at $\beta$ in $Q_j$ requires $j>l$, as its second coordinate has norm at least $l$ and both coordinates are nonzero. It also requires $j\equiv1\bmod720$. No such $j<n$ exists. At $n$ the only contributing second coordinates are the six associates of $\beta$, since $n<2l$, and the first coordinates are the six associates of $a_0^*$. Their weights agree by the individual unit rotations. Thus $v_\beta Q_n=36w(a_0^*,\beta)$, and $v_\beta M_n=72e(n)w(a_0^*,\beta)$, with no contribution at smaller indices. The two terms in the numerator of $B_n$ have unequal valuations, so
$$
          v_l(B_n)=-72e(n)|w(a_0^*,\beta)|,\qquad
                        v_l(B_j)\ge0\quad (j<n).
$$
In the exponential there is no extra denominator at $l$ up to $n$. In fact $B_j=0$ for $1\le j<721$, since $Q_1=1$ and all the other possible indices start at $721$. Also $B_l=0$, since $Q_l=Q_1=1$ and $l$ is prime. No nonzero term $B_j/j$ through index $n$ therefore acquires an additional $l$-denominator. Each contributing factorial has argument at most $n/721<l$. The contribution $\pm B_n/n$ cannot cancel against the other, integral, terms. This proves (2).

## 2. A lower bound from the last half interval

We record a sufficiently strong elementary bound for $e(n)$. Up to an exceptional set of $o(x/\log x)$ integers $n\le x$, one has
$$
                        e(n)\ \ge\ n\exp(-O((\log\log x)^3)).     \tag{3}
$$
To see this, $\sum_{n\le x}2^{\omega(n)}\le\sum_{n\le x}\tau(n)\ll x\log x$, with $\omega(n)$ the number of distinct prime factors. Thus one can assume $\omega(n)\le10\log\log x$. One can also exclude any square divisor $d^2$ with $d>(\log x)^3$, by the bound $x\sum_{d>(\log x)^3}d^{-2}$. Then $n/{\rm rad}(n)\le(\log x)^6$ by removing the largest square divisor. Finally the number of $n\le x$ having distinct prime factors $s,t$ with $(s-1,t-1)>(\log x)^5$ is at most
$$
 x\sum_{d>(\log x)^5}
        \left(\sum_{\substack{s\le x,\ s\ {\rm prime}\\s\equiv1\bmod d}}
                  \frac1s\right)^2
                 \ll x(\log x)^2\sum_{d>(\log x)^5}d^{-2}.
$$
Here the upper bound on the inner sum follows by summing over all $1+jd,\ j\ge1$. These exclusions have the stated size. On the remaining set the product of $s-1$ over the prime factors is at least $2^{-\omega(n)}{\rm rad}(n)$. Its quotient by the least common multiple is bounded by the product of all pairwise greatest common divisors, by taking each prime valuation. This proves (3).

The prime number theorem in the one fixed progression above gives $\gg x/\log x$ eligible $l\in[x/2,x-A_0]$ after these exclusions on $n=l+A_0$. Formula (2) gives
$$
                \log D_{\rm ext}(x)
                  \gg x^2\exp(-O((\log\log x)^3)).                 \tag{4}
$$
In particular this cost does not arise from powers of a fixed finite set.

## 3. A uniform upper bound over all places

We give a bound uniform in $1\le j\le x$. Factors $x^{o(1)}$ can everywhere be taken as fixed powers of $1+\max_{i\le x}\tau(i)=x^{o(1)}$, and absolute constants depending on the table and $b$. At a split prime $l$ use a prime element $\beta\mid l$. In $Q_j$, count each $\beta^h$ dividing the second coordinate separately. Writing the coordinate as $\beta^h z$ gives $O(j/l^h)$ choices for nonzero $z$ by the disk count, with none for $l^h>j$. The number of first coordinates with the required positive norm is at most six times the divisor count of that norm by ideal factorization in $K$. The integer weights are bounded independently of $j$. Hence
$$
      |v_\beta Q_j|\le x^{o(1)}j/l,\qquad
      |v_\beta G_j|\le x^{o(1)}j/l,\qquad
      |v_\beta M_j|\le x^{o(1)}j^2/l.                               \tag{5}
$$
The last two bounds follow by the divisor products, using $|(\mu*\mu)(d)|\le \tau(d)$ and $e(d)\le d$. At inert and ramified primes the norm-one identities already give valuation zero. Consequently the negative part of $v_l(B_j)$ is at most $x^{o(1)}j^2/l$ at every prime, absorbing the fixed denominators at $l\mid6b$ into the constants.

In a term contributing to $a_i$, let $m_j$ be the multiplicities in the exponential. The additional negative valuation from $j^{m_j}m_j!$ is bounded by
$$
           \sum_j \left(m_j\frac{j-1}{l-1}+\frac{m_j}{l-1}\right)
                             =i/(l-1).
$$
Since $\sum_j j^2 m_j\le i^2$, this gives
$$
               v_l(D(x))\le x^{2+o(1)}/l
$$
uniformly in $l$, with no primes beyond $x$ apart from the fixed denominators. Summing against $\log l$ proves $\log D(x)\le x^{2+o(1)}$, and (4) proves the asserted exterior growth. The same two bounds apply to the least common denominator of the $B_j$'s themselves.

## 4. Differential transcendence

Here is an obstruction that uses the first occurrence in (2), rather than a growth estimate for solutions of nonlinear differential equations. Suppose that $P$ satisfied an algebraic differential equation over $\mathbf C(X)$. Put $\partial=X\,d/dX$. We can take a nonzero equation
$$
                   R(X,P,\partial P,\ldots,\partial^hP)=0
$$
with $R\in\mathbf Z[X,Y_0,\ldots,Y_h]$. Indeed after clearing the denominators and writing the equation in powers of $\partial$, dependence among the finitely many monomials with rational power series persists over $\mathbf Q$ by the finite column rank criterion. Choose the least order and then the least degree in its highest derivative. At least one evaluated partial derivative $R_{Y_j}$ is nonzero by this minimality in characteristic zero. Put $b_0$ equal to the smallest order at zero of the nonzero evaluated partials and
$$
          T(z)=\sum_{j=0}^h z^j[X^{b_0}]
                           R_{Y_j}(X,P,\ldots,\partial^hP).
$$
This is a fixed nonzero rational polynomial.

Write $P_{<n}$ for the truncation below degree $n$. For $n>b_0$, expanding in the tail gives
$$
      T(n)a_n=-[X^{n+b_0}]
                   R(X,P_{<n},\ldots,\partial^h P_{<n}).
$$
Indeed two tail factors have order at least $2n$, and the coefficients of the partials through $b_0$ agree on the two inputs. At the primes in (2) the right side is integral at $l$ when $n=l+A_0$. But $v_l(T(n))$ is bounded independently of those large primes, since after clearing a fixed denominator $T(n)$ is a nonzero integer of size polynomial in $l$. This contradicts (2) along (4). The same proof applies directly to $\sum B_jX^j$, or to the series with $B_j/j$.

The argument uses the ray and exterior places separately. In particular neither differential transcendence nor the large combined denominator proves that infinitely many primes occur in $H(x)$.
