# The residue disks of a twice integrated physical measure and the two local Hankel bounds

Let $J_m(L)$ be the same tail numerator ideal of the physical Hermite ratio for $E_{225}/E_{5625}$, $90\mid L$. We use the bounded Amice measure $\mu$ of its native analytic ratio $\mathcal F_p$, as in [the Smith and first-layer comparison](2026-12-10-smith-invariants-and-a-sharp-lower-limit-from-the-first-cyclotomic-layer-of-the-original-hankel-ratio.md). Fix a good $p>3$ outside the fixed exceptional set, the indicated coefficient place, $r=p-\chi_K(p)$ and $\tau=1+v_pL$. Suppose that the whole usual $p$-primary group of $E_{225}$ is infinite. Then $\mu(1)=\mu(t)=0$ on $\mathbf Z_p$.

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
