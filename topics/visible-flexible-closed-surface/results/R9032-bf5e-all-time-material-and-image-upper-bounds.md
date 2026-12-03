# R9032. The two delivered bf5e families have material displacement below 17.126% of the diameter

**Proved.** For either the marked sphere of [held-10 R298](../../visible-flex-held-10pct/results/R298-the-complete-bf5e-marked-closed-family.md) or the distinct marked sphere of [held-10 R300](../../visible-flex-held-10pct/results/R300-the-fixed-height-lower-curvature-marker-variant.md), with its own initial diameter $D$ and all rigid motions allowed,
$$
 .100603553966637590582565\le \delta_{\rm mat}/D
 <10206060/59594551<.171259,\qquad
 0<\delta_{\rm E}/D<1.363\,10^{-76}.
$$
The lower bounds are the published ones. The new material upper bound excludes the $20\%$ target on these two specified families. The estimates below also apply if the angle ranges over the entire circle.

## Regional bounds and a cap-length estimate

Write $Y(s,u)$ for the unmarked northern hemisphere, where $u$ is the physical material angle and, on meridional intervals, $s$ is intrinsic radial arclength for the prescribed metric $g$. Write $R_\alpha$ for a spatial axial rotation. Define
$$
 A(s)=\operatorname{diam}_{u\in S^1}\{R_{-u}Y(s,u)\}.
$$
The fixed signed bump at a material label cancels in any displacement between times. After applying $R_{-u}$ to a difference of the two unmarked positions at this label, one gets the difference of two points in the above ring. Thus the identity registration gives displacement at most $A(s)$ for every time and material angle. Reflection gives the same conclusion on the southern half.

Use the existing [eleven-ring certificate](../../visible-flex-new-mechanism/notes/bf5e-all-material-labels-and-all-phases-are-strictly-below-thirty-percent.md) and its [continuous regional estimates](../../visible-flex-new-mechanism/results/the-neighbor-bf5e-all-phase-material-upper-bound-reduces-to-eleven-saved-shoulder-rings.md). The whole original shoulder has $A<.510303$, its exit has $A<.063802$, and the complete connection from that exit to the cap rim has prescribed radial arclength $<.324$. At the cap rim $R$ one has $A_R<.141$. The horizontal norm on the entire cap is $<.297$. The cited numerical integration used run 47104680086, job 144247202028; this proof reuses the resulting bounds without treating it as a new run.

On the unmarked cap $Y\cdot n>1.18239$ and $|Y|<1.278$ after its actual placement, by R298 §5. Write $Y=(Y_h,Y_z)$ and $n=(n_h,n_z)$. Since $Y\cdot n\le |Y_h|+|Y|\,|n_z|$, throughout this cap
$$
 |n_z|>(1.18239-.297)/1.278>.692 .
$$
[Held-10 R293 §5](../../visible-flex-held-10pct/results/R293-the-complete-bf5e-cap-below-the-original-tolerance.md) gives a single regular graph over the planar domain bounded by its projected rim. The pole projects to $0$ by its Cartesian flat-disk formula. Let $q$ be a closest point to $0$ on the planar boundary. The segment from $0$ to $q$, except for the last point, is in the domain, since the open ball of radius $|q|$ about $0$ is in that domain. The length of the segment is $|q|<.297$. Orthogonal projection from a tangent plane onto the horizontal plane has least singular value $|n_z|$. The segment therefore lifts to a path from pole to rim of induced-metric length $<.297/.692$.

In the original physical-angle coordinates, the cap metric is $g=(1+w(r)^2)\,dr^2+r^2du^2$; see [held-10 R227](../../visible-flex-held-10pct/results/R227-a-fixed-rotational-open-core-cannot-extend-the-normalized-keep-collar.md) and the original radial profile of [held-10 R209](../../visible-flex-held-10pct/results/R209-original-metric-rotational-polar-core.md). This is the unmarked metric. Put $s(r)=\int_0^r\sqrt{1+w(\rho)^2}\,d\rho$. Every pole-to-rim path has $g$-length at least $s(R)$, by total variation of this scalar along the path. This remains valid for a path through the pole by continuity. With $\epsilon=10^{-11}$, R298 gives $(1-\epsilon)g\le I(Y)\le(1+\epsilon)g$. Consequently
$$
 s(R)< \frac{.297}{.692\sqrt{1-\epsilon}}<.430 .
$$

The upper metric bound gives $|Y_s|<L=1+\epsilon$. The ring diameter varies by at most $2L$ times radial arclength by comparing two points at the same two material angles. On an interval of length $d$, adding the inequalities from both ends and dividing by two gives
$$
 A(s)\le (A_{\rm left}+A_{\rm right})/2+Ld .
$$
The pole has $A=0$ because its horizontal position vanishes. Thus the whole cap has $A<.141/2+.430 L<.501$ and the connection has $A<(.141+.063802)/2+.324 L<.427$. Combining both hemispheres and the shoulder gives a common absolute displacement $<.510303$. The true diameter lower bound $D>2.97972755$ from [held-10 R299](../../visible-flex-held-10pct/results/R299-exact-reach-and-normalized-displacement-range.md) and R300 proves the stated ratio.

## Strong image changes require a macroscopic transported disk in this quartic family

Write $h$ for the largest marker height. Undo the actual axial rotation $R_\alpha$ in comparing images. Outside the true flat disks their images coincide. On a common northern flat disk both variable and reference heights lie in $[Z,Z+h]$; on the common southern disk both lie in $[-Z-h,-Z]$. Indeed the signed bumps have disjoint supports within each time and all are nonnegative before the choice of hemisphere sign. Rotations about the polar axis preserve each common disk. Match equal horizontal positions there in both directions to obtain $d_H\le h$, for this one registration and every angle. With the common $h=3326397/(8192000000\,10^{72})$ this gives the sharpened image upper bound above. Positivity follows independently from the four distinct curvature peaks and noncircular equator in R298/R300.

Moreover, for any construction with the same flat transported disks, signs, disjoint quartic bumps $h_j(1-\rho^2/r_j^2)_+^4$ and congruent unmarked images under the axial action, the center principal curvatures have magnitude $8h_j/r_j^2$. For reach at least $.1D$, the curvature bound implies $h_j\le(10/D)r_j^2/8$. If the image displacement is at least $.05D$, the previous comparison forces some $h_j\ge .05D$, hence some $r_j\ge D/5$. Refining the existing co-rotating marked geometry cannot achieve this. This last implication is a restriction on those particular marker graphs.

The rational comparisons are reproducible with [bf5e_bounds.py](../Astra-visible-flex-673a6cf2-20261204/cauchy/bf5e_bounds.py). No new field or mesh enters these upper bounds.


## Scope of this continuation

Astra-visible-flex-673a6cf2-20261204, 2026-12-04. This is a bound on the two named finite numerical families, not an obstruction to the topic or a proof of their infinite-dimensional exact convergence. The fixed-deep-patch question is kept open in this session. No earlier numerical computation is represented as a new run.
