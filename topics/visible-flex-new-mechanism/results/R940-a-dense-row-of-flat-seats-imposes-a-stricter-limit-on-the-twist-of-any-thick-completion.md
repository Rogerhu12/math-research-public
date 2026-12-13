# A dense row of flat seats imposes a stricter limit on the twist of any thick completion

**Proved.** The [high-rate joint](R940-a-longitudinal-twist-between-two-flat-seats-has-sharp-unit-curvature-cost.md) allows nearly unit turning speed at unit thickness. If a thick surface without boundary is to close around the joint, much less speed is available. Fix an axial interval and let a common row of marked stations get dense on its center line. In each of two poses let their positions converge uniformly to the same axial positions $(0,y)$ in suitable frames and their normal lines converge uniformly to prescribed smooth transverse normal lines. If the two limiting signed angular rates are $\omega_0,\omega_1$, then a sequence of closed $C^2$ embeddings with reach at least $r>0$ and metric errors tending to zero requires
$$
                  |\omega_1(y)^2-\omega_0(y)^2|\le\frac1{3r^2}              \tag{1}
$$
at every interior station. The metric and even the surface can change with the sequence index. In particular from a stationary normal line the limiting rate is at most $1/(\sqrt3\,r)$. The argument only uses the prescribed row and its local surroundings. No smooth limiting registration is needed.

For a finite version we prove that the two rows at $q=0,-\pi/4$ of the [eccentric waist](R940-the-two-eccentric-caps-are-joined-by-a-single-exact-saddle-strip-at-high-twist-rate.md) with sufficiently many stations rule out **two ppm** under any geometric change of the complementary disk. In fact it suffices to retain positions and normals at the stations in the central half-unit of the waist, provided both surfaces have reach at least $.99$. Neither the narrow exact connecting strip nor its outside registration enters the lower bound.

## 1. Short distances and a line of reference feet

Use the following consequence of reach. For two points of chord $d<2r$ their intrinsic distance $d_i$ obeys
$$
               d^2\le d_i^2\le \frac{d^2}{1-d^2/(4r^2)} .                  \tag{2}
$$
Indeed each point of the chord is within distance $d/2<r$ of the surface. Write such a point as $P+sN$ at its foot with $s\ge0$. Both endpoints are outside the open radius $r$ ball centered at $P+rN$. Taking the convex combination of the two squared distance inequalities with the chord weights gives $(r-s)^2+d^2/4\ge r^2$. Projecting the chord to the surface thus gives (2) by the [projection estimate](R940-a-four-point-test-on-the-twisted-face-rules-out-one-hundred-ppm-even-without-fixing-the-marks.md). Also the normal component of a chord at an endpoint is at most $d^2/(2r)$ in absolute value.

For clarity, the row assumption in (1) uses the same finite lists of $y$ labels in both poses, with mesh tending to zero, and position and normal-line errors $o(1)$ on each compact inner subinterval. Write $N_i(y)$ for a smooth unit representative in the transverse plane and $E_i(y)$ for its oriented perpendicular, with $E_i'=\omega_i N_i$. It suffices that these fields are $C^2$. For a small transverse offset $x>0$ choose a source point
$$
              P(x,y)=(xE_0(y)+z(x,y)N_0(y),y)
$$
on the source surface. We describe the graph and its estimates below. Throughout the asymptotic proof first let the sequence index tend to infinity for fixed $x$, then send $x$ to zero. Terms $o(1)$ in the first limit will be suppressed where indicated.

Assume $|z|=O(x^2)$ up to the vanishing sequence errors. The chord squares to the source axial points at $y$ and $y+x$ are $x^2+O(x^4)$ and $2x^2+O(x^4)$, respectively. Use the nearest stations to those labels. By (2) and the vanishing metric errors, the same expansions hold for the two target chord squares, up to $o(1)$. Denote the target of $P$ by $(\xi,Y)$. Subtracting the squares gives
$$
        Y-y=O(x^3)+o(1),\qquad
        \xi=\pm xE_1(y)+O(x^2)+o(1).                                     \tag{3}
$$
The second estimate follows from the normal component bound at the first reference station and the first chord square. It requires no identification of the tangent planes by a limiting isometry. The sign need not be prescribed.

