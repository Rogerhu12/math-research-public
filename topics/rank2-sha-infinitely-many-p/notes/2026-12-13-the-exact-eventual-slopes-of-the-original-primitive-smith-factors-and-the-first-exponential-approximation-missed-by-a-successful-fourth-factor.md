# The exact eventual slopes of the original primitive Smith factors and the first exponential approximation missed by a successful fourth factor

Keep the primitive matrix and its Smith factors $s_m(n)$ from the [inner-disk divisibility theorem](2026-12-13-ordinary-finiteness-primes-as-actual-divisors-of-a-primitive-positive-hankel-matrix-and-the-exact-first-smith-index-of-every-inner-disk.md), with $L=6\operatorname{lcm}(1,\ldots,n)$. Fix a sufficiently large ordinary $p$, its marking, and the genuine analytic function
$$
         f(z)=C_p(\exp(z\log(1+p))-1),\qquad
         d=\operatorname{ord}_0 f,\qquad \mu_k=f^{(k)}(0).
$$
For fixed $m\ge1$ put
$$
 w_m=\min\left\{\sum_{i\in I}i+\sum_{j\in J}j:
     |I|=|J|=m,\quad
               \det[\mu_{i+j}]_{i\in I,j\in J}\ne0\right\},\qquad w_0=0 .
$$
These are all finite. There is a fixed integer $c_{p,m}$ such that, eventually in $n$,
$$
        v_p s_m(n)=(w_m-w_{m-1}-d)v_pL+c_{p,m}.                      \tag{1}
$$
In particular suppose $d=2$, which certifies finiteness of the whole usual primary group. Match $\mu_0,\ldots,\mu_5$ by the unique solution $f_*$ of a monic third-order homogeneous constant-coefficient differential equation with the prescribed first three initial data and the equation fitted using those same six derivatives. Then $\rho=\operatorname{ord}_0(f-f_*)$ is finite and $\rho\ge6$. The actual fourth Smith factor has
$$
                  v_p s_4(n)=(\rho-2)v_p L+c_{p,4}.                  \tag{2}
$$
Thus each such prime contributes at least four powers per added depth. The single four-by-four correlation determinant from the same theorem has precisely the same slope $\rho-2$, allowing another fixed intercept. In particular this order is visible from one fixed set of translated labels as well as the adelically primitive determinantal divisor.

## The genuine moment sequence has infinite Hankel rank

A finite Hankel rank for the $\mu_k$ would give a nonzero homogeneous constant-coefficient differential equation for $f$ in characteristic zero: a finite column relation annihilates all derivatives of the corresponding function at zero. The analytic solution of such an equation on a sufficiently small disk is a finite sum of exponential polynomials after adjoining the characteristic roots. Choose a positive multiple $B$ of $p-1$ and of a sufficiently large power of $p$ so that this description holds on $B\mathbf Z_p$ and all characteristic exponentials converge there. Then the sequence $f(Bj)$ would satisfy a constant-coefficient linear recurrence in $j$ for $j\ge1$. Multiplying by the marking unit to the power $Bj$ preserves this property.

The resulting sequence is exactly the algebraic sequence $(1-\pi^{Bj+1}/p)J_{Bj}$ by the original unit-restriction identity. Its entries lie in one number field. Finite Hankel rank over the completed local field implies finite rank over that number field, since vanishing of every minor of a fixed size descends. Therefore it would satisfy a constant-coefficient recurrence also in a complex embedding. Its absolute values grow faster than every exponential in $j$: the true Euler product gives $|J_{Bj}|\asymp (Bj)!\,|90/\Omega|^{Bj}$ with a fixed nonzero scale, while the omitted Euler factor has absolute value comparable to $p^{Bj/2-1/2}$ at large $j$. This contradiction proves infinite rank and finiteness of every $w_m$.

## The determinantal divisors at large depth

For row and column labels $x_i,y_j$ write
$$
        f(Z(x_i+y_j))
             = \sum_{a,b\ge0}\frac{\mu_{a+b}}{a!b!}Z^{a+b}x_i^a y_j^b.
