# R1575 — The asymptotic capacity of the original Hankel numerator ideals

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-averaging-the-stride-of-the-original-hankel-numerator-ideal-over-ordinary-primes.md)。以下保留全部证明正文。

# Averaging the stride of the original Hankel numerator ideal over ordinary primes

Let $J_m(L)$ be the integral numerator ideal formed from the physical row for $E:y^2=x^3+225$. Its entries on increasing nonnegative integer row and column lists are
$$
    \frac{h_{L(x+y)}(s_{225})}
         {(x+y)^2h_{L(x+y)}(a_{5625}/a_{5625}(0))},\qquad x+y\ge2m,\quad 90\mid L .
$$
Take the sum of the numerator ideals of all its nonzero admissible $m$-row minors in lowest terms, over the fixed coefficient field $F$, away from the same finite normalization set $S$. Define
$$
             C(L)=\liminf_{m\to\infty}
                  \frac{\log {\rm N} J_m(L)}{[F:\mathbf Q]m^2}.
$$
For each individual $L$ this is finite by the [cyclotomic-pole upper bound](../notes/2026-12-10-a-quadratic-upper-bound-for-the-actual-hankel-numerator-ideals-from-a-cyclotomic-pole-of-the-native-measure.md). Let $\mathcal B$ be the set of good split primes $p\notin S$ of $K=\mathbf Q(\sqrt{-3})$ for which the whole usual group $\Sha(E/\mathbf Q)[p^\infty]$ is infinite. Enlarge $S$ once for the finitely many small primes in the original comparisons. The [integer Vandermonde estimate, (1)](../notes/2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md) gives
$$
 C(L)\ \ge\ \frac{1}{[F:\mathbf Q]}
       \sum_{\substack{p\in\mathcal B\\p-1\mid L}}(1+v_p L)\log p.       \tag{1}
$$
Indeed retain one marked coefficient place above each such prime in the norm. Its residue degree is at least one and it is unramified. For fixed $L$ the sum is finite, so taking the liminf in $m$ loses none of the terms. This lower normalization works even when only the specified coefficient marking has been used. The physical numerator, both ordinary reference Euler factors and the same global ideal occur throughout.

## The exact mean over multiples of a fixed stride

For each fixed $k$ divisible by $90$, put
$$
    c(k)=\sum_{d\mid k}\frac{\varphi(d)}{\varphi(\operatorname{lcm}(3,d))}
       =\tau(k)-\tfrac12\tau(k/3^{v_3(k)}).
$$
For integer $X\to\infty$ one has
$$
 \frac1X\sum_{X<n\le2X}\ \sum_{\substack{p\le X,\,p\equiv1\ (3)\\p-1\mid kn}}
                 \log p = \bigl(c(k)+o_k(1)\bigr)\log X.                 \tag{2}
$$
To prove (2), write $e_p=(p-1)/\gcd(p-1,k)$. The number of admissible $n$ for a given prime is exactly $\lfloor 2X/e_p\rfloor-\lfloor X/e_p\rfloor$. Its difference from $X/e_p$ has absolute value at most one. After division by $X$, the total error is bounded by $X^{-1}\sum_{p\le X}\log p=O(1)$, uniformly in $k$. In the main term the gcd remains: it is $\sum_{d\mid k,\,d\mid p-1}\varphi(d)$. A split prime counted for this $d$ is exactly a prime congruent to one modulo $\operatorname{lcm}(3,d)$. For each such fixed modulus $D$, partial summation of the prime number theorem in arithmetic progressions gives
$$
      \sum_{\substack{p\le X\\p\equiv1\ (D)}}\frac{\log p}{p-1}
                         =\bigl(\varphi(D)^{-1}+o_D(1)\bigr)\log X .
$$
There are finitely many divisors of the fixed $k$. Their sum proves (2); the second expression for $c(k)$ comes from separating divisors divisible by three. Deleting any fixed finite set of primes changes the left side by $O(1)$.

Suppose that all but finitely many good split primes belong to $\mathcal B$. Equations (1) and (2) imply, for every such fixed $k$,
$$
 \liminf_{X\to\infty}\frac{1}{X\log X}\sum_{X<n\le2X} C(kn)
                                \ \ge\ \frac{c(k)}{[F:\mathbf Q]}.       \tag{3}
