# Large Taylor orders at the two elliptic fibers

Keep the double-zero hypothesis, $J=A/B$, $T=A-1728B$, $H=h(J)$ and the charts of [the elliptic fiber calculation](R2119-superlinear-dispersion-at-both-elliptic-fibers-including-the-phase-classes.md). Put
$$
         M_T=\min\{p^2,(pH/\log p)^{2/5}\},\qquad
         M_A=\min\{p^2,(pH/\log p)^{3/7}\}.
$$
For $U=T,A$, in any one chart and at any one projective residue vector, including the zero vector as a separate class, we have
$$
        \sum_{\substack{q\mid U,\ q\nmid 6p\\
                       \text{given class}}} v_q(U)\log q\ll H/M_U.       \tag{1}
$$
Consequently each main set of [the simultaneous splitting theorem](R2119-simultaneous-splitting-of-the-main-pole-and-both-elliptic-contact-divisors.md) requires $\gg M_U$ different rational primes and at least that order of magnitude of distinct vectors, allowing a bounded list of charts. In particular the counts are $\gg p^{4/3}$ and $\gg p^{10/7}$ respectively by [the endpoint true pole estimate](R2119-divided-powers-beyond-the-coefficient-prime-and-the-endpoint-dispersion-of-true-poles.md). The bounds hold in both congruence classes of $p$ modulo three.

## 1. Bounding the number of lattice points in one color

Use the units $f_i$ and slopes of §1 of the elliptic fiber calculation, with $d=3$ for $T$ and $d=4$ for $A$. Write $\theta$ for the residue exponent vector. If it is zero, impose the stronger condition given by any nonzero $\theta$ in our construction: every exponent is already allowable. Take the box
$$
             \mathcal A=\{a\in[-L,L]^d\cap\mathbf Z^d:
                                   \theta\cdot a=0\bmod p\},
$$
with $L<p/2$ for $T$ and $L\le p^{2/3}$ for $A$. A color is the value on $a$ of the reduced linear log coefficient $\bar\ell_1$ at one embedding over $p$.

We claim there is an embedding with at most $O(p)$ elements of any one color. For $T$ choose the slope independent of $\theta$ on reduction as there. On fixing its value the possibilities lie on an affine line over the residue field, meeting the reduced rational box in at most $p$ points by an injective coordinate projection.

For $A$ take an independent row in exactly the same way, possible by the independence of the conjugate rows proved in §2 there. Let $\Lambda'$ consist of all integral differences satisfying the two homogeneous conditions, and write $\lambda_1,\ldots,\lambda_4$ for its Euclidean successive minima. For any nonzero $a\in\Lambda'$, the value $\ell_1(a)$ is nonzero by rational independence of the four slopes, and divisible at the chosen prime over $p$. Clearing a fixed denominator and taking the norm from the degree-six field gives $p\ll\|a\|^6$. Thus $\lambda_1,\lambda_2\gg p^{1/6}$. In addition
$$
                 \lambda_1\lambda_2\lambda_3\gg p,\qquad
                 \lambda_1\lambda_2\lambda_3\lambda_4\gg p^2 .
$$
Indeed three independent vectors have every three-rowed minor divisible by $p$ because the residue rank is at most two. Four vectors have determinant divisible by $p^2$ by integer row operations modulo $p$. Apply this to independent vectors attaining the minima.

By the lattice count of §4 of [the true pole calculation](R2119-beyond-linear-dispersion-of-true-poles-from-the-two-small-levels-alone.md), applied to differences with a representative of the color, the count is
$$
             \ll 1+L+L^2p^{-1/3}+L^3/p+L^4/p^2\ll p .
$$
For clarity, in the span of the lattice points in the doubled box, say of dimension $j$, the lattice has covolume comparable to $\lambda_1\cdots\lambda_j$ by Minkowski's second theorem and covering radius $O(L)$ by using $j$ short independent vectors. Volume comparison gives the indicated sum.

## 2. Controlling long tails in a single color

Use the series $\mathcal F_a(z)=\prod f_i(z)^{a_i/p}$. The log rows $\ell_i$ of the units through a fixed order $r$ span in characteristic zero and on reduction, by §3 of [the multiscale proof](R2119-a-multiscale-taylor-argument-for-all-three-fibers-on-the-double-zero-branch.md). Work over a finite local extension containing all the scales $p^{1/i}$ with $1\le i\le r$, and use $v(p)=1$.

We give some precision details for the small-order part of that proof. Given $m$ box vectors of a common color, take the relative columns (differences with a representative). There are fixed constants $C,B$ such that for
$$
                         C m\le n_*<p,\qquad m\ge1,
$$
scale $z=p^{1/2}x$ gives $\gg m$ combinations of monomials with boundedly many differences for their exponents, integral through $n_*$ and independent on reduction through $Cm$. Their coefficients in the unscaled linear combinations may be taken of valuation $\ge-Bm$.

