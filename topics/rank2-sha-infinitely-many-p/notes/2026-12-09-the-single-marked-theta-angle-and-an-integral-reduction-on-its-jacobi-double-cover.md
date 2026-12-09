# The single marked theta angle and an integral reduction on its Jacobi double cover

Let $S(z)=\sigma(z)^{90}P_{225}(x(z)^3)$ on $E_1$ be the [spherical section with the original 225 marking](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md), $u_n=S^{(n)}(0)$. Its degree is $d_0=90$ and $u_6=35\cdot6!$. Use the [joint-angle coordinates](2026-12-09-mehlers-formula-for-the-two-separate-coefficient-225-angles-on-a-fixed-three-isogeny-curve.md) on $Y^2=X^3+tX+1$: $v=-4t^3/27$, $W=(1-v)^{-1}$, $Z=tB/A$, and $dZ/dt=W/A^2$. The purpose here is to retain the original single angle and compute its first divided digit with its correct factorial. All primes below are sufficiently large inert primes of $K=\mathbf Q(\sqrt{-3})$.

## The half-weight function and its factorial

Take the original finite vector $c_l$ of (3) in the joint-angle formula. Let $\tau_0=(-1+\sqrt{-3})/2$, $y_0=\operatorname{Im}\tau_0$, $\Lambda_1=\Omega\mathcal O_K$ and $h=\pi d_0/(2y_0\Omega^2)$. Define $T(\tau)=\sum_l c_l\exp(\pi i\tau l^2/d_0)$. The canonical theta frame gives $S(z)=C\exp(hz^2)\sum_l c_l\exp(\pi i\tau_0l^2/d_0+2\pi i lz/\Omega)$. For a heat parameter $s$ set $w=4hs$, $\tau(w)=(\tau_0-\bar\tau_0 w)/(1-w)$. Then
$$
 \sum_{j\ge0}\frac{u_{2j}}{j!}s^j
       = C(1-w)^{-1/2} T(\tau(w)).                                  \tag{1}
$$
Indeed applying $\exp(s\partial_z^2)$ to $\exp(hz^2+az)$ and evaluating at $z=0$ gives $(1-4hs)^{-1/2}\exp(sa^2/(1-4hs))$, by the heat equation with this initial condition. For $a=2\pi i l/\Omega$ the new quadratic exponential gives exactly the stated argument $\tau(w)$. Each coefficient of the lattice sum converges by Gaussian decay. Thus (1) uses $j!$, with the even derivative on the left of order $2j$.

In the fixed family $w=c_1Z$, $c_1=\pi/(6y_0\Omega^2)$, so $4h/c_1=1080$. There is a fixed algebraic function $f(v)$, on a finite marked cover, regular at its prescribed branch of zero and with $f(0)=1$, such that
$$
 u_{2j}=4200\cdot1080^{\,j-3}\,j!\,[Z^j]\,
                      A(t)^{1/2}\,t^3 f(v).                          \tag{2}
$$
For clarity, $T(\tau)$ is the finite linear combination of rational-characteristic unary theta constants from the true original congruence classes $l\bmod90$. Their weight is $1/2$ with a finite multiplier, by the theta transformation formula or Poisson summation on those classes. The ratio to the Dedekind eta function is a meromorphic modular function on a fixed finite level. Factoring out $A(t)^{1/2}$ from the right side of (1) on this family leaves a constant multiple of
$$
 (1-v)^{1/24}T(\tau(t))/\eta_{\rm D}(\tau(t)).
