# A rounded elliptical U without an active straight tail

**Proved.** A different initial geometry avoids the [flat-face and short transverse bridge obstruction](R940-flat-face-propagation-and-the-cost-of-cutting-both-rulings-on-a-variable-height-inward-arm.md). The entire high-curvature bend travels through a lower **positive** curvature. The section above the vertical walls is a rounded ellipse. The smooth closed spheres have
$$
           D_0<9.94,\qquad \inf_q\operatorname{reach}>1,\qquad
           \delta_{\rm mat}>3.019,\qquad \delta_{\rm E}>1.29.
$$
Area form, volume and integrated mean curvature are constant. The full vertical walls, two end caps and a central collar have one common metric. In the initial input there is strictly negative curvature immediately past the inner wall and positive curvature immediately past the outer wall at every active station, until the horizontal tangent. The initial meridians between the two equatorial strips have fixed, appreciably greater length than a unit semicircle.

Here we solve one additional continuous boundary problem on this object. For every initial active station and every clock, take the two actual marks at height $.095$ on opposite faces of the same initial section. There is a **smooth framed curve** with their new positions and both full forward frames, the exact initial transverse length, and a true surface strip containing the curve as a geodesic with ordinary normal radius greater than one. Its ends agree on open sets with the actual walls. These are separate witnesses for each station and clock, depending smoothly on the parameters. They do not yet give simultaneous strips in the physical carrier or a common metric away from the centerline. The roof disks of the closed carriers still have metric error.

## Axis and section

Use the right half of a symmetric U in the $xz$ plane, with $W$ the height direction. Reflect the axis in $x=0$ for the left half. Choose
$$
 B=2.16,\quad F=1.50,\quad k=.10,\quad L=3.55,\qquad P=.45,\quad E=.20.
$$
At clock $q\in[0,1]$, starting from the origin with tangent $(1,0)$ in the plane, use the following successive pairs of length and curvature, in that order,
$$
     (P,0),\quad (qL,k),\quad (BF,1/B),\quad ((1-q)L,k),\quad(E,0).
$$
The half length $S=7.44$ and angle $T=F+kL=1.855$ are fixed. Write $C_q(s)$ for the axis, $\theta_q(s)$ for its tangent angle and $n_\theta=(\sin\theta,-\cos\theta)$ for the outward planar normal. One can use independent clocks. The displacement claim uses both clocks zero initially and both one finally.

The section is the Minkowski sum of the vertical segment of half length $.10$, the ellipse of horizontal and vertical semiaxes $a=.12$ and $c=1.99$, and the disk of radius $b_0=1.01$. In particular the half width $b=1.13$. Place the centered profile in the $n_\theta,W$ plane and revolve its outer half through $\pi$ at each end about the vertical through the end center. This is the boundary of the tube whose horizontal sections are the corresponding planar neighborhoods of the axis. Only the short terminal and central germs are straight for all clocks.

The initial endpoint coordinates are
$$
 \begin{aligned}
 X&=P+B\sin T+(1/k-B)(\sin T-\sin F)+E\cos T>2.1724,\\
 Z&=B(1-\cos T)+(1/k-B)(\cos F-\cos T)+E\sin T<5.711.
 \end{aligned}
$$
The endpoint moves to the right by
$$
              (1/k-B)(\sin(kL)+\sin F-\sin T)>3.0199 .
$$
In fact $x$ at each fixed station is nondecreasing since the tangent angle decreases weakly with the clock.

For an initial diameter bound the early parts lie in the convex hull of the two disks with centers $(\pm P,B)$ and radius $B$. Their diameter is at most $2(P+B)=5.22$. On each later tail the absolute first coordinate is below $2.63$ and the second is between $2.00$ and $5.711$. Thus two such points have distance below $6.45$. For the right tail against either disk the farther center is $(-P,B)$. The squared distance from that center along the lower-curvature arc has derivative in station
$$
 2[(2P+(B-1/k)\sin F)\cos\theta +(1/k-B)\cos F\sin\theta].
$$
This starts positive and stays positive up to $T$, as seen first up to $\pi/2$ by differentiating and then by signs. On the final straight the maximum is at an endpoint, with the tip farther by substitution. Hence the entire axis diameter is below
$$
                 B+\sqrt{(P+X)^2+(Z-B)^2}+.00001<6.575 .
