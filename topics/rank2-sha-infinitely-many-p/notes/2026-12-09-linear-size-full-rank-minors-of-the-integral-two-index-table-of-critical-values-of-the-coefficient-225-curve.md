# Linear-size full-rank minors of the integral two-index table of critical values of the coefficient-225 curve

Write $K=\mathbf Q(\delta)$, $\delta^2=-3$, $E:y^2=x^3+225$ and $\Lambda=\Omega\mathcal O_K$ for its marked Néron period lattice. Let $A_\Lambda=\operatorname{area}(\mathbf C/\Lambda)/\pi_{\mathbf R}$, $M=90$, and choose $u_0\in\mu_6$ such that $u_0\Omega$ is purely imaginary. Let $\psi$ be the arithmetic CM character and $\mathcal A$ the actual $648$ marked points. Every ideal $\mathfrak a$ prime to $M$ has exactly one generator $\alpha=\psi(\mathfrak a)$ with residue in the kernel of the finite CM character. We use nonnegative exponents $a\ge b$ both divisible by six and define
$$
 J_{a,b}=\frac{a!}{\delta u_0^{a+b+1}}
  \left(\frac M\Omega\right)^{a-b+1}
  \left(\frac{\bar\Omega}{\Omega A_\Lambda}\right)^b
         L^{(90)}(\bar\psi^{a+b+1},a+1).
 \tag{1}
$$
The diagonal is the fixed rational sequence $I_a$ from [the two central values](2026-12-09-two-central-hecke-values-and-a-sequence-integral-away-from-thirty-for-the-quadratic-robert-residue.md). We prove that (1) is a single table in $\mathbf Z[1/30]$. It has rectangular submatrices of rank $d$ with $d$ consecutive admissible first exponents and $O(d)$ consecutive admissible second exponents, all $O(d)$. Keeping $a$ as the first matrix index is essential: its factorial then scales an entire row, so the rank proof applies to the original arithmetic entries. We also compute which low-order minors detect the additional ordinary augmentation condition.

## The rational functions and the two differentiations

