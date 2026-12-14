# The sharp angle of a polynomial material tangent and a single quartic on the actual waist

**Proved.** The [actual 37-control waist](./R940-sharp-temporal-cost-of-the-actual-marked-waist-and-a-cubic-position-remedy.md) admits a single polynomial of degree four in physical position, with the original end parametrizations and the original fixed waist metric, with relative Gram error below $.633$ ppm. All intervening waist curves are embedded. Degree at most three cannot pass one ppm even with free stationary metric and intermediate tangents in three dimensions when the two specified endpoint tangent fields are retained. The proof gives the exact maximal spherical length of a nearly unit vector polynomial in a range of degrees and tolerances. It does not give a matching immersion on the two open disks.

## Sharp tangent inequality

Take $n\ge2$, $d=2n$,
$$
  0<e\le10^{-4},\qquad e d^3\le .08 .
$$
For any real vector polynomial $p$ of degree at most $n$, on $[-1,1]$ let
$$
       1-e\le |p(t)|^2\le1+e.
$$
Use $a=1$ for these hypotheses alone. Under the additional conditions $|p(-1)|=|p(1)|=1$ use $a=\cos(\pi/(2d))$. With $\phi_j=(2j+1)\pi/d$ and the unique $r\in(0,1)$ such that $2r^d/(1+r^{2d})=e$, define
$$
 B_r(t)=\prod_{j=0}^{n-1}(1-2rt\,e^{-i\phi_j}+r^2e^{-2i\phi_j}),\qquad
 \Phi_a(r)=2\arg B_r(a),
$$
taking the argument continuously from $r=0$. Then
$$
 \operatorname{length}_{S}\left(\frac{p}{|p|}\right)\le\Phi_a(r).
 \tag{1}
$$
Equality is attained in two real dimensions by the complex polynomial $B_r(at)/\sqrt{1+r^{2d}}$. In particular the bound holds for the angle between the endpoint unit vectors. For a single moving material direction $v$ take $p(t)=dX_t(v)/\sqrt{g(v,v)}$.

Indeed
$$
 |B_r(t)|^2=1+2 r^d T_d(t)+r^{2d}.
$$
For $t=\cos u$ the two factors of each quadratic are $1-r e^{i(\pm u-\phi_j)}$. Taking the conjugates as well uses all $d$ roots of $-1$ and gives the identity. The polynomial roots of $B_r$ are $(r^{-1}e^{i\phi_j}+r e^{-i\phi_j})/2$ and all are in the upper half-plane. Also $B_r(-t)=\overline{B_r(t)}$ for real $t$ by pairing $\phi$ with $\pi-\phi$. Since $T_d(a)=0$ for the constrained choice of $a$, the two end norms there are one.

### Controlling spherical length by polynomial phase

First suppose $Q=|p|^2$ has exact degree $d$ and is positive on the entire real line. Factor it as $P\bar P$ where conjugation acts on coefficients and $P$ has all $n$ roots in the upper half-plane, with positive leading coefficient. Write $\psi=\arg P$ on the line. Its derivative is positive, being the sum of $\operatorname{Im} z/|t-z|^2$ over the roots $z$ of $P$. We claim
$$
 \left|\frac{d}{dt}(p/|p|)\right|\le\psi'(t).
$$
At a point of positive speed take the scalar product of $p$ with the unit tangent direction of $p/|p|$, obtaining a real polynomial $u$. At that point $u=0$ and $u'$ is the speed times $|P|$. Compare with $v=\operatorname{Im}(e^{-i\psi(t_0)}P)$ at the point $t_0$, where $v=0$ and $v'=\psi'|P|$.

If $u'>v'$, choose $c>1$ close enough that $u'>cv'$. Homogenize degree $n$ by multiplying by $\cos^n s$ at $t=\tan s$. The lifted phase of $P$ strictly increases through $n\pi$ per period of length $\pi$, including the continuation across infinity. This follows from the root formula for the derivative, whose $s$-derivative of phase has strictly positive limit at infinity. There are $n$ alternating extrema of the lifted $v/|P|$ per period. At them the lifted $u-cv$ has signs opposite to $v$ since $|u|\le|P|$. Thus there is at least one zero in each successive interval. In the interval containing $t_0$, the zero there has derivative of the opposite sign to the required crossing, forcing two extra zeros. A nonzero homogeneous polynomial of degree $n$ on the real projective line has at most $n$ distinct zeros. This proves the claim.

### Maximizing the phase integral

