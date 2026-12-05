# R43. Four high algebraic coordinates recover both original inert digits and a nonzero rational minor

**Proved intermediate result.** For each sufficiently large inert $p$, four high coefficients on fixed-window algebraic coordinates of the actual two marked functions recover the original $c_p(d)$ modulo $p^4$ up to its explicit unit. The two rows have strictly nonzero high minors over their fixed coefficient field. There is no simultaneous horizontal upper bound here for the different minors indexed by $p$.

Write $E=E_1:y^2=x^3-x$, $dz=dx/(2y)$, $\lambda=(1+i)^3$, and $\beta>0$ for its primitive real period. Let $d=137,219$, and write $f_d=D\log R_d$ for the complete minimal marked function of [the first-division computation, (1)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md). Thus $f_d$ is even, $f_d(0)=0$, and for every odd $j>2$
$$
h_{j,d}=[z^{j-1}]f_d(z)
=-4(\bar\lambda\sqrt d)^j c_j(d)
=-4\rho_d^{-j}L_d(j),\quad
\rho_d={\beta\over d\bar\lambda},\quad
L_d(j)=L(\bar\psi_d^j,j).                                             \tag{1}
$$
All formal coordinate substitutions below are in the invariant complex coordinate $z$ before taking reduction. In particular the algebraic coefficients belong to one fixed old field $F$ containing the marks for both $d$.

For a nonnegative integer $M$ let
$$
 a_j={(3/4)_j\over(5/4)_j},\quad P_M(S)=-\sum_{j=0}^M a_j S^j,\quad
 Z_M(P)=(yP_M(x^2))(P+T_0),\quad T_0=(0,0),\quad
 \kappa_M=(4M+3)a_M.
$$
Use the formal $T(z)=1/\sqrt{x(z)}=z+O(z^5)$. Since
$D(yP(x^2))=(3S-1)P(S)+4S(S-1)P'(S)$ and $x(P+T_0)=-1/x(P)$, coefficient comparison gives, in characteristic zero,
$$
 Z_M(0)=0,\qquad D Z_M=1-\kappa_M T^{4M+4},\qquad
 Z_M(z)=z-\kappa_M\int_0^z T(v)^{4M+4}dv.                          \tag{2}
$$
Let $A_{n,d}^{M}=\operatorname{Res}_{0}Z_M^{-n}d\log R_d$. This is the $n$th logarithmic coefficient in the coordinate $Z_M$ and equals $[z^{n-1}]f_d(z)(z/Z_M(z))^n$.

Fix an inert prime $p=4m+3$ large enough for the marked data, and put $\mathcal A=\{3,7,11,15\}$. For $a\in\mathcal A$, take $M=(ap-5)/4$, $s=ap$ and $N=(a+1)p-1$. Define
$$
 b_{a,d}={ap\over N\kappa_M}(A_{N,d}^{M}-h_{N,d}).
$$
For $X\le p\le2X$ one common anchor $M_*=\lceil8X\rceil+1$ has $A_{N,d}^{M_*}=h_{N,d}$ at every index above, by (2). All $A_{n,d}^{M}$ with the listed coordinate rows, anchor included, are locally integral at every sufficiently large inert prime in the whole window: $a_j=\prod_{k=1}^j(4k-1)/(4k+1)$ is integral there since the first multiples of $p$ in its numerator and denominator progressions have multipliers $1,3$, and thereafter these alternate with multipliers $5,7,9,11,\ldots$. Here all factors are $<p^2$ uniformly for large $X$. Consequently $Z_M$ is integral at $O$ in the good parameter $t=-x/y$, with linear term $1$, so inversion preserves integrality of $d\log R_d$. At the prime attached to $M$, $4M+1=ap-4$ gives one more numerator than denominator multiple and $4M+3=ap-2$ is a unit. Hence $v_p(\kappa_M)=1$ and $ap/(N\kappa_M)$ is a unit. These statements apply at every place above $p$ after finitely many exclusions. 

By (2) and $2(ap-1)>N-1$, there is an exact identity
$$
 b_{a,d}=[z^{p-1}] f_d(z) V_{ap}(z),\qquad
 V_s(z)=s z^{-s}\int_0^z T(v)^{s-1}dv .                            \tag{3}
