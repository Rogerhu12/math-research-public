# R45 supplement: unshifted native multiplication columns and a linear joint jet cutoff

**已证明的中间结论。** The rank statement concerns the actual original primitives and their exact denominators. Its small window does not detect the principal study-prime defect when the study prime exceeds the degree cutoff. Sources: [R45 original primitives](R45-original-annular-measures-and-integral-entire-dilation-primitives.md), [the actual 233 certificate](R43-supplement-the-two-actual-principal-digits-and-hankel-ranks-at-233.md), and [joint native jets](R45-supplement-joint-native-translation-jets-of-the-entire-primitives.md).

Use the same actual entire primitives $Y_{j,b,d}$ and rows $P_d$. Fix one $d=137$ or $219$. Let the primes $b\in[y/2,y]$, take $J=1$ or $2$ and choose any finite list $\mathcal I$ of distinct triples
$$
 (a,b,j),\qquad 1\le j\le J,\quad (a,b)=1,\quad b^j/4\le a\le b^j .
$$
Use **positive integral $a$**. Write $r=|\mathcal I|\ge1$. All columns $H_i(z)=Y_{j,b,d}(az)$ on this original row have independent $z$-jets through $C r$, with $C$ independent of $r,y,\mathcal I$. Their true entries, for $n\ge1$, are
$$
 [z^n]H_i=\frac{P_d^{(n)}(0)}{n!}\frac{a^n}{(b^n-1)^j}.            \tag{1}
$$
Thus increasing the number of multipliers does not shift any of the $b^n-1$ factors. A column at an individually eligible base $b$ is native integral at the same study prime and depth as $Y_{j,b,d}$, by pullback under integral formal multiplication $[a]$. This remains true at $p\mid a$. Every column satisfies uniformly
$$
 |[z^{2n}]H_i|\le e^{C_0(n+1)}(a/b^j)^{2n}n^{-n}.
                                                               \tag{2}
$$
The constants in this archimedean estimate are absolute for the two fixed rows. It follows by Cauchy on the circle $|z|=|\omega| (b^j/a)\sqrt n$, using the original section bound and the geometric small-argument tail. In particular $a\asymp b^j$ maintains bounded Gaussian type independently of the column count.

## Nonvanishing input for a fixed infinite progression of exact Hurwitz coefficients

Put $p_0=233$, $D_0=p_0(p_0-1)$. The native fixed-prime computation gives $v_{p_0}(M'_d(0))=1$ for both original Mellin measures and $M_d(0)=0$. We use this fixed certified first derivative solely to extract nonzero characteristic-zero Hurwitz coefficients. For completeness, for $n=D_0t,\ t\ge1$, the unit Mellin value is $M_d((1+p_0)^n-1)$; at this multiple of $p_0-1$ the tame character is trivial. The argument has valuation $2+v_{p_0}(t)$ and the linear term has valuation $3+v_{p_0}(t)$. All higher terms have valuation at least $4+2v_{p_0}(t)$ by native integrality. The original additive moment $\Omega_{p_0}^n P_d^{(n)}(0)$ differs from this unit moment by an integral element of $p_0^n W$ from $p_0\mathbf Z_{p_0}$, and $\Omega_{p_0}$ is a unit. In particular
$$
                       P_d^{(D_0t)}(0)\ne0\quad(t\ge1).            \tag{3}
$$
This requires no assertion about either curve's usual primary part at 233 and uses no varying-prime nonvanishing.

## Joint Vandermonde proof including the denominator correction

Take $n=D_0(t_0+k)$, $0\le k<r$. By (3) divide these rows by the nonzero $[z^n]P_d$; this division is used only for a characteristic-zero rank argument. Divide column $i$ by $x_i^{t_0}$, where $x_i=(a/b^j)^{D_0}$. The resulting matrix has entries
$$
                 x_i^k (1-b^{-D_0(t_0+k)})^{-j}.
$$
The $x_i\in[4^{-D_0},1]$ are distinct, since the positive fractions are reduced with denominators powers of distinct primes or unequal powers of the same prime. Their separation is at least $c_{D_0}y^{-2J}$ by clearing two denominators and the derivative lower bound on $u\mapsto u^{D_0}$ for $u\in[1/4,1]$. For the Vandermonde matrix $A_{k,i}=x_i^k$, Lagrange interpolation bounds its inverse norm by $r\,2^r(c_{D_0}^{-1}y^{2J})^{r-1}$: numerators are products of $r-1$ linear factors with roots of absolute value at most one. The perturbation has norm at most $Cr(y/2)^{-D_0t_0}$ for $y\ge4$, using the exact original correction. Since $\log(y/2)\ge\frac12\log y$ for $y\ge4$, $t_0=\lceil C_1r\rceil$ with a sufficiently large fixed $C_1$ gives $\|A^{-1}\|\|E\|<1$. This proves the rank bound for the full list, including multiple centers and both depths, on the selected original row. The row-index constant contains $D_0$ and is not small. One may adjoin the constant by using the additional row zero.

## Native readout and the size restriction

The earliest rank-increasing rows in the even invariant coordinate are also rows of the same nonzero determinant in the native parameter $t^2$: a unit lower triangular row transition preserves every initial rank, and the lexicographically first nonzero maximal minor is unchanged by Cauchy–Binet. This argument does not identify an arbitrary later minor with its native counterpart. In the special case where all columns have the same $b,j,d$, if $0<n_1<\dots<n_r$ are the first $r$ nonzero degrees of $P_d$, then the first pivot determinant is exactly
$$
 \det(a_i^{n_k})\ \prod_k
   \frac{P_d^{(n_k)}(0)}{n_k!\,(b^{n_k}-1)^j}.
$$
The generalized Vandermonde is nonzero: a polynomial with at most $r$ nonzero real monomials has at most $r-1$ distinct positive roots, by induction with Rolle's theorem after factoring its smallest monomial. A real kernel vector exists if this real matrix is singular. This establishes the formula and all pivot rows without any saturation assumption.

One eligible $b$ provides $\asymp b^j$ positive integral scales in the displayed interval. On $y=(\log X)^C$, their aggregate dimension for $m$ such centers is $O(m y^J)$. For study primes in $[X^\epsilon,X]$, all sufficiently large $X$ have the displayed joint cutoff strictly below $p-1$. Every positive moment in that rectangle then has nontrivial tame weight; the omitted principal pole in [R46](R46-supplement-exact-principal-defect-and-native-pluecker-coordinates.md) contributes exactly zero through the cutoff. Thus this bounded-scale rectangle has no additional condition from the original principal double zero at those primes. Introducing arbitrarily large positive integral multipliers imposes the actual type cost $2n\log^+(a/b^j)$ in (2); using common denominators instead imposes their finite-place cost. The unshifted denominator and the joint linear cutoff supply an alternative to formal translations. They do not yet furnish an infinite set of nonzero original study-prime digits.