Let $Q_*(x)=1+eT_d(ax)$, and interpolate $Q_s=(1-s)Q_*+sQ$ for $0\le s<1$. These polynomials are positive on the entire line and have degree $d$. Their upper factors $P_s$ depend smoothly on $s$. Indeed the real linearization of $P\mapsto P\bar P$ on polynomials with real leading coefficient is invertible at each such factor. If the variation of the product is zero, coprimality forces $\dot P$ to be a multiple of $P$, and the real leading coefficient forces this multiple to vanish. The dimensions agree.

For $\Psi(s)=\arg P_s(1)-\arg P_s(-1)$ with the argument followed along $[-1,1]$, one has
$$
 \Psi'(s)=\frac1\pi\operatorname{pv}\int_{\mathbb R}
 \frac{Q(x)-Q_*(x)}{Q_s(x)(x^2-1)}\,dx.                     \tag{2}
$$
To see this, $W=\dot P_s/P_s$ is regular on the closed lower half-plane, with real limit at infinity and real part $(Q-Q_*)/(2Q_s)$ on the line. Integrate $(W(z)-W(\infty))/(z-y)$ on a lower semicircle, the real axis traversed from left to right and the pole bypassed by a lower semicircle of vanishing radius. The small arc contributes $i\pi(W(y)-W(\infty))$, giving $\operatorname{Im}W(y)$ as $1/\pi$ times the principal value integral of the real part divided by $x-y$. Subtract at $y=\pm1$.

Let $U_{d-1}(\cos t)=\sin(dt)/\sin t$ and set $R(x)=(x^2-1)U_{d-1}(ax)$. Its roots in decreasing order are $x_0=1,x_d=-1$ and $x_i=\cos(i\pi/d)/a$ for $1\le i<d$. They are simple and $\operatorname{sign}R'(x_i)=(-1)^i$. At the interior nodes $(Q-Q_*)(x_i)(-1)^i\le0$. At the endpoints the same holds in the free case and the difference vanishes in the constrained case. By Lagrange interpolation on these $d+1$ roots, (2) is nonpositive if
$$
 J_i=\operatorname{pv}\int_{\mathbb R}
    \frac{U_{d-1}(ax)}{Q_s(x)(x-x_i)}\,dx>0.                \tag{3}
$$
Only interior indices are needed when $a<1$.

Here are explicit bounds for (3). Write $Z(x)=U_{d-1}(ax)/Q_s(x)$. On $|x|\le1+\delta$ with $\delta=1/(100d^2)$,
$$
 |Z'(x)|<.45d^3 .
$$
In fact $|T'_k(x)|\le1.2 k^2$ there for $k\le d$, by $T'_k=k U_{k-1}$ and $\operatorname{arcosh}(1+\delta)\le\sqrt{2\delta}$. The nonconstant Chebyshev coefficients of $Q_s-1$ are at most $2e$ in absolute value by cosine integration. Hence $|Q'_s|\le 1.2e d^3\le .096$ since $2\sum_{k=1}^d k^2\le d^3$ for $d\ge4$. Thus $Q_s>.999$ on the enlarged interval. The sum $U_{d-1}=2\sum_{k=1,3,\ldots,d-1}T_k$ gives absolute bounds $1.2d$ and $.4d^3$ for the numerator and its derivative. The claimed derivative bound follows.

At an interior index $Z(x_i)=0$, so the part of (3) on $[-1,1]$ exceeds $-.9d^3$. For an endpoint index include the extra outside interval of length $\delta$ at that endpoint. Subtracting $Z(x_i)$ gives a part bounded below by $-.45(2+\delta)d^3$. The remaining principal value of the constant contributes at worst $-d\log(2/\delta)/(1-e)>-.52d^3$. The latter inequality follows at $d=4$ and $\log(200d^2)/d^2$ decreases thereafter.

All remaining contributions outside $[-1,1]$ are positive, since $a>\cos(\pi/d)$ and $U_{d-1}$ is odd. For $x\ge3$, the Chebyshev alternation inequality gives $Q_s(\pm x)\le1+e T_d(x)$. Indeed if $(Q_s-1)/e$ exceeds this Chebyshev bound in absolute value at an exterior point, subtract its matching multiple of $T_d$ to obtain $d$ roots between alternating extrema and an extra exterior root. The product over the roots of $U_{d-1}$ gives
$$
 \frac{U_{d-1}(ax)}{U_{d-1}(x)}
 \ge (1-\tfrac32(1-a))^{d-1}>.6
