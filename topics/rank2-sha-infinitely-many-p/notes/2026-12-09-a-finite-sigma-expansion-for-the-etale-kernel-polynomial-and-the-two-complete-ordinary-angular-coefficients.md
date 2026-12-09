# A finite sigma expansion for the étale kernel polynomial and the two complete ordinary angular coefficients

Let $E_0:Y^2=X^3+c$ with $c=1/4$. Use the fixed transferred functions $F_s^0$ of [the two-digit ordinary comparison](2026-12-09-the-two-ordinary-angular-traces-on-a-sextic-quotient-using-the-canonical-frobenius-lift-modulo-p-squared.md), including the original $648$-point marking of $E:y^2=x^3+225$. Write $D$ for derivative against $dX/(2Y)$, $p=6b+1$ for the good ordinary study prime, $\pi_0,\beta=\bar\pi_0$ for the marked CM Frobenius and its conjugate, and $a=\pi_0+\beta$. Thus $\beta$ is the $p$-adic unit root of $B^2-aB+p=0$. The previous comparison reduces the native condition $C_p(X)\in(p,X^4)$ to two complete traces on the primitive étale group $E_0[\beta]\setminus\{O\}$, transferred to $E_0$ with their actual old character. Here we give both traces by finite coefficient formulas. All terms of these formulas are determined by fixed functions and their first $b$ series coefficients.

## The primitive divisor polynomial through two digits

Let $S=X^3$. The orbits of the sixth roots on the primitive étale group in characteristic zero consist of six points each. Let $D_b(S)$ be the monic polynomial of degree $b$ whose roots are their $S$-coordinates. Its distinct roots on reduction were established in the linked comparison. The polynomial admits an explicit truncated expansion with no division-point inputs.

Use the uniformization $X=\wp(z),Y=\wp'(z)/2$ and the formal parameter $u=X^{-1/2}=z+O(z^7)$. Write $t=u^6$ and define
$$
 \begin{split}
 d(t)&=(1+ct)^{-1/2}=\sum d_i t^i,\
 V(t)&=\sum_{i\ge0}\frac{d_i}{6i+1}t^i,\
 U(t)&=-\sum_{i\ge0}\frac{d_i}{6i-1}t^i,\
 B(t)&=\exp\left(\sum_{i\ge1}
                    \frac{[t^i](U(t)d(t))}{6i}\,t^i\right).
 \end{split}                                                        \tag{1}
$$
In fact $dz/du=d(t)$ since $Y=-u^{-3}\sqrt{1+ct}$, and $z=uV(t)$. Integrating $d\zeta/du=-u^{-2}d(t)$ gives $\zeta(z(u))=u^{-1}U(t)$. Differentiating $\log(\sigma(z(u))/u)$ gives precisely the last formula, including the zero constant of the logarithm by $\sigma'(0)=1$. Hence $B(t)=\sigma(z(u))/u$.

Define the unit series $g(t)$ with constant one by the triangular equation
$$
                      g(t)V(\beta^6t g(t)^6)=V(t).
$$
Equivalently $\beta u g(t)$ is the formal parameter of $[\beta]P(u)$. Then exactly in characteristic zero
$$
 t^bD_b(t^{-1})=
          g(t) B(\beta^6 t g(t)^6) B(t)^{-p}.                        \tag{2}
$$
To see this, the quotient $\sigma(\beta z)/\sigma(z)^p$ is elliptic. The linear and constant exponential multipliers under a period cancel since its quasi-period is its conjugate divided by the lattice area constant and $N\beta=p$. The remaining sign also cancels: the odd-norm $\beta$ acts invertibly modulo $2$ on the lattice, preserving the sign which distinguishes the zero vector modulo $2$ from all the nonzero vectors. The divisor of the quotient is $[\beta]^*[O]-p[O]$. Its leading coefficient at $O$ in the additive parameter is $\beta$. Thus it equals $\beta D_b(X^3)$, since $S^b$ has pole order $p-1$ and leading coefficient one. Substituting the parameter $u$ gives (2).