$$
For positive integral $s$ the constant of $V_s$ is $1$, and for $1\le k\le p-1$,
$$
 [z^k]V_s={s\over s+k}[z^k](T(z)/z)^{s-1}.                         \tag{4}
$$
Extend the truncated coefficients at $s=0$ by (4), so $V_0=1$ through this precision. The inverse parameter is $z(T)=\int_0^T(1-w^4)^{-1/2}dw$; its coefficients to order $p$ are integral because no positive exponent $4j+1\le p$ is divisible by $p$. Both $T(z)/z$ and its inverse are therefore integral through $p-1$. The finite binomial expansion of $(T/z)^{s-1}$ through this degree is polynomial in $s$ over the local integers, since only exponents $i\le(p-1)/4<p$ of $(T/z)-1$ enter. The factor $s/(s+k)$ is integral analytic for $s\in p\mathcal O_F$. Thus the expression in (3), as a function of $s$, has common Taylor coefficients integral through degree three and remainder in $s^4\mathcal O_F$, as $s$ varies in $p\mathcal O_F$. The fixed algebraic $f_d$, integral in $t$, is also integral in this range in $z$ (use $t=T/\sqrt{1-T^4}$).

Writing $b_j=b_{j,d}$, put
$$
 U_d=(385b_3-495b_7+315b_{11}-77b_{15})/128,\qquad
 V_d=-b_3+3b_7-3b_{11}+b_{15}.
$$
Cubic Lagrange interpolation at $0$ and the third difference give
$$
 U_d\equiv h_{p,d}\pmod{p^4},\qquad V_d\in p^3\mathcal O_F.           \tag{5}
$$
These statements concern the same four full coordinates; $U_d$ retains the original two digits after the unconditional factor $p^2$.

### The full high coordinates and their mixed minors are genuinely different

Each $L_d(j)$ in (1) is positive real, and there are constants $0<c<C<\infty$ independent of $j\ge3$ odd and $d$ with $c\le L_d(j)\le C$. Split conjugate Euler factors occur in pairs of squared absolute value. A self-conjugate unramified prime has real Hecke coefficient, with absolute normalized Euler parameter at most $N\mathfrak l^{-3/2}<1$. Absolute Euler majorants now give both bounds by convergence of $\sum_{\mathfrak l}N\mathfrak l^{-3/2}$.

Write $\rho=\rho_d$ temporarily. We have $\rho^4=-|\rho|^4$. The differential of $T$ gives $T''=-2T^3$. Thus $T(\rho y)/\rho$ starts with $y$ and solves $Y''=2|\rho|^4Y^3$. Its nonzero Taylor coefficients are positive, in degrees $1\bmod4$, by recursion. Define $G_d(y)=T(\rho_d y)/(\rho_d y)$, extended by $G_d(0)=1$. For real $y>0$ in the disk in question, $G_{137}(y)>G_{219}(y)>1$ by the same positive coefficients and $|\rho_{137}|>|\rho_{219}|$. The coefficients of $V_s(\rho y)$ are nonnegative for our positive $s$. In particular
$$
 {b_{a,d}\over h_{p,d}}=
 \sum_{k=0}^{p-1} [y^k]V_{ap}(\rho_d y)\,{L_d(p-k)\over L_d(p)} >1,   \tag{6}
$$
where only multiples of four with $p-k\ge3$ occur. At $k=0$ the term is $1$. In particular the chosen high entries $A_{N,d}^{M}$ and $A_{N,d}^{M_*}$ are different.

For clarity the truncation in (6) does not disturb the exponential comparison. The real integral $\beta=2\int_0^1(1-u^4)^{-1/2}du<\pi$ gives $|\rho_d|<1/100$. In the positive real direction the rescaled solution $S$ of $S'=\sqrt{1+S^4}$, $S(0)=0$, satisfies $S(v)\le2v$ for $0\le v\le1/10$, by the differential inequality up to the first threatened crossing. It follows that $G_d(2)\le\sqrt{1+(4|\rho_d|)^4}<1.00001$. By positivity the tail of $V_s(\rho_d y)$ at $y=1$ in degrees $\ge p$ is bounded by $2^{-p} V_s(2\rho_d)\le 2^{-p}G_d(2)^{s-1}$, exponentially small for $s\le15p$. On the other hand
$$
 V_s(\rho_d)=s\int_0^1 y^{s-1}G_d(y)^{s-1}dy,\qquad
 \lim_{s\to\infty}V_s(\rho_d)^{1/s}=G_d(1).
