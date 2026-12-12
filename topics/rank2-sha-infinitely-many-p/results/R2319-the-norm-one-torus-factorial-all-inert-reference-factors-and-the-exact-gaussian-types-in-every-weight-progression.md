# R2319 — The norm-one torus factorial, all inert reference factors, and the exact Gaussian types in every weight progression

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md)。以下保留全部证明正文。

# The norm-one torus factorial, all inert reference factors, and the exact Gaussian types in every weight progression

Fix the true degree-$90$ section $C=s_{225}$ on $E_1:y^2=x^3+1$ in the additive Néron coordinate. Write $u_n=C^{(n)}(0)$ and choose $D>0$ with $D u_n$ integral. Use the retained ordinary and inert primes in the [two-type comparison](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md), excluding the fixed primes dividing $D$. Put $e_p=p-\chi_{-3}(p)$ and $t_p=v_p(F_p'(0))$, with $t_p=\infty$ for zero. The criterion $t_p<\infty$ is equivalent to finiteness of the whole usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$.

For $n\ge0$ form two integers independent of the target derivatives:
$$
 \begin{split}
 T(n)&=\prod_{p\ {\rm retained}}p^{\sum_{a\ge0}\lfloor n/(e_p p^a)\rfloor},
 & L(n)&=T(n)/T(n-1)\quad(n>0),\\
 w_p(n)&=v_p(n!)-v_p\big((p\lfloor n/(p+1)\rfloor)!\big)
                     &&(p\ {\rm inert}),\\
 I(n)&=\prod_{p\ {\rm retained\ inert}}p^{w_p(n)},&
 I_0(n)&=\prod_{\substack{p\ {\rm retained\ inert}\\ e_p\mid n}}p^{w_p(n)}
                                          \quad(n>0).
 \end{split}
$$
For positive six-divisible $n$, put
$$
       h_n=\frac{D u_n}{I(n)L(n)^2},\qquad
       h_n^0=\frac{D u_n}{I_0(n)L(n)^2}.                                \tag{1}
$$
Define $H,H_0$ as the entire exponential generating functions of these sequences, with zero constant and all other indices zero. The formulas use integer factorials and congruence classes of primes. Only one true full derivative enters at each weight.

**Theorem.** Both sequences in (1) have exactly the same full reduced denominator at every positive six-divisible $n$, namely
$$
                \prod_{\substack{p\ {\rm retained}\\e_p\mid n}}
                                p^{(1+v_p n-t_p)_+}.                     \tag{2}
$$
Their prefix common denominator $B(N)$ thus satisfies
$$
 B(N)=\prod_{\substack{p\ {\rm retained}\\t_p<\infty}}
                         \prod_{\substack{j\ge t_p\\e_p p^j\le N}}p,
 \qquad
 \lim_{N\to\infty}\frac{\log B(N)}{\log N}
                           =\#\{p\ {\rm retained}:t_p<\infty\}.            \tag{3}
$$
The limit may be infinite. The two types and every finite depth of a first coefficient occur together, extending the first-digit-only entire functions of the [Euler primitive calculation](../notes/2026-12-12-a-factorial-correction-below-the-gaussian-threshold-and-an-order-two-entire-test-with-only-genuine-first-digit-denominator-primes.md).

Let $\kappa>0$ be the order-two type of $C$, with $\log M(R)/R^2$ normalization. For $6\mid M$, $6\mid b$, the projection on the positive degrees $n\equiv b\bmod M$ of $C$ has exactly type $\kappa$. The corresponding projections of $H,H_0$ have exact types
$$
       \kappa e^{-2c_I},
       \qquad
       \kappa\exp\left(-2\sum_{\substack{p\ {\rm retained\ inert}\\
                                    e_p\mid\gcd(M,b)}}
                                  \frac{\log p}{p^2-1}\right),
       \qquad
       c_I=\sum_{p\ {\rm retained\ inert}}\frac{\log p}{p^2-1}.           \tag{4}
$$
In particular, after exclusion of the finitely many primes with $e_p\mid6$, $H_0$ itself has the same type as $C$. These finite primes may be excluded throughout. The two normalizations with identical arithmetic denominators distinguish a single archimedean type from many progression-dependent types.

## Two local factorials

Writing $s=\lfloor n/e_p\rfloor$, the exponent in $T(n)$ is $s+v_p(s!)$. This is the factorial for integer-valued polynomials on the local norm-one torus of residue order $e_p$. Indeed order its elements for interpolation as $\zeta^r u^i$ at positions $ie_p+r$, $0\le r<e_p$, where $\zeta$ generates its tame group and $u$ has logarithm of valuation one. In any residue class the preceding $s'$ entries, $s'$ equal to $s$ or $s+1$, give nonunit differences of total valuation
$$
        s'+v_p\big(x(x-1)\cdots(x-s'+1)\big)\ge s'+v_p(s'!)
