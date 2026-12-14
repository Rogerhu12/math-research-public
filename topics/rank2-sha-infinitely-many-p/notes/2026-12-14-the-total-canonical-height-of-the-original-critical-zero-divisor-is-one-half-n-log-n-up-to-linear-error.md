# The total canonical height of the original critical zero divisor is one half n log n up to linear error

Let $G$ be the genuine even conductor-ninety function on $E:y^2=x^3+225$, and let $\partial$ be its invariant derivation. For every sufficiently large even $n$, including $n=p-1$ for every large ordinary study prime, the entire geometric zero divisor satisfies
$$
 \mathcal H_n:=
 \sum_{\partial^nG(Z)=0}\operatorname{ord}_Z(\partial^nG)\widehat h(Z)
                =\tfrac12 n\log n+O_G(n).
 \tag{1}
$$
One fixed simple torsion pole of $G$ suffices for the lower bound. The upper bound accounts for the different integral behavior of the invariant derivation at split and inert primes of $K=\mathbf Q(\sqrt{-3})$.

Consequently, for the genuine connected norm $B_b$ in [the reduced norm theorem](2026-12-14-the-reduced-norm-of-the-original-source-divided-by-its-moving-critical-derivative-has-external-denominators-on-every-deep-connected-shell.md), the signed external denominator height per primitive label tends, for each fixed $p$, to
$$
  \mathcal H_{p-1}-\sum_{\operatorname{ord}_Z G>0}
                            \operatorname{ord}_Z(G)\widehat h(Z)
                   =\tfrac12 p\log p+O_G(p).
 \tag{2}
$$
The reduced external denominator per label has its depth liminf and limsup within $O_G(1)$ of this signed limit. The set of excluded places may contain any prescribed finite set in addition to the exceptional places for that norm. The order of limits is first depth for a fixed study prime and then the study prime.

## At one fixed torsion pole

Use $\partial x=2y$ for the algebraic differential $dx/(2y)$. A scalar change of the differential preserves the divisor. Fix a simple torsion pole $P$ and extend scalars to a fixed number field $F$ over which all poles and $P$ are rational. Away from a fixed finite set the poles have disjoint good reduction and unit principal coefficients. At a place $v$ of ordinary good reduction over $\ell$, the reduction of the invariant derivation on the curve satisfies
$$
                         \partial^\ell=c_v\partial,\qquad c_v\ne0 .
$$
Indeed its restricted $\ell$th power is invariant, and the restricted power on the Lie algebra of an ordinary elliptic curve is invertible. At a supersingular prime this restricted power is zero. For this CM curve the good split rational primes are ordinary and the good inert rational primes are supersingular. See also [the integral critical derivative and its Cartier reduction](2026-12-14-the-original-moving-critical-derivative-generates-every-connected-weber-ray-layer-integrally-and-its-ratio-with-the-original-source-generates-the-pure-wild-layer.md).

In the formal parameter $t$ at $P$ induced by translation from the origin, write $G=r/t+O(1)$ and $\partial=u(t)d/dt$, with $r,u(0)$ units. The power series
$$
                      C_{n,P}(t)=t^{n+1}\partial^nG(P+t)
$$
has integral coefficients and constant term $(-1)^nn!r\,u(0)^n$. Let $1\le a\le\ell-1$ represent $n$ modulo $\ell-1$. In the residue field $\partial^nG$ is a nonzero scalar times $\partial^aG$, whose pole at $P$ has exact order $a+1$ since $a!$ is a unit. Hence the reduction of $C_{n,P}$ has order $n-a$ at zero. Weierstrass preparation over the completed local ring shows that the sum of $-\log|t|_v$ over all roots in $|t|_v<1$, counted with multiplicities, equals $-\log|n!|_v$. These roots give exactly the zeros of $\partial^nG$ reducing to $P$. The local canonical height of $Z-P$ at $v$ equals $-\log|t(Z-P)|_v$ on that disk and vanishes off it. In particular
$$
              \sum_{\partial^nG(Z)=0} m_Z\lambda_v(Z-P)
                                     =-\log |n!|_v .
 \tag{3}
