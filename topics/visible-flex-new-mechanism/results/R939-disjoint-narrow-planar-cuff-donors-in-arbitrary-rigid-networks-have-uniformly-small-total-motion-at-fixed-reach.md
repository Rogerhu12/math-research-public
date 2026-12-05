# Disjoint narrow planar-cuff donors in arbitrary rigid networks have uniformly small total motion at fixed reach

**Proved within the following class.** A closed connected embedded material surface is assembled from finitely many connected rigid pieces and disjoint annuli. Each annulus has true open planar collars of two distinct circles, with one rigid piece at each end. Collars of different joints have disjoint circle traces. On annulus $i$ the exact shared metric and its cuff registrations are those of [R1289, sections 1–2](../../visible-flex-larger-amplitude/results/R1289-planar-cuff-pose-bounds-and-the-vanishing-motion-of-uniformly-thick-nested-thin-donors.md). Its radii are $0<a_i<b_i$, its angular period is $2\pi$, and the radial arclength is $\ell_i$. There is a continuous proper material registration of each rigid piece. The number of pieces, the incidence graph and the genus may vary between designs. No arrangement of concentric circles is required. The two phases of a given design both have reach at least $r=D_0/10$, where $D_0$ is the initial diameter.

Write $w_i=b_i-a_i$, $E_i^2=\ell_i^2-w_i^2$, and suppose $w_i/a_i\le\eta$ for every annulus. Put $d_*=25((1+\eta)^2-1)/2$. When $d_*<1$ the material displacement between these phases obeys
$$
\frac{\delta_{\rm mat}}{D_0}
\ \le\ \frac{216\sqrt{101}}{10}
\sqrt{\frac{(2+\eta)\eta}{2(1-d_*)}}
+\frac{5\eta^2}{2(1-d_*)}.
\tag{1}
$$
For example $\eta\le10^{-6}$ gives $\delta_{\rm mat}/D_0<.218$. The bound tends to zero as the maximum relative width tends to zero. Its hypotheses place no upper bound on the final diameter. The estimate does not exclude a general network whose joint widths are one percent of their radii.

## Total cost of the joints on the initial surface

Every outer circle has diameter $2b_i\le D_0=10r$. Thus $d_i=(b_i^2-a_i^2)/(2r^2)\le d_*$. The two curvature integrations from the planar ends in R1289 give
$$
\ell_i^2\le\frac{w_i^2}{1-d_i},\qquad
\frac{E_i}{a_iw_i}\le
\frac1r\sqrt{\frac{(2+\eta)\eta}{2(1-d_*)}}.
\tag{2}
$$
The exact planar endpoint inequality also gives $\ell_i\ge w_i$. Each annulus consequently occupies intrinsic area at least $2\pi a_i\ell_i\ge2\pi a_iw_i$. The disjoint interiors imply
$$
\sum_i E_i\le\frac{A_0}{2\pi r}
\sqrt{\frac{(2+\eta)\eta}{2(1-d_*)}},
\tag{3}
$$
where $A_0$ is the area of the complete initial surface. Integrate its signed tube over $-q<s<q$, $q<r$. Opposite normal Jacobians have average $1+s^2K\ge1-s^2/r^2$. The tube has diameter at most $D_0+2q$. Applying the Euclidean isodiametric inequality and passing to $q\uparrow r$ gives
$$
\tfrac43r A_0\le \pi(D_0+2r)^3/6,\qquad
A_0\le216\pi r^2.
\tag{4}
$$
The pointwise Jacobian lower bound makes (4) independent of genus.

## A common root outside the small inward pieces

For a cuff of radius $a_i<r$, the actual pair of rolling balls at each of its points forms the bounded inner pocket of R1289, section 4. Choose a ball radius between $a_i$ and $r$. The inward planar collar lies in that pocket. Within the surface minus the cuff circle, its connected component cannot cross the boundary of the pocket. Every such boundary point outside the cuff is forbidden by one of the rolling balls. The outward collar lies outside. Thus this material circle separates the closed surface, and its entire inward component, including its boundary, lies in the ball of radius $a_i$ about its cuff center. This argument supplies separation also when the material has handles.

For disjoint separating circles, two choices of closed sides have disjoint interiors, one contains the other, or the two together cover the surface. One can see this by placing the second circle in a single component of the complement of the first. In the last case the closed sides meet by connectedness. Two small inward pieces that cover the initial surface would therefore imply $D_0\le2a_i+2a_j<4r$, contradicting $D_0=10r$. The maximal small inward pieces consequently have disjoint interiors and distinct boundary circles. Their union leaves an open exterior. There is a rigid piece in this exterior. If a point of the exterior belongs to a joint, move along that joint to its outer cuff and into the adjacent rigid piece. The interior and outer collar of this joint contain no designated inner cuff of another joint. The same conclusion holds when there are no small cuffs.

Choose one exterior rigid piece as root. Normalize the two phases by their proper poses on that piece. In the incidence graph each small inner cuff separates its whole downstream component. A simple path from the root to a point inside that component enters it in the outer-to-inner direction. A root-to-target path outside it does not enter it and return. For any other joints choose a simple path, or choose a spanning tree after retaining all separating edges. All choices refer to the original material decomposition.

## Comparison of the two actual spatial phases

In the coordinates of either incident rigid piece the relative pose of the other cuff has a translation $c_i$ and a rotation $S_i$. R1289, equation (4), gives
$$
 |c_i|^2+a_i b_i\|S_i-I\|^2\le E_i^2.
$$
The norm on the whole three-dimensional space equals its restriction to the cuff plane for a proper rotation. The inverse pose has translation of the same norm and the same rotation difference norm. Fixed rigid coordinate changes between different cuffs on one piece only change the frames in which this estimate is used.

To compare the compositions, replace the outermost pose first and proceed towards the target. The input to the difference at each joint is a point of its actual initial downstream piece, with all deeper poses still initial. When $a_i\ge r$, its distance from the cuff center is at most $D_0$, since the center is a convex combination of points on the initial cuff. For $a_i<r$ it is at most $a_i$ by the preceding pocket argument. Thus for the relevant lever length $L_i$ one has $L_i/\sqrt{a_i b_i}\le10$. Cauchy–Schwarz in the pose inequality at each phase bounds the difference on this downstream point by
$$
 2E_i\sqrt{1+L_i^2/(a_i b_i)}\le2\sqrt{101}\,E_i .
$$
Outer factors are rigid and preserve norms. No intermediate mixed composition needs a curvature or reach assumption.

If the target lies in the interior of a joint, stop the composition at its entry cuff. In that cuff's normalized frame the registered radial geodesic starts with the same position and tangent in both phases. Its ambient acceleration in either actual phase has norm at most $1/r$. Twice integrating along the common radial arclength bounds the remaining two-phase difference by $\ell_i^2/r$. This works from either entry cuff. A point on a rigid piece has no local remainder. Therefore
$$
 \delta_{\rm mat}\le2\sqrt{101}\sum_i E_i+\max_i\ell_i^2/r.
$$
Now $w_i\le\eta D_0/2$. Substitution from (2)–(4) proves (1). The new estimate uses the initial area of disjoint joints in place of a bound on the sum of radially nested widths. It leaves open joints of substantially greater relative width and is separate from the current freely moving spindle-cap family.
