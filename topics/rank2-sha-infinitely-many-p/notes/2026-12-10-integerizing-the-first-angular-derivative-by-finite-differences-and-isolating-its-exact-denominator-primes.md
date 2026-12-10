# Integerizing the first angular derivative by finite differences and isolating its exact denominator primes

Let $R_n$ be the original fixed rational ratios of [the degree-ninety theta sections](2026-12-09-a-fixed-rational-matrix-of-binomial-returns-to-the-original-signed-derivative.md), with $R_0=0$. Fix any set $\mathcal P$ of admitted inert primes other than $89$. At each $p\in\mathcal P$ put $r=p+1$ and use the true integral coordinate $F_p(Y)$ and generator $g_p$ of that comparison, so $R_{ri}=F_p(g_p^{ri}-1)$. Retain $89$ separately with [the first-derivative congruence that fixes its linear window](2026-12-10-a-linear-window-and-an-exact-anti-diagonal-valuation-for-the-original-divided-angular-moments.md). All primes here are greater than three. Define
$$
   \mathcal A(n)=\{p\in\mathcal P\cup\{89\}:p+1\mid n\},\qquad
   M(n)=\prod_{p\in\mathcal A(n)}p .
$$
We construct one sequence of positive integers $J_n$, starting with $J_0=0$, from finitely many original ratios at each step. It has three properties.

1. For every $p\in\mathcal P$ the numbers $J_{ri}$ interpolate an analytic function of $i\in\mathbf Z_p$ whose derivative at zero is exactly $r\log_p(g_p)F_p'(0)$. Its forward difference of order $k$ at zero is divisible by $p^k$.
2. Its logarithmic height satisfies
$$
  \sum_{n\le X}\log J_n\ \le\
     \frac{X^2}{2}\sum_{p\in\mathcal P}
                      \frac{\log p}{(p+1)^2}
                     +O(X\log^2(2X)).                                  \tag{1}
$$
The quadratic term omits $89$. The extra $p$-adic precision beyond $i$ at step $n=ri$, summed over $i\le I$, is at most $I$ for each $p$. This removes the linear-in-$i$ factorial cost of requiring interpolation as a bounded power series in the multiplicative angular coordinate.
3. There is an **exact ordinary rational denominator**
$$
 \operatorname{den}\left(\frac{J_n}{(n M(n))^2}\right)
   =\prod_{p\in\mathcal A(n)}
       p^{\max\{0,\,2(1+v_p n)-v_p(R_n)\}}.                            \tag{2}
$$
If $R_n=0$ at an index with $\mathcal A(n)\ne\varnothing$, use valuation $+\infty$. The union of the prime divisors in (2), over all $n$, equals the set of retained primes $p$ at which $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is finite. Every such $p$ occurs with unbounded exponent. The construction uses the actual ratios on the right side of (2); it does not need to know in advance which primes have finite primary group.

## Choosing the finite differences with their exact derivative

For a sequence $a(i)$ let $\Delta a(i)=a(i+1)-a(i)$. At a fixed $p\in\mathcal P$ denote the original $k$-th difference by $d^R_k=\Delta^k(R_{r\cdot})(0)$. Then $d^R_k\in p^k\mathbf Z_p$. Indeed $F_p$ is the transform of an integral measure on $\mathbf Z_p$, and the difference evaluates to the integral of $(g_p^{rx}-1)^k$. The rational values give the asserted base field. The Newton interpolation
$$
                 \sum_{k\ge1}d^R_k\binom{x}{k}
$$
is analytic on the closed $p$-adic unit disc. The norm of its $k$-th term is at most $p^{-k+v_p(k!)}$, which decays exponentially. Its values at the nonnegative integers agree with $F_p(g_p^{rx}-1)$, so equality holds throughout the disc. As $[x]\binom{x}{k}=(-1)^{k-1}/k$, its derivative at zero is $\sum_{k\ge1}(-1)^{k-1}d_k^R/k$.

Define for each such $p$
$$
                    w_i=i-v_p(i),\qquad s_i=\min_{k>i} w_k
                    \quad (i\ge0),\qquad e_i=s_i-s_{i-1}\quad(i\ge1).
$$
Here $s_0=1$, $s_i$ is nondecreasing and tends to infinity, and $s_i\le i+1$. Thus $\sum_{i\le I}e_i=s_I-1\le I$. Every minimum can be found by a finite search since $k-\log_p k$ increases eventually and tends to infinity. The identity $s_{i-1}=\min(w_i,s_i)$ shows that $e_i>0$ implies $w_i=s_{i-1}$.

