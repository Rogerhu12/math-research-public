# A smooth closed U-shaped family with uniform thickness and both displacement bounds

There is an explicit closed family $F_t:S^2\to\mathbb R^3$ with initial diameter $D<.993$ and with all of the following inequalities on the same material and the same surfaces:
$$
\operatorname{reach}F_t(S^2)\ge .102>.1D\quad(0\le t\le1),\qquad
\delta_{\rm mat}>.313>.3D,\qquad \delta_{\rm E}>.10 .
$$
The formula below has a $C^4$ material surface and is at least $C^2$ jointly in space and time. It also admits a $C^\infty$ version with the same constants. Its initial induced metric is explicitly identified. The displayed family does not keep that metric, and the last section quantifies its error. The intrinsic target differs from the previously used scale-four and weakly bent reference spheres.

## A finite generator and its complete normal chart

Fix the length $L=.78$, half-width $w=.02$, turn radius $r=.212$, transition width $e=.016$ and rounding radius $R=.105$. Put $b=(\pi r+e)/2$ and let $S$ be the increasing quintic $10t^3-15t^4+6t^5$ clipped to zero and one. Define
$$
\alpha'(u)=\{S((u+b)/e)-S((u-b+e)/e)\}/r,\quad \alpha(-b)=0.
$$
Thus $0\le\alpha'\le1/r$, the total turn is $\pi$, and $\alpha(-u)=\pi-\alpha(u)$ on the entire line, including the affine tails. For $a=.03+.97t$ let $\theta=a\alpha$, $T=(\cos\theta,-\sin\theta)$, $N=(\sin\theta,\cos\theta)$ and $C'=T$ in the $xz$ plane. Fix the integration constant by $C(-L/2)=(0,0)$. Write $\kappa=\theta'$ and use
$$
\Phi_a(u,y,h)=(C(u)+hN(u),\,y),
$$
with $y$ in the ambient middle coordinate. Its three orthogonal differential components along $T,e_y,N$ are $(1+h\kappa)du,dy,dh$.

We give the projection argument for the full chart, including the ends of the short segment. For $0<d<r$, the inward offset $Z=C-dN$ has derivative $(1-d\kappa)T$. At each point $p$, the exterior normal $N(p)$ supports the whole offset: $(Z(q)-Z(p))\cdot N(p)\le0$ follows by integration to the left and right, since $T(s)\cdot N(p)=\sin(\theta(p)-\theta(s))$ and the total turn is at most $\pi$. This holds for the complete line with its affine ends. Let $B$ be the closed convex hull of the offset. Each $Z(p)$ belongs to $B$, and every $C(p)$ has distance $d$ from $B$. In particular $|C(q)-(C(p)-dN(p))|\ge d$. The outward ball is clear from the same supporting half plane for $C$. These give the two ordered ball inequalities with radius $d$ on the open infinite curve. This curve is simple: projection on its middle tangent is strictly increasing for $a<1$. At $a=1$ it increases strictly within the turn, and the two possibly overlapping projected tails lie on distinct parallel lines (their vertical separation is at least $2r$). The positive-speed offset is simple by the same argument with the separation at least $2(r-d)$.

At an endpoint of $C([-L/2,L/2])$, admissible nearest-point normal directions may also have a component pointing away along the end tangent. Project every segment point onto the tangent directed inwards from that endpoint. The projection is nonnegative: its derivative in oriented arclength is the cosine of an increasing relative angle in $[0,\pi]$, so its minimum occurs at one of the two ends. At the opposite end the displacement is parallel to the middle tangent by symmetry, with nonnegative projection on the inward starting tangent. Reversing the arc gives the right-end assertion. The extra outward tangent component therefore only decreases the normal scalar product with every chord. The two ball inequalities extend to every unit normal in both endpoint cones. For a point at distance $s<d$ from the segment, a nearest point $p$ exists; its unit direction lies in the corresponding normal cone. The inequalities show that any other $q$ is farther, by the squared-distance gap $(1-s/d)|q-p|^2$. Consequently the segment has reach at least $.211$. Its product
$$
K_a=C([-L/2,L/2])\times[-w,w]
$$
has the same lower bound since squared distances add and the interval has a unique nearest point everywhere. The same normal argument on the infinite curve gives injective chart coordinates for $|h|<.211$ and the usual smooth inverse there. At a labelled point in that chart put $u_{\rm ex}=(|u|-L/2)_+$, $y_{\rm ex}=(|y|-w)_+$. Whenever $h^2+u_{\rm ex}^2+y_{\rm ex}^2<.211^2$,
$$
\operatorname{dist}(\Phi_a(u,y,h),K_a)^2=h^2+u_{\rm ex}^2+y_{\rm ex}^2 .
\tag{1}
$$
For $u$ outside the segment, its generator is straight, so the vector to the corresponding endpoint has horizontal-normal component $h$ and outward-tangent component $u_{\rm ex}$. The endpoint cone just proved makes this the nearest vector. Within the segment the normal line gives the assertion directly. Conversely a point at distance below $.211$ has these same coordinates by projecting to $K_a$, resolving an endpoint vector along its straight extension if necessary, and projecting the interval component independently.