Put $u=a-b$. At $u=0$ use the cited diagonal result. At $u\ge6$, use on the marked Weierstrass family the value
$$
           \sum_{A\in\mathcal A'}\bigl(-D^{u-1}x\bigr)(A),
   \qquad D=d/\omega' .
$$
Here $D^{u-1}$ is iterated differentiation of the elliptic function in the invariant direction. The chosen coordinate $x$ is taken in the standard Weierstrass normalization associated with the differential (equivalently $\wp$). In the flat Hodge family with periods $v\mapsto v-w\bar v/A_\Lambda$, the translated old points are carried with their labels. This rational function evaluates the $u$th elliptic derivative of the marked zeta sum, because $\zeta'=-\wp$. Its $b$th ordinary derivative with respect to the horizontal parameter $w$ at zero is
$$
 (-1)^u a!\,A_\Lambda^{-b}
  \sum_{A\in\mathcal A}\sum_{\ell\in\Lambda}
         \frac{\overline{\ell+A}^{\,b}}{(\ell+A)^{a+1}}
   =(-1)^u\,\delta u_0^{a+b+1}J_{a,b}.                            \tag{2}
$$
In fact differentiating first in the elliptic variable contributes $(-1)^u u!$ and the horizontal expansion of $(t-w\bar t/A_\Lambda)^{-u-1}$ contributes $\binom{u+b}{b}$. The ordinary horizontal derivative contributes $b!$. The $\zeta$ linear subtraction is gone since $u\ge6$. The series and all its required horizontal coefficients are absolutely convergent, the absolute exponent in the lattice being $u+1>2$. Uniform convergence on any sufficiently small horizontal disk follows from the real-linear period map being bounded below. Substitute $\ell+A=(\Omega/M)\psi(\mathfrak a)$ to obtain (1). In particular the ideal sum itself, with its actual CM phase, is
$$
             \sum_{(\mathfrak a,M)=1}\alpha^{-a-1}\bar\alpha^b .
 \tag{3}
$$
For $u\to\infty$ this tends to one exponentially, uniformly in $b$. This follows by separating the unit ideal and bounding the rest by $\sum_{N\mathfrak a>1}(N\mathfrak a)^{-(u+1)/2}$.

For the integral derivative statement use the enhanced short Weierstrass family and the vector field giving the derivatives of the flat Hodge lift in the integral proof of the cited diagonal formula. Its algebraic vector field is defined with $6$ and the discriminant inverted, and extends to the finite étale marked levels there after their primes have been inverted. The identity of the vector-field flow with $w$ uses the horizontal pair $e_0, e_1$ at the point, with differential $e_0+w e_1$. The derivation $D$ on a Weierstrass fibre is likewise integral after these same inversions, since for $Y^2=X^3+D_0 X+B_0$ it takes $X$ to $2Y$ and $Y$ to $3X^2+D_0$. All the transported primitive torsion points avoid the zero section in the good reductions. Thus iterating both derivatives in the stated order in (2) gives elements of the ring of old integers with only $2,3,5$ inverted. The Galois-invariant trace over the old orbit lies in $K$, with all the initial Hodge data defined over $K$. Finally the complex $L$-value in (1) is real by conjugating ideals, and $\bar\Omega/(\Omega A_\Lambda)=(2\pi_{\mathbf R}/\sqrt3)/\Omega^2$. Since $a+b+1$ is odd and $u_0\Omega$ purely imaginary, division by $\delta u_0^{a+b+1}$ gives a real value. It is therefore in $\mathbf Q$, and integrality just proved puts it in $\mathbf Z[1/30]$.

## A finite interpolation argument retaining the primitive old coefficients

There exist positive integers $L,C$ independent of $d$ such that, with $B=Ld+1$ and $A=B+Cd$, the matrix
$$
        \bigl(J_{6(A+i),\,6(B-j)}\bigr)_{
                  0\le i<d,\ 0\le j\le Ld}
               \quad\hbox{has rank }d\quad(d\ge1).                 \tag{4}
$$
We give the proof over the chosen complex embedding. Every gamma, period and orientation factor in (1) separates as a product of a nonzero row factor and a nonzero column factor, including $a!$. Additional positive row and column scalings by powers of $d^3$ present (3) in the form
$$
    \sum_{\alpha} w_\alpha z_\alpha^i\bar z_\alpha^j,\qquad
       z_\alpha=d^3/\alpha^6,\qquad
       w_\alpha=\bar\alpha^{6B}/\alpha^{6A+1}.                     \tag{5}
$$
The distinct ideals give distinct nodes because the only sixth roots of unity are the units of $K$ and associates generate the same ideal. The weights are complex in general. We keep them intact and use interpolation in the column variable to isolate one of them.

Here are elementary lattice estimates with constants independent of $d$. There is a fixed $c>1$ such that one can choose $d$ nodes with $d\le N\alpha\le cd$. Indeed ideals prime to $(90)$ correspond to lattice points in a fixed union of nonempty congruence classes modulo $90$ with one generator per ideal, or one may count points in all admissible residue classes and divide by six. Each congruence class in a fixed annulus of radii comparable to $\sqrt d$ has its area main term and $O(\sqrt d+1)$ boundary error by comparison with translates of a lattice cell. Increasing $c$ handles bounded $d$ as well. For any fixed $K_0>c$ the number of nodes $N\alpha\le K_0d$ is at most $L_0d$, for an absolute integer $L_0$ depending on $K_0$. All these nodes in the $z$-plane are separated by at least $c_0d^{-1/2}$ with $c_0>0$ depending only on $K_0$. For a proof assume $|\alpha|\ge|\beta|$. The ratio $t=\beta/\alpha$ lies in the closed unit disk and $|1-t^6|\ge c_1\min_{\epsilon\in\mu_6}|t-\epsilon|$ there, by the six simple zeros and compactness. Distinct ideals give $|\beta-\epsilon\alpha|\ge1$. Therefore
$$
 |z_\beta-z_\alpha|=d^3|\beta|^{-6}|1-t^6|
          \ge c_1d^3|\beta|^{-6}|\alpha|^{-1}
          \ge c_0 d^{-1/2}.
$$

Consider coefficients of a possible row relation in the scaled matrix. Normalize their polynomial $P$ of degree at most $d-1$ to have maximal coefficient one in complex absolute value. Among the $d$ annular nodes just chosen there is a $\beta$ such that $|P(z_\beta)|\ge\exp(-c_2d)$. In fact those nodes lie in $|z|\le1$, and for any one of them the product of its distances to the others is at least $\exp(-c_3d)$. To see this, disjoint disks of radius $c_0/(2\sqrt d)$ about points show that the $j$th nearest neighbor is at distance at least $c_4\sqrt{j/d}$, decreasing the constant also for the first few neighbors. Multiplication and $d!\ge(d/e)^d$ prove the product estimate. The numerator polynomials of the Lagrange basis have coefficients bounded by $2^d$. Interpolation of $P$ now proves the lower bound.

Choose $K_0>c$ so large that $K_0^{-3}<1/2$, then $L\ge L_0$. For this $\beta$ form the column polynomial
$$
       Q(t)=\prod_{\substack{N\alpha\le K_0d\\ \alpha\ne\beta}}
                      \frac{t-\bar z_\alpha}{\bar z_\beta-\bar z_\alpha}.
$$
It has degree at most $Ld$ and equals the individual indicator of $\beta$ on the entire truncated set. For $|t|\le K_0^{-3}$ one has $|Q(t)|\le\exp(c_5d)$ with $c_5$ depending only on $K_0$. Indeed for $|z_\alpha|>3$ each quotient is bounded by $2$. The other numerator factors are bounded by $4$ and their denominator product has the preceding disk-packing bound, using the same separation and at most $L_0d$ nodes. This gives the asserted exponential bound. Also $|P(z)|\le2$ on this small disk.

If the rows were dependent evaluating the entire untruncated sum on the pair of test polynomials would give $\sum_\alpha w_\alpha P(z_\alpha)Q(\bar z_\alpha)=0$. The contribution of $\beta$ has absolute value at least $\exp(-c_2d)(cd)^{-3(A-B)-1/2}$. The absolute value of the entire tail is at most
$$
 c_6\exp(c_5d)(K_0d)^{1-3(A-B)-1/2}.
$$
For this estimate use the elementary $O(x)$ count of ideals of norm $\le x$ in successive dyadic annuli; the exponent is sufficiently large and the geometric tail constant is uniform. Taking $A-B=Cd$ with one sufficiently large fixed integer $C$ makes the tail smaller than the isolated term for every $d$, since $K_0/c>1$. This proves (4). Positivity of the weights at different ideals is not needed. In particular ordinary vanishing conditions on long blocks of this table confront actual nonzero rational minors on a linear index window.

## The ordinary augmentation condition and a minor nonzero in every large weight

At each ordinary prime on the full old ray in [the two-direction Katz comparison](2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md), take $p=\pi\rho$ with connected marking $\pi$, $\rho=\bar\pi$, and let $r_p$ be the usual Selmer corank over $\mathbf Q$. For $a\ge b>0$ divisible by $p-1$, the original bounded unit measure satisfies
$$
 \int x^a y^b\,d\mathcal B
   =c_0 c_1^a c_2^b
        (1-\pi^a/\rho^{b+1})(1-\pi^b/\rho^{a+1}) J_{a,b},
 \qquad
 v_p(J_{a,b})\ge r_p\bigl(1+\min(v_p a,v_p b)\bigr).              \tag{6}
$$
The constants are fixed $p$-adic units at the given marking. Indeed the Hecke character is $\psi^{a+1}/\bar\psi^b$ and its primitive value at zero is exactly the $L$-value in (1). Bannai–Kobayashi Theorem 3.11 gives the complex factor $a!(2\pi_{\mathbf R}/\sqrt3)^b(M/\Omega)^{a+b+1}$ and the ordinary factor $\Omega_p^{a+b+1}$. The extra power $M^{2b}$ relative to (1) is a column factor. The two Euler factors in (6) are units. The unramified-period normalization in the cited measure divides out the single leading $\Omega_p$. Each coordinate rescaling in the finite Fourier comparison gives a fixed unit power separately in $a,b$. Hence one can take each of $c_1,c_2$ to be $\Omega_p$ times a unit in $\mathbf Z_p^\times$ at the selected full-ray embedding, and $c_0$ is a unit. Since $\mathcal B$ lies in the $r_p$th power of the two-variable augmentation ideal, evaluation at the two powers of $1+p$ proves (6). If the entire usual primary group is infinite, $r_p\ge4$ by the original parity and CM Selmer comparison.

One explicit noncentral minor is
$$
        C_h=J_{3h,h}J_{4h,2h}-J_{3h,2h}J_{4h,h},\quad 6\mid h,\ h>0.
 \tag{7}
$$
It is nonzero for every sufficiently large such $h$. Divide both terms by the common product of their two row and two column factors from (1), retaining the four ideal sums. Let $\lambda_7=\psi(\mathfrak l)$ for either prime above seven, and take $\theta=\arg\lambda_7$. The resulting complex determinant equals
$$
       -2\,7^{-(h+1)/2}\cos((5h+1)\theta)
                     + O(13^{-h/2}+7^{-h}).                         \tag{8}
$$
Indeed the $a-b$ gaps in the four entries are $2h,2h,h,3h$, respectively. On the first two and last entries the remaining ideal sum after the unit ideal is $O(7^{-h})$. The entry $(3h,2h)$ has the two indicated conjugate norm-seven terms, and all remaining admissible ideals have norm at least $13$. Summing by dyadic shells bounds their absolute contribution by $O(13^{-h/2})$, uniformly for large $h$. The complex number $\lambda_7/\bar\lambda_7$ has infinite order by its two opposite nonzero ideal valuations. In particular $(\lambda_7/\bar\lambda_7)^{5h+1}\ne-1$. A nearest odd multiple of $\pi_{\mathbf R}i$ to $(5h+1)\log(\lambda_7/\bar\lambda_7)$ has multiplier $O(h)$, with a fixed branch of the logarithm. The lower bound for a nonzero linear form in logarithms of the two fixed algebraic numbers $\lambda_7/\bar\lambda_7$ and $-1$ gives $|\cos((5h+1)\theta)|\gg h^{-c}$ for a fixed $c$; when the angular distance is bounded away from zero this is immediate. See [Baker–Wüstholz, Logarithmic forms and group varieties](https://doi.org/10.1515/crll.1993.442.19). This proves the assertion from (8). On the arithmetic side (6) yields $v_p C_h\ge2r_p(1+v_p h)$ for every covered $p$ with $p-1\mid h$. Thus $v_p C_h<8(1+v_p h)$ would give finiteness of the entire usual $p$-primary group. The archimedean expansion proves nonidentity; by itself it gives no such valuation upper bound.

## Returning the original diagonal from arbitrarily remote noncentral weights

The central value has the following integral expression modulo an explicit power, using only the fixed noncentral table. Suppose $(p-1)^2\mid h$, $h>0$, and put $e=1+v_p(h)$. For every integer $k\ge1$ one has
$$
 I_h\equiv\sum_{j=1}^k(-1)^{j-1}\binom{k}{j}J_{(j+1)h,h}
                   \pmod {p^{\min(ke,h)}} .                         \tag{9}
$$
All coefficients and entries displayed in this congruence are rational, with denominators supported at $30$. The squared tame period in the hypothesis makes this an assertion for the actual numbers rather than a coordinate rescaling unknown to the rational table.

Here are the period and precision arguments. An ordinary formal multiplicative isomorphism for the fixed Néron model exists over the completed maximal unramified integers, as in the linked Katz comparison. The ratio of its Witt Frobenius conjugate to the original is an automorphism of $\widehat{\mathbf G}_m$ since the curve and differential descend to $\mathbf Z_p$. Such an automorphism has differential in $\mathbf Z_p^\times$: its action on the constant geometric Tate module of compatible multiplicative torsion points (as an abstract free $\mathbf Z_p$-module) is multiplication by a unit. The action determines the formal homomorphism, since an integral bounded power series vanishing on the entire system of $p$-power torsion is zero by finite Fourier inversion on its Amice measure. Equivalently the endomorphism with this action is $[u](T)=(1+T)^u-1$, $u\in\mathbf Z_p$. Consequently $\sigma(\Omega_p)/\Omega_p\in\mathbf Z_p^\times$ regardless of which of the two reciprocal conventions for the period is chosen. In the residue field $\bar\Omega_p^{p-1}\in\mathbf F_p^\times$. It follows that $c_i^{(p-1)^2}\in1+pW$ for $i=1,2$ by the explicit factors after (6), with $W$ the complete unramified integers. Therefore $c_i^h\in1+p^eW$. In addition $x^h,y^h\in1+p^e\mathbf Z_p$ on the full unit domain. This use of Frobenius concerns only the finite residue of the period; it asserts no algebraicity of $\Omega_p$.

For each integer $s\ge1$ put
$$
 U_s=c_0^{-1}\int (x^h/c_1^h)^s (y^h/c_2^h)\,d\mathcal B .
$$
By (6) this equals $J_{sh,h}$ times its two displayed Euler factors. Both factors are one modulo $p^h$, uniformly for $s\ge1$. Each $J_{sh,h}$ is integral. Thus $U_s\equiv J_{sh,h}\bmod p^h$. The forward difference of order $k$ on the complete integral multiplies its integrand by $(x^h/c_1^h-1)^k$, so it belongs to $p^{ke}W$ at each $s$. Apply this at $s=1$ and use $J_{h,h}=I_h$ to get (9), with the congruence descending to rational $p$-integers.

One may take the $k$ interpolation nodes to start at any integer $s_0\ge2$. More explicitly the polynomial in $s$ with values in $W/p^{ke}W$ given by
$\sum_{i=0}^{k-1}\binom{s-1}{i}(\Delta^i U)_1$ takes the values $U_s$ at every positive integer modulo $p^{ke}$, by finite Newton expansion there. Its value at $1$ is also $\sum_{i=0}^{k-1}\binom{1-s_0}{i}(\Delta^i U)_{s_0}$ modulo the same power. This follows by translating the binomial basis with the integral Vandermonde identities (or by first interpolating a polynomial with lifted integral Newton coefficients, then reducing). The latter reads only $U_{s_0},\ldots,U_{s_0+k-1}$, with integer coefficients. Replacing these $U$ values by (1) has the same $p^h$ cap. Thus the original diagonal is accessible through arbitrarily remote, absolutely convergent noncentral ideal sums. Their row factorials and CM periods in (1) are part of the congruence.

For a direct rank-two comparison take $h_j=(p-1)^2p^j$. All of the following limits exist in $\mathbf Q_p$, and the equality is an exact one:
$$
 \lim_{j\to\infty}\frac{I_{h_j}}{h_j^2}
   =3\lim_j\frac{J_{2h_j,h_j}}{h_j^2}
    -3\lim_j\frac{J_{3h_j,h_j}}{h_j^2}
      +\lim_j\frac{J_{4h_j,h_j}}{h_j^2}.                           \tag{10}
$$
In fact the group-ring series in (6) has no terms of total degree zero or one. On the ray $(a,b)=(sh,h)$ its value divided by $h^2$ tends to $\log_p(1+p)^2 Q_2(s,1)$, where $Q_2$ is its homogeneous quadratic term in the chosen principal-unit variables. The factors $c_i^{sh},c_i^h$ tend to one here by the period argument, and the Euler factors tend to one by their positive-weight estimates. The remaining factor is just $c_0^{-1}$. Equation (9) at $k=3$ also proves (10) directly, since $3e-2v_p(h_j)\to+\infty$. Each limit of rational numbers lies in $\mathbf Q_p$. By the proven nondegenerate anticyclotomic mixed height of the two original points and the [two-direction rational criterion](2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md), the common native limit in (10) is nonzero if and only if the entire usual primary group is finite. In that case at least one of the three noncentral limits is nonzero. If that primary group is infinite then (6) makes all three zero. The number of primes giving the nonzero alternative remains undetermined.

The full-rank complex assertion (4), the individual minor (7) and the local return (9) apply to the same fixed entries. At a fixed $p$ the fourth-order improvement applies where *both* exponents have trivial tame weight and corresponding principal weights approach zero. A large rectangular minor with arbitrary intervening weights does not inherit that improvement simply by containing one native cell. A further global valuation or rank estimate that keeps this restriction is needed to use (4) for infinitely many primes.