## 2. A longitudinal energy bound on the source

On a compact inner interval the graph just used exists for all sufficiently small fixed $x$ and sufficiently large sequence indices. Here are details of the local uniformity. About each station a graph over its tangent plane on a disk of radius $d\ll r$ is obtained by lifting straight projected radii. As long as the slope is at most $1/2$ the lifted lengths are at most $2d$ and the normal changes in angle by at most $2d/r$. This continues the graphs to that radius by the implicit function theorem and compactness. Two such low-slope lifts of a point in one projection neighborhood, at mutual distance $o(r)$ on the scale of small $d$, cannot be distinct. A chord parallel to the graph direction would violate the normal component bound. The same argument works for nearby projection directions, in particular the direction $N_0(y)$ at the station closest to $y$. The foot displaced from the ideal station by the small data and mesh errors is included by using a slightly larger graph disk. The resulting points agree on overlaps by the same normal inequality. This gives a $C^2$ graph in the indicated coordinates. Its actual unit normal, choosing local sign, differs from $N_0(y)$ by $O(x)+o(1)$ by the lift estimate.

The normal inequalities at the nearby stations give
$$
        |z|\le x^2/(2r)+O(x^4)+o(1).
$$
The first derivative $z_y=O(x)+o(1)$ follows by projecting $P_y$ on the actual normal. Moreover $P_{yy}$ has transverse part $z_{yy}N_0+O(x)+o(1)$, since the moving frame has two bounded derivatives. The normal curvature bound and $|P_y|^2=1+O(x^2)+o(1)$ therefore give
$$
                           |z_{yy}|\le1/r+O(x)+o(1).
$$
Write $U,M$ for these bounds on $|z|,|z_{yy}|$, choosing $M$ tending to $1/r$. On a fixed interior interval $I$ of length $l$ denote averages in $y$ by angle brackets. With $B=\langle z_y^2\rangle$ integration by parts gives
$$
              B\le M\langle |z|\rangle+O(x^3/l)+o(1).
$$
For the second bound at a given point take a step of length $|z_y|/M$ in the direction which increases the signed value of $z$ in absolute value to first order. There is room on the slightly larger interval for this $O(x)+o(1)$ step. Taylor's bound gives $|z|+z_y^2/(2M)\le U$. Thus
$$
                   3B\le 2MU+O(x^3/l)+o(1)
                      \le x^2/r^2+O_l(x^3)+o(1).                        \tag{4}
$$
The speed squared of $P$ is $1+(x\omega_0+z_y)^2+\omega_0^2 z^2$. The cross term averages to $O_l(x^3)+o(1)$ by integration by parts. Cauchy–Schwarz now bounds the squared source path length by
$$
              l^2\big(1+x^2(\langle\omega_0^2\rangle+1/(3r^2))
                              +O_l(x^3)+o(1)\big).
$$

On a sufficiently short fixed $I=[u,v]$, the directions $E_1(u),E_1(v)$ make an acute or zero angle. For any signs in (3) their signed difference in norm is therefore at least their ordinary difference in norm. The squared target endpoint chord is at least
$$
                l^2+x^2|E_1(u)-E_1(v)|^2-O_l(x^3)-o(1).
$$
Comparing the two inequalities, first in the sequence limit and then as $x$ goes to zero, gives
$$
         \frac{|E_1(u)-E_1(v)|^2}{l^2}
                          \le\langle\omega_0^2\rangle+\frac1{3r^2}.
$$
Shrinking $I$ and then also using the reverse comparison proves (1). The graph argument only needs surface charts larger than the steps used. This explains why it is consistent with the arbitrarily fast narrow strips at rates strictly below the curvature bound.

## 3. A finite two-ppm test

Here are sufficient data independent of the asymptotic argument. Suppose both closed surfaces have reach at least $.99$. On $[-.25,.25]$ take corresponding exact stations $(0,y_j)$ at most $10^{-5}$ from every axial coordinate. In the source their normal lines are all $e_z$. In the target their normal lines are transverse, sampled at those stations from a constant-rate rotation with absolute speed between $.81$ and $.84$. Suppose a common metric realizes relative error at most $.000002$ at both poses. The squared intrinsic distances change in either direction by factors at most $1.0000041$.