$$
This follows by taking the square root of the period and modular discriminant identity used for weight one in the joint-angle source, choosing the branches at zero. This function is algebraic over $\mathbf C(t)$ and regular over the smooth open locus after the finite old level, multiplier and discriminant roots are adjoined. The finite markings are étale on this locus. The coefficients of (1) occur only for $3\mid j$, since $S$ has its sixfold symmetry, and the first is $j=3$. As $Z=t$ times a unit series in $t^3$ and $A$ is a unit series in $t^3$, the remaining function has the form $t^3 f(v)$ up to scalar. Its leading coefficient fixes this scalar using $u_6/3!=4200$. Formula (2) determines rational Taylor coefficients of $f$ and its algebraicity descends to $\mathbf Q(v)$ by linear dependence; one may still work on the finite old cover. On its normalization ramification away from $v=0,1,\infty$ is unnecessary: in the smooth $t$ family the old theta levels are étale and the required nonconstant root comes from the invertible discriminant. In assertions about meromorphic forms it also suffices to include any fixed ramification or poles in a single fixed exceptional divisor. The half-power of $A$ in (2) is retained throughout.

## One integral double cover for the first divided digit

Put $j=(p+1)/2$, $M=(p-5)/6$, so $j=3(M+1)$. The change of residue gives
$$
 [Z^j]\sqrt A\,t^3f(v)
       =[t^j]t^3 f(v)W A^{p/2}B^{-(p+3)/2}.                         \tag{3}
$$
Both the exponent $p/2$ and $j!$ in (2) are important. The spherical endpoint gives $N_p(0)\equiv u_{p+1}/(p+1)!\bmod p$. In particular the coefficient in (3) is divisible by $p$ and its quotient by $p$ is tested below.

Use $m=\lfloor p/12\rfloor$, $d=3m+1$, $\lambda_0=-4d(d+2)$, $e=7/4-\lambda_0$ and $c=-1/[24(d+1)]$. Thus $M=2m$ or $2m+1$. Use the [Jacobi and confluent Cauchy calculation](2026-12-09-a-jacobi-polynomial-and-fixed-cauchy-moments-for-both-periods-of-the-joint-hermite-test-through-two-digits.md) for these parameters. In particular
$$
 J(v)=J_m^0(v),\qquad J_m^\beta(v)={}_2F_1(-m,m+4/3+\beta;4/3;v),
 \qquad b(v)=J(v)+2ec\,\partial_\beta J_m^\beta(v)|_0 .