Indeed use the induction of §1 of the multiscale proof starting at row two. For the coefficient assertion, at the terminal step only the constant is needed. At each preceding row $i$, the induction is used with an integer $j\le m$ and returns reductions independent on a prefix through $D=C_{i+1}j$. Transfer of these combinations from scale $i+1$ to scale $i$ costs at most $D(1/i-1/(i+1))$ in coefficient valuations. To verify this, before transfer every vector of coefficients of minimum valuation zero gives a unit in that prefix. After transfer the prefix minimum is at most the displayed cost. Thus in any combination integral after transfer the coefficients on this previous basis have valuations at least the negative of that cost. This applies to the saturated basis taken in the rescaling step. Multiplying with each representative column incurs no coefficient loss and uses just one extra difference. The selected products are already independent by the derivative interpolation there, so no inversion with uncontrolled cost is needed. The number of stages is fixed. Increasing $B,C$ covers all stages and gives the assertion. All divisions in that induction use only truncations below $p$.

Fix a sufficiently large integer $C'>\max(C,4(B+C+1))$ and restrict $m$ to at most $p/(2C')$. Take $n_*=C'm$. Rescale these combinations to $z=px$. As just proved, a saturated integral basis on the prefix through $Cm$ now costs at most another $Cm/2$ in the coefficient bound. All entries after that prefix through $n_*$ reduce to zero: the rescaling gives strictly more than $Cm/2$ in the tail before the basis change.

For every individual column used here, its exponent $a$ is a sum of differences within the color. Thus $\ell_1(a)$ is divisible at the chosen unramified prime. The log coefficients after substituting $px$ and dividing by $p$ have valuations at least $1$ in degree one and at least $k-1-v_p(k)\ge k/2$ in degree $k\ge2$ for large $p$, by the integral log derivative. The exponential therefore has ordinary coefficients in degree $k$ of valuation at least $k(1/2-1/(p-1))$. For $k>n_*$ this exceeds $(B+C/2)m$. Thus the **whole series** on the saturated basis are integral with independent polynomial reductions of degree at most $Cm$. No bound on the complex heights of the local transformations is used.

## 3. Derivative interpolation above the coefficient prime

Use coordinates $k![x^k]$ at $z=px$. Multiplication is integral in these coordinates by the binomial rule. The representative of color $c$ has reduced entries $c^k$ at every $k$: separate the linear exponential from the log terms of order at least two, whose exponential has integral positive-degree coefficients reducing to zero by the estimate in §2. Multiply the combinations for a color by its representative column. For an ordinary polynomial reduction $\sum P_j x^j$ in §2 the reduced factorial coordinates are
$$
              \sum_{j\le k} P_j\,k(k-1)\cdots(k-j+1)c^{k-j}.
$$
These are the ordinary derivative evaluations, of orders $j\le Cm<p$, on $X^k$. As in §3 of the endpoint true pole estimate, the input index $k$ can exceed $p$ because the factorial ratios are integers before reduction.

Put $N=|\mathcal A|\gg L^d/p$. Start from any $s\le N$ of its elements and cap the number $m_c$ retained in each occurring color at $\lfloor p/(2C')\rfloor$. By §1 we still have $\sum m_c\gg s$. All derivative orders through $Cm_c$ at the different colors give independent evaluations on polynomials of degree less than $\sum_c(Cm_c+1)$, by divisibility by the product of the corresponding linear factors with these multiplicities. Thus the above combinations give rank $\gg s$ on a prefix of length $O(s)$, over characteristic zero. All columns have exponents in the original congruence lattice of norm $O(L)$.

Echelon reduction in characteristic zero now gives positive lower density of ordinary vanishing orders in every prefix through $N$, including the bounded prefixes by the presence of order one. Indeed there is a nonzero lattice vector in the box for our choices below, and its linear coefficient is nonzero in characteristic zero by rational independence. The constant column is included. The prefix sumset argument of §2 of the multiscale proof gives full Taylor rank through $N$ by bounded products, still with exponents of norm $O(L)$.

## 4. Global use

For $d=3,4$ respectively choose $L$ to be the integer part of $c M_U^{1/(d-1)}$ for a sufficiently small fixed $c>0$. The box limits in §1 hold. Use $n=\lfloor c' L^d/p\rfloor\le N$ for a sufficiently small fixed $c'>0$. We have
$$
         n\ll p^2,\qquad
         n^2\log p\ll c^{2d-1} LH/p,\qquad
                         np/L\asymp M_U .
$$
The endpoint height bound ensures the box counts tend to infinity. Translate by a large fixed multiple of a congruence vector of length between $L$ and $2L$, obtained by multiplying a nonzero box vector. This preserves the rank and gives valuation at least $Ln_l/p$ at a place over each true pole $l$ on all translated monomials, by (2) of the elliptic fiber calculation.

Use the translated full minor to cancel the constant one through order $n$. As in §4 of the endpoint true pole proof the simultaneous coefficient height including one is $O(n^2\log p)$, using ordinary rows over the fixed number field. Thus the evaluated combination with one is nonzero by the true pole valuations and $\log B\sim H$, taking $c$ small. Its height is $O(LH/p)$. At each prime of the given residue class, all translated monomials have residue one and coincide with the local series, integral away from $6p$. The parameter valuation is $v_q(U)/2$ for $T$, $v_q(U)/3$ for $A$. Summing the resulting valuations, with the local coefficient losses bounded together by $O(n^2\log p)$ in normalized weights, gives (1) by the product formula in bounded degree. The assertions on counts follow by the main masses in the simultaneous splitting theorem.
