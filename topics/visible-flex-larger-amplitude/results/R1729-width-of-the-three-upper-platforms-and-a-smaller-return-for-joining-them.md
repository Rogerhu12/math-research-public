# R1729. Width of the three upper platforms and a smaller return for joining them

**Proved.** The signed tube in [R1725](R1725-three-moving-upper-disks-on-the-true-polar-arms.md) cannot be turned into a closed-surface reach bound by merely filling its free boundary. Even radius $.118$ is too large on the return branch specified below. This uses the actual requirement of reach at least $.1D_0$ and allows arbitrary genus. We also give a smaller platform with a long tangential approach that avoids this particular test and passes the same open-surface tube check.

## Why the upper pieces must keep their distance

Use lengths scaled temporarily so the reach is at least one. Two points on a closed $C^2$ embedded surface have a common oriented unit normal and a chord of length $2a\le3.98$ perpendicular to it. Their intrinsic distance is less than $6.5$. We spell out the bound for use also when the data approach these conditions.

It suffices to consider $1\le a\le1.99$, since shorter chords give intrinsic distance below $\pi$ by the short-chord inequality of R1713. Put the points on the horizontal axis at $\pm a$ and consider the segment parallel to their common normal of half length one about the midpoint. If the segment meets the surface, either point can reach this intersection in intrinsic length at most
$$
 f(a)=\arctan(a/2)+2\arcsin((\sqrt{a^2+4}-1)/2).
$$
Indeed advance a unit speed geodesic horizontally towards the midpoint with length $\tau=\arctan(a/2)$. It gains at least $\sin\tau$ along the axis, with transverse error at most $1-\cos\tau$, since its ambient curvature is at most one. It cannot overshoot since $\tau<a$. The distance remaining is at most
$$
 \sqrt{(a-\sin\tau)^2+(2-\cos\tau)^2}=\sqrt{a^2+4}-1<2 .
$$
Apply the short-chord inequality to that distance. In particular $2f(2)<6.20$.

If the segment misses the surface, all of it is on one side. Choose the two tangent-ball centres on the opposite side. Their joining line contains one endpoint of the segment, and between each centre and that endpoint there must be an intersection with the surface. Write $y_1,y_2$ for the horizontal distances from the respective centres to such intersections. Both belong to $[1,a]$ by the tangent balls. The preceding argument and a third short chord give total intrinsic length at most
$$
 f(y_1)+f(y_2)+2\arcsin\left(a-\frac{y_1+y_2}{2}\right) .
$$
This is convex in each variable. For $f$, the negative second derivative of the arctangent has magnitude $4y/(y^2+4)^2$, already dominated by $4/(y^2+4)^{3/2}$ from twice the inner function of the arcsine. Thus one need only check the four corners. Using $f(1)<1.80$, $f(2)<3.10$, $2\arcsin(.99)<2.86$ gives a strict bound below $6.5$ in all cases.

The same upper bound holds for sufficiently small perturbations of the marked data with $2a\le3.97$. For example, run the same test with a midpoint segment parallel to the first normal. If it misses, choose the appropriate point on it and take the two line segments from the selected centres to this point. All the lengths, angles and transverse errors in the estimates then change by $o(1)$. Equivalently pass to any limiting configuration of these finitely many points and directions. All chords to which the intrinsic inequality was applied have strict room below two for $a$ near $1.99$. For $a$ tending to one from either side use the same midpoint-segment proof, with the second case allowing limiting $y_1=y_2=1$. For limits strictly below one the first short chord alone suffices.

## Applying the estimate to the moving platforms

In the limiting units of R1725, put $A=2+W$ with $W=\pi/3.45+.001$. Consider three disjoint equal material disks of radius $s>0$ on those returns. The common centre in the initial development of its own arm is $B e^{-i\tau}$, with
$$
 0\le\tau\le.78,\qquad B\le A .
$$
Assume the disks lie in the planar returns throughout the clock, with the indicated material coordinates and frames. For the actual members take fixed disks with these limiting data. The same obstruction applies when decorations leave the boundary and a neighbourhood of it unchanged, and when the centre data are changed by $o(1)$.

First, if a closed surface contains the original arms, then
$$
 .254<\rho=.1D_0\le1/3.45 .
$$
The upper bound uses the actual curvature. For the lower bound take the two horizontal tangent rulings where the bend reaches angle $\pi/2$ in adjacent windows at time zero. On the first take ruling coordinate $-.24$, on the next $+.24$. Both are available since $1+w$ tends to a value between $1.455$ and $1.457$ and $\arctan(.24/1.455)<.167$. Their axial coordinates tend to at least $1+1/3.45$. The inner tangent balls give
$$
 D_0\ge2\rho+\sqrt3(1+1/3.45-\rho)+.24-o(1)
