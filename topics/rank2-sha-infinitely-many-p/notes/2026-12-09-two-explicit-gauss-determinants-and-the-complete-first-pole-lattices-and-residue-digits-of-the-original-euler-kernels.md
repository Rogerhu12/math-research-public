# Two explicit Gauss determinants and the complete first-pole lattices and residue digits of the original Euler kernels

Use the marked six-term function $f_2$, $v=-4t^3/27$, $W=(1-v)^{-1}$, and the normalized periods $A=F(1/12,7/12;2/3;v)$ and $B=F(5/12,11/12;4/3;v)$, where $F$ denotes the Gauss hypergeometric series with constant one. Write $\theta=v\,d/dv$, $U=A/B$, $G=f_2W/B$, $C=W/(AB)$ and
$$
 \begin{aligned}
 T_+&=(3\theta+5)^{-1}(GU),&P_{1,+}&=CT_+,\\
 T_-&=(3\theta+7)^{-1}(G/U),&P_{1,-}&=CT_- .
 \end{aligned}
$$
The native kernel is $P_{1,+}$ for inert primes and $P_{1,-}$ for split primes of $\mathbf Q(\sqrt{-3})$. We use the fixed differential and spherical section of $E_{225}$ from [the two Euler ladders](2026-12-09-the-two-fixed-euler-ladders-their-ordinary-parent-trace-and-nonzero-block-hankel-minors-of-linear-size.md). All local claims omit a fixed finite set. We construct an explicit rational comparison determinant at each of the two periods, compute its full signed valuation, and identify the actual leading and next residue digits at the first pole circle of each native kernel. The polar part alone has a complete Smith formula in every size beyond the degree of that circle.

## A comparison with known determinants at every place

