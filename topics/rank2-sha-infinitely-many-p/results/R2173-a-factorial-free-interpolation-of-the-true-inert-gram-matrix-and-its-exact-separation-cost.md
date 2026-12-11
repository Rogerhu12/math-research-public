# R2173 — A factorial-free interpolation of the true inert Gram matrix and its exact separation cost

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-factorial-free-interpolation-of-the-true-inert-gram-matrix-and-its-exact-separation-cost.md)。以下保留全部证明正文。

# A factorial-free interpolation of the true inert Gram matrix and its exact separation cost

Let $C,S$ be the two real degree-$360$ sections for the coefficient-$225$ curve in the [true inert reflection](../notes/2026-12-11-the-true-inert-weight-reflection-and-the-carry-free-transport-of-the-complete-mixed-angular-table.md), with $C(0)=0$, $S(0)=1$. Write $u_j(F)=F^{(j)}(0)$, $c_j=u_j(C)/j!$, $s_j=u_j(S)/j!$. At a retained inert prime put $e=p+1$, $N=e/6$, and $L_p^{\rm orb}=\lceil N/2\rceil$. To keep the orbit count separate from a scalar, denote by $\ell_p$ the nonzero factor called $L_p$ in the reflection formula. Its full Fourier moments satisfy
$$
 M_{-i}=M_i,\quad M_{i+N}=-M_i,\quad
 M_0=2\ell_p c_e,\quad
 M_i=\ell_p(c_{e-6i}s_{6i}-c_{6i}s_{e-6i})\quad (0<i<N).           \tag{1}
$$
Zero mass here means that the actual first digit vanishes. A nonzero mass suffices for finiteness of the entire usual primary group. We use any sufficiently large good primes throughout.

## A fixed polynomial in the physical angle index

Take $D=3$ or $5$, $r=De$, and $0<j\le r$ divisible by six. Put
$$
 W_{r,j}=u_{r-j}(C)u_j(S)-u_j(C)u_{r-j}(S),\qquad
 T_{D}(j)=\prod_{k=0}^D(j-k).
$$
There is a single scalar $A_p=(-1)^D\gamma^{D-1}/\ell_p$ such that, if $e\nmid j$, then
$$
                    W_{r,j}/T_D(j)\equiv A_p M_{j/6}\pmod p .        \tag{2}
$$
If $j=ae$, $1\le a\le D$, then
$$
             -\frac{2a}{D-2a}\,\frac{W_{r,j}}{T_D(j)}
                               \equiv A_p M_{j/6}\pmod p .           \tag{3}
$$
The denominator in (2) is a $p$-unit. In (3) it has exactly one $p$ in $T_D(j)$ and the displayed quotient is integral. There is no binomial in either moving index.

For the proof use $u_{e+n}(F)\equiv(n+1)\gamma u_n(F)$, with $\gamma$ the common curvature unit of the two sections. This is the equal-degree version of the [supersingular unary curvature](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md). Write $j=ae+h$, $0<h<e$. Then $6\le h\le e-6$, and $a+h$ lies between $6$ and $p-1$. In particular $T_D(j)$ is a unit. The two lift factors beyond $\gamma^{D-1}$ are the rising products $(h+1)^{\overline a}$ and $(e-h+1)^{\overline{D-a-1}}$. Wilson gives $h!(e-h)!\equiv-h(h-1)$ since $h$ is even. Multiplying these three expressions gives $(-1)^{D-a}T_D(j)$, using $j\equiv a+h\bmod p$. The sign $(-1)^a$ is precisely the one in (1), proving (2).

For (3) the all-block Newton congruences of the reflection proof at $0\le t\le D$ give
$$
 u_{te}(S)\equiv t!\gamma^t,\qquad
 u_{te}(C)/p\equiv-t\,t!\gamma^{t-1}c_e\pmod p,