$$
regardless of the choice of interior side. This proves the lower bound with slack.

The common limiting centre in upper-plane coordinates is
$$
 A-B e^{i(\tau-t)} .
$$
At the near phase $t=\tau$ the three disks have centre separation $\sqrt3(A-B)$. Disjoint embeddings require that this be at least $2s$ in the limit. Indeed the real planar patches need not be precisely coplanar. If their limiting interiors overlapped, two independent compact normal cylinders over small interior subdisks would overlap for all sufficiently close members, contrary to positive reach. With decorated interiors one may instead take undecorated boundary points of nearly coincident circles where the two circles intersect. The case of coincident limiting circles also gives such a pair of boundary points. Their common limiting normal gives overlapping open normal neighbourhoods at those interior surface points.

Take on each of two disks the boundary label towards the other centre at the near phase. Their limiting chord then has length
$$
 d=\sqrt3(A-B)-2s
$$
in a common tangent plane with equal normals. This pair has to separate at the farther endpoint of the clock. Indeed the two boundary offsets at the near phase rotate physically by $\tau-t$ under the plane maps in R1725. The later separation at either endpoint has limit
$$
 |\sqrt3 A-(\sqrt3 B+2s)e^{i(\tau-t)}|.
$$
At one endpoint $|\tau-t|\ge.39$, so the limiting separation is at least $\sqrt3 A\sin(.39)>1.91$ by projection. Hence the true separation exceeds $1.91$ for close members. If $d\le3.97\rho$ the preceding lemma and the two-phase metric comparison would bound this separation by $1.0000011(6.5)/3.45<1.89$. Therefore $d>3.97(.254)$ is necessary.

Since the entire material disk stays on the planar continuation at both endpoint phases, $B\cos(.39)\ge1+W+s$. Consequently
$$
 d\le \sqrt3\left(A-\frac{1+W+s}{\cos(.39)}\right)-2s .
$$
The right side at $s=.118$ is less than $1.008$, whereas $3.97(.254)>1.008$. This excludes all $s\ge.118$, in particular the large platforms of R1725. The distance obstruction here uses only almost coincident tangent data and two placements of the marks. It also works if the limiting gap vanishes, by the short-chord inequality directly.

## Smaller platforms and the approach to them

Here is an alternative open surface which leaves the gaps wider. Use
$$
 B=2.18,\qquad \tau=.39,\qquad s=.03 .
$$
In the developed coordinate $z=x+iy$ of each arm, join $(1.749,0)$ by a straight segment to
$$
 z_1=(B+.224i)e^{-i\tau}
$$
and then by a second segment to $z_2=B e^{-i\tau}$. Use the $.001$ neighbourhood of the two segments and the full disk of radius $s$ at $z_2$. The elbow leaves a straight tangential approach of length $.224$ to the centre. Take the R1725 bend unchanged throughout.

The first segment leaves the old cut transversely, since its $x$ increment exceeds $.34$ and its transverse increment has magnitude below $.63$. The new region has $w>.23$ throughout the clock by checking its endpoints. The entire second segment and the new disk are in the planar part. Indeed
$$
  B\cos(.39)-.224\sin(.39)-.001>1.92>1+W,\qquad
 B\cos(.39)-.03>1.98 .
$$
The developed radius of each added point is below $2.211$. In the limit $|Y|<1.24$ since on the first segment $1.749\sin t<1.231$ at the starting end and $B\sin(.39)+.224<1.06$ at the other. The same bounds cover the neighbourhood and disk. Before the planar continuation $X_\sigma\ge.999$. On it $\xi+|Y|/\sqrt3\le 2(2.211)/\sqrt3<A$. Hence all offsets within each new window are in its own open sector, and the one-window proof of R1725 gives the signed tube through $.285$ simultaneously in time.

Initially the first segment up to the planar continuation has $|Y|<.31$ by its slope and $X<1.17$. On the rest of the first segment and the second, the horizontal radius is the norm of an affine map, so it suffices to bound the endpoints. At the elbow it is below $1.04$, at the platform centre below $1.23$, and at entry to the plane below $1.06$. Thus including the narrow sides and disks the old initial horizontal radius bound $1.330$ still works. Together with the height bound $.582$ this gives initial diameter below $2.75$. The R1717 material witness above $.575$ and final diameter above $2.99$ are retained, as are the single exact metric and the strong spatial $C^2$ continuity. The strict estimates pass from the limit to the chosen true members as in R1725.

The new limiting separation of the nearest boundary marks at the near phase is
$$
 \sqrt3(A-2.18)-.06>1.20>4/3.45 .
$$
It is outside the range of the preceding exclusion. It remains to connect the moving platforms and account for all free lateral edges and the reach of a closed surface.
