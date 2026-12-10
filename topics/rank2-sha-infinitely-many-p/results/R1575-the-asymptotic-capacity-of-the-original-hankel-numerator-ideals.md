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


## 补证：The full residue-disk algebra and the two local Hankel bounds

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-residue-disks-of-a-twice-integrated-physical-measure-and-the-two-local-hankel-bounds.md)。以下保留全部证明正文。

# The residue disks of a twice integrated physical measure and the two local Hankel bounds

Let $J_m(L)$ be the same tail numerator ideal of the physical Hermite ratio for $E_{225}/E_{5625}$, $90\mid L$. We use the bounded Amice measure $\mu$ of its native analytic ratio $\mathcal F_p$, as in [the Smith and first-layer comparison](../notes/2026-12-10-smith-invariants-and-a-sharp-lower-limit-from-the-first-cyclotomic-layer-of-the-original-hankel-ratio.md). Fix a good $p>3$ outside the fixed exceptional set, the indicated coefficient place, $r=p-\chi_K(p)$ and $\tau=1+v_pL$. Suppose that the whole usual $p$-primary group of $E_{225}$ is infinite. Then $\mu(1)=\mu(t)=0$ on $\mathbf Z_p$.

Let $h$ be the least positive integer such that some residue disk of depth $h$ has nonzero total mass or nonzero first moment $\int t\,d\mu$. It exists: a nonzero bounded measure cannot vanish on every compact open ball. If the first nonzero primitive cyclotomic value of $\mathcal F_p$ is at order $p^k$, then $h\le k$ by finite Fourier inversion. Put
$$
            d=p^{h-1},\qquad b=v_p(d!)=\frac{d-1}{p-1}.
$$
For all strides one has
$$
         \liminf_{m\to\infty}\frac{v_{\mathfrak p}J_m(L)}{m^2}
                                   \le d\tau+b .                      \tag{1}
$$
If the original stride is native, meaning $r\mid L$, there is also the lower bound
$$
         \liminf_{m\to\infty}\frac{v_{\mathfrak p}J_m(L)}{m^2}
                                   \ge \tau+b/d .                     \tag{2}
$$
The normalization is $v_p(p)=1$. Both results concern the same ideal of actual positive-weight minors, including the ordinary inner-ball contribution. The factor $d$ in (1) depends on the first active layer and can still be large.

## The disk algebra of the original primitive

Define $\nu(Q)=\int I^2Q\,d\mu$, where $I^2$ takes a second primitive in the variable $t$. At depth $h-1$ the two moments on each disk vanish separately. Thus the primitive defining $\nu$ may be taken independently on each disk, including its two constants. This gives a functional on tuples of functions overconvergent on the $d$ disks. In $u=(t-a)/d$ on a given disk it is $d^2$ times the corresponding double-primitive functional for the restricted measure in $u$. Locally its monomial moments have absolute value $O((n+2)^2)$. The functional is continuous on each slightly enlarged closed disk of convergence.

It is unbounded for the maximum of the $d$ unit-disk Gauss norms on this disjoint union. Indeed in at least one disk the restricted measure $\mu_a$ has a first-level subdisk with nonzero mass or first moment in $u$. Write $M_j,B_j$ for $\int1\,d\mu_a,\int u\,d\mu_a$ on the subdisk indexed by $j\in\mathbf F_p$. Both sums over $j$ are zero. If some $M_j\ne0$, there is $c\in\{0,\ldots,p-1\}$ such that $\sum_j\omega(j-c)M_j\ne0$, where $\omega(0)=0$ and $\omega$ is the Teichmüller lift on the units. All nontrivial additive Fourier multipliers of this tame kernel are nonzero Gauss sums. Taking the double primitive of $(u-c)^{p^n-2}$ now gives numerator tending to this nonzero sum and denominator of valuation $n$. If all $M_j$ vanish, choose $c$ using the nonzero vector $B_j$ instead. For $(u-c)^{p^n-1}$ the numerator $\int (u-c)^{p^n+1}d\mu_a$ tends to $\sum_j\omega(j-c)(B_j-cM_j)$ and the denominator again has valuation $n$. Both tests have Gauss norm one on that disk. Extend each by zero on the other disks to obtain the assertion.

On the native integer grid put $y=(\exp(\lambda t)-1)/\lambda$ with $v_p(\lambda)=\tau$, using the prime-to-$p$ stride multiplier $r/\gcd(r,L)$ when needed. This is an overconvergent integral change of coordinate on the unit disk, with overconvergent inverse. For $0\le a<d$ write $y_a=y(a)$ and set
$$
     P(Y)=(d!)^{-1}\prod_{a=0}^{d-1}(Y-y_a).
$$
On each depth-$h-1$ disk $P(y)$ gives an analytic isomorphism to the closed unit disk, also on some slightly enlarged disk. To see this put $Y=y_a+d Z$. For $a'\ne a$, $v_p(y_a-y_{a'})=v_p(a-a')<h-1$ by the exponential isometry. Also
$$
 v_p\!\left(d\prod_{a'\ne a}(y_a-y_{a'})\right)=v_p(d!) .
$$
The equality follows because $\binom{d-1}{a}$ is a $p$-unit (all digits of $d-1$ equal $p-1$). Hence $P(y_a+dZ)$ is a unit multiple of $Z\prod_{a'\ne a}(1+d Z/(y_a-y_{a'}))$. All nonconstant factors in the product are congruent to one modulo the maximal ideal. This map and its inverse are analytic on a disk of radius strictly greater than one, by the contraction mapping principle on a sufficiently small enlargement. For $d=1$ the product is empty. The map from $u$ to $(y(a+du)-y_a)/d$ has the same analytic isomorphism property directly.

Every overconvergent function on the disjoint union can therefore be written
$$
            \sum_{e=0}^{d-1} y^e A_e(P(y))
