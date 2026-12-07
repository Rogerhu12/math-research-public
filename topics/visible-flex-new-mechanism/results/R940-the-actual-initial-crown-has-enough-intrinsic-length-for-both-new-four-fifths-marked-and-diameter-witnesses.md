# Both four-fifths witnesses have enough intrinsic separation in the completed initial crown

Use the original closed crown at $\lambda_0=261125/262144$ and the alternative hard annulus at $\lambda_1=4/5$. The central labels lie at $y=0$. If $L_H=12.688$ is the length of the old hard part and $P=33.088$ the full period, take the two unordered material pairs $(L_H+s,P-s)$ with $s=59/25$ and $7/2$. They are exchanged by reflection across $x=0$ in the original closed crown. All distances below refer to these exact material stations.

| $s$ | Whole smoothed initial intrinsic distance, strict lower bound | Terminal Euclidean chord, outer interval |
|---|---:|---:|
| $59/25$ | $12.239899$ | $(10.724,10.728)$ |
| $7/2$ | $12.004713$ | $(11.915,11.925)$ |

The terminal columns use the independent directed meridian evaluation in run 47733800995, job 146349015982. The first row gives a material amplitude above $3.1720049237867$ after allowing every ambient isometry. The second gives an unmarked Hausdorff separation above $.9709400178617$ from the initial diameter bound. Each row passes its intrinsic-distance test with the stronger requirement of exact isometry. The first term in the table gives a lower bound on the actual infimum over all initial surface paths. Tests which only provide an upper bound on a particular path cannot establish that comparison. Existence of a common-metric cap, the remaining material-pair inequalities and a complete thick movie remain open.

## The reflecting section

Write $C(l)$ for the original unit-speed planar cylinder profile, $Q=C+.998(-T_z,T_x)$ for the inner parallel, $O=(0,0,3.1212)$, $S=3.991$, and
$$
 b(l)=\sqrt{S^2-Q_x(l)^2-(Q_z(l)-O_z)^2}.
$$
The raw cylinder has intrinsic metric $dl^2+dy^2$ out to $|y|=b(l)$. Its adjoining canal connects $C(l)+b(l)e_y$ to the spherical rim $O+(1+.998/S)(Q_x,b,Q_z-O_z)$. The roof lies on the sphere with radius $S+.998$. The raw completed surface is $C^{1,1}$, with two-sided reach greater than $.997$. We use $r=.997$ for all estimates before transferring to the relative smoothing.

For a mirrored pair $p,p'$, the raw distance equals twice the distance from $p$ to the fixed section. Every path between them meets the section. Conversely, a minimizing path from $p$ to the section and its reflection have the required length. Select a shortest half and fold to $y\ge0$ using the independent horizontal reflection. It stays on the positive $x$ side until its last point. The terminal unit tangent is $-e_x$ by first variation at a free endpoint on the section. Along the section the surface normal belongs to the $yz$-plane. The section is regular also at the joins. The only two cylinder or canal profile labels on that plane are $l_A=L_H/2$ and $l_B=L_H+10.2$. Indeed, the embedded generating curve and its inward parallel are reflection invariant, and these are the fixed material stations. On the canal an axis point has a unique nearest point on the inner solid, which must also be fixed by reflection.

If the half never exits the wall, its length is at least $\min(l_p-l_A,l_B-l_p)$. Otherwise, write $E=C(l)+b(l)e_y$ for its first upper-wall exit and $T_l=C'(l)$. The initial leg is a Euclidean line in the developed cylinder. Its length and exit tangent are
$$
 a=\sqrt{(l-l_p)^2+b(l)^2},\qquad T_0=((l-l_p)T_l+b(l)e_y)/a .
$$
There is no period ambiguity on the open positive-$x$ half of the cylinder. The folded shortest path has the same length as a true minimizer, hence it also has a continuous tangent and bounded acceleration. For the raw $C^{1,1}$ surface the geodesic has $|T'|\le1/r$ almost everywhere. Equivalently, this follows from the metric characterization of positive reach and the resulting $C^{1,1}$ regularity and curvature bound for minimizing geodesics. At joins the tangent has no jump.

## The last piece of a minimizing half

