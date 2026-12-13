# Two complete polar disks and four meridian strips of fixed metric open by more than six units on a thick closed sphere

**Proved.** Two copies of the [four-sector analytic disk](R940-an-analytic-polar-disk-joins-a-full-flat-annulus-and-four-independent-cylindrical-sectors-at-quadratic-parabolic-contact.md) can be connected at **all four** cylindrical sectors simultaneously. There is a $C^2$-continuous family of $C^2$ embedded spheres with an exact common metric on both full disks, their flat annuli, and the four connecting strips of positive width. On the entire spheres, for initial diameter $D$,
$$
 D<9.65,\qquad \inf_t\operatorname{reach}(F_t)>.98,
 \qquad \delta_{\rm mat}\ge3.12>.32D,\qquad \delta_{\rm E}>.53>.05D .
$$
Each of the strips carries two moving curved regions. The straight length transferred from the horizontal to the vertical direction is what moves the poles. The two disks and four strips have a connected regular neighborhood of genus zero with four boundary curves, still in the common metric. Thus four disks of the closed surface are left to solve. The particular auxiliary filling below establishes the geometric bounds only. Its area changes, so it must be replaced to obtain an isometric closed motion.

## A rounded cylinder with four straight parts on each horizontal section

Use Cartesian horizontal coordinates and vertical coordinate $z$. First construct a smooth plane convex body $C$ invariant under the eight symmetries of the square, with
$$
 .99\,\overline B^2\subset C\subset 1.005\,\overline B^2,
 \qquad (1,y)\in\partial C\quad (|y|<.05).
$$
For example in the unit circle graph $f(y)=\sqrt{1-y^2}$ replace $f$ near the rightmost point by $.996+h(f-.996)$, with $h$ the convolution of $\min(u,0)$ and a smooth even nonnegative unit-mass kernel supported in $(-.001,.001)$. This increasing concave clipping preserves concavity, is constant on $|y|<.05$ and agrees with $f$ outside the small affected arc. Repeat on the other three sides. All changed graph values are at least $.994$. Scale by $1/.996$. Write $\gamma$ for the boundary and $\nu$ for its outer normal.

Take
$$
 d=3.12,\qquad A=.55,\qquad a=A+d(1-t),\qquad V=2dt,\quad 0\le t\le1 .
$$
For a curve of length $L=1.58$ take a smooth curvature $k$ symmetric about $L/2$, positive on the open interval, flat to all orders at both ends, with
$$
               k\le1,\qquad \int_0^L k=\pi/2 .
$$
For instance multiply a unit plateau on $[.003,L-.003]$ with smooth end cutoffs by a normalizing constant. Start horizontally and turn up, using unit tangent $(\cos\theta,\sin\theta)$ where $\theta$ is accumulated curvature. Symmetry gives a displacement $(b,b)$. We have
$$
                     1\le b\le1+L-\pi/2<1.01 .
$$
Indeed $\int\cos\theta\ k=1$ and $\int\cos\theta(1-k)\le L-\pi/2$.

Write $(x,z)$ for the meridian starting at $(0,0)$ with this quarter turn, followed by a vertical segment of length $V$, and then its reflected, reversed quarter turn ending at $(0,H)$ where $H=2b+V$. Here $x$ is measured outwards from the edge of the flat cap. The side of the sphere is
$$
               \big(a\gamma(u)+x\nu(u),z\big).
$$
Use $a C$ as bottom and top at heights $0,H$. The position is smooth through both ends and through the middle, even when $V=0$. For instance in the middle the quarter profiles extend by a vertical straight line, with errors flat at the extension point. The full meridian there is the straight line plus the deviations of the two quarters on opposite sides, with the deviations extended by zero. This gives smooth joint dependence on meridian length and time up to $t=0$. At the two horizontal joins use the local normal coordinates of the smooth plane curve, extending $x$ slightly below zero. These formulas give smooth families of surface charts.

## A full tube before inserting the curved disks

The outer side normal is $(\sin\theta\,\nu,-\cos\theta)$, with $\theta$ now measured on the whole meridian. Offset by $\lambda$ with $|\lambda|<1$. In the meridian this replaces the two coordinates by
$$
                 x_\lambda=x+\lambda\sin\theta,\qquad
                 z_\lambda=z-\lambda\cos\theta .