$$
In particular $\limsup_{L\to\infty,\,90\mid L} C(L)/\log L=\infty$, because $c(k)\ge\tau(k)/2$ is unbounded on multiples of $90$. Hence a single uniform estimate $C(L)\ll\log(2L)$ would imply that the whole usual primary group is finite at infinitely many split primes. The estimate could even be replaced by a bound on the left side of (3) uniform in $k$; no interchange of the $k$ and $X$ limits is required.

## A weaker sufficient bound on exceptional strides

There is an unconditional sequence $90\mid L\to\infty$ for which
$$
 \#\{p:\ p\equiv1\ (3),\ p-1\mid L\}
    \ \ge\ \exp\left(c\,\frac{\log L}{\log\log L}\right)
                   \quad\text{for every fixed }c<0.6736\log2           \tag{4}
$$
eventually on the sequence. We give the split-prime restriction of the construction, since a lower bound counting both residue classes alone would not prove (4). Use the unconditional construction in [Fan and Pollack, *The maximal order of the shifted-prime divisor function*, §3, (3.13)–(3.18), pp. 7–9](https://arxiv.org/pdf/2510.14167).

In their notation the squarefree integer $k_x$ is the product of primes up to $(u-\epsilon)\log x$, possibly with one exceptional prime removed. We may keep $3$ in $k_x$ for all sufficiently large $x$. If the exceptional conductor has a prime factor other than $3$, select that prime as the factor to remove. If it is a power of $3$ greater than $3$, it divides no squarefree modulus under consideration and no factor need be removed on its account. The only remaining fixed conductor $3$ has a fixed nonprincipal Dirichlet $L$-function nonvanishing at one. Its usual zero-free region up to the height $\exp(\eta(\log x)^{3/4})$ also excludes the rectangle (3.16) after shrinking the absolute $\eta$. This shrinking is allowed in their Proposition 3.1. Equivalently, in the exceptional-real-zero formulation a fixed character's possible exceptional real zero stays bounded away from one. The principal conductor is covered by the usual zeta zero-free region in the same way.

Choose a random divisor $d$ of $k_x$ with the Bernoulli distribution of §3. Its probability of containing $3$ is $\rho=(0.4736-\epsilon)/(u-\epsilon)$, bounded away from zero. Their simultaneous acceptable-modulus event, consisting of (3.17), (3.18), and the exclusion of the exceptional character conductors, has probability $1-o(1)$. Intersect it with $3\mid d$. The intersection has probability at least $\rho-o(1)$. On it every individual divisor has the same upper bound for its mass as in their entropy count (3.8). Therefore the number of retained moduli still satisfies (3.15), with the same exponential constant. Each has the estimate $\pi(x;d,1)\gg x/(\varphi(d)\log x)$ of (3.13). All of its counted primes are now split.

For clarity, the passage from moduli to a common integer uses pairs $(b,p)$ with $b\le x^u/d$, $\gcd(b,k_x)=k_x/d$, $p\le x$, and $d\mid p-1$. Different moduli give disjoint pairs since $b$ recovers $d$. The estimates following (3.15) give the same lower bound per retained modulus and the same upper bound for the range of the multiples $b(p-1)$ of $k_x$. Pigeonholing these multiples supplies a single integer $n$ with exponentially many pairs. For a fixed $n$ and $p$ there is at most one $b=n/(p-1)$, hence the count is of distinct split primes. Fan and Pollack's exponent in terms of $n$ strictly exceeds $0.6736\log2$ before rounding. Multiplying $n$ by $90$ retains all its shifted-prime divisors and changes $\log n$ by $O(1)$. This proves (4).

Consequently if the split primes with finite whole usual primary group were finite, (1) would imply
$$
 \limsup_{\substack{L\to\infty\\90\mid L}}
  \frac{\log(1+C(L))\,\log\log L}{\log L}
                      \ \ge\ 0.6736\log 2 .                            \tag{5}
$$
Removing all fixed exceptional primes from (4) costs only a fixed number from the count. In particular an upper bound for the limsup in (5) strictly below this constant would prove infinitely many split primes of finiteness, even if the available upper bound for $C(L)$ is much larger than a power of $\log L$. The established cyclotomic-pole estimate is finite for each stride separately. Its presently available dependence on the supporting primes does not give either of these uniform upper bounds.