## Smoothing the edge in the material coordinates

Let $\sigma=2^{-30}$ and define $p_\sigma(x)=\mathbb E[(x-\sigma T)_+^2]$ with $T$ distributed on $[0,1]$ with density $30t^2(1-t)^2$. This is a polynomial recipe. It is zero for $x\le0$, equals $\sigma^2(s^5-s^6+2s^7/7)$ at $s=x/\sigma\in[0,1]$, and equals $x^2-\sigma x+2\sigma^2/7$ for $x\ge\sigma$. In particular $0\le p_\sigma''\le2$ and
$$
(x-\sigma)_+^2\le p_\sigma(x)\le x_+^2,\qquad
|p_\sigma'(x)-2x_+|\le2\sigma .
$$
The common material surface $M$ is
$$
h^2+p_\sigma(|u|-L/2)+p_\sigma(|y|-w)=R^2 .
\tag{2}
$$
It is a smooth radial graph about the origin. On every ray the left side eventually increases without bound and its radial derivative is strictly positive at height $R^2$, as follows by taking its gradient against $(u,y,h)$. The absolute values occur only where the corresponding term is constant near the coordinate origin. Define $F_t$ by restricting $\Phi_a$ to this same surface, using its radial graph as a sphere parametrization. Formula (1), the injective normal chart and $1+h\kappa>0$ prove global embedding and the requested continuity in $C^2$. A smooth compactly supported positive symmetric density on $(0,1)$, in place of the polynomial density, makes $p_\sigma$ smooth of all orders. Choosing the corresponding smooth monotone clipped step for $\alpha'$ then gives a $C^\infty$ version, with the same order, symmetry and mass estimates everywhere below.

For the unregularized comparison surface $\Sigma_a^*=\{d(\cdot,K_a)=R\}$, the reach is at least $R$. Indeed a point on the level is $c+R n$ with unique foot $c\in K_a$. The whole line segment $c+s n$, $0<s<.211$, has the same foot, by the ordered inequalities for the planar segment and the interval (or (1)). The inner ball of radius $R$ centered at $c$ misses the level in its interior. The outer ball of radius $R$ centered at $c+2Rn$ does as well by the 1-Lipschitz distance function and $2R=.21<.211$. The squared distance is $C^1$ on the positive tube and its gradient is $2(x-c)$, obtained by the nearest-point difference quotients. This supplies the normal and both ball signs at all level points, including the rounded seams. The familiar squared-distance comparison with a nearest point then gives the reach assertion.

Here are explicit estimates transferring *all* ordered balls to the smooth surface. At a point $x$ of (2), $R\le d(x,K_a)\le R+\sqrt2\,\sigma$ by (1) and the two scalar hinge bounds. Its comparison point $x^*=c+Rn$ thus satisfies $|x-x^*|<2\sigma$. Write $f$ for the left side of (2) in the moving ambient chart, and $f_*=d(\cdot,K_a)^2$. Since the nonzero $u$-hinge is on the straight tails, the two gradients differ in Euclidean norm by at most $2\sqrt2\,\sigma$. We get $|\nabla f|\ge2R-2\sqrt2\,\sigma$ and $|n_x-n_{x^*}|<28\sigma$ using the normalized gradient of $f_*$.

