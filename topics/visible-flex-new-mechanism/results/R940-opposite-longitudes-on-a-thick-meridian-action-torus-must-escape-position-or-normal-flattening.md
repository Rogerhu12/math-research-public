# Opposite longitudes on a thick meridian-action torus must escape position or normal flattening

**Proved.** Suppose a $C^2$ embedded torus of diameter $D$ has reach at least $r=D/10$ and exact metric
$$
     ds^2+R(s)^2\,d\theta^2,\qquad (s,\theta)\in(\mathbb R/L\mathbb Z)
                                      \times(\mathbb R/2\pi\mathbb Z),
$$
where $R>0$ is $C^2$. Suppose some angular orbit $B$ bounds a smooth embedded disk with interior in the bounded component, transverse at its boundary. Let $N$ be the outward unit normal. No reflection assumption is made.

For any $\alpha$, take both longitudes $\theta=\alpha,\alpha+\pi$. In every rigid coordinate system at least one point of these curves has
$$
                         |z|>.015r\qquad\text{or}\qquad |N_z|>.10 .        \tag{1}
$$
There is a stronger necessary condition for the two curves to be exactly coplanar. In this case some straight subarc of a longitude must turn its surface normal through total variation **greater than** $2.62$ radians. In particular some connected region of $K=-R''/R\le0$ must have
$$
                             \int \sqrt{-K}\,ds>2.62 .                      \tag{2}
$$
For a finite number of negative bands, a nonempty signed sum of their optical lengths must be an integer multiple of $\pi$, possibly zero. Thus exact coplanarity is impossible, for example, for two real analytic longitude curves, or whenever the negative optical lengths together with $\pi$ are rationally independent.

## Projection and planar cores

Normalize $r=1$ and take a coordinate system in which both longitudes have $|z|\le h=.015$. Write $G_i$ for the space curves, $C_i$ for their horizontal projections, $P_i$ for the projected lengths and $D_i$ for the planar disks enclosed by the projections.

The [slab argument](R940-a-mirror-across-the-compressing-circles-of-a-thick-torus-forces-a-twenty-percent-perimeter-gap.md) makes these projections simple, disjoint, regular and side by side. In detail, the longitudes are unit-speed geodesics realizing intrinsic distance on all shorter arcs, and $R\ge1$ by Wirtinger on the angular geodesic at its minimum. Thus their spatial separation is at least two by the short-chord bound. Consequently
$$
                          \mathrm{dist}(D_1,D_2)\ge 2\sqrt{1-h^2}.
$$
The horizontal speed is at least $1-h$, and $P_i\ge(1-h/2)L$ by integrating the square of the vertical speed as in the slab argument. Their planar reach is at least $(1-h)^2$ by the same proof. Specifically, the curvature bound gives projected curvature at most $(1-h)^{-2}$. A projected chord shorter than $2(1-h)^2$ has shorter spatial arc length at most $2\arcsin\sqrt{(1-h)^4+h^2}<\pi(1-h)^2$. For this last scalar inequality, $\sqrt{(1-h)^4+h^2}<.971<\sin(1.4)$ and $2.8<\pi(1-h)^2$. The middle tangent estimate on the projected arc then prevents any two equal nearest offsets at distance less than $(1-h)^2$.

Set $t=.97<(1-h)^2$, and let $K_i$ be the compact core in $D_i$ at distance at least $t$ from its boundary. The inward normal strips are embedded through distance $t$. Retracting any point in the strip to its foot at depth $t$ gives a continuous retraction of $D_i$ onto $K_i$. In particular $K_i$ is nonempty and connected. Also $D_i=K_i+\overline B_t^2$ by the same strips. Each $G_i$ has length $L>9.01$ by the [support-point estimate](R940-a-longitudinal-geodesic-through-a-support-point-needs-more-than-nine-reach-radii.md) applied to the foliation of all longitudes. Thus the inner strip alone gives
$$
                          |D_i|\ge tP_i-\pi t^2>5.71 .                     \tag{3}
$$

## Radial direction of the normal

Let $\nu_i$ be the planar unit normal pointing out of $D_i$ and regard it as a horizontal vector. If (1) fails then, writing $T$ for a space unit tangent, $1-T_z^2\ge(1-h)^2$, so
$$
        |N\cdot\nu_i|=\sqrt{1-\frac{N_z^2}{1-T_z^2}}>.994=\rho .
$$
The sign is constant on each curve. Call the sign positive or negative relative to the planar disk.

On a positive curve the disk contains a planar disk of radius $2.98$. Indeed extend its continuous height on $C_i$ over $D_i$ with $|z|\le h$, for example by linear decay along its inward collar and zero farther in. The resulting graph spans $G_i$. By the [linking argument](R940-a-longitudinal-geodesic-through-a-support-point-needs-more-than-nine-reach-radii.md), the exterior offset of $B$ at every distance less than one meets this graph. Passing to a limit gives a point $y$ on the graph at exterior distance one from the torus. For any point $p$ on $G_i$, $|y-(p-N(p))|\ge2$ by the interior and exterior balls.

Take $p$ projecting to a closest boundary point of $D_i$ to the projection of $y$, at planar distance $d$. Then $p-y=d\nu_i+v e_z$ with $|v|\le 2h$. Hence
$$
                4\le d^2+1-2\rho d+4h^2+4h\cdot .10,
