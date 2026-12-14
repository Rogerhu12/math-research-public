# The complete exponential waist at its original constant negative curvature

Take $L=1.5343981$, $\beta=1.9$, and the convex planar closed waist parametrized by arclength with curvature
$$
 \kappa(s)=d\exp(\beta\cos(\pi s/L)),\qquad \int_0^L\kappa(s)\,ds=\pi/2 .
$$
Reflect the quadrant at its endpoints. The curvature has period $2L$; the oriented waist closes at $4L$. The metric
$$
 du^2+\cosh^2(du)\,ds^2
$$
has an actual embedded realization on the whole two-sided band $|u|\le .3$ with this planar waist as a geodesic, Gaussian curvature $-d^2$, and both absolute principal curvatures below $3.26$. Here $\cosh^2(du)$ means the square of $\cosh(d\,u)$. This is the original normalized $d$, greater than $.48$. The estimate concerns the band; neither the normal tube of an eventual closed completion nor a common metric on its two caps is asserted.

Use the [periodic sine–Gordon construction](../../visible-flex-larger-amplitude/results/R1404-a-complete-sine-gordon-waist-with-embedded-band-and-normal-neighborhood.md). In the mass coordinate $dx=\sqrt{d^2+\kappa^2}\,ds$, let $w(x)=2\arctan(\kappa/d)$. Solve the periodic equation $\omega_{vv}-\omega_{xx}=-\sin\omega$, $\omega(x,0)=w(x)$, $\omega_v(x,0)=0$. Its d'Alembert integral is a contraction on $|v|\le .55$, since $.55^2/2<1$. The smooth periodic solution is even in $v$. When $0<\omega<\pi$, the principal lengths and curvatures in the $x,v$ directions are
$$
 A=\cos(\omega/2)/d,\quad B=\sin(\omega/2)/d,\qquad
 k_1=d\tan(\omega/2),\quad k_2=-d\cot(\omega/2).
$$
These forms satisfy Gauss–Codazzi. The initial curve and vertical transverse vector give their frame; periodic continuation fixes the original Euclidean monodromy. On the geometric period $4L$ the initial position and frame close, so the developed surface is periodic.

For an explicit lower bound on $\omega$, put the origin of mass arclength at a minimum of $w$. From that minimum to the neighboring maximum the curvature ratio is $a(s)=\exp(-\beta\cos(\pi s/L))$ for $0\le s\le L$; it increases. The period of $w$ in mass arclength is $P=2d\int_0^L\sqrt{1+a(s)^2}\,ds>2.2$. For $0\le v\le .55$ the two d'Alembert feet $x-v$ and $x+v$ have circle distance $2v$. At least one has distance at least $v$ from the nearest minimum. Writing $w_{\min}=2\arctan a(0)$ and $w_*(v)$ for the increasing value at distance $v$ from a minimum,
$$
 \omega(x,v)\ge [w_{\min}+w_*(v)]/2-v^2/2 .
$$
This lower estimate uses only $\sin\omega\le1$. It proves positivity, and a first-crossing argument in the integral equation gives $\omega\le\max w<\pi$.

The [interval calculation](../scripts/r940_cover_the_exact_exponential_waist_by_a_half_wave_with_its_original_negative_curvature.py) uses the monotone left and right sums over 4,096 intervals for $d$ and the cumulative mass length. For $j/20\le v\le (j+1)/20$ it selects the last grid point whose upper mass bound is at most $j/20$. Its $w$ gives a lower bound on $w_*(v)$. Subtract $(j+1)^2/800$ from the resulting average to obtain a floor $m_j$. The eleven exact interval comparisons give
$$
 \min_j m_j>.294,\qquad
 \sum_{j=0}^{10}\frac{\sin(m_j/2)}{20d}>.313,\qquad
 d\cot(.294/2)<3.26,\qquad \max\kappa<3.22 .
$$
See the [complete native run](https://github.com/Rogerhu12/math-research-public/actions/runs/49417984459). Every path to $|v|=.55$ has intrinsic length at least $\int_0^{.55}\min_x B(x,v)\,dv>.313$ from the waist. All its unit-speed perpendicular geodesics therefore exist to $|u|\le .3$. Their transverse Jacobi factor is $\cosh(d\,u)$.

Here is a direct injectivity check on this full Fermi band. Let $T$ be the unit longitudinal Fermi tangent and $N$ the oriented unit normal of the surface, with their waist values chosen as the unit tangent and one of the unit normals of the planar oval. Along each Fermi geodesic both $T$ and $N$ rotate through angle at most $K|u|$, where $K=3.26$. Indeed $T$ is intrinsically parallel along it and the Euclidean derivatives of $T,N$ have norm at most $K$. The entering Fermi velocity is vertical, so the horizontal projection $x_h$ of the developed point differs from its waist start by at most $a=(1-\cos(.3K))/K$.

The convex planar oval has radius of curvature at least $r=1/3.22$. Its support function $h$ satisfies $h+h''\ge r$, so its enclosed body is the Minkowski sum of a convex body and the radius-$r$ disk. Its boundary has unique nearest feet at planar distances below $r$. Let $q$ be the arclength coordinate of the foot of $x_h$. The angle $\eta$ between the normals of the initial waist point and its nearest foot is bounded by $\arcsin(a/r)$. Along the oval, taking the tangential component at the foot gives at least $r|\sin\eta|$ until $|\eta|=\pi/2$. The same component is at most $a$, since $x_h-\gamma(q)$ is normal to the oval; continuity from $u=0$ and $a<r$ exclude reaching $\pi/2$.

The calculation gives $.3K+\arcsin(a/r)<1.45<\pi/2$. Thus $T$ has positive dot product with the planar tangent at the nearest foot, and $N$ has positive dot product with the consistently oriented corresponding planar normal. At each fixed $u$, $s\mapsto q$ has positive derivative and degree one because the waist map is the identity at $u=0$. We can use $(q,u)$ on the entire band. The map $(s,u)\mapsto(q,z)$ to foot and world height has nonzero Jacobian by the normal dot product and has the positive orientation of the waist. Therefore height is strictly increasing in $u$ at fixed $q$. Equal world points have the same $q$ and height, hence the same $u$ and $s$. Compactness now gives the claimed embedding.
