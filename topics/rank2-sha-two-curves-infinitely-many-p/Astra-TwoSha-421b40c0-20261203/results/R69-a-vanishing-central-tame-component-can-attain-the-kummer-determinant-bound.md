# A vanishing tame component can leave the ordinary Kummer determinant unchanged

Let $p\ge5$, $M=p-1$. Consider integral bounded measures on $(\mathbf Z_p^\times)^2$, invariant under interchange of the two coordinates. For each $n\ge2$ there is such a measure $\mu=\mu_{p,n}$ with the following properties.

* Its component for the pair of trivial tame characters is zero as a measure on the two principal unit groups. In particular its Mellin transform on this whole component is zero to every order.
* Write $H_{ij}=\int x^iy^j\,d\mu$ for $0\le i,j<n$ and $n_a=\#\{0\le i<n:i\equiv a\bmod M\}$. Then
$$
   v_p(\det H)=
   2\sum_{a=0}^{M-1}
    \left\{\binom{n_a}{2}+\sum_{j=0}^{n_a-1}v_p(j!)\right\}.             \tag{1}
$$
This is the lower bound from ordinary one-variable Kummer divisibilities applied to the rows and the columns of a general bounded integral measure.

Indeed, reorder the indices by $i=a+Mr,\ 0\le r<n_a$, and let $u_h=(1+p)^h$ for $0\le h<\max n_a$. Form the set of labels $(a,h),\ 0\le h<n_a$. Since $n_0=\lceil n/M\rceil\le n/2$ for $M\ge4,\ n\ge2$, one can swap each $(0,h)$ with a different noncentral label, and fix all remaining labels. Let $P$ be the integral symmetric permutation matrix so obtained. For labels outside the allowed ranges put their matrix coefficients equal to zero. At each pair of principal units $(u_h,u_j)$ prescribe $P_{(a,h),(b,j)}$ as its full tame Fourier transform. Explicitly, put mass
$$
 \frac1{M^2}\sum_{a,b=0}^{M-1}
              \zeta^{-a}\eta^{-b}P_{(a,h),(b,j)}
       \quad\text{at }(\zeta u_h,\eta u_j),
       \qquad\zeta,\eta\in\mu_M\subset\mathbf Z_p^\times .
$$
These are integral masses, define a symmetric finite measure, and tame orthogonality gives the prescribed transform. The entire $(0,0)$ component vanishes point by point.

Put $(V_a)_{rh}=u_h^{a+Mr}$ for $0\le r,h<n_a$. Then
$$
 H=\operatorname{diag}(V_a)P\operatorname{diag}(V_a)^{\mathsf t}.
$$
The column factors $u_h^a$ are units. The remaining determinant of $V_a$ is the Vandermonde on $u_h^M$, with $v_p(u_j^M-u_h^M)=1+v_p(j-h)$ for $h<j$. Multiplying its ordinary elementary pair factors gives (1).

For the claimed universal lower bound replace the monomials $x^{a+Mr}$ by $x^a\prod_{h<r}(x^M-u_h^M)$ in each block, a triangular change of determinant one. On $\mathbf Z_p^\times$, write $x=\zeta(1+p)^t$ with $t\in\mathbf Z_p$. The product is divisible by $p^r r!$: each factor has valuation $1+v_p(t-h)$, and $\prod_{h<r}(t-h)/r!\in\mathbf Z_p$ by the integral binomial polynomial. Apply the same change in the other variable. Integral moments of a bounded integral measure still have integral values after factoring out these row and column powers. This proves the lower bound for *every* such measure.

The same proof applies to an array restricted to indices $di,dj$, where $p\nmid d$, by replacing the effective tame group by its $d$th-power image of size $M'=M/\gcd(M,d)$, and the ratio of successive principal-unit exponents by $dM'$. Equivalently, choose lifts of the elements of $\mu_{M'}$ under $\zeta\mapsto\zeta^d$. Bounded integrality and character orthogonality on the quotient are unchanged. This variant requires that the central labels admit distinct noncentral partners (for example $M'\ge3$, $n\ge2$ except when $n=1$; directly use $\lceil n/M'\rceil\le n/2$). 

Thus simultaneous divisibility of the distinguished tame grid, even at every weight and to arbitrary depth, together with boundedness and symmetry, does not imply **any** additional valuation in (1). The measure is allowed to depend on $p,n$; this is enough to delimit deductions from these local hypotheses alone. The original fixed Kronecker array in R68 obeys its own two Euler factors, translation laws, and algebraic relations across different tame rectangles and different primes. The construction does not realize that particular array and does not rule out stronger estimates that use those relations.