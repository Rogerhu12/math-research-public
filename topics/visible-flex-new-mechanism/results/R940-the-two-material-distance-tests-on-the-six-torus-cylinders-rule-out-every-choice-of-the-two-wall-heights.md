# Two distance tests on the six torus cylinders for all choices of their wall heights

**Proved.** Keep the [two waist and four meridian cylinders](R940-two-waist-and-four-complete-meridian-cylinders-have-one-exact-metric-and-all-rolling-ball-tests-through-a-large-torus-opening.md), including their arclength labels. Allow the two heights to change throughout the family subject to the same rectangular returns, namely $2H_x+a_t$ and $2H_y+b_t$ constant, and each height above $.11$. No smooth closed completion keeping this data, initial diameter $D_0\le9.966$ and reach at least $.1D_0$ has a common metric with relative error at most $.002$. The test allows arbitrary interiors of the eight disks, even if their topology or registration is changed. In particular the reach tests for the hard pieces by themselves left a genuine metric obstruction.

## Intrinsic comparison of two physical chords

Write $r=.987$. At time zero the opposite outer $y$ marks imply $D_0\ge2(3.9358+1.003)>9.87$, so $r$ is an available closed-surface rolling radius. On either completed surface, if a chord has length $d<2r$, its intrinsic distance satisfies
$$
 \ell\le 2r\arcsin(d/(2r)).
$$
Indeed, project the chord continuously onto the surface by nearest point. Every point of the chord is at distance at most $d/2$ from the surface. Its projection remains within distance $d$ of the initial foot by the triangle inequality using the nearer endpoint. If the intrinsic distance along this projected path ever reached $\pi r$, a minimizing geodesic of that length would have chord at least $2r$. More generally a unit-speed geodesic of length $l\le\pi r$ has chord at least $2r\sin(l/(2r))$, by integrating the scalar product of its tangent with its middle tangent, since its curvature is at most $1/r$. This gives the claim.

A useful lower bound uses one endpoint normal $N$. Let $\alpha$ be the angle of the chord direction with the tangent plane, so $\sin\alpha$ is the absolute normal chord component divided by $d$. If $d\ge r\alpha$, every shortest geodesic has length at least
$$
 d+r(\alpha-\sin\alpha). \tag{1}
$$
Along the first $r\alpha$ of the geodesic the angle of its tangent with the chord is at least $\alpha-s/r$ at arclength $s$. Integrate the resulting loss in projection onto the chord. One can replace $\alpha$ by any smaller nonnegative angle as long as the corresponding initial length is available. These inequalities hold for the actual whole surface; no shortest path is assumed to remain in a prescribed strip.

If a common tensor has relative error at most $.002$, intrinsic distances between the same labels at times zero and one can differ by a factor of at most
$\sqrt{1.002/.998}<1.00201$.

## Height variables and the rounded corners

Let $h=H_x(1)$, $k=H_y(0)$, $s=1.003$. We have
$$
 H_x(0)>h+1.507,\qquad H_y(1)>k+.9209 .
$$
Also $k<.593$. At the initial outer $y$ upper corner the core has a point within $\sqrt2\,10^{-4}$ of $(b_0,k)$ with normal parallel to that vector, by continuity of the normal through the whole quadrant. After the $s$ offset this gives, with its opposite lower corner,
$$
 \sqrt{b_0^2+k^2}\le 4.983-s+\sqrt2\,10^{-4}.
$$
Use $b_0>3.9358$. For the following marks, every rounded core corner lies within the coordinate square of side $\eta\le10^{-4}$ at the corresponding rectangular corner. Its monotone length is at most $2\eta$. Up to a given normal turning angle $\phi\in(0,\pi/2)$, the offset has arclength $H+s\phi+e$ from the waist, $|e|\le\eta$, because the initial straight part has length $H-\eta$ and the offset adds $s\phi$. Its vertical coordinate is in $[H+s\sin\phi-\eta,H+s\sin\phi]$. Measured outward from the inner waist, the increase in radial coordinate is in $[s(1-\cos\phi),s(1-\cos\phi)+\eta]$. Inward from the outer waist the decrease has the same bounds.

## The outer corner requires $h>.65$

Select the following **material** pair by their terminal positions. The first mark lies on the outer waist collar at $z=.099$ at planar outward normal angle $\theta=1.14$ measured from the positive $x$ axis. The other lies on the upper outer corner of the positive $x$ strip at transverse coordinate $y=.0118$ and normal angle $\phi=1.56$ measured up from the outward horizontal.

