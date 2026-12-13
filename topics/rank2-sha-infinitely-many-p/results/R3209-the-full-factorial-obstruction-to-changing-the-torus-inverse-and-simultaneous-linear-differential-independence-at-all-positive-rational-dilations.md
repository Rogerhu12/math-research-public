# R3209 — The full factorial obstruction to changing the torus inverse, and simultaneous linear differential independence at all positive rational dilations

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-full-factorial-obstruction-to-changing-the-torus-inverse-and-simultaneous-linear-differential-independence-at-all-positive-rational-dilations.md)。以下保留全部证明正文。

# The full factorial obstruction to changing the torus inverse, and simultaneous linear differential independence at all positive rational dilations

Use the [rational two-type theta inverse](../notes/2026-12-13-a-single-rational-physical-theta-inverse-whose-denominator-primes-are-exactly-all-primes-of-finite-usual-primary-outside-a-fixed-set.md). Keep $l_{p,n}$ from its (4), the local norm-one groups $T_p$, the factorial $T(n)$, and the actual theta section $C=s_{225}$ with $u_n=C^{(n)}(0)$. Allow **arbitrary** rational $b_n$, $n\ge1$, integral at the discarded primes, subject only to the local interpolation requirement of that construction: at every retained $p$, $b_n-l_{p,n}$ is the positive-moment sequence of an integral functional on integer-valued polynomials on $T_p$. No centering, positivity or additional archimedean condition is imposed in the first assertion.

Then
$$
                \limsup_{\substack{n\to\infty\\6\mid n}}
                   (|b_n|/n!)^{1/n}>0.                                  \tag{1}
$$
Thus no integral correction in this construction can make
$$
  V(z)=\sum_{n>0} b_n u_n\,z^n/n!
$$
entire. Even this assertion about the transformed section uses the arithmetic nonvanishing of the actual $u_n$, not just a growth estimate for the multiplier. The lower bound (1) is sharp up to an exponential factor by $T(n)\le b_n<2T(n)$ in the given construction.

For the second assertion assume only $|b_n|\le\exp(o(n^2))$, which includes the constructed choice and all choices of finite Gevrey order. Put $B(z)=\sum_{6\mid n,\ n>0} b_n z^n/n!$. The functions
$$
             C(cz),\quad B(cz),\quad V(cz)\qquad (c\in\mathbf Q_{>0})
$$
together with **all** their derivatives, are linearly independent over $\mathbf C(z)$, even modulo $\mathbf C[z]$ after clearing denominators. The assertions about differential equations concern formal additive series. In particular a linear differential relation with any finite number of positive rational rescalings cannot be restored by changing the integral corrections.

## The torus Hankel determinant

Write $\beta_n=\mathbf1_{6\mid n}b_n$. The monomial tests give exactly the denominator formula of the cited construction for $b_n$, and $6\mid r_p$ for both types. In particular $\beta_n$ has infinitely many distinct denominator primes. Its common denominator through degree $N$ is at most $\exp(O(N))$: the first powers contribute at most twice the sum of $\log p$ through $N+1$ and any extra powers require $p(p-1)\le N$ and contribute $O(\log N)$ per such prime. Here we use the elementary Chebyshev bound.

Let $g\in K^\times$, $K=\mathbf Q(\sqrt{-3})$, be any fixed nontorsion element of norm one. Outside a fixed finite set of primes
$$
                         s_n(g)=(1-g^n)^2\beta_n
$$
are integral moments on the local torus. For the correction part use the second difference of translation on the test polynomial, and average over the six global units. For the local reference at split primes, approximate $g$ at the chosen place by positive powers $g_p^j$. Then
$$
             (1-g^n)^2/(1-g_p^n)^2
                    =\lim_j\left(\sum_{i<j,\ i\ge0}g_p^{in}\right)^2 .
