# Ordinary finiteness primes as actual divisors of a primitive positive Hankel matrix and the exact first Smith index of every inner disk

For $n\ge6$ set $L=6\operatorname{lcm}(1,\ldots,n)$ and use only the original rational derivatives on $y^2=x^3+225$ in
$$
           A_n=[J_{L(1+i+j)}]_{0\le i,j<n}.
$$
Multiply by a common rational scalar to get an integer matrix $A_n^\circ$ of content one. Its sign is immaterial. For all sufficiently large $n$ it has full rank. Write its positive Smith factors as $s_1(n)\mid\cdots\mid s_n(n)$.

At every sufficiently large ordinary $p\le n$, put $h=v_pL$ and let $D_{p,h}$ be the number, with multiplicity, of original zeros on $v_p(X)\ge h+1$. Then
$$
 \boxed{\quad
       \operatorname{rank}_{\mathbf F_p}(A_n^\circ\bmod p)=D_{p,h}+1,
 \qquad p\mid s_j(n)\ \Longleftrightarrow\ j\ge D_{p,h}+2 .\quad}    \tag{1}
$$
In particular an ordinary prime divisor $p\le n$ of the single positive integer $s_4(n)$ certifies that the original characteristic-zero central order $d_p$ is exactly two and that the whole usual primary group is finite. The weaker test $p\mid s_5(n)$ also certifies this finiteness by parity, allowing central order three. These finite-stage implications have no false positives outside fixed small exceptions. For each fixed ordinary $p$ the first Smith index divisible by $p$ is eventually exactly $d_p+2$. Thus every $p$ with $d_p=2$ eventually occurs as an actual divisor of $s_4(n)$, while a prime with $d_p>2$ never divides that integer at stages $n\ge p$.

For the fourth-factor test it suffices to use just four rows, all $n$ columns, and the gcd of the $4$-rowed minors after removing the matrix content. Divisibility of this gcd at $p\le n$ gives the same test. All these characteristic-zero minors are nonzero and have the same sign when the indices are increasingly ordered. The [positive Hölder criterion](2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md) selects primes missing from a numerator and uses the degree-$90$ section quotient. Here the prime divides a primitive Smith factor made solely from the original connected $J$, and the whole list of first divisibility indices gives the actual closed-disk counts.

## The reduction after removing the content

Write $e=p-1$, $C_p(X)=\sum_{k\ge2}a_kX^k$, $b=\min_k(v_p(a_k)+(h+1)k)$. By Weierstrass preparation $D=D_{p,h}$ is the largest minimizing index. The [closed-disk bound](2026-12-13-the-entire-first-closed-disk-of-the-original-ordinary-series-has-a-totient-bound-and-at-most-one-quarter-of-the-first-digits-can-underread-the-central-order.md) gives $D\le D_{p,0}<p-1$ for all the primes in the assertion. Put
$$
       P(Y)=\overline{p^{-b}C_p(\exp(LY\log(1+p))-1)} .
$$
This is a polynomial of degree $D$: the inner variable divided by $p^{h+1}$ reduces to a nonzero linear function in $Y$. The genuine moment comparison at positive $s$ divisible by $e$ is $C_p((1+p)^s-1)=e_su_p^{-s}J_s$ with $u_p$ a unit and $e_s=1-\pi^{s+1}/p\equiv1\bmod p$. Consequently
$$
 \overline{p^{-b}J_{L(1+i+j)}}=
                       \bar u_p^{L(1+i+j)}P(1+i+j).                   \tag{2}
$$
The lower bound $v_pJ_{L(1+i+j)}\ge b$ is attained already on row zero, since its labels cover $\mathbf F_p$ and $P$ is nonzero of degree $<p$. Removing the global rational content therefore has exactly the effect of dividing by $p^b$ and multiplying by a residual scalar unit. The additional factors in (2) are products of row and column units. The rank may be computed after extending the residue field.

The translates $P(Y+t)$ for $t\in\mathbf F_p$ span the full space of polynomials of degrees at most $D$. Indeed the coefficients from degree $D$ down to degree $D-k$ are polynomials in $t$ of degrees $0,\ldots,k$ with leading terms $[Y^D]P\,{D\choose l}t^l$ for $0\le l\le k$. All these binomial coefficients are units since $D<p$. In particular any $\min(D+1,4)$ distinct translates are independent, and the translates on all the residues have rank $D+1$. Evaluation at the column labels is injective on this polynomial space. This proves the asserted rank, including the four-row variant. The Smith statements follow by reduction of the primitive integer matrix.

The [strict shifted minors](2026-12-13-uniform-exponential-comparison-of-every-sparse-gram-matrix-of-the-original-derivatives-with-its-factorial-matrix-and-strict-positivity-of-all-shifted-minors.md) apply with shift $L/6$ and the row and column exponents $(L/6)i,(L/6)j$. They give full rank globally and the nonzero mixed minors for all sufficiently large $n$. Finally $D_{p,h}\ge d_p\ge 2+t_p$, where $t_p$ is the corank of the usual primary group and is even. At fixed $p$, $h\to\infty$ and the unique minimizing coefficient is eventually the one at $d_p$, since this coefficient is nonzero and all coefficients are integral. This proves the stated finiteness and eventual equalities.

## A fixed four-by-four archimedean and ordinary comparison

The rational Gram correlation from the first four labels,
$$
      B_n=\frac{\det[J_{L(1+i+j)}]_{0\le i,j<4}}
                       {\prod_{i=0}^3 J_{L(1+2i)}} ,
$$
satisfies $0<B_n<1$ and $1-B_n=O(e^{-cL})$ for all sufficiently large $n$. Indeed it is the determinant of the positive correlation matrix. In absolute value each normalized off-diagonal entry is $O(e^{-cL})$ by the original formula $J_s=a(90/\Omega)^s\,s!\mathscr E_s$, Stirling's formula at the midpoint of two distinct fixed multiples of $L$, and $\mathscr E_s=1+O(7^{-s/2})$. Strict inequality follows from strict positivity of the underlying form and its nonzero off-diagonal entries.

At every fixed sufficiently large ordinary prime it has the exact limit
$$
         B_n\longrightarrow
       \frac{\det[(1+i+j)^{d_p}]_{0\le i,j<4}}
                              {\prod_{i=0}^3(1+2i)^{d_p}}
                 \qquad\text{in }\mathbf Q_p.                         \tag{3}
$$
The marking powers separate row by row and column by column and cancel exactly. All unit-restriction Euler factors tend to one. Dividing each entry of the remaining matrix by $a_{d_p}(L\log(1+p))^{d_p}$ leaves the indicated powers in the limit. This rational limit is zero if and only if $d_p=2$. For $d\le2$ the kernel $(x+y)^d$ has rank at most three. For $d\ge3$, expand in monomials using the binomial theorem and take $x=1/2+i$, $y=1/2+j$. Each four-term Cauchy--Binet summand has the same sign, since the powers of $x$ are increasing and the complementary powers of $y$ are decreasing. Each generalized Vandermonde is nonzero, proving the claim. The Smith test uses all indicated columns in order to exclude finite-stage divisibility arising from a single accidental dependence. Infinitely many distinct admissible prime divisors of $s_4(n)$ or $s_5(n)$ remain to be established.