$$
Both derivatives along the curve acquire the factor $1+\lambda k>0$, where on the vertical segment $k=0$. Thus between endpoints $x_\lambda>0$, and $z_\lambda$ increases strictly from $-\lambda$ to $H+\lambda$. At fixed interior height
$$
                    \frac{d x_\lambda}{d\lambda}=\frac{1}{\sin\theta}>0 .
$$
The horizontal sections of the side are outward parallel curves of $a C$, whose exterior points have unique normal coordinates by convexity. The cap interiors project into the interior of $a C$, and different offsets have disjoint cap planes on each side. Opposite caps also stay separate, since $H\ge2$. The caps and positive-radius parallels thus give an injective normal map on the entire open unit tube. This proves embedding and reach at least one. The upper bound on absolute normal curvature is one as well. In particular in the circumferential direction with curvature $k_C$ of $\gamma$ the magnitude is $k_C\sin\theta/(a+x k_C)\le1$, since $x\ge\sin\theta$ by the same quarter-turn estimate or reflection.

## Inserting the two disks and fixing all four transverse coordinates

Scale the preceding analytic disk by $1/2$, using its small parameter $p>0$. Center at the pole, with its tangent plane horizontal. Fix the first marked ray along the positive first horizontal axis. The four marks and their meridian frames are related by the ambient square symmetries, by invariance of both fundamental forms and uniqueness with the chosen initial frame. In particular at the first mark the angular unit tangent is the positive second horizontal vector. The meridian tangent in the other two coordinates has angle $\eta=O(p)$ with the horizontal. This follows also from $m=0$ on the marked meridian and $k=O(p)$ there.

In each cylindrical sector prescribe its curvature in **scaled** arclength $v$ equal to the required initial curvature at zero and zero from $v=.0005$ onwards. Make its integral $-\eta$, by adding a smooth bump away from zero and from $.0005$. Its norm is still $O(p)$, with a fixed constant. Consequently each sector from that distance onwards is exactly horizontal, and the four heights agree. Translate vertically to make this common height zero.

These disk graphs can be smoothly cut off away from the required region, in the following $C^2$ sense. Continue the previous construction to flat meridian width $.02$ before scaling. Its estimates still apply since
$$
 \sqrt{(R+.02)^2-R^2}<.19,\quad |\varphi'|/a_{\rm ray}<3.2,\quad w_0>.85 ,
$$
in the ray notation of that proof. The angular gaps also remain disjoint, since $2\arccos(R/(R+.02))<.44<W_0\pi/2$. The scaled disks, viewed from above, approach the round planar disk of radius $(\sqrt3/2+.02)/2$ in the following precise respects. The meridian lengths converge to the Euclidean ones, the tangent frames along radial geodesics differ from the horizontal parallel frames by $O(p)$ by the uniform bound on shape, and the angular coefficient $w$ converges with its first derivative. Here for the angular unit tangent the intrinsic derivative along the radial geodesic is zero. These observations give uniform convergence in position and first derivatives in radial arclength coordinates, including Cartesian derivatives at the center by the corresponding bounds on $w/s$. Hence the horizontal projection is injective by the uniform derivative comparison to the identity on a round disk. Its image contains the disk of radius $.441$ for small $p$, by the boundary estimate and degree. The shape bound makes the graph Hessian uniformly $O(p)$.

Multiply the height of the projected graph by a smooth radial cutoff equal to one up to $.436$ and zero from $.440$ onwards. This leaves the whole original polar disk and its full width $.005$ unscaled flat annulus unchanged, as their limiting projected outer radius is below $.4356$. It gives a fixed $C^2$ graph $f_p$ on the lower cap, tending to zero in $C^2$. It is zero on
$$
                       x_1\ge .434,\qquad |x_2|\le .005
$$
and the other three copies. Indeed the limiting horizontal coordinate of the beginning of the flat sector at $v=.0005$ is $\sqrt3/4+.0005<.434$, and at $|x_2|\le.005$ that sector continues past the cutoff radius. The rectangle $.434<x_1<.435,\ |x_2|<.005$ is inside the original scaled disk with its annulus, for small $p$. This is an actual planar overlap.

Use $H-f_p$ on the upper cap. Both graph insertions are far inside $a C$ for every $t$. They leave the side and the regions of the four flat ports unchanged.

## Material strips and one registration of the entire sphere