Only powers through $t^b$ are used. The coefficients of $B$ in this range are $p$-integral by (1), since $6i-1<p$, $i<p$, and the factorials in the exponential have unit denominators. In $V$, the only potentially nonintegral coefficient is the top one $d_b/p$. In the recursion for $g$ it occurs only in $(1-\beta^{p-1})d_b/p$, which is integral. Consequently two digits of the monic $D_b$ are given by (1)–(2) using $\beta$ only modulo $p^3$; taking $\beta\equiv a-p/a-p^2/a^3\bmod p^3$ suffices. The trace $a$ itself is fixed by its Hasse congruence and the Weil bound, as in the linked comparison.

## Recovering the division logarithm from the same polynomial

Put $J=X^2Y$, $P(S)=S^4(S+c)^3$, so $J^6=P(S)$. For every nonzero point $y$ of $E_0[\beta]$ the quantity $H_0(y)=-p Z_0(y)$ of the original comparison has the exact formula
$$
 H_0(y)=J(y)L_b(S(y)),\qquad
 L_b(S)=3\frac{D_b''(S)}{D_b'(S)}
                      +\frac{7S+4c}{2S(S+c)}.                       \tag{3}
$$
Primes here denote ordinary polynomial derivatives. Indeed at a simple zero $z_y$ of $\psi_\beta(z)=\sigma(\beta z)/\sigma(z)^p$, its second coefficient divided by its first derivative is
$$
              \frac{D^2\psi_\beta(y)}{2D\psi_\beta(y)}
                   =\beta\overline{\beta z_y}/A_\Lambda
                       -p\zeta(z_y)=-p Z_0(y).
$$
The first contribution comes from translating the sigma numerator away from the period $\beta z_y$. In the algebraic parameter, $DS=6J$ and $DJ=X(7S+4c)$, so differentiation of $D_b(S)$ twice gives (3). In particular the true $H_0$ is recovered from the already computed étale polynomial. Formula (3) is taken at its simple roots, where $S$, $S+c$ and $D_b'$ are units after reduction. The earlier nonzero additive character on $E_0[\beta]$ shows $L_b$ is also a unit on the primitive quotient.

For $s=0,1,2,3$ set $R_s(S)=F_s^0/J^s$. These are fixed rational functions in $S$: the numerator has character $v^{-s}$ and $J$ has character $v^{-1}$. On the primitive quotient they are regular at every sufficiently large ordinary prime. In the free algebra $(I/p^2)[S]/D_b(S)$ define
$$
       W=\left(P(S)^b L_b(S)^{p-1}/a-1\right)/p\pmod p.             \tag{4}
$$
The numerator is zero modulo $p$ in this algebra because it is $H_0^{p-1}/a-1$ at the whole primitive étale kernel. Division is performed on the representative of degree below $b$ after reduction modulo the lifted polynomial $D_b$ with two digits. In particular reduction modulo only the special-fiber polynomial before taking this quotient can lose a carry.

The two desired complete traces on the normalized model are
$$
    6[S^{b-1}]\left(
       D_b'(S)\sum_{s=0}^j {j\choose s}(-W)^{j-s}\frac{R_s(S)}{L_b(S)^s}
                     \bmod D_b(S)\right)\pmod p,
                       \qquad j=2,3.                                \tag{5}
$$
The remaining remainder and divisions in (5) use the residue polynomial. Over each root its summand has the value in the complete scheme-trace formula. Lagrange interpolation identifies the indicated leading coefficient with the sum of these values over the quotient, and multiplication by six restores every marked point. The original ordinary criterion modulo $(p,X^4)$ is simultaneous vanishing of (5). A nonzero coefficient yields finiteness of the usual primary group for that prime.

Formula (5) uses one reciprocal polynomial of degree $(p-1)/6$ computed by the fixed series (1) and (2), its first two derivatives, and the four fixed old rational functions. It eliminates the coordinates of all the variable division points, multiplication by the variable integer $a$, and the explicit lift of the Frobenius morphism from the calculation of the traces. The top binomial carry in (2) and the reduction modulo the lifted polynomial in (4) remain part of the formula. No nonvanishing assertion for infinitely many $p$ follows from finiteness of these coefficient computations alone.