For either triple $(a,b;c)$ displayed above write $F=F(a,b;c;v)$ and
$$
 M_F(v)=\frac{F(a,b+1;c+1;v)}{F(a,b;c;v)}
        =\frac{c}{b(c-a)}\left(b+(v-1)F'(v)/F(v)\right).
 \tag{1}
$$
For the second identity integrate the derivative of
$x^b(1-x)^{c-b}(1-vx)^{-a}$ over $0<x<1$. For the normalized beta average with density proportional to $x^{b-1}(1-x)^{c-b-1}$ and $H=(1-vx)^{-a}$, this gives $(c-a)\int xH=bF+(v-1)F'$. Both triples have $0<b<c$, so the boundary terms vanish. Thus the comparison sees every simple first-circle zero of $F$ through an actual logarithmic derivative. Its full moments are fixed independently of the prime.

The Stieltjes-fraction coefficients of $M_F=1/(1-g_1v/(1-g_2v/(1-\cdots)))$ are
$$
 g_{2j+1}=\frac{(a+j)(c-b+j)}{(c+2j)(c+2j+1)},\qquad
 g_{2j+2}=\frac{(b+j+1)(c-a+j+1)}{(c+2j+1)(c+2j+2)}
 \quad(j\ge0).
$$
This is [Gauss's continued fraction, DLMF 15.7.1–15.7.2](https://dlmf.nist.gov/15.7), normalizing each denominator to one and using $F$ rather than the regularized function. If $m_i=[v^i]M_F$, then
$$
 \det(m_{i+j})_{0\le i,j<m}
      =\prod_{k=1}^{m-1}(g_{2k-1}g_{2k})^{m-k}.                   \tag{2}
$$
Indeed the even contraction is the Jacobi fraction with diagonal coefficients $g_1,g_2+g_3,g_4+g_5,\ldots$ and lower recurrence coefficients $\lambda_k=g_{2k-1}g_{2k}$. One elementary proof is to form the tridiagonal matrix with this diagonal, superdiagonal one and subdiagonal $\lambda_k$. Its $(0,0)$ resolvent series is the Jacobi fraction by successive Schur complements, so its moments are the $m_i$. The monic three-term recurrence polynomials give mutually orthogonal rows with norms $1,\lambda_1,\lambda_1\lambda_2,\ldots$: the recurrence and tridiagonality show that the $k$th polynomial applied to the first basis vector has support only on the $k$th vector, with coefficient the product of the first $k$ subdiagonal entries. Applying the transposed recurrence has coefficient one. The change from powers is monic triangular; taking the product of norms proves (2). Every factor is positive. In particular the signed valuation of this comparison determinant at every prime, including any positive part, is exactly the sum of the elementary valuations in (2). The monic change need not be integral at every prime, and no global Smith assertion for the full comparison matrix is needed for (2).

## Two digits of every actual first-circle residue

At an inert prime put $h=(p+1)/3$ and let $\alpha$ range over the first $h$ zeros of $A$ in the $v$ coordinate. At a split prime put $h=(p-1)/3$ and use the first $h$ zeros of $B$. The [Newton computation](2026-12-09-the-arithmetic-of-the-first-period-zeros-and-a-periodic-family-of-coefficients-of-the-marked-euler-primitive.md) gives $v_p(\alpha)=1/h$ in either case and the roots are simple by the Wronskian. Their Weierstrass polynomial is Eisenstein: the first edge has height one and length $h$, and a root already has degree at least $h$ by its valuation. Hence the $h$ roots form one conjugacy class; $L=\mathbf Q_p(\alpha)$ is totally tamely ramified of degree $h$, with ring of integers $\mathbf Z_p[\alpha]$.

The Wronskian gives the exact identity
$$
                     C=1-3\theta\log A+3\theta\log B .
$$
Let $\rho(\alpha)=\operatorname{Res}_{v=\alpha}P_{1,\epsilon}(v)\,dv$. Then
$$
 \frac{\rho(\alpha)}{\alpha}=
 \begin{cases}
     -3T_+(\alpha)&p\ \text{inert},\\
      3T_-(\alpha)&p\ \text{split}.
 \end{cases}                                                       \tag{3}
$$
These are exact values in $L$. Indeed $T_+$ is analytic there at inert $p$ (possible first denominator in its integrand is an outer $B$-zero) and $T_-$ is analytic there at split $p$ (the period $A$ has constant reduction on the disk). Dividing a convergent series by $3i+5$ or $3i+7$ preserves its open convergence radius.

For inert primes put $S_0=(3\theta+6)^{-1}G$. The complete transverse band calculation in the Newton source, through extra degree $h-2$, gives
$$
 T_+(\alpha)\equiv
      (T_+-US_0)_{\le h-2}(\alpha)\pmod{\alpha^{h-1}}.             \tag{4}
$$
Here the truncation is made in the original $v$ parameter; its coefficients through the stated index are integral. To see the substitution explicitly, in the scaled ring write $X=v^h/p$ and $c=pU_h\bmod p$. The two initial series, through transverse order $h-2$, are $U_{\le h-2}(v)+cX$ and $(T_+)_{\le h-2}(v)+cX(S_0)_{\le h-2}(v)$. The omitted terms have valuation at least $(h-1)/h$ on this circle. Since $U(\alpha)=0$, eliminating $cX$ gives (4), including its sign. At split primes one has
$$
             T_-(\alpha)\equiv(T_-)_{\le h-1}(\alpha)\pmod{\alpha^h}.
 \tag{5}
$$
Indeed $f_2W/A$ is integral on the open disk at ordinary $p$. For $h\le j<2h$, the denominator $3j+7$ is a unit. For $j\ge2h$, $j/h-v_p(3j+7)\ge1$ for large $p$: if the latter valuation is zero or one this is immediate, and for valuation $b\ge2$ use $3j+7\ge p^b$. The possible denominator at $h-2$ is already cancelled by the original mass congruence.

The six-term computation gives $F_2=t^6-(29/162)t^9+\cdots$, so $f_{2,1}=29/24$. Directly from the two hypergeometric triples,
$$
 A_1=7/96,\quad B_1=55/192,\quad U_1=-41/192,\quad G_1=123/64 .
$$
Consequently $(T_+)_1=(S_0)_1=41/192$ and $(T_-)_1=41/192$. Equations (4)–(5) give, uniformly at every root on the original circle,
$$
 T_+(\alpha)=1/30+(41/1152)\alpha\bmod{\alpha^2},
 \qquad
 T_-(\alpha)=1/7+(41/192)\alpha\bmod{\alpha^2}.                    \tag{6}
$$
The first constant is $1/5-1/6$. Thus subtracting $-(1/10)\theta\log A$ in the inert case, or $(3/7)\theta\log B$ in the split case, increases the valuation of the normalized residue $\rho/\alpha$ by exactly $1/h$ for $p>41$. Matching the constant leaves a genuine next digit at each of the $h$ roots. Formula (1) translates these comparisons to the Gauss functions with the full meromorphic multiplier $v/(v-1)$ and its constant term retained.

## Exact Smith invariants of the whole first pole part

The sum of the principal parts is the rational function
$$
                 S_p(v)=\sum_{\alpha}\frac{\rho(\alpha)}{v-\alpha}
                    \in\mathbf Q_p(v).
$$
Its $m$-square Hankel entries at zero are
$$
                 -\operatorname{Tr}_{L/\mathbf Q_p}
                     \big((\rho(\alpha)/\alpha)\alpha^{-i-j}\big).
$$
For any $m\ge h$, the lattice generated by $1,\alpha^{-1},\ldots,\alpha^{1-m}$ equals $\alpha^{1-m}\mathcal O_L$: the last $h$ powers give its integral basis in reverse order. The resulting surjection of free $\mathbf Z_p$-modules splits. The matrix is thus a zero block of size $m-h$ and a full trace pairing on $\mathcal O_L$ scaled by $\alpha^{2-2m}$ and the unit $-\rho/\alpha$. The inverse different of the tame extension is $\alpha^{1-h}\mathcal O_L$. Under the trace duality the image relative to the unit dual lattice is therefore $\alpha^{h+1-2m}\mathcal O_L$. Put $d=2m-h-1=qh+b$, with $0\le b<h$. Its nonzero elementary divisors have valuations
$$
        -q-1 \ \text{with multiplicity } b,\qquad
        -q   \ \text{with multiplicity } h-b.                       \tag{7}
$$
Indeed multiplication by a unit does not affect the ideal, $p^q$ removes $qh$ powers of the uniformizer and the remaining quotient has length $b$ and is killed by $p$. This proves (7) including the integral unit factors when $q=0$. It gives the same entire first-pole Smith profile for $\theta\log A$ or $\theta\log B$ on its matching circle, since there $\rho/\alpha=1$. If using $M_F$ itself instead, its residue divided by $\alpha$ has the extra factor $c(\alpha-1)/(b(c-a)\alpha)$, of valuation $-1/h$; (1) specifies the multiplier converting to the unit comparison.

More generally, replacing the normalized first-circle weight by any nonzero Galois-equivariant value of $\alpha$-valuation $d_0$ replaces $h+1-2m$ by $h+1-2m+d_0$. In particular the constant subtractions in (6) save exactly one in the total first-pole denominator length for $m\ge h$ and $h\ge2$. This is one in the sum over the $h$ dimensional trace lattice, not one for each root. The more accurate integral polynomial subtractions in (4)–(5) have their respective higher guaranteed local valuations. These statements apply to the polar part; the complementary analytic series can affect integral and positive elementary divisors of the full marked kernel. Equation (2) gives the full determinant of the explicitly identified comparison, and does not identify that determinant with the full arithmetic target.