In each of the four vertical planes use the horizontal coordinate in the direction of its mark and a transverse coordinate $y$ in the local positive angular direction. From horizontal coordinate $.434$ on the lower cap follow a straight line out to $a$, then the side meridian, then the upper horizontal line inwards to $.434$. Throughout, translate transversely by each $|y|<.005$. The vertical side formula here uses the straight part of $a\partial C$, since $a\ge.55$ and $.005<.05a$. The total longitudinal length
$$
                   2(a-.434)+2L+V=2(A+d-.434)+2L
$$
is independent of time. Mark by longitudinal arclength from the beginning and by $y$. This gives the Euclidean metric on the entire strip, including where a bend moves past a material point. At both ends the registration is fixed in the translated cap coordinates, by the length identity. It is exactly consistent on the planar overlaps with the two fixed disk markings. All strips are disjoint from one another. There is room to shrink the transverse width, for example to the closed interval $[-.003,.003]$, and keep open neighborhoods.

Here is a justification that these markings extend to a $C^2$-continuous registration of the complete spheres. First work on the smooth model before graph insertion. On spacetime the smooth family of surfaces projects submersively to time by the charts above. Lift unit time speed to the surface family. Prescribe the lift associated to the arclength markings just given on the four open strips, as well as zero spatial speed on an open bottom region and vertical speed $H'$ on the corresponding top region of horizontal radius $.47$. The two prescriptions agree on overlaps because $a\ge .55$. Smooth local lifts elsewhere and a partition of unity extend these prescriptions after shrinking to the closed narrower strips and the regions of radius $.46$. More explicitly, the additional partition functions can be chosen supported away from those closed sets in spacetime. Integration on the compact family gives the required diffeomorphisms with their specified markings. Inserting the fixed graphs afterwards by the map at fixed horizontal coordinates gives $C^2$ embeddings with the prescribed rigid cap action, since the graphs vanish from radius $.440$ onwards.

The union of the marked caps and four strips thickens within their domains of exact isometry to a compact surface with smooth boundary. It is obtained from two disks by adding four disjoint rectangles between them. Its Euler characteristic is $-2$, and it lies on a sphere, so it has four boundary components. Their exterior consists of four disks. This is a single registered object, including both full analytic polar regions.

## The three quantitative bounds

The graph insertions tend uniformly in $C^2$ to the smooth model, in the fixed registration just constructed. The normal map of the model on the compact interval $[-.99,.99]$ is an embedding at each time. Its derivative is nonsingular by the curvature bound. These properties persist uniformly in time for the perturbed normal maps, which converge in $C^1$. Indeed in any hypothetical sequence of collisions take a limiting time and a limiting pair of normal coordinates. Distinct limits contradict injectivity, and equal limits contradict the uniform local inverse estimate in one chart there. The surfaces therefore have reach at least $.99$ for small fixed $p>0$.

Use $p$ small enough also that $\|f_p\|_\infty<.001$. Initially the maximum horizontal radius is at most $1.005(3.67)+1.01$ and the vertical range is less than $2.022$. Thus
$$
              D\le\sqrt{4(1.005(3.67)+1.01)^2+2.022^2}<9.65 .
$$
The distance of the two marked poles increases by exactly $2d=6.24$. One of the two errors under any alignment is at least $d$, proving the material bound.

The initial minimum width is at most $2b+.002$ using the vertical. At final time the surface contains the whole side with constant horizontal section $A\partial C$ offset by $b$ and vertical length $2d$. Its convex hull contains the product of a disk of radius $.99A+b$ with that vertical interval. The minimum width of this product is $2(.99A+b)$ since $d>.99A+b$. Widths of a compact set agree with those of its convex hull, and minimum width changes by at most twice the Hausdorff distance in any alignment. This proves
$$
                    \delta_{\rm E}\ge .99 A-.001>.53 .
$$

## What has to change for a common metric

Write $P_C$ and $S_C$ for the perimeter and area of $C$. The closed area up to a constant independent of time is
$$
           2a^2 S_C + a P_C(2L+V)+2\pi b V .
$$
Indeed a side parallel at distance $x$ has length $aP_C+2\pi x$, and the two fixed quarter profiles and the graph insertions contribute fixed terms. With $\sigma=dt$ the quadratic coefficient is $2S_C-2P_C<0$, by the divergence formula $2S_C\le 1.005 P_C$. The indicated auxiliary filling cannot have a common metric under any registration. A different filling must in particular compensate for this area change and match the four pairs of curved boundary traces. The construction proves the exact common metric on the two polar disks and their four connections, along with the global geometric bounds for the auxiliary spheres.