$$
Taking an $m$-rowed minor gives a series in $Z$ whose first possible degree is $w_m$. Its coefficient there is the polynomial
$$
 H_m(\mathbf x,\mathbf y)=
 \sum_{|I|=|J|=m,\;\sum I+\sum J=w_m}
 \frac{\det[\mu_{i+j}]_{I,J}}{\prod_{i\in I}i!\prod_{j\in J}j!}
                         \det[x_a^i]_{1\le a\le m,\,i\in I}
                         \det[y_b^j]_{1\le b\le m,\,j\in J}.
                                                                         \tag{3}
$$
In each generalized Vandermonde determinant the first index ranges over the $m$ labels. Formula (3) is the finite coefficient form of Cauchy--Binet. Alternants for distinct partitions are linearly independent, as seen from their distinct exponent multisets; the same applies in the two separate variable sets. Thus $H_m$ is not zero. Its minimum valuation on integer tuples is finite and is attained on two fixed increasing tuples of distinct nonnegative integers, with the column labels positive. Indeed the integral tuples are dense in $\mathbf Z_p^{2m}$, the polynomial is continuous and nonzero, and repeated labels give zero. Replacing labels by sufficiently close distinct integers and permuting them leaves the valuation unchanged.

The remaining coefficients in the determinant expansion have a uniform lower valuation bound for integral tuples. This follows from boundedness of the coefficients of the restricted analytic series $f(z)$ and the integrality of the binomial coefficients in $(x+y)^k$, with $m$ fixed. On setting $Z=L$, every higher term eventually has strictly greater valuation than the minimum contributed by (3), uniformly in all labels. The fixed minimizing tuples occur in the sampled range once $n$ is large. Replacing the analytic entries by $u_p^{-L(x+y)}J_{L(x+y)}$ changes each entry by an error of valuation at least $L$; this follows from the exact Euler factor and the positive column labels. Such errors are negligible for fixed $w_m$ compared with $w_m v_pL+O_p(1)$. The marking powers separate into row and column units. We obtain a valuation $w_m v_pL+\kappa_{p,m}$ for the gcd valuation of all the unscaled $m$-rowed minors at this prime. For $m=1$ one has $w_1=d$. Subtracting the common content and taking consecutive determinantal quotients proves (1).

## The first rank-three approximation when $d=2$

The first three-by-three derivative Hankel determinant is $-\mu_2^3\ne0$ since $\mu_0=\mu_1=0$. The linear recurrence
$$
                \mu_{i+3}=c_0\mu_i+c_1\mu_{i+1}+c_2\mu_{i+2}
$$
therefore has a unique fit at $i=0,1,2$. This defines $f_*$ by its corresponding differential equation and matching data of orders zero through two. It matches derivatives through order five, and infinite Hankel rank gives finite first discrepancy $\rho\ge6$. All four-rowed minors of the infinite derivative matrix of $f_*$ vanish. To encounter index $\rho$ in a four-by-four minor, its total index weight must be at least $\rho+6$, since the first three indices on each side sum to at least $0+1+2$. Equality is attained with $\{0,1,2,3\}$ and $\{0,1,2,\rho-3\}$: only the last corner differs from the approximating matrix, and its cofactor is $-\mu_2^3\ne0$. Hence $w_4=\rho+6$, whereas $w_3=6$. Formula (1) now gives (2).

At this minimal weight the only potentially nonzero terms in (3) have sets $\{0,1,2,a\}$ and $\{0,1,2,b\}$ with $a,b\ge3$ and $a+b=\rho$. Their derivative minors are all the same fixed nonzero number, namely $-\mu_2^3(f-f_*)^{(\rho)}(0)$. At the four fixed row labels $0,1,2,3$ and column labels $1,2,3,4$ the remaining factors in every summand are strictly positive rational numbers, by the ordinary and generalized Vandermonde formulas (a zero first row label contributes the constant column). Their sum is nonzero in characteristic zero. Thus the same valuation slope $w_4$ holds for this fixed unscaled four-by-four determinant. Dividing by its four diagonal readings subtracts $4d=8$ from the slope, yielding the assertion about the correlation. This determines the full growth at a successful fixed prime; a lower bound for the number of distinct such primes is still needed.
