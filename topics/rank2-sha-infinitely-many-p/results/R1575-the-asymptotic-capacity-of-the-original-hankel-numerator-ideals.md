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


## 补证：Smith convexity and the sharp first-layer lower limit

完整补证原稿见 [来源笔记](../notes/2026-12-10-smith-invariants-and-a-sharp-lower-limit-from-the-first-cyclotomic-layer-of-the-original-hankel-ratio.md)。以下保留全部证明正文。

# Smith invariants and a sharp lower limit from the first cyclotomic layer of the original Hankel ratio

Use the physical degree-ninety ratio for $E:y^2=x^3+225$, the tail numerator ideal $J_m(L)$, and the original local measure $\mathcal F_p$ from [the cyclotomic-pole comparison](../notes/2026-12-10-a-quadratic-upper-bound-for-the-actual-hankel-numerator-ideals-from-a-cyclotomic-pole-of-the-native-measure.md). Outside the fixed normalization set, let $p>3$ be a good study prime and write $r=p-\chi_K(p)$, $\tau=1+v_pL$, and $b=r/\gcd(r,L)$. The coefficient marking is the one in the comparison. Assume the whole usual primary group of $E$ is infinite, so the bounded native ratio $\mathcal F_p$ has a zero of order at least two at $T=0$. Write $e_m=v_{\mathfrak p}J_m(L)$ with $v_p(p)=1$.

For a primitive $p^k$-th root $\zeta$ with $\mathcal F_p(\zeta-1)\ne0$, put $a=\zeta-1$. For the same pole-clearing polynomial as in the linked proof let $D$ be the number of its nonzero monomials in $1+T$, so $D\le2p^k$. We prove
$$
 \limsup_m \frac{e_m}{m^2}
        \le D\left(\tau-v_p(a)+\frac1{p-1}\right).                   \tag{1}
$$
There is a different estimate when $k=1$ is available. In that case
$$
             \liminf_m\frac{e_m}{m^2}\le\tau.                        \tag{2}
$$
When in addition $r\mid L$, the [Vandermonde lower bound](../notes/2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md) gives equality in (2). The subsequence used for (2) is allowed to depend on $p$ and $L$.

## An integral matrix and its convex determinantal exponents

On the integer subgrid of step $b$ the exact inert kernel, or the analytic part at a split prime, is
$$
          f(s)=\mathcal F_p(\exp(\lambda s)-1)/s^2,\qquad
                    v_p(\lambda)=\tau .
$$
At $s=0$ use its analytic continuation. The discarded split-prime inner ball contributes $O(p^{Lbs}/s^2)$ for positive integer $s$, with both actual ordinary Euler factors in the reference. Multiplication of the lists by $b$ only contributes a unit. Every finite nonzero minor of the matrix $(f(x+y))$ on nonnegative integer arguments has valuation at least $e_j$ in size $j$. Indeed simultaneously add large positive multiples of $p^t$ to the two lists, before multiplying by $b$. The lists land in the tail of size $j$; the true entries converge to the displayed kernel up to the fixed unit. This proves the assertion when $e_j>0$ by the definition using numerator ideals. For $e_j=0$ it follows from integrality of $f$ on the integer grid, since its bounded numerator vanishes to order at least two. These are the original ratio and tail comparison, including the split-prime error.

Let $E_j$ be the least valuation of a nonzero size-$j$ minor of this infinite integral analytic matrix, and $E_0=0$. All sizes occur: the pole-clearing construction gives transformed kernels of unbounded rank as sums of at most $D$ diagonally scaled copies and one fixed-rank term. Bounded rank for the original would be impossible. The value group of the coefficient discrete valuation field is discrete, also after the finite cyclotomic extension. Thus the minima are attained. For any fixed $N$ place row and column indices attaining all of $E_1,\ldots,E_N$ in a single finite rectangle. Its determinantal exponents through size $N$ are exactly those same minima. The Smith normal form shows that $E_j-E_{j-1}$ are nonnegative and nondecreasing. Moreover $E_j\ge e_j$.

In the pole-cleared Cauchy determinant of size $n$, write $b_0$ for the rank bound of its single polynomial correction. The exact valuation on consecutive nodes is
$$
       (\tau-v_p(a))n(n-1)+2\sum_{j=0}^{n-1}v_p(j!).
$$
The remaining $D$ summands are each a row and column unit scaling of the original analytic matrix, times one fixed scalar whose valuation may also contain $-2\tau$. A column expansion followed by Laplace expansion yields a sum of products of minors of these $D$ matrices and the polynomial correction. In any nonzero term their sizes $n_1,\ldots,n_D$ sum to at least $n-b_0$. Take $n=Dm+b_0$. By discrete convexity and monotonicity, $\sum_i E_{n_i}\ge D E_m$. The fixed scalars and entries of the polynomial correction cost $O_{p,L}(n)$ in valuation. Hence the true transformed determinant has valuation at least $D e_m-O_{p,L}(n)$. Dividing its exact valuation by $D m^2$ proves (1).

## Unbounded moments of a twice integrated functional