$$
The approximants are moments of finite integral sums of torus point masses. At inert primes multiply this expression by $\delta(1-g_p^{2n})$, where $\delta=\sqrt{-3}$, which gives exactly the smoothed inert reference. All these statements suffice on polynomials with zero constant term. At the conjugate split place the smoothing factor differs by $g^{-2n}$, also a torus translation. The finite exceptional primes cost at most exponential common denominator through $N$ by the fixed denominator of $g$.

Use $D_m(g)=\det(s_{1+i+j}(g))_{0\le i,j<m}$. Change both rows and columns from monomials to monic torus Newton polynomials, using the nodes $1,g_p,g_p^2,\ldots$. By the minimum valuation formula for each such polynomial, the valuation at every retained good place is at least $2\sum_{i<m}e_{i,p}$. If $D_m(g)\ne0$, the product formula, using both conjugate archimedean absolute values, gives
$$
      \log|D_m(g)|\ge 2\sum_{i<m}\log T(i)-O_g(m^2)
                          =m^2\log m-O_g(m^2).
$$
Indeed the deleted finitely many local lower bounds would cost $O_g(m^2)$, as do all denominators. If (1) failed we would have $|s_n(g)|\le C_A e^{-An}n!$ for every $A>0$, because $|g|=1$. The sum of indices in every determinant term is $m^2$, and each is at most $2m$. Taking $A$ sufficiently large forces all sufficiently large $D_m(g)$ to be zero. The monic orthogonality argument in [the ordinary Hankel obstruction](../notes/2026-12-13-a-single-rational-diagonal-inverse-of-optimal-gevrey-order-one-half-with-exactly-the-original-jet-denominators.md) shows that $s_n(g)$ then satisfies a constant recurrence.

Take two multiplicatively independent choices $g,h$, for instance ratios of conjugate generators above two distinct split primes. Both smoothed sequences would be exponential polynomials for all large $n$, by the constant recurrence description in characteristic zero. They satisfy
$$
            (1-h^n)^2s_n(g)=(1-g^n)^2s_n(h).
$$
In the finitely generated group of all their nonzero frequencies together with $g,h$, kill the torsion by restricting to each progression $n=am+b$ with $a$ a common torsion exponent. On such a progression exponential polynomials form a Laurent polynomial algebra in a basis of the free frequency group raised to the $m$th power, with polynomial variable $m$. The representation is injective by independence of polynomial multiples of distinct exponentials (successive shift differences separate them). The two binomials are coprime there: their exponent vectors are linearly independent over $\mathbf Q$, and after choosing the primitive direction of the first as a basis element none of its linear factors divides the second. Consequently $(1-g^n)^2$ divides $s_n(g)$ in that algebra. Thus $\beta_n$ is eventually an exponential polynomial on each progression, giving a rational generating function. Since the coefficients are rational the recurrence descends to $\mathbf Q$ by linear algebra. This contradicts infinitely many denominator primes, proving (1).

The [actual positive derivatives](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md) are all nonzero at positive multiples of six. Moreover $D u_n$ are rational integers for one fixed $D>0$ by the [integral theta normalization](../notes/2026-12-12-the-norm-one-torus-factorial-all-inert-reference-factors-and-the-exact-gaussian-types-in-every-weight-progression.md). Thus $|u_n|\ge1/D$ there, proving the assertion about $V$.

## Separating the coefficient polynomials and the Hasse action

Set $v_n=b_nu_n$. A putative linear differential relation as in the statement gives for every sufficiently large $n$ a relation of the form
$$
   \sum_{c,j} c^n\big(P_{c,j}(n)\beta_{n+j}
                 +Q_{c,j}(n)v_{n+j}+R_{c,j}(n)u_{n+j}\big)=0,           \tag{2}
$$
with finitely many positive rational $c$ and nonnegative shifts $j$ after translating the starting index. The polynomials can be taken over $\mathbf Q$ since the series are rational, by finite-column linear algebra. They are not all zero: for a given dilation, family and shift, distinct multiplying monomials $z^k$ in the differential operators give distinct falling factorial degrees $k$ after extracting exponential coefficients.