$$
using $1-a\le\pi^2/(8d^2)$. Also $U_{d-1}(x)/T_d(x)\ge1/x$ by the hyperbolic formulas. As $T_4(3)=577$ and $d^3/T_d(3)$ decreases for $d\ge4$, we have
$$
 e+1/T_d(3)<.2/d^3 .
$$
Thus the two tails together contribute more than
$$
 \frac{1.2}{e+1/T_d(3)}\int_3^\infty\frac{dx}{x(x+1)}
 >1.7d^3,
$$
which proves (3). Consequently $\Psi(1)\le\Psi(0)=\Phi_a(r)$ for globally positive $Q$ of full degree. For general $p$ apply the proved bound to the orthogonal concatenation of $\sqrt{1-\eta}\,p$ and $\sqrt{\eta}\,B_r(at)/\sqrt{1+r^{2d}}$ for $\eta>0$, then let $\eta$ decrease to zero. Its squared norm is a convex combination, and its normalized path converges in $C^1$ on the interval. This proves (1).

## Realizing every smaller angle on a common waist

Let the endpoint tangents be $C\exp(i\beta_j(\theta))$ with common speed $C>0$, the normal-angle functions of the paired waists shifted by $\pi/2$. Use $a=\cos(\pi/(2d))$. For $-1<r<1$ the function $\Phi_a$ is smooth, odd and strictly increasing, since each factor contributes to $\partial_r\arg B_r(a)$
$$
 \frac{2\sin\phi_j\,[a(1+r^2)-2r\cos\phi_j]}
 {|1-2ar e^{-i\phi_j}+r^2 e^{-2i\phi_j}|^2}>0 .
$$
At every angular coordinate solve
$$
 \Phi_a(r(\theta))=\beta_1(\theta)-\beta_0(\theta)
$$
and prescribe the actual angular derivative throughout the motion by
$$
 C\exp\left(i\frac{\beta_0+\beta_1}{2}\right)
             \frac{B_{r(\theta)}(at)}{\sqrt{1+r(\theta)^{2d}}}.
 \tag{4}
$$
The endpoints are exact. Squared speed divided by $C^2$ equals $1+e(\theta)T_d(at)$ with $e(\theta)=2 r(\theta)^d/(1+r(\theta)^{2d})$. For the free common metric take instead $a=1$ and denominator $1+r^d$ in (4), and use the fixed angular comparison $C^2/(1+e(\theta))$. In this case $\Phi_1(r)=2\sum_j\arctan(2r\sin\phi_j/(1-r^2))$. Both formulas are exact within their ranges.

Half-turn antisymmetry permits integration to a centered closed waist, retaining degree at most $n$ in physical position. Reflection follows from $B_{-r}=\overline{B_r}$ on the real axis. Since the phase is monotone in time at every label for fixed positive or negative $r$, each fundamental quadrant keeps the signs of the two tangent components of its endpoints in its interior. Its coordinates are strictly monotone and the four reflected arcs meet only at their matched ends. Thus every intermediate waist is embedded. The transverse derivative can be kept fixed and vertical along the waist, giving the same two-dimensional relative Gram bound there.

For the actual pair the angular gap satisfies $.99086<A\le\pi/2$ by the [first sine coefficient and quadrant bounds](./R940-sharp-temporal-cost-of-the-actual-marked-waist-and-a-cubic-position-remedy.md). For $n=3$ and $e=10^{-6}$ one has $r<.09$ and
$$
 \Phi_1(r)\le 8r/(1-r^2)<.726 .
$$
This excludes all cubic paths under the stated endpoint conditions. For $n=4$ take $r_*=.154$. At $a=\cos(\pi/16)$ direct interval multiplication gives
$$
 .702<\operatorname{Re}B_{r_*}(a)<.704,\qquad
 .710<\operatorname{Im}B_{r_*}(a)<.713.
$$
For instance substitute $a\in[.980785,.980786]$, $\cos(\pi/8)\in[.923879,.923880]$, $\sin(\pi/8)\in[.382683,.382684]$ and $\sqrt{1/2}\in[.707106,.707107]$, with the other phases obtained by exact symmetries. The bounds follow by squaring the half-angle radicals. Therefore $\Phi_a(r_*)>\pi/2$ and (4) works everywhere with $|r|<.154$, with
$$
   e(\theta)\le 2(.154)^8 < .633\cdot10^{-6}.
$$
This answers the degree question for the waist and the original fixed metric. It leaves the first and second derivatives away from that circle uncontrolled.