$$
with overconvergent $A_e$ on the unit disk. Their unit-disk Gauss norms are bounded by a fixed multiple of that of the tuple. In fact use the inverse roots $Y_a(V)$ on the $d$ disks and invert the Vandermonde matrix $(Y_a(V)^e)_{a,e}$. Its differences are fixed nonzero $y_a-y_{a'}$ times analytic units on the closed disk: the errors have size at most $|d|$ there. The same formula gives convergence on a slightly larger disk. The inverse matrix has finite norm depending only on the fixed disks and coordinate.

It follows that for some $e<d$ the sequence
$$
                         c_n=\nu(y^e P(y)^n)
$$
is unbounded. Otherwise applying the displayed representation and passing to polynomial truncations of the $A_e$ would bound $\nu$ by the Gauss norm on the entire union, contradicting the subdisk tests. Moreover $|c_n|_p=O_{p,L,d}((n+2)^2)$. On each local unit disk the test has Gauss norm at most one. On a fixed slightly larger disk of radius $R$ it has norm at most $R^{C(n+1)}$ for a fixed $C$. Expand in the local coordinate and split the degree at $2C(n+1)$, using the monomial estimate on the initial part and the geometric tail on the rest.

## Accessing the upper bound on the original integer grid

As in the first-layer comparison, take a sequence of radii increasing to one on which the maximum of $|c_n|_p\rho^n$ occurs at a unique $N$. These $N$ tend to infinity and $v_p(c_N)$ is eventually negative. For $m=N+1$ the anti-diagonal of $(c_{i+j})_{0\le i,j\le N}$ is the unique largest determinant term after inserting the weights; its valuation before weighting is $m v_p(c_N)$.

The original analytic grid consists of $\lambda^2\nu(Z^{x+y})$ with $Z=\exp(\lambda t)$ and nonnegative integer $x,y$. The polynomials $\lambda y=Z-1$ and
$$
       K(Z)=\lambda^d d!\,P(y)
                 =\prod_{a=0}^{d-1}(Z-\exp(\lambda a))
$$
have integral coefficients. Use the row tests $(\lambda y)^e K(Z)^i$ and column tests $K(Z)^j$, for $0\le i,j<m$. These operations take integral linear combinations of integer-grid rows and columns of a finite rectangle. By Cauchy–Binet the valuation of their determinant is at least the minimum valuation of the analytic size-$m$ minors of that rectangle, hence at least $v_{\mathfrak p} J_m(L)$. This last comparison uses the original shift of both lists by large multiples of $p^t$ and clears the ordinary inner ball before passing to the nonzero analytic determinant. It also holds when the displayed rectangle includes a zero index or sums below $2m$. The valuation of the transformed determinant is exactly
$$
            (d\tau+b)m(m-1)+(e+2)\tau m+m v_p(c_N).
$$
This proves (1).

## The extra lower contribution at a native stride

Assume $r\mid L$, so that all the original indices are on this very native grid. In the polynomial variable $Y$ put $Q(Y)=d!P(Y)$ and use the monic polynomial of each degree $i$,
$$
 M_i(Y)=Q(Y)^{\lfloor i/d\rfloor}Y^{i\bmod d},
      \qquad B_i(Y)=(d!)^{-\lfloor i/d\rfloor}M_i(Y).
$$
The $B_i(y)$ are integral in Gauss norm on each disk. The same polynomial-growth argument as above gives
$$
             |\nu(B_i(y)B_j(y))|_p\ll_{p,L,d}(i+j+2)^2 .
$$
The change from ordinary monomials $Y^i$ to the monic $M_i$ is unit triangular over the integers of the coefficient field. In the expansion of $Z^x=(1+\lambda y)^x$ on the $B_i(y)$, the coefficient of $B_i$ consequently has valuation at least
$$
                     \tau i+b\lfloor i/d\rfloor .
$$
This holds uniformly for all nonnegative integers $x$: the coefficient only receives contributions from degrees $i'\ge i$ with valuations at least $\tau i'$. The same holds for every column index.

For a size-$m$ analytic minor use both expansions and Cauchy–Binet. In each term the row and column degree lists are strictly increasing. The pairing determinant on these degrees loses at most a fixed constant times
$$
             \sum_{i\ {\rm in\ rows}}\log(2+i)
                   +\sum_{j\ {\rm in\ columns}}\log(2+j)
$$
in valuation, by the preceding polynomial moment estimate and the ultrametric inequality. The linear lower bound $(\tau+b/d)i-b$ for the coefficient valuation dominates this logarithmic loss monotonically from a fixed index on. Summing over the two lists shows that every analytic minor has valuation at least
$$
                (\tau+b/d)m^2-O_{p,L,d}(m\log(2m)).
$$
For example one can sum the increasing minorant of $(\tau+b/d)i-b-C\log(2+i)$ at $i=0,\ldots,m-1$ on each side; finitely many initial terms affect the fixed error only.

At inert primes this applies directly to the actual positive-weight entries. At an ordinary prime, in the prescribed tail $s=x+y\ge2m$ each discarded inner-ball entry has valuation at least $Ls-2v_p(s)-O(1)\ge 2Lm-O_{p,L}(\log(2m))$. In the determinant expansion a term using $m-u$ such entries retains a size-$u$ analytic minor. Use $L\ge\tau+b/d$, which holds since $90\mid L$, $p>3$ and $b/d<1/(p-1)$. The combination of the analytic bound and the entry bounds has quadratic part at least $(\tau+b/d)(u^2+2m(m-u))\ge(\tau+b/d)m^2$. This holds for every allowed choice of lists, and proves (2) for the ordinary matrix as well.

There is an exact calibration for a bounded measure supported in a single disk $a+p^s\mathbf Z_p$. Write its Amice transform as $(1+T)^a F_1((1+T)^{p^s}-1)$. If it has both zero moments globally and its first nonzero cyclotomic value occurs at order $p^{s+1}$, the restricted measure in the scaled coordinate has both zero moments and a nonzero first-layer Fourier value. Multiplication of the Hankel kernel by $\exp(a\lambda(x+y))$ is a row and column unit scaling. The effective weight parameter for $F_1$ is $p^s\lambda$. Thus its analytic integer-grid ideal has lower limit exactly $\tau+s$ by the first-layer upper proof and the ordinary analytic Vandermonde lower proof at this scale. This applies, for example, to $((1+T)^{p^s}-1)^2$. For the general physical measure, (1) uses all $d$ disks at once, with their full finite algebra basis. Neither the single-disk calibration nor a nonzero primitive value of the full measure identifies a physical restriction with an individual summand of the original determinant.


## 补证：A logarithmic average at one common matrix size

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-logarithmic-average-in-the-common-matrix-size-for-the-original-hankel-numerator-ideals.md)。以下保留全部证明正文。

# A logarithmic average in the common matrix size for the original Hankel numerator ideals

Let $J_m(L)$ be the original physical numerator ideal for $E_{225}/E_{5625}$ in its size-$m$ tail at fixed stride $90\mid L$. Put $e_{m,\mathfrak p}=v_{\mathfrak p}J_m(L)$, with $v_p(p)=1$ at the fixed good, unramified coefficient places. As in [the original numerator ideal, definition (2)](../notes/2026-12-10-the-integer-numerator-ideal-of-the-original-hankel-minors-at-all-primes-and-both-native-reductions.md), take each numerator in lowest terms and omit its factors in the fixed set $S$ before taking the ideal sum. Throughout this note $\log {\rm N} J_m(L)=\sum_{\mathfrak p\notin S} e_{m,\mathfrak p}[F_{\mathfrak p}:\mathbf Q_p]\log p$ means this $S$-depleted log norm, with $v_p(p)=1$. Every prime used in the averaging lower bound is outside the same fixed set, apart from the finitely many primes already discarded there. There is a bound on the logarithmic average in the **same integer size $m$** at all primes. Use the [finite prime set $\mathcal P(L)$](../notes/2026-12-10-a-fixed-prime-support-and-an-all-size-quadratic-bound-for-the-numerator-ideals-of-the-original-hankel-matrices.md) and the actual physical ratio at each place. At an infinite usual-primary place define $h$ as the first depth at which a residue disk of its bounded measure has nonzero zeroth or first moment. Write $d=p^{h-1}$, $b=(d-1)/(p-1)$ and $\tau=1+v_pL$. Then
$$
 \limsup_{X\to\infty}\frac1{\log X}
     \sum_{m\le X}\frac{e_{m,\mathfrak p}}{m^3}
       \ \le\ (d\tau+b)\,\frac{p-p^{-1}}{2\log p}.                  \tag{1}