Fix any sufficiently large $n$. At all sufficiently large split primes $p$ and every $k\ge0$, putting $e=p-1$, we have
$$
       \beta_{n+j+ke}\equiv\beta_{n+j},\qquad
       u_{n+j+ke}\equiv a_p^k u_{n+j}\pmod p .
$$
For the first congruence all the fixed $n+j$ are positive and less than $e$. The reference denominators are units and the correction uses integrality on the torus of the polynomial $(x^{n+j+ke}-x^{n+j})/p$. For the second congruence use the [ordinary curvature identity (1)](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md), where $a_p$ is the Hasse scalar of $E_1$. This scalar is the trace of Frobenius modulo $p$ and is neither zero nor one: ordinarity gives nonzero, and trace one would give $\#E_1(\mathbf F_p)=p$ by Hasse's bound for large $p$, impossible because of the rational two-torsion.

Apply (2) at $n+ke$. Modulo $p$ the exponential factors are unchanged and the polynomial variable becomes $n-k$. Replacing $k$ by $k+p$ preserves that variable and multiplies the terms containing $u$ by $a_p$. Subtraction separates the two groups. Now $n-k$ ranges over the whole residue field, so every individual polynomial coefficient vanishes in each group once $p$ exceeds the degrees. This holds for infinitely many primes with $n$ fixed, hence over $\mathbf Q$. Repeating for every large $n$ leaves constant coefficient relations of the two forms
$$
        \sum c^n A_{c,j}\beta_{n+j}=0,\qquad
        \sum c^n(B_{c,j}v_{n+j}+E_{c,j}u_{n+j})=0.                     \tag{3}
$$

## Eliminating the dilation relations

We use a simple growth observation. Suppose $|x_n|\le\exp(o(n^2))$ and
$$
          \sum_{c,j} c^n A_{c,j}x_{n+j}=O(C_0^{n+1}(n!)^s)
$$
for $s\ge0$, with a nonzero coefficient and finitely many positive real bases and nonnegative shifts. Then $|x_n|=O(C_1^{n+1}(n!)^s)$ for some $C_1$. Indeed divide by the largest active base to the $n$th power and solve for the largest shift $d$ at that base. With $m=n+d$ the bound takes the form
$$
 |x_m|\le A\sum_{i=1}^J |x_{m-i}|
       +A e^{-\eta m}\sum_{i=0}^J |x_{m+i}| + C_2^{m+1}(m!)^s
$$
for fixed $A,J,\eta>0$. Divide by $B^m(m!)^s e^{\epsilon m^2}$, taking $B>C_2$ so large that $A\sum_{i=1}^J B^{-i}<1/4$. For $0<\epsilon<\eta/(4J+4)$ the forward coefficients sum to less than $1/4$ for all sufficiently large $m$, uniformly in $\epsilon$, since the factorial quotients grow only polynomially. The normalized sequence attains its maximum by subquadratic growth. The inequality bounds this maximum uniformly by the initial segment or twice the uniform inhomogeneous bound. Letting $\epsilon$ decrease to zero proves the observation.

The first relation of (3) would imply an exponential bound for $\beta$, contradicting (1). In the second, the actual Gaussian type gives $|u_n|\le C_0^{n+1}\sqrt{n!}$, with strictly positive $\limsup (|u_n|/\sqrt{n!})^{1/n}$. If any $B_{c,j}\ne0$, use the observation with $s=1/2$ and $x=v$, treating all the $u$ terms as forcing. The resulting bound contradicts (1) and $|u_{6i}|\ge1/D$. With only $u$ terms left the observation with $s=0$ contradicts their positive Gaussian type. This rules out (2) and proves the simultaneous assertion.

All local corrections considered here leave the actual physical denominator formula unchanged. The obstruction to an entire additive inverse and the independence result hold even if the contributing prime set in that formula is finite. They do not settle the size of that set.