Process $n=1,2,\ldots$ in order. For $p\in\mathcal A(n)\setminus\{89\}$ write $n=ri$. The value $d_i=\Delta^i(J_{r\cdot})(0)$ has coefficient one on the current $J_n$; all the other terms are already fixed. First impose $p^i\mid d_i$. If $e_i>0$, impose precisely $e_i$ additional digits on $d_i/p^i$ so that
$$
          \sum_{k=1}^i(-1)^{k-1}(d_k-d_k^R)/k
                                 \ \in p^{s_i}\mathbf Z_p .            \tag{3}
$$
In fact the previous sum is in $p^{s_{i-1}}\mathbf Z_p$, including the empty sum, and the coefficient on $d_i/p^i$ now has valuation $w_i=s_{i-1}$. Its unit part is invertible. When $e_i=0$, both the previous sum and the newly added term already lie in $p^{s_i}\mathbf Z_p$. This proves inductively that the local prescription is one residue class modulo $p^{i+e_i}$.

If $89\in\mathcal A(n)$ impose $J_n=R_n\bmod 89^{2(1+v_{89}n)}$. For **each** other prime $\ell\mid n$ outside $\mathcal A(n)$ impose $\ell^{2v_\ell n}\mid J_n$ (including $\ell=89$ when $90\nmid n$). These moduli and all the preceding prime-power prescriptions are pairwise coprime. Take the least positive solution. This gives a definite construction using rational numbers at finite indices, including when the least nonnegative solution is zero.

Let $J^{[p]}(x)=\sum_{i\ge1} d_i\binom{x}{i}$. It converges on the closed unit disc, interpolates $J_{ri}$, and (3) gives the exact equality
$$
                 (J^{[p]})'(0)=r\log_p(g_p) F'_p(0).                 \tag{4}
$$
All coefficients of degree at least two in $J^{[p]}$ belong to $p^2\mathbf Z_p$: for $i\ge2$ we have $i-v_p(i!)\ge2$. The same assertion holds for the original interpolation, since its differences satisfy the same divisibility. Their constant terms both vanish. Thus at $n=ri$,
$$
                    J_n-R_n\in p^{2(1+v_p n)}\mathbf Z_p .             \tag{5}
$$
The congruence is imposed directly at $89$. At the other primes, (4) refers to an analytic function in $x$; no equality of higher angular ideals is used.

## The height and the denominator

The logarithm of the modulus from the nonnative primes dividing $n$ is at most $2\log n$. The total logarithm at $89$ from the native indices is $O(X)$ by the linked calculation. The extra exponents $e_i$ contribute at most $\sum_{p\le X}\log(p)\lfloor X/(p+1)\rfloor=O(X\log^2(2X))$ using the sum over all integers as an upper bound. For each $p\in\mathcal P$ the main modulus has total exponent $I(I+1)/2$ with $I=\lfloor X/(p+1)\rfloor$. Replacing this by $X^2/(2(p+1)^2)$ costs $O(X\log^2(2X))$ after summation, including the convergent tail beyond $X$. This proves (1).

At the primes outside $\mathcal A(n)$ the chosen squares exhaust the denominator in (2). At each native prime the denominator exponent depends only on the residue modulo $p^{2(1+v_p n)}$, which is exactly (5). If $F'_p(0)=0$, the analytic expansion of $F_p(g_p^{ri}-1)$ starts in degree at least two and has all those coefficients divisible by $p^2$. Thus this prime never appears in (2). If $F'_p(0)\ne0$, put $c_p=v_p(F'_p(0))$. At $n=(p+1)p^k$ with $1+k>c_p$, the linear term has valuation $1+k+c_p<2(1+k)$, so (2) gives the exact exponent $1+k-c_p$. This argument uses the original interpolation also for $89$. The signed comparison identifies $F_p'(0)\ne0$ with finiteness of the whole usual primary group, proving the claimed equality of sets.

For comparison with a finite determinant, fix $a=p+1$ divisible by $90$ and let $p>2m$. On the bad-primary hypothesis $F'_p(0)=0$, the divided function $J^{[p]}(x)/x^2$ has all forward differences of order $k\le2m-2$ divisible by $p^{k+2}$. Indeed the coefficient of $x^d$ in that function is divisible by $p^{\min_{i\ge d+2}(i-v_p(i!))}$, at least $p^{k+2}$ for $d\ge k$ in this range. Differencing kills the terms of smaller degree. The standard row and column differences therefore give the lower bound $m(m+1)$ at $p$ for the valuation of the nonzero determinant with entries $J_{a(n+i+j)}/(n+i+j)^2$ in the linked linear window. If $m=89^\ell$ and $n=1$, the sum of the main and extra local CRT exponents over any permutation of its entries is precisely $m(m+1)$ when $p>2m+1$: for $s\le2m-1$ one has $e_s=1$, and $\sum_i(s_i'+1)=m(m+1)$ for $s_i'=1+i+\pi(i)$. This equality accounts for the entire leading contribution of that prime in this particular comparison. An excess from the actual values or a further determinant estimate is needed to prove that the denominator in (2) has infinitely many prime factors.