$$
at principal coordinate $x\in\mathbf Z_p$. The $(n+1)$st ordered point attains $s+v_p(s!)$. The normalized Newton products therefore form the triangular basis of integral-valued polynomials by successive evaluation. At an inert prime the point set in the unramified quadratic ring is conjugation-stable. Averaging a test polynomial with its conjugate preserves integrality and any rational leading coefficient, since two is a unit. Thus the same leading coefficient ideal occurs for rational local polynomials. The local denominator ideals at all retained primes put together give $T(n)$; one may descend the leading coefficients simultaneously by finite CRT since each local correction is trivial for $e_p>n$. In particular
$$
                         L(n)=\prod_{\substack{p\ {\rm retained}\\
                                              e_p\mid n}}p^{1+v_p n} .      \tag{5}
$$

At an inert $p$, write $n=(p+1)s+r$, $0\le r<p+1$. For the true section in its common scalar-five frame the [mixed Newton formula](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md) gives
$$
                  [z^n]C=(\beta/p)^s T_{C,r}(s)/s!,
$$
with a unit $\beta$ and integral restricted $T_{C,r}$. In fact for $w_j=[z^j]\exp(-\beta z^{p+1}/p)C$ the coefficient of the falling factorial of index $i$ is $(p/\beta)^i w_{(p+1)i+r}$. The true bound $v_p(w_j)\ge-\lfloor j/(5(p-1))\rfloor$ gives integrality at every $r$ and decay in $i$. The scalar dilation preserves derivative valuations. Hence $p^{w_p(n)}\mid D u_n$ at every residue index, since $s+v_p(s!)=v_p((ps)!)$. The exponent is nonnegative as $ps\le n$. At $r=0$ the reference has exact valuation $w_p(n)$ because its restricted series is a unit. At an ordinary principal weight the reference is a unit. Equations (1),(5) therefore leave valuation $v_p(q_n)-2(1+v_p n)$ at a marked prime, where $q_n$ is the actual target/reference ratio. At every unmarked prime the two numerators after the indicated divisions are integral. The linear and nonlinear terms of $F_p$ at radius $1+v_p n$ give exactly (2) by the [minimum-weight calculation](../notes/2026-12-12-an-exact-dyadic-denominator-from-positive-original-theta-derivatives-at-the-minimum-two-type-weights.md). Each $e_p p^j$ is six-divisible. Taking maxima proves the product in (3); every fixed finite $t_p$ contributes $\log N+O_p(1)$ eventually, proving the limit by restriction to arbitrary finite subsets.

## Uniform growth of the normalization factors

At inert $p$, Legendre's formula gives
$$
       w_p(n)=\frac{n}{p^2-1}+O(1+\log_p(2n)).
$$
When $I_0(n)$ is used there are at most $2\tau(n)$ marked places of either type, as $p=e_p\pm1$. Consequently, uniformly in $n$,
$$
 \log I_0(n)=n\sum_{\substack{p\ {\rm retained\ inert}\\e_p\mid n}}
                    \frac{\log p}{p^2-1}+O(\tau(n)\log(2n)),\qquad
                         \log L(n)=O(\tau(n)\log(2n))=o(n).              \tag{6}
$$
For all the inert primes together one has
$$
                      \log I(n)=c_I n+O(\sqrt n\log(2n)).                \tag{7}
$$
To see this, sum the Legendre error for $p\le2\sqrt{n+1}$. Above that threshold the actual exponent is $\lfloor n/p\rfloor-\lfloor n/(p+1)\rfloor$. A nonzero difference requires $p=\lfloor n/a\rfloor$ for some positive $a\le\sqrt{n+1}$. Thus the actual total from this range is $O(\sqrt n\log(2n))$. The tail of the proposed main term is bounded by $O(n\sum_{l>2\sqrt{n+1}}\log l/l^2)=O(\sqrt n\log(2n))$, as required.

Likewise, writing $n!_{\rm ret}=\prod_{p\ {\rm retained}}p^{v_p(n!)}$, one gets
$$
 \log\frac{T(n)}{n!_{\rm ret}}
 =n\left(\sum_{p\ {\rm retained\ split}}\frac{\log p}{(p-1)^2}
                        -c_I\right)+O(\sqrt n\log(2n)).                   \tag{8}
$$
At a small retained prime subtract the Legendre estimates for $v_p((ps)!)$ and $v_p(n!)$ with $s=\lfloor n/e_p\rfloor$. This gives main term $n\chi_{-3}(p)/(e_p(p-1))$ with the same error per prime. At a large split prime the difference is $\lfloor n/(p-1)\rfloor-\lfloor n/p\rfloor$; nonzero terms require $p-1=\lfloor n/a\rfloor$ for $a\ll\sqrt n$. The inert calculation was just given. This proves (8). The fixed missing factorial factors have their usual separate Legendre estimates.

## Every true angular projection attains the full Gaussian type

In the reduced sigma frame $C=(x\sigma^2)^{45}P(x^{-3})$ with the fixed polynomial of the target. The sigma period law on its period lattice $\Lambda$ gives
$$
 C(z+\lambda)=\epsilon_\lambda
                 \exp(\kappa|\lambda|^2+2\kappa\bar\lambda z)\,C(z),
                  \qquad |\epsilon_\lambda|=1 .