$$
The lower bound follows by restricting to $[1-\epsilon,1]$ and taking $\epsilon\downarrow0$, and the upper bound by replacing $G_d(y)$ with $G_d(1)$. Applying the fixed bounds for $L_d$ in (6) yields
$$
 \lim_{p\to\infty\ {\rm inert}}{1\over p}
       \log\left|{b_{a,d}\over h_{p,d}}\right|=a\log G_d(1).          \tag{7}
$$
For $b>a$ the mixed determinant from $b_{a,\bullet}$ and $b_{b,\bullet}$ is therefore nonzero for all sufficiently large $p$: the product with $b$ on the $137$ row has strictly greater exponential rate than its swapped product.

In particular let
$$
 D_p= U_{137}V_{219}-U_{219}V_{137}.
$$
In $D_p/(h_{p,137}h_{p,219})$ the unique largest exponential rate in (7) is that of $b_{15,137}b_{11,219}/(h_{p,137}h_{p,219})$. Its coefficient is $(-77/128)(-3)-(315/128)=-21/32$. Hence $D_p\ne0$ for every sufficiently large inert prime. By (5) and the two original supersingular Selmer bounds, $v_p(D_p)\ge5$ always. If $v_p(c_p(137)),v_p(c_p(219))\ge4$, then $v_p(D_p)\ge7$. Indeed both $U$'s are in $p^4$ in the second case. The same conclusion holds under the stronger hypothesis that both usual primary groups are infinite. Thus $v_p(D_p)<7$ would imply vanishing of at least one whole usual primary group at this prime. All original coefficients occur in the fixed old field $F$. Although the ambient coordinate table can be fixed on any window, the particular high minor at each prime still uses its own indices. Its nonvanishing over $F$ does not bound the valuations simultaneously.

In fact the characteristic-zero determinant can be taken rational:
$
                 \mathcal D_p={D_p\over h_{3,137}h_{3,219}}\in\mathbf Q^\times.
$
Over $K=\mathbf Q(i)$, CM endomorphisms are defined and Galois acts by one scalar $u$ on $E[d\bar\lambda]$, free of rank one over $\mathbf Z[i]/(d\bar\lambda)$. Moreover $u\equiv1\bmod\bar\lambda$, since $E[(1+i)^3]$ consists of $E[2]$ and the four points of $x=\pm i$ with $y=\pm(1\mp i)$, all defined over $K$. For example the doubling formula sends all four latter points to $(0,0)$. Multiplying $P_b$ by $u$ permutes the dyadically marked classes and multiplies their weights by the common character $(Nu/d)$. It follows that $h_{j,d}/h_{3,d}\in K$ for all odd $j\ge3$. For $j\equiv3\bmod4$ this is real by (1), since $\rho_d^4$ is real. All coefficients in (3) contributed by $V_s$ are rational and use only this residue class. Consequently $b_{a,d}/h_{3,d}\in\mathbf Q$, proving the assertion. The fixed nonzero $h_{3,d}$ are local units outside fixed primes. Both valuation bounds above therefore hold for the ordinary valuation of the nonzero rational number $\mathcal D_p$.

For the two original arithmetic comparisons see [the supersingular highest critical value for $137$](../../../rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md) and [the corresponding theorem for $219$](../../Astra-ShaPair-4ec5e805-20261203/results/R3-e219-weight-p-highest-critical-value-bounds-usual-selmer.md). The explicit coordinate family (2) should also be compared with the characteristic-$p$ single-pole primitive in [the supersingular logarithmic coordinates, (7)–(8)](../../../rank2-sha-infinitely-many-p/results/R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md).

### The anchor and working high entries are units