$$
The section is contained in the vertical segment of half height $H=.10+c-a=1.97$ plus the disk of radius $b$. Indeed in a unit direction with absolute vertical component $v$, the ellipse support is at most $a+(c-a)v$ by squaring. Therefore
$$
                    D_0\le\sqrt{6.575^2+4H^2}+2b+o(1)<9.94 .
$$
Two opposite marks in the terminal sections have horizontal separation increasing by more than $6.039$ in the limit. This proves the material lower bound under arbitrary rigid motions and reflections. At the final clock the outer points have separation greater than $2(2.1724+3.0199+b\sin T)>12.55$ in the limit, giving the unmarked bound by comparison of diameters.

## Normal margins and smoothing

The planar axis has a normal radius through $2.135$, including the terminal cones. For completeness, on one half use the argument of the [open inward arm](R940-a-rotating-rigid-saddle-on-both-roofs-of-an-inward-turning-U.md) with radius bound $B$ and angle range $T<\pi$. A chord turning through $\gamma$ is the radius-$B$ circular chord plus a nonnegative combination of tangents at intermediate angles. The arc displacement minus $B$ times the starting inward normal has length $B$ and nonnegative scalar product with each such tangent. This gives the inward ball bound, and the outward one follows by convexity on the half. The same calculation works backwards. At a terminal point if the arriving chord has negative forward component the turn exceeds $\pi/2$ and cancellation of the forward circular component forces the absolute normal displacement to be at least $B(1-1/\cos\gamma)\ge 2B$. Otherwise allowing an outward forward component only improves the terminal normal bound. Before $\pi/2$ the horizontal coordinate on the right arm is at least $P+B\sin\theta$ after the initial straight. Beyond $\pi/2$ it is at least $X$. Thus the offsets through $2.135$ stay on the appropriate half, including the terminal cones. The common central straight joins across the mirror.

The profile has planar normal radius at least $b_0$ as a convex parallel curve. All offsets of the surface by signed distances $z$ through $|z|\le1.004$ are obtained from the offsets of this profile. Their horizontal radii are bounded by $b+1.004<2.135$. Except on the axis they determine the unique planar nearest axis station and the radial direction, including in the terminal cones. On the axis the only possibilities are the two poles of the offset section at the recovered station. The strict convex rounding gives unique profile normal coordinates, so the spatial normal map is single-valued in the inverse direction as well.

Smooth the axis curvature in station with an even probability kernel of arbitrarily short support. This leaves the total length and turn and the short rigid germs intact. For the section, convolve its periodic curvature in arclength with an even smooth nonnegative kernel, positive in the interior of its support. Integrating the tangent preserves closure by half-period antisymmetry and preserves the two mirrors, after centering. The maximum curvature stays at most $1/b_0$ and the vertical straight parts shorten by arbitrarily little. These convex plane profiles retain normal radius at least $b_0$. The inward parallel at any smaller radius has positive speed with the same monotone tangent angle and is again a convex closed curve. Its outward parallel at the same radius recovers the original. Smooth symmetry at the vertical poles gives smooth revolutions there.

At the two joins of straight cylinders and terminal revolutions use local graph smoothing in the common rigid end frames. The ideal joins are $C^{1,1}$, with curvature magnitude bounded on the two sides by $1/b_0$. On the revolution the circle curvature in the second form is at most $1/b_0$ since the meridian has the interior rolling disk of radius $b_0$. On the bent sides the longitudinal curvature magnitude is at most $1/(B-b-o(1))$. One may take sufficiently small tangent charts, smooth by convolution and use cutoffs on a fixed finite cover. The second derivatives are convex averages of the old ones up to arbitrarily small errors from chart slopes, and derivatives falling on the cutoffs cost arbitrarily little by first-order convergence. In particular the new curvatures stay below $.995$. Away from a small neighborhood of the diagonal, the strict normal bounds persist by compactness. Near the diagonal a shortest arc of length $s$ has initial normal displacement at most $.995s^2/2$ and chord length $s(1-O(s^2))$, uniformly in local graphs. This proves the asserted normal margin on the smooth carriers. The extra join smoothing can be confined within $.005$ of the terminal station.

## Exact portions and the input curvature

For the smoothed profile write $z(v),y(v)$ for its signed horizontal and vertical coordinates at arclength $v$. The side is
$$
               C_q(s)+z(v)n_{\theta_q(s)}+y(v)W .