The angular mollifier throughout the support computation at $\theta$ sees only $5.07\cos u$ before convolution, since $\theta+10^{-4}<\arccos(2.077/5.07)$. After adding the $.001$ disk, the two planar coordinates at this normal are $5.07\int\cos v\,\omega(v)\,dv+.001\cos\theta$ and $.001\sin\theta$. Each exceeds the smoothing scale for the coordinate extension. Thus after the straight additions and the $s$ offset, the true point has coordinates
$$
 (a_1+s-1.004(1-\cos\theta),\ l_1+\gamma+1.004\sin\theta,\ .099).
$$
At its waist the arclength from the positive $x$ mark is at least $s\theta+.0149$ because of the straight part. It is below $1.17$ by adding $s\theta$ to the sum of absolute horizontal and vertical changes on the unoffset planar outline. The same label at the initial time lies on the almost straight side. In detail, at normal angle $.0002$ all angles used in angular averaging of the first support come from the single upper clipped vertex. Its mollified $y$ coordinate already exceeds $3$, and the two coordinate additions preserve the normal there. Before reaching this angle, the derivative of vertical planar displacement with respect to arclength is at least $\cos(.0002)$. The initial $y$ coordinate of our first point therefore exceeds $(s\theta+.0149)\cos(.0002)$.

The second mark has arclength at most $h+1.56s+.0001$ from the outer waist. At time zero it lies on the straight rise or in the first $.059$ of the rounded offset. Since the tangent starts vertical and the turn rate is at most $1/s$, its loss of height against the arclength is at most $.059^3/(6s^2)$. From the coordinate bounds, the initial and terminal chord lengths obey
$$
 d_0\ge \sqrt{1.146^2+(h+1.4653)^2},\qquad
 d_1\le \sqrt{.409^2+.916^2+(h+.904)^2}.
$$
For example, the horizontal $x$ difference at time one is bounded by $|s(1-\cos1.56)-1.004(1-\cos1.14)|+.0001$, and the $y$ difference by $.0151+1.004\sin1.14-.0118$.

For $.11<h\le.65$ the upper chord bound $D(h)$ is below $2r$. The derivative of $2r\arcsin(D(h)/(2r))$ is at least $(h+.904)/r>1$, because $D\sqrt{1-D^2/(4r^2)}\le r$. The initial lower bound has derivative below one. At $h=.65$ the initial bound exceeds $2.405$ and the terminal intrinsic upper bound is below $2.397$. Thus the distance ratio exceeds $2.405/2.397$ throughout, contradicting the required metric window. This forces $h>.65$.

## Two inner meridians then violate the distance window

We now have $h-k>.057$. Take the positive $x$ inner strip at transverse $y=.0119$ and at arclength $k+.405$ up from its waist. Take the positive $y$ inner strip at transverse $x=.0119$, at the label whose initial inner corner normal has turned upward through one radian. Write $d_* = c-s-.0119$, so $1.0111<d_*<1.0112$. At time zero the $x$ strip is straight at the specified label, with normal $-e_x$. The two horizontal separations are $d_*$ and a number in $[d_*+s(1-\cos1),d_*+s(1-\cos1)+.0001]$. The vertical separation is in $[s\sin1-.405-.0001,s\sin1-.405]$. Thus
$$
 1.838<d_0<1.841,\qquad |N\cdot\widehat{\mathrm{chord}}|>1.011/1.841>\sin(.58).
$$
By (1) the initial intrinsic distance exceeds $1.838+.987(.58-\sin .58)>1.869$.

At time one the two strips' attained inner turns are at most $.3481/s$ and $.0823/s$ respectively, by the arclengths and the bounds on the two heights. The first planar separation is therefore at most $1.0718$ and the second at most $1.0148$ using $1-\cos u\le u^2/2$. The larger arclength is at most $k+1.0031$. The shorter arc can lose at most $.3481^3/(6s^2)$ in height, including its rounded start by the same turn-rate bound. The larger arc stays higher, so the vertical difference is at most $.6055$. Consequently
$$
 d_1\le\sqrt{1.0718^2+1.0148^2+.6055^2}<1.596,\qquad
 \ell_1<1.860 .
$$
The last step uses $1.596<1.974\sin(1.860/1.974)$. All decimal trigonometric comparisons above can be obtained from the alternating Taylor bounds through degrees 12 and 13. Again the required ratio fails. This excludes **all** the indicated height changes.

The two obstructions have different physical sources. The outer one uses the joint sharp turn in the two orthogonal directions near the terminal tip. The second uses two distinct inner rises with changing turn stations. A replacement must release some of these profiles or change the marked length data. Keeping all six cylinders and simply attempting more general fillings cannot suffice.