Let $l=|x-y|$ be a chord of the smooth shell. For $l\le.001$, its straight segment stays within distance $R+\sqrt2\,\sigma+.0005<.106$ of $K_a$, and (1) gives $|h|<.106$ throughout. For a unit direction $V=X T+Y e_y+Z N$, direct differentiation with $\theta'_{\rm line}=\kappa X/(1+h\kappa)$ gives
$$
\operatorname{Hess} f[V,V]
=\left(p_\sigma''(|u|-L/2)+\frac{2h\kappa}{1+h\kappa}\right)X^2+
p_\sigma''(|y|-w)Y^2+2Z^2.
$$
The two terms in the first parenthesis have disjoint supports. The magnitude of that parenthesis is at most two since $.106=r/2$. Taylor's formula along the chord and $f(x)=f(y)$ give $|n_x\cdot(y-x)|\le l^2/(2R-2\sqrt2\,\sigma)$. For $l\ge.001$ use the old ordered normal inequality on $x^*,y^*$. The diameter of every new shell is less than $\sqrt{L^2+4w^2}+2(R+\sqrt2\,\sigma)<.993$, so $l<1$. At $\tau=.102$,
$$
2\tau|n_x\cdot(y-x)|
\le(\tau/R)(l+4\sigma)^2+2\tau(4\sigma+28\sigma l)
< .972\,l^2+16\sigma<l^2 .
$$
For the last strict inequality it is enough that $16\sigma<.028\cdot10^{-6}$, which holds for this explicit choice. The smaller choice $2^{-42}$ also satisfies all the estimates. Together these cover all chords and both normal signs. For any nearest projection of a point at distance $s<\tau$, its direction is normal and the squared distance to another point of the shell exceeds $s^2$ by at least $(1-s/\tau)l^2$. Hence reach is at least $.102$ uniformly. This proof controls the actual smoothing at every phase.

## Two material points and the images

Put $d_\sigma>0$ for the root $p_\sigma(d_\sigma)=R^2/2$, so $R/\sqrt2\le d_\sigma\le R/\sqrt2+\sigma$. Take the same two material points $u=\pm(L/2+d_\sigma)$, $h=-R/\sqrt2$, $y=0$. At angle $a\pi$ their separation, projected on the middle tangent, is the generator's middle-tangent displacement plus $2d_\sigma\cos\delta-\sqrt2 R\sin\delta$, $\delta=a\pi/2$. At the initial time $\delta<.048$, so their true distance exceeds $L\cos\delta+\sqrt2R(\cos\delta-\sin\delta)>.918$. At $a=1$ the straight tangential extensions cancel in the difference. The turn has vertical descent $J$ satisfying $2r\le J\le2r+e$, because the positive measure $du-r\,d\theta$ has mass $e$ across the turn. Reflection symmetry gives zero horizontal separation of the two generator endpoints. Thus the two final material points are separated by $J-\sqrt2R<.292$. Under any rigid motion including reflection, the larger of their two registration errors exceeds $(.918-.292)/2=.313$.

For the independent image comparison use the two endmost points with $h=y=0$, whose tail extension is at least $R$. Initially $D\ge(L+2R)\cos\delta>.988$. At the final phase subtract the center of the radius-$r$ semicircle tangent at the turn entrance. Inside the turn the displacement from that center is a radius-$r$ vector plus an integral of unit velocity against the positive mass $e$. Including either full straight tail gives norm at most $r+e+(L-2b)/2<.279$. Thus the final median sheet fits a ball of radius $\sqrt{.279^2+w^2}<.281$. Formula (1) then gives final shell diameter $<2(.281+R+\sqrt2\,\sigma)<.773$. Since a Hausdorff discrepancy bounds half the absolute diameter difference of compact sets, $\delta_{\rm E}>(.988-.773)/2>.10$.

## The metric left to solve

With the same labels the first form at strength $a$ is the restriction of
$$
(1+h a\alpha'(u))^2du^2+dy^2+dh^2 .
$$
Freeze its actual initial value at $a=.03$. The two differ already on the outer flat face over the turn plateau, where $h=R$ and $du$ is a free tangent covector. The relative excess at the final time is $((1+R/r)/(1+.03R/r))^2-1>1.1$. The initial shape has an open region of negative Gaussian curvature: take $h<0$ above an active curved generator and a transverse rounded side with $p_\sigma''>0$. The longitudinal tangent has negative second form for the defining function, while the transverse tangent has positive second form, and their mixed form vanishes. This fixed initial metric therefore comes from a nonconvex shape. The positive physical clearances constrain an actual spatial correction of the full first form; they do not establish convergence to an isometry.