$$
The polynomial $b$ has degree $m$, $b(0)=1$. Its reduction $J\bmod p$ is separable with roots away from 0 and 1. Write $a(v)$ for the normalized complementary solution at $\lambda_0$. In the notation (4)–(5) of that source $a=P+tJ L$, or explicitly
$$
 a(v)=P(v)-\frac{vJ(v)}{\gamma^2}\sum_{j'\ge0}\frac{v^{j'}}{3j'+2},
       \qquad \gamma=(-1)^m m!/(4/3)_m ,
$$
viewing the invariant polynomial $P(t)$ as a polynomial in $v$. Put
$$
 Q(v)=1+\frac p2\left[\log(a/J)\right]_{\le M}
            -\frac{3ec}{2}\left[\log(1-v)\right]_{\le M}.            \tag{4}
$$
These are Taylor truncations at zero. All coefficients needed are $p$-integral by the coefficient recurrence for the two periods; integration and logarithmic denominators in this range are below $p$. They can alternatively be obtained from the two fixed bilateral Cauchy arrays (7a)–(7c) of the Jacobi calculation.

Let $v=w^6$, take the smooth branch $Y(0)=1$ of $Y^2=b(w^6)$ and pull the original branch of $f$ back to this cover. For a differential in the variable $w$ write $[w^n]\omega$ for the coefficient after division by $dw$. Define
$$
 \Omega_p=\frac{w^4 f(v)\,Q(v)}{(1-v)Y^3}\,dw,\qquad
 C_p=4200\cdot1080^{j-3}j!\,(-4/27)^M .
$$
The full original congruence is
$$
 \begin{aligned}
 [w^{p-1}]\Omega_p&\equiv0\bmod p,\\
 N_p(0)&\equiv- C_p\,\frac{[w^{p-1}]\Omega_p}{p}\pmod p .
 \end{aligned}                                                       \tag{5}
$$
All sufficiently large primes here have $C_p$ a unit. Indeed in (3) the factor $A^{p/2}B^{-(p+3)/2}$ is $B^{-3/2}(A/B)^{p/2}$. In the required window (2), (7c) of the Jacobi calculation give $B=b+ecJ\log(1-v)\bmod p^2$, and $A/B\equiv a/J\bmod p$. Since $(A/B)(0)=1$, its $p/2$ power agrees with $1+(p/2)\log(a/J)$ through the window modulo $p^2$. Expanding the remaining $-3/2$ power gives exactly $b^{-3/2}Q$. The conversion from $[t^j]t^3$ to $[v^M]$ multiplies by $(-4/27)^M$. Finally $p-1=6M+4$, while $(p+1)!/p\equiv-1\bmod p$. This proves (5) including its sign. The polynomial in (4) contains the complementary period as well as the variation of the Jacobi denominator.

## Removing every moving pole and retaining the exact part

All the interpolation in the following calculation is over the $p$-local integers. Define $U$ by
$$
             \deg U<m,\qquad U=-\frac{Q}{3v(1-v)b'}\pmod b,          \tag{6}
$$
where primes on functions of $v$ denote $d/dv$. The inverse exists since the leading coefficient of $b$ is a unit and its reduction has simple roots away from 0 and 1. Set
$$
 L_m=\frac{Q+3v(1-v)Ub'}{(1-v)b}-5U-6vU',
                 \qquad M_m=-6vU.                                    \tag{7}
$$
The polynomial in the first numerator is divisible by $b$. Its degree is at most $2m+1$, so after division the only finite candidate pole of $L_m$ is the fixed simple pole at $v=1$, and its growth at infinity is $O(v^m)$. The polynomial $M_m$ also has degree at most $m$. An exact identity of meromorphic differentials on the characteristic-zero cover, with integral expansions at the marked branch, is
$$
 \Omega_p=d\left(\frac{w^5f(v)U(v)}Y\right)
              +\frac{w^4}{Y}\big(f(v)L_m(v)+f'(v)M_m(v)\big)\,dw.    \tag{8}
$$
Indeed use $Y'=3w^5 b'(v)/Y$ in the $w$ derivative. The cubic-denominator terms have numerator $Q/(1-v)+3vUb'$ after extracting $w^4 f$. The rest of the derivative gives the last two terms of $L_m$ and the term $M_m f'$. Thus on the double cover all poles from the zeros of the Jacobi polynomial have been removed from the second differential in (8): at a simple zero $dw/Y$ is regular. This is an integral subtraction in the actual marked coordinate. The fixed poles or ramifications of the old function and the points at infinity are retained.

In the special fibre the nontrivial deck involution in $Y$ negates this differential. At any of the moving simple branch points the unreduced cubic-denominator form has at most a second-order pole and its Laurent series in $Y$ has even exponents times $dY$. Hence its residue is zero and Cartier removes its pole. At $w=0$ on the stated branch the value of Cartier is zero by the first line of (5). The divided digit in that equation is a further piece of information. Concretely (8) gives
$$
 \frac{[w^{p-1}]\Omega_p}{p}=
 [v^M]\frac{fU}{\sqrt b}
 +\frac1p[v^M]\frac{fL_m+f'M_m}{\sqrt b}.                           \tag{9}
$$
The last numerator is divisible by $p$ by (5) and exact differentiation. The first term is necessary because $[w^{p-1}]d(w^5 fU/Y)=p[w^p](w^5fU/Y)$. In particular, dropping exact differentials after the division by $p$ changes the native test.

The numerator of the second form in (8) lies in the span of two fixed functions $f,f'$ with polynomial degrees at most $m$ and the single fixed possible additional pole at 1. The cover $Y^2=b(w^6)$ and the two numerator polynomials depend on $p$. For example monomials $w^4v^j\,dw/Y$ at infinity have order determined by $w^{6j+4-3m}dw$ before adjoining the fixed old cover. Thus the computation has both a regular part and possible contributions at fixed poles and infinity. Formula (9) supplies the whole divided value at the original point; a proof that it is nonzero for infinitely many inert primes is still required.