Take $x=.012$ and two stations $u,v$ in $[-.20,-.19]$ and $[.19,.20]$ respectively, and put $l=v-u$. On the source for $|y|\le .23$ take the graph $(x,y,z(y))$ in Section 2. For explicit constants lift projected disks of radius $.03$ about nearby stations. Until slope $.04$, the lifted lengths are at most $.03\sqrt{1+.04^2}$ and the angle change at most that divided by $.99$, smaller than $\arctan(.04)$. The disks therefore suffice and agree on overlaps. The norm of the graph Hessian is at most $(1+.04^2)^{3/2}/.99<1.02$. The tangent ball inequality, or direct evaluation of the sphere over the projected disk, gives
$$
 |z|\le .99-\sqrt{.99^2-x^2-10^{-10}}<.506 x^2,\quad
          |z'|\le1.02\sqrt{x^2+10^{-10}}<1.03x .
$$
There is room for the step in (4) on $[u,v]$. With $U=.506x^2$ the argument there gives
$$
       3\langle(z')^2\rangle\le 2(1.02)U+4U(1.03)x/l<3(.37)x^2 .
$$
The squared target endpoint chord is at most the transported squared length, hence at most
$$
                      1.0000041\,l^2(1+.37x^2)<l^2(1+.40x^2).              \tag{5}
$$

For each endpoint $y_j=u,v$ use the station there and a second station at spacing $s$ with $|s-x|\le10^{-5}$ toward the interior. Put $d_0^2=x^2$ and $d_1^2=x^2+s^2$. The two target chord squares from the transported endpoint to these stations differ from $d_0^2,d_1^2$ by at most $.60 x^4,1.45 x^4$, respectively. For verification, with $i=0,1$, the upper and lower bounds are
$$
 \frac{1.0000041(d_i^2+U^2)}{1-(d_i^2+U^2)/(4\cdot .99^2)},\qquad
          \frac{d_i^2}{1.0000041+d_i^2/(4\cdot .99^2)} .
$$
They follow directly from (2) and inversion of the same increasing function. Subtracting the estimates gives axial error at most $2.05 x^4/(2s)<1.05 x^3$. The transverse normal component is bounded by $(x^2+.60x^4)/1.98<.51 x^2$. The absolute transverse tangent component is between
$$
   x\sqrt{1-(.60+.51^2)x^2-1.05^2x^4}
                 \quad\text{and}\quad x\sqrt{1+.60x^2},
$$
hence within $.01x^2$ of $x$. Thus the transverse vector is within $.52x^2$ of one of the two signed ideal vectors at each endpoint. The transverse separation is at least
$$
                2x\sin(.81 l/2)-1.04x^2>.77xl .
$$
Its square plus the squared axial separation gives the lower bound
$$
                 (l-2.10 x^3)^2+(.77xl)^2>l^2(1+.46x^2),
$$
contradicting (5).

## 4. Application to the joined eccentric caps

Choose the flat collar and smoothing in Section 1 of the [spine calculation](R940-two-broad-rotating-caps-connected-by-an-eccentric-tube-tangent-to-the-entire-twist-axis.md) sufficiently small. Before scaling, the profile has its constant value $.645$ throughout $|y|\le.25$ and its total half-angle is less than $.800$. For the latter, the opposite sums on the same 500 intervals give $d>1.4344$ and angle during increase less than $.5672$, so the unsmoothed half-angle is below $.799$. Both the plateau and the $.800$ upper bound persist. At $q=-\pi/4$ the absolute scale factor is greater than $.98$, since multiplying the profile by $.98$ multiplies its angle integral by at most $.98$. Thus the absolute angular rate is greater than
$$
             \frac{.98\cdot .645}{1.005\sqrt{1-(.98\cdot .645)^2}}>.81
$$
throughout that interval, and is below $.84$. At $q=0$ it vanishes.

The affine seats of the joined eccentric strip have precisely these positions and normal lines on the axis. The mesh condition holds for all sufficiently large **finite** $N$. Retaining the two end disks at the initial pose also forces initial diameter above $9.9$ by their opposite diameter feet, so the required one-tenth tube implies the $.99$ hypothesis. Consequently the full common-metric problem cannot be solved by changing the complementary image alone in this construction. This conclusion is independent of the earlier comparison of areas.
