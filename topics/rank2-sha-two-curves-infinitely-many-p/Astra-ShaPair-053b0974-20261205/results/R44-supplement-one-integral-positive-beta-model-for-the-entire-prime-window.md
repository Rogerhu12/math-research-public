# R44 supplement. The fixed beta moment array and a single integral positive rational model of degree $N/8+O(1)$

For $p=4s+\epsilon,\ \epsilon\in\{1,-1\}$, use the [complete original markings of R44 (1)](R44-one-reciprocal-mark-and-one-delannoy-reflection-table-at-all-primes.md); in particular
$$
 F_{d,+}(X)=\sum_b\frac{\gamma_bu_b}{1-16u_b^4 X},\qquad
 F_{d,-}(X)=4X\sum_b\frac{\gamma_bu_b^3}{1-16u_b^4 X},\qquad
 H_{d,p}=[X^s]F_{d,\epsilon}(X)B(X)^{-p}
 =-2(-2)^{p-1}d^{p/2}c_p(d).
$$
Here $B={}_2F_1(1/4,1/2;5/4;X)$. Both $F_{d,\epsilon}(0)$ vanish, including the genuine rank-two central identity for the plus row. We work outside the fixed bad primes. All congruences concern every original mark, for both curves.

**Fixed input.** Put $w=X/(X-1)$ and
$$
 M(w)={}_2F_1(1,1/2;5/4;w)=\sum_{n\ge0}\mu_n w^n,\qquad
 \mu_n=(1/2)_n/(5/4)_n.
$$
The Pfaff identity gives $B(X)=(1-X)^{-1/2}M(w)$. It follows directly also from Euler's beta integral by the substitution $t\mapsto1-t$ in the Euler integral for the parameter $1/4$, retaining the exponent $-1/2$. The series $M$ is exactly the Stieltjes transform $\int_0^1(1-tw)^{-1}d\nu(t)$ of the probability measure with density proportional to $t^{-1/2}(1-t)^{-1/4}$. The complete coefficient identity is
$$
 H_{d,p}=(-1)^s[w^s]\,
 F_{d,\epsilon}\!\left(\frac{-w}{1-w}\right)
 (1-w)^{s-1-p/2}M(w)^{-p}.                                                \tag{1}
$$
Indeed $dX/X=dw/[w(1-w)]$; the displayed half power has its branch of constant one. No part of the odd row's $4X$ is absorbed into $M$.

Fix a large integer $N$. Take $N/2+2<p\le N$, and put $q_p=\lceil s/2\rceil,\ q=\lceil (N+1)/8\rceil$. There is a **single** $G_N=A/D$ with rational coefficients, $A(0)=D(0)=1,\ \deg A=q-1,\deg D=q$, such that:

1. All coefficients of $A,D$ are integral at every tested prime and share a dyadic denominator of logarithm $O(N)$, with numerators of logarithmic size $O(N)$.
2. Over the reals $G_N=\sum_{h=1}^q w_h/(1-\xi_h w)$, with distinct $0<\xi_h<2,\ w_h>0,\ \sum w_h=1$. Thus its infinite Hankel array of Taylor coefficients has rank $q$.
3. At **each** tested $p$, $G_N\equiv M\bmod (p^4,w^s)$; the right side of (1) remains congruent to the full original $H_{d,p}\bmod p^4$ after replacing $M$ by $G_N$. The reduction of the same infinite coefficient Hankel array has rank exactly $q_p$ over $\mathbb F_p$.

The rank in statement 3 holds at every tested prime. Its difference from $q$ is independent of success or failure of the original arithmetic tests.

## The local normalized positive templates

For general moments $\mu_n=(a)_n/(c)_n$ one has
$$
 \det(\mu_{i+j})_{0\le i,j<r}
 =\prod_{i=0}^{r-1}\frac{i!(a)_i(c-a)_i}{(c)_{r+i-1}} .                \tag{2}
$$
Factor $(a)_i/(c)_{i+r-1}$ from row $i$; the residual column $j$ is the evaluation at $x=i$ of $(a+x)_j(c+x+j)_{r-1-j}$, of degree at most $r-1$. Evaluate this polynomial array instead at $x=-a-i$. The Vandermonde ratio is $(-1)^{r(r-1)/2}$, and the new array is triangular with diagonal $(-1)^i i!(c-a)_{r-1-i}$. This proves (2). For the shifted sequence $\mu_{n+1}$ multiply the determinant for $(a+1,c+1)$ by $(a/c)^r$.

Every moment $\mu_j$ for $j<s$ is $p$-integral: in $(5/4)_j$ the odd numerators are $5,9,\ldots,4j+1\le4s-3<p$. At $r=q_p$ the determinant (2) is a unit: its largest denominator index is $2q_p-2\le s-1$; the factorials have indices at most $q_p-1<p$; the positive odd numerators in $(1/2)_i$ are at most $2i-1$, and those in $(3/4)_i$ at most $4i-1<p$. For the shifted determinant at $r=q_p-1$ in the odd case, $(a+1,c+1)=(3/2,9/4)$, $c-a=3/4$, $a/c=2/5$. The largest numerator in any denominator $(9/4)_{2q_p-4}$ is $4(2q_p-4)+5=8q_p-11<p$; the positive odd numerators of $(3/2)_i,(3/4)_i$ are at most $2i+1,4i-1$, respectively, and $i!,(2/5)$ are units for the large $p$ in question.