$$
Indeed the equianharmonic rotation forces the quasi-period map of sigma to be a real positive constant times $\bar\lambda$ by the Legendre relation. The remaining elliptic factors are periodic. The norm $e^{-\kappa|z|^2}|C(z)|$ is periodic, bounded above and nonzero somewhere, so the same $\kappa$ is exactly the positive upper type.

Consider finitely many unit complex numbers $\xi_i$ with pairwise distinct $\xi_i^6$. The functions $C(\xi_i z)$ are linearly independent: all positive $u_{6a}$ are nonzero by the [physical positive-weight argument](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md), and the first successive powers of the distinct $\xi_i^6$ give an invertible Vandermonde matrix. We claim every nonzero constant combination $F$ of these functions has full type $\kappa$.

Choose unbounded $w_j$ such that each $\xi_iw_j=\lambda_{ij}+\varepsilon_{ij}$ with $\lambda_{ij}\in\Lambda$ and all $\varepsilon_{ij}\to0$. One can take $w_j$ to be positive integer multiples of a fixed nonzero vector, using returns to the identity in the product of the compact real tori; a finite orbit gives exact returns. On applying the common translation
$$
                 F(z)\longmapsto
                    e^{-\kappa|w_j|^2-2\kappa\bar w_j z}F(z+w_j)
$$
the $i$th summand becomes a scalar of modulus $e^{-\kappa|\varepsilon_{ij}|^2}$ times
$
 e^{-2\kappa\overline{\varepsilon_{ij}}\xi_i z}C(\xi_i z+\varepsilon_{ij}).
$
The scalars have simultaneous limits of modulus one on a subsequence. The local uniform limit of the translated $F$ is a nonzero combination of the original rotations by independence. At a point where the limit is nonzero, the modulus of $F(z+w_j)$ times $e^{-\kappa|z+w_j|^2}$ consequently stays bounded below. This proves the claim. Projection to a residue class is such a combination after collecting equal sixth powers. The terms in each collected class add with nonzero coefficient since $6\mid b$. This proves the assertion for $C$.

## Exact progression types and singularities after a half-factorial transform

Formula (7), (6), and the coefficient criterion for order-two type give (4) for $H$ on every progression. For $H_0$ write $g=\gcd(M,b)$. All $e_p\mid g$ are unavoidable throughout the given progression, so (6) gives the upper bound in (4). Fix any cutoff $Y$. There is a refined progression on which $\gcd(n,\operatorname{lcm}_{p\le Y}e_p)$ agrees primewise with the gcd of $g$ and that lcm. In fact set $n=g x$, keep $x\equiv b/g\bmod M/g$, and require $x$ coprime to all primes of that lcm not already dividing $M/g$. The existing residue is a unit at primes dividing $M/g$. This is consistent by CRT and produces an arithmetic progression in the original one (also for $b=0$). The only marked $p\le Y$ there have $e_p\mid g$. The log cost per degree from $p>Y$ is at most $\sum_{p>Y}\log p/(p^2-1)+o(1)$. The true $C$ projection on the refined progression has full type by the preceding argument. The coefficient formula and $Y\to\infty$ give the matching lower bound for $H_0$.

In particular the half-factorial power series
$$
                            A(x)=\sum_{a\ge1}\frac{h^0_{6a}}{(3a)!}x^a
$$
has infinitely many singularities on its finite circle of convergence. To prove this, if an entire sixfold exponential series has positive finite type $\tau$ on an index subsequence, Stirling's formula gives $\limsup |h_n^0/(n/2)!|^{1/n}=2\sqrt\tau$ on that subsequence. We may exclude the fixed places with $e_p\mid6$ as above. Thus the radius is $(2\sqrt\kappa)^{-6}$. The projection onto indices $a$ divisible by $m_p=(p+1)/6$ at any retained inert prime has a strictly larger radius by (4), since it forces its $e_p$. Suppose only finitely many points of the first circle were singular for $A$. Let $B$ be the lcm of the orders of those ratios of two such points which are roots of unity. There exists a retained inert prime with $\gcd(m_p,B)=1$: write $p=6t-1$, and choose one residue $t$ modulo each prime dividing $B$ avoiding both $0$ and, where applicable, $6^{-1}$. At $2,3$ only $0$ is forbidden. The resulting reduced progression for $p$, also imposing $p\equiv5\bmod6$, has infinitely many primes by Dirichlet's theorem. At a singular boundary point $x_0$, all the other terms in $\sum_{\zeta^{m_p}=1}A(\zeta x)$ are analytic across $x_0$. The sum itself extends across the first circle by the projection radius. This contradicts singularity at $x_0$. There is at least one such singular point since the radius is finite.

It follows that $H_0$ is not D-finite over $\mathbf C(z)$. Otherwise its coefficient sequence on the progression $6a$ would be P-recursive, as would its product with the hypergeometric sequence $(6a)!/(3a)!$. The resulting $A$ would be D-finite and have at most finitely many possible finite singularities, contrary to the preceding conclusion.

The infinite singular set follows from the marked inert normalization even before the size of (3) is known. The uniformly normalized $H$ has the same exact denominator data with a single Gaussian type on all progressions. Neither type calculation has yet shown that the genuine common denominator $B(N)$ grows faster than every power of $N$.