One can even check the unit assertion directly on the minimal unsmoothed divisor, so no smoothing factor need be dropped. Write $\eta=d\log R_d$, $\operatorname{div} R_d=\sum n_T[T]=2\sum_b\gamma_b([P_b]-[-P_b])$, $e_T=E_1^*(T)$, and
$$
 K_\eta(z)=\sum_{\{T,-T\}}n_T e_T{x'(z)\over x(z)-x(T)}
                        -\zeta(z)f_d(z).
$$
The proof of [the Cartier identities (7)–(8)](../../../rank2-sha-infinitely-many-p/results/R1082-two-logarithmic-coordinates-of-the-original-supersingular-unit-and-the-fixed-cartier-coefficient.md) applies verbatim to this integral odd unit on $E_1$: it requires $C\eta=\eta$, poles only at the fixed good marks, $f_d(0)=0$, and antisymmetry of the signed residues. More explicitly the characteristic-$p$ primitive $Z$ there has $Z(T)=c e_T^p$ with $c\in k^\times$, and in the strict parameter $w$, $\mathcal H=(w-Z)^{1/p}=-c^{1/p}\zeta+O(t^p)$. Cartier of $Z\eta$ has residues $c^{1/p}n_T e_T$ and no pole at $O$ since $C\eta=\eta$ has zero constant; summing the residues yields $\sum_{\{T,-T\}}n_T e_T=0$ in characteristic zero by infinitely many good reductions. Comparing the even differentials gives $C(Z\eta)=c^{1/p}\sum_{\{T,-T\}} n_Te_T\,d\log(x-x(T))$. Therefore $C(w\eta)=c^{1/p}K_\eta(z)dz+O(t^p)dt$. For fixed $a=3,7,11,15$, the Cartier coefficient in degree $a$ is $\bar h_{(a+1)p-1,d}^{1/p}$: $w=z+O(z^{p^2})$ with the canonical strict comparison and the index stays below $p^2$. All the displayed small indices give
$$
 \bar h_{N,d}^{1/p}=c^{1/p}\overline{[z^a]K_\eta}.
$$
To see that the right hand side is a unit for large $p$, repeat [the mixed critical formula, (2)–(3)](../../../rank2-sha-infinitely-many-p/results/R1082-one-mixed-critical-hecke-value-and-its-exact-supersingular-polar-term.md) on the same divisor. For $a$ odd $>2$ the differentiated kernel gives
$$
 [z^a]K_\eta={\pi\over\beta^2}\sum_T n_T\,\mathcal E_a(T),\qquad
 \mathcal E_a(P)=\sum_{\gamma\in\beta\mathbf Z[i]}
             {\,\bar P+\bar\gamma\,\over(P+\gamma)^{a+1}} .
$$
Indeed the differentiated $\wp-E_1^{*\,2}$ has nonconstant term
$2(\pi/\beta^2)(-1)^a a!\mathcal E_a$, evaluated at $-T$ with factor $1/(2a!)$; $\mathcal E_a(-T)=-\mathcal E_a(T)$. Now $P_b=\beta(1+\bar\lambda b)/(d\bar\lambda)$ and $\gamma_b=(N(1+\bar\lambda b)/d)$. Summing the signed pairs gives $4\sum_b\gamma_b\mathcal E_a(P_b)$. The residue classes of $1+\bar\lambda b$ modulo $d\bar\lambda$ concatenate into the primary Gaussian generators, with Jacobi symbol zero precisely at the excluded ideals. Hence
$$
 [z^a]K_\eta=
 {4\pi\over\beta^{a+2}}{(d\bar\lambda)^{a+1}\over d\lambda}
 L_{(d\lambda)}(\bar\psi_d^{\,a+2},a+1)\ne0.
$$
The Euler product converges absolutely at unitary argument $a/2>1$. The coefficient on the left is algebraic by its fixed old-mark expression; also $e_T$ is algebraic by the usual torsion zeta multiplication and the square-lattice completion, and the Laurent coefficients of $\zeta$ are algebraic. We obtain $h_{N,d}\in\mathcal O_F^\times$ locally at all sufficiently large inert primes. By (4), $b_{a,d}\equiv h_{p,d}\equiv0\bmod p$ and $N\kappa_M/(ap)$ is a unit, so the working high $A_{N,d}^{M}$ is also a unit at its matched prime while remaining strictly different in characteristic zero by (6).