$$
Here and below local expressions are summed with the standard absolute weights on a common splitting field. Equation (3) holds above every good split prime outside a fixed finite set. At other good places the local heights are nonnegative. At the fixed bad and archimedean places their negative parts are bounded per point, with bounds stable under field extension. The total degree of the zero divisor is $D(n+1)$ where $D$ counts the simple poles of $G$. Translation by $P$ preserves the canonical height. Therefore
$$
              \mathcal H_n\ge
                    \sum_{\ell\ \mathrm{split}}v_\ell(n!)\log\ell-O_G(n)
                        =\tfrac12 n\log n-O_G(n).
 \tag{4}
$$
For the last estimate use the prime number theorem in the fixed reduced classes modulo three, or its Mertens form $\sum_{\ell\le n,\ \ell\equiv1\bmod3}\log\ell/\ell=\tfrac12\log n+O(1)$. The contributions of higher prime powers and of rounding in Legendre's formula are $O(n)$.

## Bounding the whole algebraic polynomial

Write $G=P_0(x)/Q(x)$ with integral coefficients over $K$ after a fixed common scaling. Since $n$ is even,
$$
                      A_n(x)=Q(x)^{n+1}\partial^nG/n!
$$
is a polynomial over $K$ of degree $O_G(n)$. This follows by induction from $\partial^2=4(x^3+225)d^2/dx^2+6x^2d/dx$. The polynomial $n!A_n$ is integral. At an archimedean embedding take a fixed circle $|x|=R>1$ avoiding the pole abscissas and branch values. Its compact preimage can be translated through a fixed complex disk in the invariant parameter while remaining free of poles. Cauchy's estimate thus gives $|\partial^nG/n!|\le C^{n+1}$ everywhere above the circle. After multiplying by $Q^{n+1}$ the same type of bound holds there for $A_n$. Cauchy's coefficient formula bounds its coefficient norm by $\exp(O_G(n))$ at each embedding.

At a good supersingular prime $\ell$, reduction of $\partial^\ell$ is the zero derivation. On the integral affine ring with $Q$ inverted, $\partial$ is integral and $\partial^\ell$ carries the entire ring into $\ell$ times that ring. This is taken over $K$, unramified at the good inert $\ell$. Iteration gives divisibility of $\partial^nG$ by $\ell^{\lfloor n/\ell\rfloor}$ in this ring. Away from finitely many primes the Gauss norm of $Q$ equals one. Equivalently, the vertical valuation of a polynomial in $x$ on the integral smooth curve is the minimum of its coefficient valuations, since the reduction of $x$ is transcendental. Therefore the coefficient denominator of $A_n$ at such $\ell$ costs at most
$$
      \bigl(v_\ell(n!)-\lfloor n/\ell\rfloor\bigr)\log\ell.
$$
The sum of these costs is $O(n)$, bounded by $n\sum_\ell\log\ell/(\ell(\ell-1))$. The fixed exceptional primes also cost $O_G(n)$ since $n!A_n$ is integral. At a good split prime the cost is bounded by $v_\ell(n!)\log\ell$. This proves that the projective height of the coefficient vector of $A_n$ is at most $\frac12 n\log n+O_G(n)$.

The sum of the logarithmic heights of the roots of $A_n$, including multiplicities, is bounded by the projective coefficient height plus $O_G(n)$. This follows from the local Mahler measure at the archimedean places and the multiplicative Gauss norm at every finite place. Possible superfluous factors add nonnegative root heights. Pullback along $x$ has degree two, and $\widehat h(Z)=\frac12 h(x(Z))+O_E(1)$. Consequently the abscissa estimate bounds $\mathcal H_n$ by the same leading term. The origin, if present, contributes zero. Combined with (4) this proves (1).

For (2), in the divisor of $G/\Theta_p$ cancellation at a common zero subtracts the same height from the uncombined positive and negative divisors. Every pole of $G$ and every pole of $\Theta_p$ is torsion. Thus the height of the polar divisor minus the height of the zero divisor of their ratio is exactly the left-hand side of (2). The total height of the actual zero divisor of the ratio is bounded by the fixed zero height sum of $G$. The signed limit and both reduced-denominator estimates now follow from the reduced norm theorem.