$$
At a finite whole usual-primary place the local contribution is zero. In particular the capacity $C(L)=\liminf_m \log {\rm N}J_m(L)/([F:\mathbf Q]m^2)$ satisfies
$$
 C(L)\ \le\ \frac1{[F:\mathbf Q]}
   \sum_{\substack{p\in\mathcal P(L),\,\mathfrak p\mid p\\
              \#\Sha(E_{225}/\mathbf Q)[p^\infty]=\infty}}
       [F_{\mathfrak p}:\mathbf Q_p]\,(d\tau+b)\frac{p-p^{-1}}2 .     \tag{2}
$$
The sum is restricted to the same places outside the fixed normalization set. In contrast to choosing separate record sizes at different primes, (2) furnishes an upper bound for one global ideal sequence. The remaining dependence on the primes and their first active depths has not been bounded uniformly in $L$ at the [split-prime averaging threshold](../notes/2026-12-10-averaging-the-stride-of-the-original-hankel-numerator-ideal-over-ordinary-primes.md).

## Moments on the finite union of disks

We retain the original integer analytic subgrid from [the residue-disk bounds](../notes/2026-12-10-the-residue-disks-of-a-twice-integrated-physical-measure-and-the-two-local-hankel-bounds.md). Namely $\lambda$ has valuation $\tau$ and already incorporates the $p$-unit factor $(p-\chi_K(p))/\gcd(L,p-\chi_K(p))$. Write $\mu$ for the bounded measure and $\nu(f)=\int I^2f\,d\mu$, where $I^2$ takes two primitives in the variable $t$. On every disk $A=a+d\mathbf Z_p$ both lower moments vanish, so the two integration constants can be chosen independently there. The exponential coordinate and the polynomial parameter are
$$
  y(t)=\frac{\exp(\lambda t)-1}{\lambda},\qquad
  v=P(y)=\frac{\prod_{a=0}^{d-1}(y-y(a))}{d!}.
$$
On the full closed disk above $A$, the parameter $v$ is an isomorphism to the unit disk with overconvergent inverse $t=t_A(v)$, taking $v=0$ to $a$. The cited finite free algebra argument supplies some fixed integer $0\le e<d$ for which $c_n=\nu(y^e v^n)$ is unbounded in $p$-adic absolute value, and $|c_n|_p\ll(n+2)^2$.

At all actual integer arguments $t=a+du$ the reduction of $v$ belongs to $\mathbf F_p$. Indeed the variable $(y(a+du)-y(a))/d$ reduces to $u$, and every other factor $(y(a)-y(a'))/(a-a')$ reduces to one. The leading unit in $P$ on this disk reduces to the rational unit $d\prod_{a'\ne a}(a-a')/d!$. There are finitely many such disks. All the coordinates lie in a complete discrete valuation field with finite absolute ramification index (an unramified completion is allowed). Thus on the integer arguments with $v$ a unit, $v/\omega(\bar v)$ lies uniformly in $1+\mathfrak m$. For positive integers $j$ this implies
$$
         |v^j-\omega(\bar v)^j|_p\ll_p p^{-v_p(j)} .
$$
One can first raise a principal unit to a fixed power of $p$ to enter the exponential isometry disk and adjust the constant for the finitely many smaller valuations. On the other arguments $|v|_p$ is uniformly bounded below one. Put $\omega(0)=0$ and use only positive exponents.

In the coordinate $v$ expand on each disk
$$
 y(t_A(v))^e t_A'(v)=\sum_{\ell\ge0} a_{A,\ell}v^\ell,\qquad
 t_A(v)y(t_A(v))^e t_A'(v)=\sum_{\ell\ge0} b_{A,\ell}v^\ell .
$$
The coefficients are bounded in absolute value by $C R^{-\ell}$ for some $R>1$. Taking the double primitive based at $a$ is integration of $(t-t')y(t')^e v(t')^n\,dt'$ from $t'=a$ to $t'=t$. Termwise integration therefore gives
$$
 c_n=\sum_{\ell\ge0}\frac{1}{n+\ell+1}
       \sum_A\int_A (t\,a_{A,\ell}-b_{A,\ell})
                       v(t)^{n+\ell+1}\,d\mu(t).                      \tag{3}
$$
This equality is in the original marked measure and converges for each $n$, by the exponential coefficient decay.

For $\sigma$ a residue class modulo $p-1$ define $B_{\ell,\sigma}$ by replacing $v^{n+\ell+1}$ in the inner sum in (3) with the function on units $\omega(\bar v)^\sigma$ extended by zero. Some $B_{\ell,\sigma}$ is nonzero. Otherwise the unit estimate above, and exponential decay in $j=n+\ell+1$ on the nonunits, bound the $\ell$-term uniformly in $n$ by $C'R^{-\ell}$ after division by $j$. This would bound $c_n$. In particular it is actual nonvanishing after summation over all the marked disks that is used below.

## Newton maxima with a fixed asymptotic ratio

Fix a real $K>0$ and for each positive integer $H$ weigh the $n$-th coefficient by
$$
                    p^{-H}|c_n|_p\exp(-K n/p^H).
$$
For the $\ell$-term in (3) set $u=(n+\ell+1)/p^H$. It is a positive element of $\mathbf Z[1/p]$. After this weighting the term is bounded by
$$
              C R^{-\ell}\,p^{v_p(u)}
                  \exp(-K u)\exp(K(\ell+1)/p^H).                    \tag{4}
$$
These bounds are uniform also for $K$ in any fixed compact subinterval of $(0,\infty)$. For large $H$ the last factor absorbs at most half the exponential decay in $\ell$. Since $p^{v_p(u)}\le u$ for positive $u\in\mathbf Z[1/p]$, all terms exceeding any fixed positive threshold have bounded $\ell$ and $u$ bounded both above and away from zero. Then (4) bounds their denominators as well: $p^{v_p(u)}$ is bounded away from zero. Thus the significant pairs $(\ell,u)$ belong to a fixed finite set, independent of $H$. This controls the full infinite sum, by the ultrametric inequality.

For a fixed pair, evaluate at the integer $n=u p^H-\ell-1$ for large $H$. If $\ell'\ne\ell$ is fixed, $v_p(n+\ell'+1)$ eventually equals $v_p(\ell'-\ell)$, so its normalized contribution tends to zero. The uniform tail bound treats the remaining $\ell'$. In the designated term the exponent $u p^H$ tends to zero $p$-adically; its residue class modulo $p-1$ is fixed since $p\equiv1\bmod(p-1)$. Denote that class by $\bar u$, using the inverse of $p$ modulo $p-1$ for the denominator of $u$. The limit of the weighted absolute value at these indices is exactly
$$
                    p^{v_p(u)}|B_{\ell,\bar u}|_p\,e^{-Ku}.          \tag{5}
$$
Indeed on units the power tends uniformly to its Teichmüller value and on nonunits it tends uniformly to zero. If this limit is positive the other terms cannot cancel it. There is such a pair, by the nonzero $B$ and the availability of a positive integer in every residue class.

Choose $K$ outside the countable set where two nonzero expressions (5) with different $u$ are equal. A positive maximal limiting weight is attained, by (4), and all pairs attaining it have a single $u_*>0$. It follows that every maximizing index for the actual weights has the form $u_*p^H+O(1)$ for all sufficiently large $H$. To see this, keep a threshold strictly below the positive maximum and use the fixed finite list from (4). Each of the competitors on that list has the limit (5), and distinct $u$ have a strict gap at the maximum. If needed, perturb $K$ to $K_H\to K$ to avoid ties between distinct actual indices at each $H$. There are countably many tie values, and the same finite-list proof and strict gap remain valid. We have thus obtained a unique Newton maximum for each sufficiently large integer $H$ at $N_H=u_*p^H+O(1)$. Its absolute coefficient value satisfies $|c_{N_H}|_p\asymp p^H$.

## Using the same integer sizes at every prime

Write $m_H=N_H+1$. The exact anti-diagonal determinant calculation on the tests $(\lambda y)^e(\lambda^d d!P(y))^i$ and $(\lambda^d d!P(y))^j$ gives a valuation
$$
             (d\tau+b)m_H(m_H-1)+(e+2)\tau m_H
                              +m_H v_p(c_{N_H}).                       \tag{6}
$$
Let $E_m$ be the minimum for all size-$m$ minors of the infinite integral native analytic grid. Every test in (6) is an integral row or column combination on a finite rectangle. Hence $E_{m_H}\le(d\tau+b)m_H^2+O_{p,L,d}(m_H\log(2m_H))$. The actual $e_{m,\mathfrak p}$ is at most $E_m$: shift the analytic lists through positive integer arguments in the original tail. At ordinary primes the inner-ball error at the shifted argument $s'$ has valuation at least $L(r/\gcd(L,r))s'-2v_p(s')-O(1)$ and hence tends to zero in the coefficient field.

The analytic $E_m$ are convex, by the finite-rectangle Smith construction in [the first-layer comparison](../notes/2026-12-10-smith-invariants-and-a-sharp-lower-limit-from-the-first-cyclotomic-layer-of-the-original-hankel-ratio.md). Between $A=m_H$ and $B=m_{H+1}$ they are bounded above by the chord between the bounds for these endpoints. Thus for $A\le m\le B$,
$$
 E_m\le (d\tau+b)((A+B)m-AB)+O_{p,L,d}(A\log(2A)),
 \qquad B=p A+O_{p,L,d}(1).
$$
Summing this inequality after division by $m^3$ over one such interval gives at most
$$
                    (d\tau+b)\,\frac{p-p^{-1}}2+O_{p,L,d}(\log(2A)/A).
$$
This is obtained by integrating $((1+v)x-v)/x^3$ over $1\le x\le v$, where $v=B/A$, and bounding the Riemann sum error by $O_p(1/A)$. Up to $X$ there are $(\log X)/\log p+O_{p,L,d}(1)$ complete intervals; the last partial interval is bounded by a full interval since the exponents are nonnegative. This proves (1). The support is finite at fixed $L$ independently of $m$, so the field-normalized sum of (1) bounds the same logarithmic average of $\log {\rm N}J_m(L)/([F:\mathbf Q]m^2)$. Its lower limit is at most that average upper bound, proving (2).

Mere nonvanishing in many angular classes need not give more Newton indices in one multiplicative interval. For example take $d=1$, $y=(\exp(\lambda t)-1)/\lambda$ and $\mu=\delta_0-2\delta_1+\delta_2$, away from $p=2,3$. The coefficient with $\ell=0,\bar u=1$ in (5) is a unit: modulo $p$ the relevant first moment is $-2+4=2$. All the $B_{\ell,\sigma}$ are integral: in (3) the two factors on this disk are $1/(1+\lambda v)$ and $\log(1+\lambda v)/(\lambda(1+\lambda v))$, both integral. Thus for each fixed $v_p(u)$ the largest weight is attained at $u=p^{v_p(u)}$; every other $u$ of that valuation is larger and has no larger coefficient factor. Many of the other residues give nonzero first moments, for instance whenever $2^\sigma\not\equiv1\bmod p$. Nevertheless this test has only the one geometric family of maximizing scales. This example concerns the Newton comparison and gives no lower bound on the true gaps between good matrix sizes obtained by other tests.


## 补证：The first-layer Hankel pencil on the original grid

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-finite-first-layer-hankel-pencil-and-recurring-large-minors-of-the-original-physical-ratio.md)。以下保留全部证明正文。

# The finite first-layer Hankel pencil and recurring large minors of the original physical ratio

Let $\mathcal F$ be the actual bounded ratio for the two degree-ninety sections of $E_{225}/E_{5625}$ on the integer subgrid for a good prime $p>3$. Write $\mu$ for its Amice measure on $\mathbf Z_p$, $\lambda$ for the exponential parameter with $v_p(\lambda)=\tau=1+v_pL$, and $e_m=v_{\mathfrak p}J_m(L)$. We retain the fixed coefficient marking outside the exceptional set. Suppose that the whole usual primary group is infinite and that $\delta=\operatorname{ord}_T\bar{\mathcal F}(T)<p-1$ is finite. In particular $\delta\ge2$. Put
$$
 m_j=\overline{\mu(j+p\mathbf Z_p)},\qquad
 M_s=\sum_{j\in\mathbf F_p}m_j j^s\quad (s\ge1),\qquad M_0=\sum_j m_j.
$$
These are moments of the physical quotient, with residue values in the marked coefficient field. The reduction of $\mathcal F$ modulo $T^p$ is $\sum_jm_j(1+T)^j$, since $(1+T)^p=1\bmod T^p$ in the residue field. Triangular change from binomial to power moments gives $M_s=0$ for $0\le s<\delta$ and $M_\delta\ne0$.

For every positive $a$ with $2a<p$ define the $a$-square polynomial matrix over the residue field
$$
       K_a(Z)_{ij}=\frac{M_{i+j+2}-Z M_{i+j+1}}{i+j+1},
                 \qquad 0\le i,j<a.                                  \tag{1}
$$
If $\det K_a(Z)\ne0$ then, at every sufficiently large integer $H$, the original grid has sizes
$$
       m_H=a p^H+O_{p,a}(1),\qquad
       e_{m_H}\le \tau m_H^2+O_{p,L,a}(m_H\log(2m_H)).                \tag{2}
$$
When $r=p-\chi_K(p)$ divides $L$, the leading coefficient $\tau$ in (2) is also the lower limit at these sizes. This implication makes no assumption on a single largest angular coefficient.

There are two unconditional choices within the stated first-layer hypothesis:
$$
                             a=\delta-1,\qquad a=\delta.              \tag{3}
$$
For these choices we allow $2a\ge p$ using the divided entries described below. In particular the two scales occur on the physical inert branch whenever the [primitive theta quotient estimate, (7)](R1566-heights-and-galois-orbits-of-the-original-torsion-theta-values.md) applies. There the nonzero first primitive value on the admitted rays gives, for fixed sufficiently small $\eta>0$ and all sufficiently large primes, $\delta\le(5/8+\eta)(p-1)<p-1$. The reference in that height estimate is $B$, with $D_B(0)$ a unit. On the physical row $D_V$ is also a unit; passing from $D_U/D_B$ to $D_U/D_V$ multiplies by $D_B/D_V$, and the fixed target normalization is a unit outside the fixed exceptional set. This preserves the residual order $\delta$. It does not identify the remaining coefficients of the two ratios.

## The exact residues on a block of repeated sizes

Use the [double-primitive functional and coordinate](../notes/2026-12-10-smith-invariants-and-a-sharp-lower-limit-from-the-first-cyclotomic-layer-of-the-original-hankel-ratio.md)
$$
 \nu(P)=\int I^2P(t)\,d\mu(t),\qquad
 y(t)=\frac{\exp(\lambda t)-1}{\lambda},\qquad c_n=\nu(y^n).
$$
The two lower moments of $\mu$ vanish. Write $H_\ell=\sum_{j=1}^\ell j^{-1}$ and $H_0=0$. With the primitive based at zero the inverse $t(v)=\log(1+\lambda v)/\lambda$ gives
$$
   c_n=\sum_{\ell\ge0}\frac{(-\lambda)^\ell}{n+\ell+1}
          \int(t+H_\ell/\lambda)y(t)^{n+\ell+1}\,d\mu(t).            \tag{4}
$$
Indeed $dt/dv=(1+\lambda v)^{-1}$ and the coefficient of $v^\ell$ in $t(v)/(1+\lambda v)$ is $(-1)^{\ell-1}\lambda^{\ell-1}H_\ell$. This is the one-disk specialization of [the common-size moment expansion, (3)](../notes/2026-12-10-a-logarithmic-average-in-the-common-matrix-size-for-the-original-hankel-numerator-ideals.md).

Put $q=p^H$. For $0\le n\le2aq-2$, first suppose $2a<p$. For large $H$ the entries $q c_n$ are integral. Modulo the maximal ideal the only surviving positions are
$$
  n=uq-1:\ \frac{M_{u+1}}u,\qquad
  n=uq-2:\ -\frac{M_u}u,\qquad 1\le u\le 2a .                       \tag{5}
$$
To see the uniformity in $n,\ell$, the numerator coefficient of the $\ell$-th integral has valuation at least $\min(\ell\tau,(\ell-1)\tau-\lfloor\log_p\ell\rfloor)$ for $\ell\ge1$. For $\ell\le q$ the valuation of $n+\ell+1$ is at most $H+1$ for this entire range (and for $a<p$ below). Thus, after multiplying by $q$, all sufficiently large fixed $\ell$ up to $q$ vanish in the residue field. For $\ell>q$ the denominator valuation is at most $\log_p((2a+2)\ell)$ and the exponential coefficient decay again discards the whole tail. For the finitely many remaining $\ell$, when $q\nmid n+\ell+1$ there is a positive extra power from $q/(n+\ell+1)$. Otherwise the exponent is $uq$ and $y(t)^{uq}$ converges uniformly to the Teichmüller $u$-th power on units and to zero off them. For $\ell=0$ its reduced integral with the prefactor $t$ is $M_{u+1}$; for $\ell=1$ the reduced integrand is the negative of this unit power, with sum $-M_u$. All larger $\ell$ vanish. This proves (5), with (5) understood only at indices in range.

For $a<p$ and $2a\ge p$ there is just one additional multiplier with positive valuation among $1\le u\le2a$, namely $u=p$. If $\delta\ge3$, retain in that case the two actual coefficient limits
$$
        \overline{p^{-1}\!\int t\,\omega(\bar t)\,d\mu(t)},\qquad
        \overline{p^{-1}\!\int(-\lambda t-1)\omega(\bar t)\,d\mu(t)}
                                                                         \tag{6}
$$
in place of the two fractions in (5), with $\omega(0)=0$. The numerators are divisible by $p$ because $M_1=M_2=0$ (the good coefficient ring is unramified). At $\ell=2$, after division by $p$, the potentially marginal term is proportional to $\lambda H_2\int\omega(\bar t)\,d\mu/p$, whose reduction is zero because $M_1=0$. For $\ell\ge3$ the bound $(\ell-1)\tau-\lfloor\log_p\ell\rfloor\ge2$ suffices for fixed $\ell$. The uniform tail argument above is unchanged. Uniform convergence at these finitely many fixed $u,\ell$ can be taken modulo $p^2$ before dividing. Thus the whole matrix still has precisely two diagonals per block, with the divided values (6) in the exceptional positions. No equality of divided moments of two different reference quotients is needed.

## Rank after reordering the residue classes

Consider the $aq$-square matrix $(q c_{i+j})$. Order the rows by residue $s$ first, writing $i=Iq+s$ with $0\le I<a$. Order the columns by $t$ first in $j=Jq+q-1-t$, $0\le J<a$. For the closest residue blocks one has
$$
               i+j=(I+J+1)q-1+s-t .
$$
For $s=t$ the block is the constant term $K_0$ of (1); for $t=s+1$ the block is the linear coefficient $K_1$. In the extended range use (6) for the corresponding entries of $K_0,K_1$ when $I+J+1=p$. There is only one wraparound corner, at $s=q-1,t=0$, with multiplier $I+J+2$. It affects at most $a$ rows. Discarding this perturbation leaves the block-triangular Toeplitz matrix of $K_0+ZK_1$ on the truncated polynomial module $(k[Z]/Z^q)^a$, up to reversing the ordering (or taking transposes). Here $k$ is the residue field. Consequently the true residual rank is
$$
             q\,\operatorname{rank}_{k(Z)}(K_0+ZK_1)+O_a(1).          \tag{7}
$$
In fact the polynomial Smith factors are fixed while $q$ grows. Each nonzero factor contributes $q-O_a(1)$ upon reduction modulo $Z^q$, by its finite order at zero; the degrees of their product are at most $a$. Unimodular matrix changes remain invertible, and the wraparound has rank at most $a$.

If the rank over $k(Z)$ is $a$, pick a nonzero residual minor of size $m=aq-O_a(1)$. Its row and column lists inside $0,\ldots,aq-1$ each omit only $O_a(1)$ indices. For the same minor of $(c_{i+j})$, its valuation is $-Hm$. The two triangular differences on the true integer grid produce entries $\lambda^{i+j+2}c_{i+j}$. These are integral combinations on a finite rectangle of the original analytic grid and have the indicated minor of valuation
$$
   \tau\left(2m+\sum_{\text{selected rows}} i+
                     \sum_{\text{selected columns}} j\right)-Hm
                         =\tau m^2+O_{p,L,a}(m\log(2m)).
$$
Cauchy–Binet bounds the analytic determinantal minimum from above by this quantity. The same upper bound holds for the original tail by shifting the integer arguments to infinity, including the vanishing split inner-ball error in the [native comparison](../notes/2026-12-10-a-quadratic-upper-bound-for-the-actual-hankel-numerator-ideals-from-a-cyclotomic-pole-of-the-native-measure.md). This proves (2).

Finally in the constant matrix for $a=\delta-1$ all entries with $i+j<\delta-2$ are zero, and the anti-diagonal $i+j=\delta-2$ is constantly $M_\delta/(\delta-1)\ne0$. Thus the constant determinant of the pencil is nonzero. In the linear coefficient matrix for $a=\delta$ it is the anti-diagonal $i+j=\delta-1$ with entry $-M_\delta/\delta$ which gives a nonzero determinant. This is the top coefficient of the pencil determinant up to the indicated sign. The exceptional entries (6), when present, lie strictly beyond each of these anti-diagonals. If $\delta=2$ the two choices never require the extension for $p>3$. This proves (3).

For $a<\delta-1$ even the first row of (1) vanishes. For example the bounded Amice transform $T^\delta$ has residual order $\delta$, is nonzero at the first primitive character, and has a zero of order at least two at the origin whenever $2\le\delta<p-1$. Taking $\delta$ near $p/2$ meets the stated numerical residual-order bound while exhibiting this entire initial range of singular pencils. Thus that bound, and the rank obtained merely from the first surviving anti-diagonal, do not prove that the good values of $a$ fill most of a multiplicative $p$-interval. The deeper digits of the actual physical matrix or other independent minors can carry information lost in (5).


## 补证：The full quadratic limit at an active first layer

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-residues-of-the-hankel-pade-matrices-and-the-full-quadratic-limit-at-an-active-first-layer.md)。以下保留全部证明正文。

# The residues of the Hankel–Padé matrices and the full quadratic limit at an active first layer

Keep the actual signed or ordinary bounded ratio $\mathcal F$ for the two degree-ninety sections on the integer subgrid of the original $E_{225}/E_{5625}$ comparison. Fix a good $p>3$ outside the finite normalization set, its marked unramified coefficient ring $\mathcal O$ with $v(p)=1$, and $90\mid L$. Write $r=p-\chi_K(p)$ and take the subgrid multiplier $r/\gcd(r,L)$, prime to $p$, if needed. The exponential parameter is $\lambda$ with $\tau=v(\lambda)=1+v_pL$. Write $\mu$ for the actual Amice measure. Assume the whole usual primary group is infinite, so its two lower moments vanish. Define, in the given characteristic-zero marking,
$$
 b_j=\int_{j+p\mathbf Z_p}d\mu,\qquad
 a_j=\int_{j+p\mathbf Z_p}t\,d\mu,\qquad j\in\mathbf F_p .
$$
If at least one of these $2p$ quantities is nonzero, the numerator ideal of the [original positive tail](../notes/2026-12-10-a-quadratic-upper-bound-for-the-actual-hankel-numerator-ideals-from-a-cyclotomic-pole-of-the-native-measure.md) satisfies
$$
 \limsup_{m\to\infty}\frac{v_{\mathfrak p}J_m(L)}{m^2}\le\tau .
 \tag{1}
$$
If $r\mid L$, its native lower bound gives the limit, exactly $\tau$. In particular the same sequence of *all* integer matrix sizes works at every one of the finitely many places in the fixed-stride ideal with an active first layer. The hypotheses hold whenever the physical ratio is nonzero at a first primitive character. They also allow a first derivative on that layer with all its masses zero. No condition on the number of nonzero tame Fourier coefficients is required.

The [first-layer pencil](../notes/2026-12-10-the-finite-first-layer-hankel-pencil-and-recurring-large-minors-of-the-original-physical-ratio.md) read the top two diagonals modulo $p$ for a small block of fixed size $a$. Here $a$ can be arbitrarily large for each fixed $p$. Denominators in the matrix of these blocks can have any valuation down to $-\lfloor\log_p(2a+p)\rfloor$. The gain comes from a left inverse integral on the Gauss disk, provided we allow at most $p-1$ additional block rows. Its proof uses the separately marked residues of a rational derivative.

## A rectangular matrix of divided endpoint moments

Let $K$ be a complete discretely valued field of characteristic zero, with uniformizer $p$. Let $\xi$ range over $d$ units with distinct residues. Give them integral weights $w_\xi$, at least one of which is a unit. Write
$$
 h_i=\frac{\sum_\xi w_\xi \xi^{i+1}}{i+1},\qquad
 S(X)=\sum_{i\ge0}h_i X^{i+1},\qquad
 S'(X)=\sum_\xi\frac{w_\xi\xi}{1-\xi X}.
$$
For each $a\ge1$, put $R=a+d$. The $R$-by-$a$ matrix $H=(h_{i+j})_{0\le i<R,\ 0\le j<a}$ has a left inverse integral over the valuation ring, allowing the entries of $H$ itself to have denominators. Equivalently, for every integral column $x$ with a unit coordinate, some coordinate of $Hx$ has valuation at most zero.

For the latter assertion put $Q(X)=\sum_{j<a}x_j X^{a-1-j}$, of Gauss norm one, and let $P$ be the truncation of $SQ$ through degree $a-1$. The next $R$ coefficients of $SQ$ are the coordinates of $Hx$. If they all belonged to $p\mathcal O_K$, then $E=SQ-P$ would have integral coefficients divisible by $p$ through degree $a+R-1$, with its first $a$ coefficients zero. With $D=\prod_\xi(1-\xi X)$,
$$
 D(E'Q-EQ')=D\bigl(Q^2 S'-P'Q+PQ'\bigr)
 \tag{2}
$$
is a polynomial of degree at most $2a+d-3$. Its entire list of coefficients belongs to $p\mathcal O_K$, since the derivative on the left costs at most one known degree and preserves divisibility. No integrality was needed for $P$ itself.

Consider an open residue disk centered at $X_0=\xi_0^{-1}$ with $w_{\xi_0}$ a unit. The sum of the residues of $S'-(P/Q)'$ inside this disk is $-w_{\xi_0}$. A derivative of a rational function has zero residue at each geometric pole, including poles of any multiplicity. On the other hand this rational function is (2) divided by $DQ^2$. In the coordinate $X-X_0$ take radii $\rho<1$ increasing to one, large enough to enclose all poles in the disk, and avoiding their radii. In a completed algebraic closure one can use radii in its value group. The coefficient of $(X-X_0)^{-1}$ in the resulting Laurent expansion is precisely the sum of those residues, by partial fractions. Its norm is at most $\rho$ times the Gauss norm at $\rho$. Translation by $X_0$ preserves the radius-one polynomial Gauss norm. Therefore both polynomial denominator norms tend to one, while the numerator norm is at most $|p|$. Passing to the limit contradicts the unit residue. This proves the assertion. Applying Smith normal form to an integral multiple of $H$ gives the integral left inverse.

In the application take $K$ to be the completion of the rational function field in $Z$ for its $p$-adic Gauss valuation; its residue field is $k(Z)$, where $k$ is the marked residue field. The endpoint variable $X$ in (2) remains independent of $Z$. If a polynomial matrix approximates $H$ entrywise with error in $p\mathcal O_K$, the same primitive-column assertion applies to that matrix. For a polynomial matrix this yields a left inverse already over the Gauss valuation ring inside the rational function field, before completion: perform Smith reduction in the discrete valuation ring $\mathcal O[Z]_{(p)}$, after clearing the one scalar power of $p$. Thus one can choose a polynomial matrix $B(Z)$ and a polynomial $V(Z)$ with integral coefficients, $\bar V\ne0$, such that
$$
                       B(Z)\widetilde H(Z)=V(Z) I_a
 \tag{3}
$$
for the approximating polynomial matrix $\widetilde H$. These polynomials can depend on $a,p,L$.

## The actual symbol on the first layer

Both total lower moments vanish, so some nonzero residue $j$ has $(a_j,b_j)\ne(0,0)$. Set
$$
 \kappa=\min_{j\ne0}\{v(a_j),v(b_j)\},\qquad
 y(t)=(\exp(\lambda t)-1)/\lambda,\qquad
 \vartheta(Z)=\log(1+\lambda Z)/\lambda .
$$
For $\omega_j$ the Teichmüller lift of $j\ne0$, put
$$
 w_{\omega_j}(Z)=
       \frac{a_j-\vartheta(Z)b_j}{p^\kappa(1+\lambda Z)}.
 \tag{4}
$$
We may take all $d=p-1$ endpoints. The weights are integral in the Gauss ring, and at least one is a unit because $\bar\vartheta(Z)=Z$. In particular the mass and first moment at the same endpoint are retained separately even if their reductions there are proportional as scalars. Let $H(Z)$ be the rectangular matrix above with weights (4).

For the genuine double-primitive functional $\nu(P)=\int I^2P(t)\,d\mu(t)$ define $c_n=\nu(y^n)$. In the [exact moment expansion, (4)](../notes/2026-12-10-the-finite-first-layer-hankel-pencil-and-recurring-large-minors-of-the-original-physical-ratio.md) its term for $\ell$ is
$$
 \frac{\int (A_\ell t+B_\ell)y(t)^{n+\ell+1}\,d\mu(t)}
      {n+\ell+1},\qquad
 \sum_{\ell\ge0}(A_\ell t+B_\ell)Z^\ell
                 =\frac{t-\vartheta(Z)}{1+\lambda Z}.
 \tag{5}
$$
All $A_\ell,B_\ell$ are integral, including at $\ell=1$. Their valuations grow at least $(\ell-1)\tau-\lfloor\log_p\ell\rfloor$ for $\ell\ge1$. Fix $a$ and $R=a+d$. Write $q=p^h$ and take $h\to\infty$ with $0\le n<(R+a)q$. The entries to be approximated now are $q c_n/p^\kappa$, without assuming that they are integral. The following reductions are all in the additive sense of an error belonging to $p\mathcal O$.

First truncate (5) at a fixed $J=J(p,a,\kappa)$ with error in $p\mathcal O$ after the indicated scaling, uniformly in $n$ for sufficiently large $h$. For $\ell\le q$ one has $v(n+\ell+1)\le h+\log_p(R+a+2)$, which together with the coefficient bound proves the assertion past a fixed $J$. For $\ell>q$ use $v(n+\ell+1)\le\log_p((R+a+2)\ell)$ and the same coefficient decay. Enlarge $J$ if necessary so that truncating the symbol $H(Z)$ at $Z^J$ also has Gauss error in $p\mathcal O_K$. This is possible because all its finitely many divisors $i+j+1$ are fixed.

For the finitely many $\ell\le J$ put $N=n+\ell+1$. If $q\nmid N$ and $v(N)\le h-\kappa-1$, the factor $q/(p^\kappa N)$ already has positive valuation. If $q\nmid N$ and $v(N)>h-\kappa-1$, the integer $N$ is divisible by an unbounded power of $p$. Uniformly on units, $y(t)^N$ can be replaced by $\omega_{\bar t}^{N}$ to precision higher than $\kappa+1$ for large $h$, since $y(t)\equiv t\bmod p$. Off the units the integrand is negligible to the same precision. The resulting integral is divisible by $p^\kappa$ by the definition of $a_j,b_j$. Since $v(q/N)\ge1$, this entire term again lies in $p\mathcal O$. This also covers exact positive first-layer depths when every endpoint quantity was initially divisible by $p$.

If $N=u q$, then $u$ ranges through a fixed finite set of positive integers. The same Teichmüller replacement to precision $\kappa+v(u)+1$ gives the entry
$$
  \frac{1}{u p^\kappa}
     \sum_{j\ne0}(A_\ell a_j+B_\ell b_j)\omega_j^u
              \pmod {p\mathcal O}.                                   \tag{6}
$$
Here $\omega_j^{q}=\omega_j$, since the endpoints come from the rational residue classes $\mathbf F_p$. The storage of the section coefficients in the unramified marked ring does not change this identity. Formula (6) is exactly the coefficient of degree $\ell$ of the $(I,J')$ block of $H(Z)$ for $u=I+J'+1$.

## Transfer of the integral inverse to growing actual minors

Order the rows of the $(Rq)$-by-$(a q)$ matrix $(q c_{i+j}/p^\kappa)$ by writing $i=I q+s$, and the columns by $j=J'q+q-1-t$, with $0\le s,t<q$, $0\le I<R$, $0\le J'<a$. In the ordinary band $t=s+\ell$ in (6) one has $u=I+J'+1$. For $q>J$ the only other band comes from wrapping across the end of this ordering. It is supported on at most $J$ terminal residue blocks of rows, so its rank over the coefficient field is bounded independently of $h$. With $S_q$ the nilpotent one-step shift in the indicated ordering and $\widetilde H$ the polynomial truncation through $J$, the matrix has the form
$$
              \widetilde H(S_q)+p\,E_q+C_q ,
 \tag{7}
$$
where $E_q$ is integral entrywise and $\operatorname{rank}C_q=O_{p,a,\kappa}(1)$. This assertion uses the complete set of original indices. The wraparound entries themselves can have denominators.

Multiply (7) on the left by the integral operator $B(S_q)$ of (3). The result is $V(S_q) I_a$ plus a multiple of $p$ with integral coefficients and a bounded-rank perturbation. To remove the latter, use a unimodular row operation putting all of its potentially nonzero rows into the first $\operatorname{rank}C_q$ rows, then discard those rows. Such a transformation exists even when its entries had denominators, by saturation of the left annihilator over a DVR. The remaining integral matrix has residual rank at least
$$
                     a q-a\,\operatorname{ord}_0(\bar V)
                            -O_{p,a,\kappa}(1).
$$
Indeed multiplication by $\bar V$ on $k[Z]/Z^q$ has cokernel of dimension $\min(q,\operatorname{ord}_0(\bar V))$. Left multiplication by an integral matrix cannot decrease the minimum valuation of all minors of a given size, by Cauchy–Binet. Consequently the original matrix in (7) has a minor of size $m_h=a q-O_{p,a,\kappa}(1)$ of valuation at most zero. For the unscaled $c_{i+j}$ its valuation is at most $(\kappa-h)m_h$.

On the integer grid, finite differences in both indices take $f(i+j)$, for $f(s)=\mathcal F(\exp(\lambda s)-1)/s^2$, to $\lambda^{i+j+2}c_{i+j}$. These differences are integral row and column operations on the full rectangle. The sum of the selected row and column indices plus $2m_h$ is at most $m_h^2+d q m_h+O_{p,a,\kappa}(m_h)$, by using the largest $m_h$ indices in $0,\ldots,Rq-1$ and in $0,\ldots,a q-1$. Write $E_m^{\rm an}$ for the minimum valuation of a nonzero $m$-minor on the entire analytic grid. This proves
$$
 E_{m_h}^{\rm an}\le \tau(1+d/a)m_h^2+
                            O_{p,L,a,\kappa}(m_h\log(2m_h)).           \tag{8}
$$
The analytic grid is integral because $\mathcal F$ is integral with a double zero and $(\exp(\lambda s)-1)/s$ is integral. Its determinantal minima are nondecreasing, by expansion of minors. Every true tail exponent is at most the corresponding analytic minimum by shifting the integer arguments to infinity through $p$-adically vanishing displacements. In the split case the omitted inner-ball term has valuation at least $L(r/\gcd(r,L))s-2v_p(s)-O_{p,L}(1)$ on these shifts, as in the original comparison.

Finally fix $A\ge1$. For each large $m$, choose $h$ so $Aq\le m<pAq$, and take $a=\lfloor m/q\rfloor+2$. Only finitely many $a$ occur while $m$ tends to infinity with $A$ fixed. Thus the witness in (8) has $m_h\ge m$ eventually and $m_h/m\le1+2/A$. Bound $v_{\mathfrak p}J_m(L)$ by $E_m^{\rm an}\le E_{m_h}^{\rm an}$, then let $A\to\infty$ to obtain (1).

For a fixed stride the original numerator ideals have support in a common finite set outside their fixed normalization set. On a finite subset of active places, (1) bounds the limsup of the sum of their local contributions by the sum of $\tau\log N\mathfrak p$ there. At native active places with the whole usual primary group infinite this sum has the asserted actual limits. A prime whose first level has no mass or first moment needs a deeper-disk argument. The result does not bound the total weighted size of the support as $L$ varies or settle infinitude of study primes.

## 补证：Simultaneous active disks in the original determinantal ideal

完整补证原稿见 [来源笔记](../notes/2026-12-10-simultaneous-active-disks-in-the-full-determinantal-ideal-of-the-ordinary-and-signed-hankel-ratios.md)。以下保留全部证明正文。

# Simultaneous active disks in the full determinantal ideal of the ordinary and signed Hankel ratios

Use the physical ratio, the positive-tail ideal $J_m(L)$ outside the fixed normalization set, and the good marked prime $p>3$ of [the endpoint residue theorem](../notes/2026-12-10-the-residues-of-the-hankel-pade-matrices-and-the-full-quadratic-limit-at-an-active-first-layer.md). Suppose the entire usual primary group is infinite. Let $h$ be the least positive integer for which at least one residue disk has nonzero mass or first moment for the bounded original ratio measure $\mu$. Put
$$
 d=p^{h-1},\qquad b=v_p(d!)=(d-1)/(p-1),\qquad \tau=1+v_p L.
$$
Call a parent disk modulo $d$ active if some child modulo $pd$ has nonzero mass or first moment in characteristic zero; write $s$ for the number of active parents. Thus $1\le s\le d$. We prove, on the same original integral grid,
$$
 \limsup_{m\to\infty} \frac{v_{\mathfrak p}J_m(L)}{m^2}
                   \le \frac{d\tau+b}{s}.
 \tag{1}
$$
If all $d$ parents are active and $p-\chi_K(p)\mid L$, the [native lower bound, (2)](../notes/2026-12-10-the-residue-disks-of-a-twice-integrated-physical-measure-and-the-two-local-hankel-bounds.md) makes this a limit equal to $\tau+b/d$. The hypothesis uses the actual child sums on each specified parent. Existence of an individual nonzero raw coefficient on a finer layer need not make that child sum nonzero. In (1) even one active parent yields an upper bound for every large matrix size.

## Interpolation on all parent disks

Use $y=(\exp(\lambda t)-1)/\lambda$, with the native subgrid multiplier when necessary, and $Z=\exp(\lambda t)$. For $0\le A<d$ set $y_A=y(A)$ and
$$
 v=P(y)=\frac{\prod_{A=0}^{d-1}(y-y_A)}{d!},\qquad
 K(Z)=\lambda^d d!\,P(y)=\prod_{A=0}^{d-1}(Z-\exp(\lambda A)).
$$
On the disk $t=A+du$ the coordinate $v$ has an integral analytic inverse $u=T_A(v)$ converging on a slightly enlarged disk, with $T_A(0)=0$ and with reduction a nonzero scalar times $v$. The reduction of $v$ on this disk really labels its $p$ children by $\mathbf F_p$. Indeed $y(t)-y(A)$ divided by $d$ reduces to $u$, and $(y_A-y_B)/(A-B)$ is congruent to one for $A\ne B$. The remaining slope is the reduction of the rational unit $d\prod_{B\ne A}(A-B)/d!$. Write $Y_A(v)=y(A+dT_A(v))$. The inverse of the Vandermonde matrix with entries $Y_A(v)^e$, $0\le e<d$, has entries convergent on a fixed slightly enlarged disk in $v$. The proof and the nonvanishing valuation of every difference are given in the [disk algebra of the original double primitive](../notes/2026-12-10-the-residue-disks-of-a-twice-integrated-physical-measure-and-the-two-local-hankel-bounds.md). In particular, for each parent, active or otherwise, the function $\mathbf1_A$ on the disjoint union is represented there by
$$
                 \mathbf1_A=\sum_{e<d} y^e \sum_{j\ge0}\alpha_{A,e,j}v^j,
 \qquad |\alpha_{A,e,j}|_p\le C R_0^{-j},\quad R_0>1 .
 \tag{2}
$$
Both constants are fixed with $p,L,h$. The denominators in this inverse Vandermonde are allowed.

Because each parent has zero mass and first moment, $\nu(Q)=\int I^2Q\,d\mu$ is the sum of its separate disk functionals $\nu_A$. In $u=(t-A)/d$ the latter is $d^2$ times the functional defined by taking two primitives in $u$. For $0\le e\le2d$, following the change of coordinate in each such primitive gives the useful linear bound
$$
                  |\nu_A(y^e v^n)|_p\le C_1(n+1),\qquad n\ge0 .
 \tag{3}
$$
In fact in the integral of $(u-u')Y_A(v')^e(v')^n\,du'$ the coefficients of $Y_A(v')^e T_A'(v')$ and of $T_A(v')Y_A(v')^e T_A'(v')$ decay geometrically. The term of degree $\ell$ is divided only by $n+\ell+1$. Its reciprocal has norm at most $n+\ell+1$, and $u,v$ are integral on every child. The two basepoint constants disappear by the separate moment equalities. This proves (3) with $d^2$ included.

For $\mathbf1_A$ let $\Phi_{A,J}(y)$ denote the finite truncation of (2) at $j=J$. For any fixed integer $a\ge1$ write $R=a+p-1$ and $q=p^H$. Given any fixed extra precision $c$, one may choose $J$ independent of $H$ so that, for every pair of parents and $n<(R+a)q$,
$$
 q\Big(\nu(\Phi_{A,J}\Phi_{B,J}v^n)
                  -\mathbf1_{A=B}\,\nu_A(v^n)\Big)\in p^c\mathcal O .
 \tag{4}
$$
To check this, expand the difference of products using both full series (2). Each omitted summand has at least one of $j,j'$ greater than $J$. By (3) its norm after the factor $q$ is at most
$C_2 R_0^{-(j+j')}(n+j+j'+1)/q$ in ordinary real notation. The bound tends uniformly to zero as $J$ grows, since $n/q<R+a$. The series converge for the primitive, and the full product is exactly $\mathbf1_{A=B}\mathbf1_A$. This pays the approximation on every inactive parent as well as every active one.

## Left inverses and minors of the common integer grid

On the $A$-th parent and for $j\in\mathbf F_p^\times$, define
$$
 B_{A,j}=\int_{\bar v=j}d\mu_A,\qquad
 A_{A,j}=\int_{\bar v=j}u\,d\mu_A,
$$
where $\mu_A$ is the actual restriction expressed using $u$. On every active parent at least one of these quantities for $j\ne0$ is nonzero, since both sums including $j=0$ vanish. Let $\kappa_A$ be their minimum valuation. In the Gauss field on a new variable $W$ form
$$
 w_{A,j}(W)=\frac{T'_A(W)\bigl(A_{A,j}-T_A(W)B_{A,j}\bigr)}{p^{\kappa_A}} .
 \tag{5}
$$
These weights are integral, and at least one is a unit for each active $A$: the reduction of $T_A$ is a nonconstant linear function and its derivative is a unit. The endpoints $\omega(j)$ have distinct residues. The Padé residue argument therefore gives an integral left inverse of the $(a+p-1)$-by-$a$ matrix with $(i,j')$ entry $\sum_{j\ne0} w_{A,j}(W)\omega(j)^{i+j'+1}/(i+j'+1)$, in the completed Gauss valuation ring, and of any sufficiently accurate polynomial truncation.

More explicitly, order the $Rq$ local rows and $a q$ columns by their indices modulo $q$, with the column residues reversed. The matrix of $(q/(d^2 p^{\kappa_A}))\,\nu_A(v^{i+j'})$ is the nilpotent-shift evaluation of such a polynomial matrix modulo an integral multiple of $p$ and a perturbation of rank bounded independently of $H$. This is the [endpoint residue theorem, (5)–(7)](../notes/2026-12-10-the-residues-of-the-hankel-pade-matrices-and-the-full-quadratic-limit-at-an-active-first-layer.md) in the coordinate $T_A$. Its expansion has coefficient series $T'_A(W)(u-T_A(W))$ in place of $(t-\vartheta(W))/(1+\lambda W)$. Its coefficients are again integral and decay geometrically. For $q\nmid n+\ell+1$ use the trivial factor $q/(n+\ell+1)$ until the valuation of $n+\ell+1$ is greater than $H-\kappa_A-1$. Beyond that threshold the endpoint integrand can be replaced by its Teichmüller value to precision exceeding $\kappa_A+1$; the sums $A_{A,j},B_{A,j}$ then pay $p^{\kappa_A}$. For $n+\ell+1=kq$ the same replacement, to the fixed precision $\kappa_A+v_p(k)+1$, gives the coefficient of (5) divided by $k$. Geometric coefficient decay handles the entire remaining tail. This checks the normalization even when every nonzero actual child moment is nonunit.

Take the direct sum over the $s$ active parents. Apply (4) with $c>2v_p(d)+\max_A\kappa_A$. The resulting direct-sum matrix can be replaced, modulo an entrywise multiple of $p$, by the *actual* rectangular matrix with rows $(A,i)$, columns $(B,j')$, and entries
$$
             \frac{q}{d^2p^{\kappa_A}}
                   \nu(\Phi_{A,J}\Phi_{B,J}v^{i+j'}) .
 \tag{6}
$$
Use the integral polynomial left multipliers from the endpoint theorem on its diagonal blocks. Their products on the approximating diagonal blocks are multiplications by polynomials with nonzero reductions in the nilpotent-shift module. Their total residual rank is $s a q-O_{p,L,h,a}(1)$, even after clearing the finitely many wraparound rows. The perturbation in (4) is a multiple of $p$ after every left multiplier. Saturating the annihilator of the bounded-rank correction and applying Cauchy–Binet therefore shows that (6) has a minor of size $m=s a q-O_{p,L,h,a}(1)$ and valuation at most zero. Undoing the row factors costs $O_{p,L,h,a}(m\log(2m))$ in absolute value.

For each $A$, multiply $\Phi_{A,J}$ by a fixed nonzero scalar to make it a polynomial in $Z$ with integral coefficients. This is possible since it already is a finite polynomial in $y=(Z-1)/\lambda$ and $v=K(Z)/(\lambda^dd!)$. It costs a fixed valuation per selected row or column, independent of $H$. The tests used on the physical integer grid are now the products of these fixed integral polynomials and $K(Z)^i$ in the rows and $K(Z)^{j'}$ in the columns. All their pairings are integral linear combinations of integer-grid entries, including the common $\lambda^2$ factor. Thus (6) controls the *original* determinantal minimum; no local projection has been applied to $J_m(L)$.

Each index among $0,\ldots,Rq-1$ can occur at most $s$ times in the selected rows, and likewise in the columns for $0,\ldots,aq-1$. The sum of the selected indices is at most
$$
                m^2/s+(p-1)qm+O_{p,L,h,a}(m).
$$
Indeed the largest possible row indices occupy the final $a q$ indices, each repeated $s$ times, up to a bounded number of omissions; the columns use the full interval up to a bounded number of omissions. Since $v_p(\lambda^d d!)=d\tau+b$, the analytic determinantal minimum at this $m$ is at most
$$
          \frac{d\tau+b}{s}\left(1+\frac{p-1}{a}\right)m^2
                         +O_{p,L,h,a}(m\log(2m)).
$$
To get all sizes, choose $A_0\le m/(s q)<p A_0$ and $a=\lfloor m/(s q)\rfloor+2$, then use monotonicity of the analytic determinantal minima and let $A_0$ tend to infinity. Shifting both lists of arguments to the positive tail transfers the bound, including the decaying ordinary inner-ball term. This proves (1).

An active parent count at this first depth can be smaller than the number of disks on which the measure has support. If the measure is known to be entirely supported on a single disk of depth $h-1$, one instead factors out $\exp(\lambda A(x+y))$ and changes scale to $d\lambda$ on that disk. The endpoint theorem then gives the all-size coefficient $\tau+h-1$ on its native analytic grid. The quantity in (1) uses the complete physical distribution even in the absence of this support hypothesis.