$$
which implies $d>2.98$.

On a negative curve the projected bounded solid extends at least $1+\rho$ beyond the support function of $D_i$ in **every** planar direction. Indeed at the corresponding support point $p$ use the interior ball centered at $p-N(p)$ of radius one, since $\nu_i$ equals that direction. The bounded solid has the same diameter as its boundary.

These facts already exclude any positive curve. If both are positive take the line of the two inscribed-disk centers. If only one is positive take the center on that side and any point of $K_j$ on the other. For radii $a_i$ equal to $2.98$ on the positive and $t$ on the negative sides, the two centers have distance at least $a_1+a_2+2\sqrt{1-h^2}$. On their line the width of the projected bounded solid is at least
$$
            2(a_1+a_2)+2\sqrt{1-h^2}
                        +(\text{number of negative sides})(1+\rho)>10
$$
in either case.

## Two negative curves

For $x\in K_1,y\in K_2$ the two radius-$t$ disks give the lower bound below. The support extension on both sides along their line gives the upper bound.
$$
            3.94=A<2t+2\sqrt{1-h^2}\le |x-y|
                         \le 10-2t-2(1+\rho)=4.072=H .                     \tag{4}
$$
Such a narrow range of cross distances contradicts (3). Here are the details.

First both cores have diameter at least $\delta=1.08$. Otherwise, fix any point in the other core and use it as the origin. All points in the small core have radii in $[A,H]$ and their pairwise angular differences are at most $2\arcsin(\delta/(2A))$. This bound is less than $\pi/2$, so one angular interval of that length contains the core, by unwrapping around any of its directions. In the direction of the middle of the interval its width is at most
$$
                            H-\sqrt{A^2-\delta^2/4}<.17.
$$
It fits a rectangle of sides $.17,\delta$. The planar disk, being its $t$-neighborhood, would have area at most
$$
                      \pi t^2+2t(.17+\delta)+.17\delta<5.57 ,
$$
contrary to (3).

Now choose pairs $x_0,x_1$ in $K_1$ and $y_0,y_1$ in $K_2$ with each pair separated by $\delta$, using connectedness. Put
$$
 e=x_1-x_0,\quad f=y_1-y_0,\quad v=(x_1+x_0-y_1-y_0)/2,\quad
                           W=H^2-A^2<1.058 .
$$
The four squares $|v\pm e/2\pm f/2|^2$ lie in an interval of length $W$ by (4). Averaging and taking signed differences gives
$$
 |v|^2\ge A^2-\delta^2/2,\quad |v\cdot e|,|v\cdot f|\le W/2,\quad
                               |e\cdot f|\le W .
$$
But the two unit vectors $e/\delta,f/\delta$ have components along $v/|v|$ bounded by $W/(2\delta|v|)<.127$. In the plane this gives
$$
                        |e\cdot f|\ge\delta^2(1-2\cdot .127^2)>1.12 .
$$
This contradiction proves (1).

## Exactly coplanar curves

For coplanarity take $z=0$ on both curves. At each point of nonzero curve curvature the normal $N$ is horizontal by geodesicity, hence equals $\pm\nu_i$. This remains true on the closure of these points. The remaining open intervals are straight and $\nu_i$ is constant there. On such an interval write $k,m$ for the longitudinal and mixed normal derivatives as in the support-point estimate. Then $k=0$ and the Gauss equation gives $K=-m^2$, so $|N'|=|m|=\sqrt{-K}$.

Suppose all these intervals have total normal variation at most $2.62$. The two endpoint signs of each agree since $2.62<\pi$. The normal angle from their common direction anywhere on the interval is at most $1.31$ by using the nearer endpoint in total variation. Thus on each whole curve the sign of $N\cdot\nu_i$ is constant and its absolute value exceeds $.25$.

For a positive curve use the same spanning argument with $h=0$. The inequality $4\le d^2+1-2d(N\cdot\nu_i)$ now gives $d>2$. For a negative curve the support extension is the full two units. Indeed a support line admits a contact that is a limit of points of nonzero curvature. If the original contact lies in a straight interval, take an endpoint of that interval. The planar normal there is the support direction and $N=-\nu_i$. The planar core argument also works for any $t<1$ since the projections now equal the curves themselves and their planar reach is at least one by the near-chord proof. With both signs positive the two inscribed radii greater than two and the gap of two force diameter greater than ten. With just one positive the same follows by taking $t$ up to one for the other disk, adding its two-unit support extension. Two negative curves are already excluded by the core argument, which uses only the support extension, separation, lengths and planar reach. This proves (2) and the stronger straight-arc assertion.

Finally, if the open set $K<0$ has finitely many components, every component meeting the interior of the required straight arc is wholly contained in that arc provided its endpoints have $m=0$. This last proviso holds because the arc endpoints are limits of points of nonzero curve curvature where $N$ is horizontal locally and the mixed derivative $m$ vanishes. Thus $K=0$ at the endpoints. On the straight arc $N$ turns in the fixed normal plane of the line, with signed speed equal to $m$ up to a fixed choice of sign. The endpoints are horizontal, so the integral of this signed speed belongs to $\pi\mathbb Z$. On each negative band the speed has one strict sign. This gives the claimed nonempty signed combination. Real analytic closed regular curves have no straight subarc, giving the other stated case.