$$
Writing $\kappa=\theta_q'$ gives metric $(1+z\kappa)^2ds^2+dv^2$. In the material label $m=s+z(v)\theta_q(s)$ it becomes
$$
               (dm-z'(v)\theta_q(s)\,dv)^2+dv^2 .
$$
The range of $m$ at each $v$ is fixed and the area form is exact. This registration is rigid in the terminal and central germs and isometric on the full remaining vertical walls, including $|y|\le.095$. The volume and integrated mean curvature separate into terms proportional to the fixed axis length and total turn. Indeed the filled section has the volume factor $1+z\kappa$, the transverse curvature depends only on $v$, and the longitudinal curvature times the area factor is proportional to $\kappa$ at fixed $v$. The rounded terminal changes are all rigid.

At every station where curvature can change, the smoothed axis curvature is positive at all clocks, because the unsmoothed positive interval is the same for all of them. Immediately off the straight vertical profile portions the section curvature is positive. The product with the longitudinal curvature therefore has opposite strict signs on the two sides through to the horizontal tangent. This effect is finite in the limit. For example on the profile sector where the normal turns from angle $\pi/6$ to $\pi/3$ above horizontal, the limiting curvature radius of the profile is
$$
            b_0+\frac{a^2c^2}{(a^2\cos^2\theta+c^2\sin^2\theta)^{3/2}}
                    <1.068.
$$
The absolute longitudinal curvature is at least $.10\cdot .5/(1+b/B)$ for $P+.01\le s\le S-E-.01$. Hence the absolute Gaussian curvature there is above $.030$ even for sufficiently small smoothings.

## Continuous prices for the two end frames

Start at any station $.02\le s\le S-.02$ in the initial arm. Use both vertical marks at height $.095$, one on each side. The original transverse meridian from one to the other is geodesic, since its unit tangent differentiates in the normal direction. Its length $l$ in the limit is the sum of $\pi b_0$, half the ellipse perimeter and $.010$. This is above $7.16$ by the vertical variation of the ellipse, so $l>7.15$ on the smooth carriers.

For the ideal axis let $A_q,O_q$ denote the current inner and outer points with these labels. They are obtained by measuring lengths $s-b\theta_0(s)$ and $s+b\theta_0(s)$ along the respective parallels. Write $\theta_i,\theta_o$ for their present tangent angles, $D=O_q-A_q$ and $d=|D|$. Then on the entire parameter rectangle
$$
              2.24<d<3.44,\qquad
      \angle(D,n_{\theta_j})<1.23\quad(j=i,o).                     \tag{1}
$$

For reproducibility, run the [frame calculation](../scripts/r940_price_all_rolling_cross_section_frames_after_swapping_two_positive_axis_curvatures.js) with no arguments. It includes all $1025^2$ grid points on the full station and clock ranges. A V8 run gave

```
{"count":1050625,"low1e5":510759,"high1e5":1167613,"orientation1e5":2789}
```

SHA-256 with one LF is `46934d366ef5c61e189acf8b1611c9224dd4c584a0fce9bf5fe73460f1d6f57d`. The last three fields are the lower and upper squared-distance bounds and the smaller of the two positivity tests for the normal dot product and its square minus $.35^2d^2$, in units of $10^{-5}$. In particular on the grid $2.259<d<3.418$ and both directional cosines exceed $.35$.

Here are error allowances. Sine and cosine are evaluated by Taylor polynomials through degrees 25 and 24 at arguments through 2. Their truncation errors are below $10^{-15}$. The absolute series sum is below 8, and the angle evaluation uses only five clipped steps with divisors at least $1-b/B>.47$. For instance the residual unspent offset arclength at each step is the positive part of the previous budget minus the offset span, up to binary64 errors below $10^{-13}$ per step. Thus angle errors are below $10^{-11}$ and each term in a coordinate sum, including division by a nonzero curvature at least $.10$, has error below $10^{-9}$. Even $10^{-5}$ on each final squared or signed comparison preserves the stated grid tests. The elementary diameter and displacement calculations above likewise follow by the degree-24 or 25 series on $[0,2]$.

For the mesh losses the derivative of $D$ in $s$ has norm at most two, since the two offset arclength speeds add to two. At fixed station
$$
         |\partial_q\theta_q|\le C=L(1/B-k)<1.29
$$
and this derivative vanishes off the high-curvature arc. At fixed parallel arclength the change of station exactly cancels the angular change of the normal term in the position derivative. Thus the velocity of each mark is bounded by $CBF$ by integration on the axis. The tangent angle at each mark has Lipschitz constants at most $1/(B-b)$ in $s$ and $C/(1-b/B)$ in $q$, by differentiating the arclength label. These bounds are piecewise and integrate across all seams by continuity. Rounding to nearest therefore costs less than $.0114$ in $D$ and $.0049$ in tangent angle. The direction of $D$ costs less than $.0051$ from that vector error, and $\arccos(.35)<1.214$. This proves (1) with strict room, retained after smoothing by uniform convergence of the parallel labels and frames.

## A true geodesic with the prescribed end frames

Work in the vertical plane with horizontal direction $D/d$. Join the marks by two equal ascending and descending vertical legs, two symmetric quarter turns and a horizontal straight. Use a smooth symmetric curvature pulse on each turn of length $a_*=1.59$, integral $\pi/2$, vanishing on short end neighborhoods, with maximum below $.995$. Such pulses are obtained by smoothing a rectangular pulse with a slightly shorter support. Each turn has equal horizontal and vertical travel $j$ by symmetry, with
$$
                        1<j\le a_*/\sqrt2 .
$$
The lower bound follows by integrating in angle and the upper one by the chord. The middle horizontal length $d-2j$ is positive by taking the pulses sufficiently close to constant curvature, since their limiting $j$ is $2a_*/\pi<1.013$. For instance take $j<1.04$. Each vertical leg then has length
$$
                   h_*=(l-2a_*-d+2j)/2>1.265 .
$$
Write $\gamma$ for this arclength curve, with tangent $T_*$. Prescribe its unit conormal $P_*$ to be the horizontal wall tangent at each end. On the two turns and middle straight take the constant horizontal unit vector perpendicular to $D$ selected by those frames. On each vertical leg rotate the conormal between its two horizontal values through the smaller signed angle. This rotation can be smoothly constant in end neighborhoods and have speed below $.99$ because the absolute angle is below $1.23$ by (1) and $h_*>1.265$. All choices can be made smooth in the parameters by scaling fixed pulse shapes. Both $T_*'$ and $P_*'$ are perpendicular to the tangent plane spanned by $T_*,P_*$. Their supports are disjoint.

A local strip starts with $\gamma(t)+zP_*(t)$. In a very short neighborhood of either end let $C_j(z)$ be the actual horizontal parallel of the prescribed vertical wall measured in signed arclength from the mark. Add
$$
                  \chi_j(t)(C_j(z)-C_j(0)-zP_*(t))
$$
where the cutoff equals one near the end and goes to zero before the twist begins, entirely in the vertical straight wall germ. Thus the added term vanishes to first order at $z=0$ and the strip agrees on open ends with both actual walls. On the centerline the second form has only its longitudinal entry on the turns, only its mixed entries where the conormal rotates, and only its transverse entry in the two end transitions. The last entry is bounded by the wall curvature, below $.98$ on sufficiently small smoothings. Hence the principal curvatures are strictly below one in absolute value. The centerline is a geodesic since its acceleration is normal. The lower witnesses follow by reflection.

Finally the planar centerline is contained in a smooth convex stadium of curvature below $.995$, by completing it on the other side of the vertical legs. Thus its planar normals have the strict rolling inequality with radius above one. This follows by taking an inward parallel of radius slightly above one as for the smoothed profile. Projection onto the stadium plane gives the same normal chord inequality for any normal of the strip along the centerline, including on the twisted legs. Distinct centerline points have distinct positions. For fixed smooth choices, compactness and the strict curvature bound give a positive common strip width with ordinary normal radius above one. More explicitly, extend each end a little in its rigid wall, use local graphs and the curvature margin on short pairs, then use the centerline normal inequality with a slightly reduced radius on the remaining compact set of pairs. The same local and distant split gives injectivity.

This solves the endpoint and frame problem with a genuine strip for each pair. Its transverse second form is not yet chosen to keep the whole strip metric fixed across clocks. The strips have also not been checked against other stations of the physical roof. Both issues matter for completing a disk.