We now assume that the first cyclotomic layer has a nonzero value. Let $\mu$ on $\mathbf Z_p$ be the bounded measure of Amice transform $\mathcal F_p$. In particular $\int 1\,d\mu=\int t\,d\mu=0$. For a polynomial $P(t)$ let
$$
      \nu(P)=\int I^2P(t)\,d\mu(t),\qquad I^2(t^d)=\frac{t^{d+2}}{(d+1)(d+2)}.
$$
The value is independent of the linear polynomial chosen in taking the double primitive. One has $|\nu(t^d)|_p\ll(d+2)^2$. In particular $\nu$ is continuous on functions overconvergent on the closed unit disk, with termwise evaluation on any slightly larger disk of convergence.

Write $\mu_j=\mu(j+p\mathbf Z_p)$, $j\in\mathbf F_p$. The finite additive Fourier transform of this vector at the chosen nontrivial character is $\mathcal F_p(\zeta-1)\ne0$. Extend the Teichmüller lift $\omega$ on $\mathbf F_p^\times$ by zero at zero. There is some $c\in\{0,\ldots,p-1\}$ with $\sum_j\omega(j-c)\mu_j\ne0$. Indeed translation and finite Fourier transformation multiply the designated Fourier coefficient by a nonzero Gauss sum of the nontrivial multiplicative character $\omega$, up to replacing a character by its inverse. Its product with the inverse Gauss sum is $\omega(-1)p$, which is nonzero in the coefficient field.

For $d=p^h-2$, the numerator in
$$
 \nu((t-c)^d)=\frac{\int(t-c)^{p^h}\,d\mu(t)}{(p^h-1)p^h}
$$
tends to $\sum_j\omega(j-c)\mu_j$. This follows from uniform convergence to the Teichmüller lift on every unit class and to zero on the remaining ball. Hence these values of $\nu$ are unbounded. This uses the mass on an actual residue class detected by a primitive value at the first layer.

Put $y(t)=(\exp(\lambda t)-1)/\lambda$ and $c_j=\nu(y^j)$. The parameter defines an isometric automorphism of the closed unit disk with inverse $\log(1+\lambda y)/\lambda$. Both power series are integral and converge on slightly larger disks; one may choose a single real $R>1$ sufficiently close to one so that their Gauss norms at $R$ are at most $R$. The sequence $c_j$ grows at most polynomially in $j$ in absolute $p$-adic value. Indeed coefficients of $y^j$ have norm at most one through degree $2j$, and the coefficients above degree $2j$ are bounded by $R^{j-d}$ in degree $d$. The moment estimate for $t^d$ therefore gives $|c_j|_p\ll_R(j+2)^2$.

The $c_j$ are also unbounded. Otherwise every polynomial in $y$ would satisfy a uniform bound on its $\nu$ value by a constant times its unit-disk Gauss norm. Express $(t-c)^d$ in $y$ by the integral overconvergent inverse, whose power series for this fixed $d$ has integral coefficients. Its polynomial truncations converge on a slightly larger disk, and their evaluations under $\nu$ converge after the original substitution. The supposed uniform bound would bound all values $\nu((t-c)^d)$ by a single constant. The preceding sequence rules this out.

## A nonvanishing minor with exact valuation at the lower limit

For a real $\rho<1$ choose $N$ maximizing $|c_j|_p\rho^j$. Choose $\rho\uparrow1$ away from the countably many ties. Subexponential growth gives a maximum, and unboundedness gives $N\to\infty$. In the determinant $(c_{i+j})_{0\le i,j\le N}$ every permutation term has the same total exponent of $\rho$. The unique largest term is the anti-diagonal, where every index is $N$. The determinant thus has valuation exactly $(N+1)v_p(c_N)$.

We can use this minor on the actual integer grid without dividing integer row operations by a factorial. The moment formula for $f$ reads $f(s)=\lambda^2\nu(\exp(\lambda st))$, also at zero. Apply the triangular forward-difference matrix on each side to the consecutive nodes $0,\ldots,N$ of $f(i+j)$. Both matrices have unit determinant. The transformed entry is exactly $\lambda^{i+j+2}c_{i+j}$. Consequently for $m=N+1$ the original analytic minor has valuation
$$
                  \tau m(m+1)+ m\,v_p(c_N).
$$
Through the preceding subgrid comparison it is an upper bound on $e_m$. The polynomial growth estimate bounds the negative part of $v_p(c_N)$ by $O(\log(2N))$; on the maximizing sequence $v_p(c_N)$ is eventually negative. This proves (2).

An arbitrary nonzero value at a higher layer was sufficient for (1). For (2) the proof uses the first-layer Fourier value itself. Nonzero values somewhere over each coarse ball at deep levels do not supply that Fourier value. Also the simultaneous sum of local limsups in the global upper bound cannot be replaced by a sum of the local lower limits. Neither assertion here provides a uniform-in-stride upper bound of the strength required in the [split-prime averaging criterion](../notes/2026-12-10-averaging-the-stride-of-the-original-hankel-numerator-ideal-over-ordinary-primes.md).