$$
with the second value zero at $t=0$. Indeed its corrected sigma unit $\beta$ satisfies $\beta\equiv-\gamma$: the two formulas for $u_e(S)$ give this on using $e!/p\equiv-1$. More generally $(te)!/p^t\equiv(-1)^t(t!)^2$. Apply the reference Newton congruence at $t$ and the target congruence after division by $p$ to get the displayed formulas. Finally $T_D(ae)/p\equiv a(-1)^{D-a}a!(D-a)!$. Their quotient gives (3), since $D$ is odd.

## Bounded node values on the full triangle

The two-variable Hurwitz numerator can be computed at any chosen node using rational lifts of polynomial size, uniformly in the indices. This follows directly from the fixed algebraic frame. Put $w=x^{-1/2}$, with $w=z+O(z^7)$, and $U=(\sigma/w)^{360}$. Each of the two sections has the form $U f_F(w^6)$, where $f_F$ is a rational polynomial of degree at most $60$. In fact $F/\sigma^{360}$ is an even elliptic function with polar divisor bounded by $360[O]$, hence a polynomial in $x$ of degree at most $180$. Sixth-root invariance leaves only powers of $x^3$. Multiplication by $w^{360}$ gives the stated frame. Fix an integer clearing both finite coefficient vectors.

For every $0\le k\le60$ let $H_{n,k}$ be the $n$th Hurwitz derivative of $Uw^{6k}$ at the origin. These are integral at every retained prime, for all $n$. Each basis section is $\sigma^{360}x^{180-3k}$. In the local frame of the cited integral curvature proof it is a regular function times $(\sigma/t)^{360}$, with the invariant derivation regular on the integral differential algebra. At a node of characteristic $p$, replace $H_{n,k}$ by its centered integer representative modulo $p^2$ in this rational frame. The resulting linear functional on $f_F$ has value of absolute size at most $O(p^2)$ on both original sections and agrees with $u_n(F)$ modulo $p^2$. The coefficient choices are independent of $F$ and apply separately at $n=j$ and $r-j$, even when the indices coincide. Thus (2) and (3) can be read with polynomial-sized inputs on the whole triangle, without paying for $(r-j)!j!$ or for two separate Chinese remainder problems extending over all study primes. This is also compatible with the [centered dual Hermite construction](../notes/2026-12-10-one-two-type-hermite-reading-with-a-superexponential-real-tail-and-the-exact-original-denominator.md); the elementary finite polynomial frame suffices for these two fixed sections.

For clarity, the normalized $M_i/\ell_p$ and $A_p M_i$ in (2) and (3) belong to $\mathbf F_p$ in this frame. Having evaluated (2) or (3), use a centered integer lift of the result. The division by the one $p$ on a resonant node is made before that last reduction.

## Interpolating all primes in an interval

Fix $m$ and real constants $12/D<\alpha<\beta_1<6$. Use the actual inert primes $\alpha m<p<\beta_1m$. Then $0<6l\le12m< D(p+1)$ for every $1\le l\le2m$, and $m>2L_p^{\rm orb}$ for large $m$. These primes need not have $p+1$ dividing any common preselected weight. Their nodes are $s=(p+1)/6$. Denote the centered integer from (2) or (3) for $j=6l$ by $v_{s,l}$. It reduces to $A_p M_l$ at its own node and satisfies $|v_{s,l}|\le p/2$.

There is a literal Lagrange interpolation at $1/6$. Use all integer nodes between the smallest and largest selected nodes, giving unused nodes arbitrary bounded integer payloads, for instance zero. The span is less than the smallest study prime. At $1/6$ the cardinal polynomial for $s$ reduces to one modulo $p=6s-1$ and all the other cardinal polynomials reduce to zero. These cardinal values are integral at the study primes since their denominator before evaluation is a product of factorials of the node differences. Their common rational denominator is $\exp(O(m))$: writing the extreme nodes as $A,B$, each value is
$$
 \binom{1/6-A}{s-A}\binom{B-1/6}{B-s}.