When $s=2q_p$, take the ordinary $q_p$-point Gaussian quadrature for $\nu$. The monic orthogonal polynomial is obtained from (2) using moments through $2q_p-1=s-1$. Its roots are distinct in $(0,1)$ by orthogonality and the sign-change argument. Lagrange interpolation after polynomial division gives exactness through degree $2q_p-1$, and the quadrature weights are positive by applying exactness to squares of the Lagrange basis. The resulting $[q_p-1/q_p]$ normalized rational function $A_p/D_p$ is integral over $\mathbb Z_p$ in both polynomials: solve the unit Hankel system for the monic denominator in the reciprocal variable, then form the numerator by multiplication of the integral moment series through degree $q_p-1$. This uses rational symmetric data without requiring the roots or individual real weights to belong to $\mathbb Q_p$.

When $s=2q_p-1$, prescribe a node at $0$ and use the $(q_p-1)$-point Gaussian quadrature for $t\,d\nu(t)$. Its nodes $\xi_i$ are positive and its weights $v_i>0$. The rule for $d\nu$ uses weights $v_i/\xi_i$ at those nodes and the remaining mass at zero, by writing any polynomial as $f(0)+t h(t)$. It is exact through $2q_p-2=s-1$; the weight at zero is strictly positive by testing the square of the Lagrange polynomial equal to one there and zero at the positive nodes. The normalized rational function now has type $[q_p-1/q_p-1]$, including its constant contribution from the node $0$. Its denominator comes from the shifted unit Hankel system; the largest moment needed in this system is $\mu_{2q_p-2}$. The numerator is obtained from the original moments through degree $q_p-1$, so both normalized polynomials are again integral at $p$. Using ordinary Gaussian quadrature at this parity would introduce one additional moment, potentially nonintegral when $p$ splits.

In both cases the infinite coefficient Hankel matrix over $\mathbb F_p$ of this local rational function has rank at most $q_p$ by its type: a series with normalized denominator degree at most $q_p$ and numerator degree less than $q_p$ satisfies a recurrence from index $q_p$ onward. Its first $q_p$-square determinant is (2) modulo $p$, because $2q_p-2\le s-1$. Thus the rank is exactly $q_p$, including the Radau node at zero in the odd case.

## One model at all the primes and all real places

Pad $A_p,D_p$ by zero coefficients to the asserted global degree bounds. Prescribe all their coefficients modulo $p^4$; this is possible independently at all the primes by the Chinese remainder theorem. To fix the archimedean size and signs, in the reciprocal variable $t$ use the respective monic targets
$$
  t^qD(1/t)\ \sim\ 2^{1-q}T_q(t-1),\qquad
  t^{q-1}A(1/t)\ \sim\ 2^{1-q}U_{q-1}(t-1),
$$
where $\sim$ here means coefficientwise approximation, not an asymptotic identity of functions. Write $P_N=\prod p^4$ over the tested primes, so $\log P_N=O(N)$. Take a dyadic denominator $M_0$ between $P_Ne^{5q+4}$ and $2P_Ne^{5q+4}$. For each nonleading coefficient choose a numerator in its prescribed residue class modulo $P_N$, namely $n\equiv M_0 a_p\pmod{p^4}$ at each tested prime for its specified local coefficient $a_p$, which minimizes the distance from $M_0$ times the real target. The coefficient error is at most $P_N/(2M_0)<e^{-5q-4}$. Keep both leading coefficients exactly one. The Chebyshev polynomials have all coefficient sizes $\exp(O(q))$ by their recurrences, proving the height estimate.

At $t=1+\cos((k+1/4)\pi/q)$ and $1+\cos((k+3/4)\pi/q)$, $0\le k<q$, both targets have absolute value at least $2^{1-q}/\sqrt2$. This follows from the cosine and sine formulas for $T_q,U_{q-1}$. The perturbations contribute at most $q2^qe^{-5q-4}$. Thus there is one root of the reciprocal denominator in each central half-interval, and one root of the reciprocal numerator in each separating interval. Degrees and signs make all these roots positive, simple and strictly interlacing in $(0,2)$. The residues in the inverse variable are positive by interlacing, and the monic leading coefficients give sum one. By construction the two normalized polynomials specialize to their prescribed local templates modulo $p^4$. Their unit constant terms allow series inversion to full precision; $F_{d,\epsilon}(0)=0$ gives the last native congruence in statement 3.

The coefficient array and its positive global weights are now fixed across the window; no splitting of each node in $\mathbb F_p$ has been used. A unit or an extra rank fall controlled specifically by the two original $c_p(d)$ is still needed for a product-formula proof of horizontal nonvanishing.