If the foot is on the spherical roof, use the **last** entry through its rim. Denote it $B=O+(S+.998)n$, with $n_x\ge0$. The minimizer follows a great circle to the axis plane and arrives normally at that plane. The final roof leg has length at least $(S+.998)\arcsin(n_x)$. The entry tangent for the shorter forward arc is
$$
 T_1=\bigl(-h,n_x n_y/h,n_x n_z/h\bigr),\qquad h=\sqrt{1-n_x^2}.
$$
Along the great circle traced backwards from the foot, the $y$ coordinate is $y_{\\rm foot}\\cos(t/(S+.998))$. The whole open upper roof lies in $y>0$, so this final arc is shorter than a quarter-circle. A tangency to the rim can have zero last-leg length, which is covered by the same bounds. When the foot lies on a canal arc, use $B$ on that actual arc and $T_1=-e_x$. Its section is parametrized exactly by $x=0$, $y=b+.998\sin t$, $z=Q_z+.998\sigma\cos t$ with $0\le t\le\arccos(\sigma(Q_z-O_z)/S)$ and $\sigma=-T_x(l_A)$ or $-T_x(l_B)$.

For a foot in the cylinder use its last re-entry $B=C(l')+b(l')e_y$. Because the developed terminal tangent is horizontal, the entire last wall segment is a **constant-height longitude** with length $|l'-l_A|$ or $|l'-l_B|$. Its initial tangent is $-T_{l'}$ towards $A$, $T_{l'}$ towards $B$. The case of a foot at a join follows by allowing a zero length there. This last fact removes the spurious option of arriving at an arbitrary lower wall height by a straight spatial chord from above.

On the remaining geodesic from $E$ to $B$, take lengths $v,u\ge0$ with $u+v\le |B-E|$. Bounded acceleration encloses the corresponding two positions by the tangent approximations with errors $v^2/(2r)$ and $u^2/(2r)$. Its length is therefore at least
$$
 |B-uT_1-E-vT_0|+u+v-(u^2+v^2)/(2r).
$$
The certificate maximizes over $u,v\in\{0,1/4,1/2,3/4,1,5/4\}$ using the indicated test on the lower bound of the bare chord. It adds the known first and last lengths. All actual paths, including repeated exits and re-entries, have one of these decompositions.

## Directed domain and saved computations

The 140-bit Arb source bounds each entire material interval by its genuine midpoint and its true length. The center $C$ moves at unit speed, $Q$ at speed at most $1+.998$, and $T$ at speed at most one. Endpoint position and tangent boxes are rounded out to multiples of $10^{-6}$. The block calculation uses exact signed integer arithmetic and integer-square-root checks. For each pair of boxes it rounds the lengths down. It takes the minimum across every admissible first and last box. The coarsest, intermediate and finest graphs in these two runs are interval covers of the parameter sets. They do not stand for a collection of individually tested paths.

At $s=59/25$, the lower half-distances are $6.200685$ for an axis-wall or axis-canal foot, $6.119950$ for a last spherical arc and $7.84$ for a complete cylinder route. At $s=7/2$ the corresponding refined halves are $8.453485$ and $6.002357$ for the two last wall geodesics, $8.328078$ and $6.015019$ for the two canal arcs, $6.283084$ for the sphere and $6.7$ for the complete wall. The last-wall run uses 1,390 first-exit and 1,390 last-exit intervals, plus 56 and 109 actual canal-angle intervals. The closed relative smoothing is within $2\times10^{-18}$ of the raw surface and fixes the named material points, so nearest projection to the raw surface multiplies length by at most $1/(1-2\times10^{-18}/.997)$. Applying this factor and rounding down gives the table.

The first program is [the directed mirror-section and spherical-arc certificate](../scripts/r940_bound_the_actual_initial_half_crown_distance_to_its_reflecting_section_with_both_geodesic_tangents_and_the_last_true_spherical_arc.py). Run 47734272821, job 146350544675, saved artifact 16022917733, 1,408 bytes, SHA-256 `3f847c820accb92088d877a6e6b42a474114107ac037f1eb5151c57413173824`. The second is [the last horizontal cylinder and two canal checks](../scripts/r940_resolve_the_last_horizontal_cylindrical_geodesic_on_the_only_remaining_four_fifths_crown_diameter_pair.py). Run 47734651990, job 146351744629, saved artifact 16022278915, 974 bytes, SHA-256 `0839f76c6380979e66d262323cde19a3eb2e1d4bb961953b51ab89a0948ea43f`.