$$
At primes away from six these generalized binomials have integral $p$-adic arguments. At two and three the total losses from the two numerators and factorials are $O(B-A)$; the real product formula or the individual binomial products gives absolute value $\exp(O(m))$. Thus all the interpolated entries and their common denominator are exponentially bounded in $m$, including the complete mixed triangular input of (2) and (3).

For a sharper constant, ranks allow a common nonzero scale at each prime. Put $P=\prod_{\alpha m<p<\beta_1m,\ p\ {\rm inert}}p$ and take the integers
$$
 X_l=\sum_{s=(p+1)/6}(P/p)v_{s,l},\qquad
 \mathcal K_{ij}=X_{i+j}+{\bf1}_{i\ne j}X_{|i-j|}\qquad(1\le i,j\le m). \tag{4}
$$
The second term is omitted at equality. At $p$ this is a nonzero common multiple of the true Gram matrix with the original mass subtracted on its main diagonal. Thus its rank is at most $L_p^{\rm orb}$ for a zero first digit and at least $m-L_p^{\rm orb}$ for a nonzero first digit. The characteristic-zero construction uses the same two sections at every node and has no fixed finite-ray restriction inside the inert primes.

The integer selector sum has $|X_l|\le P\,\#\{p\}/2$. If desired choose an integer $0\le b\le m$ such that $\det(\mathcal K+bP I_m)\ne0$. Such a choice exists by the monic characteristic polynomial. This optional shift preserves all the asserted reductions. Every order-$m$ determinant so obtained satisfies
$$
        \log|\det(\mathcal K+bP I_m)|
              \le m\log P+O(m\log m).                                  \tag{5}
$$
Hadamard gives the assertion directly. For zero first digit the $p$-part of that integer determinant has valuation at least $m-L_p^{\rm orb}$ by integral row reduction. If almost all inert first digits vanish, their forced contribution in this interval is
$$
 m\log P-\sum_p L_p^{\rm orb}\log p
   =\left(\frac{\beta_1-\alpha}{2}
            -\frac{\beta_1^2-\alpha^2}{48}+o(1)\right)m^2.             \tag{6}
$$
Here the prime number theorem in the fixed inert progression gives $\log P=((\beta_1-\alpha)/2+o(1))m$, and partial summation evaluates the term $p/12$ in the orbit count. For instance with $D=5$, $\alpha=3$, $\beta_1=5$, (5) has leading coefficient one and (6) has coefficient $2/3$.

## The cost of separating arbitrary node tables

There is an exact obstruction to a universal improvement of the leading term in (5) based solely on scalar isolation of distinct nodes. Let integer selectors $b_p$ kill the payload at every other study prime and preserve it up to a unit at $p$, for arbitrary integral payloads. Then $P/p\mid b_p$ and $p\nmid b_p$. The same applies after one common denominator clearing for rational selectors integral at the study primes, with that denominator prime to $P$.

Even the formal reciprocal-moment identities and orbit rank count allow sharp leading growth. Choose one $p_*$ in the interval with $p_*\equiv5\bmod12$, possible for all large $m$ by the fixed-progression prime number theorem. Its $N$ is odd. Take at this node only the symmetric point mass at $t=-1$ with moments $M_i=(-1)^i$, and give the other nodes zero mass and zero moments. These are admissible abstract reciprocal tables on the specified cosets. The characteristic-zero punctured matrix at the selected node is $2vv^{\rm t}-I_m$, $v_i=(-1)^i$, and has determinant of absolute value $2m-1$. With the integer selectors the single surviving term has determinant at least $(P/p_*)^m(2m-1)$ in absolute value. Its logarithm is $m\log P-O(m\log m)$. This example concerns a uniform estimate for independent input tables. It makes no identification of that point mass with the physical coefficient-$225$ row.

Consequently the factorial loss can be removed while keeping every prime in an inert interval and both signs of every physical moment. Obtaining a smaller determinant for the specific sections requires information relating the payloads at different primes, or a construction that permits terms from other nodes to survive with controlled rank. Equations (5) and (6) alone give no cross-prime nonvanishing.
