# Two moving Hu patches keep a common near-metric and all cross-patch feet through a quarter turn of the screw axis

Use the genuine initial Hu meridian modified by the convex three-curve combination with parameters \((.4,.065,.65)\). Set \(R=.270259\), \(k=.997/.31\), \(B=2\pi/5\), \(l=.064\), and use the full longitudinal interval \([-2/5,2/5]\). The near patch consists of the whole straight face and adjoining shoulders of original coordinate width \(u_*=.0589\) on either side. The far patch consists of the opposite straight interval and the portion of each adjoining shoulder with \(u\ge .86B\). The domain between these two patches is still to be filled at the prescribed metric and radius.

There is a continuous motion of these two patches from their actual positions on the initial elbow. Throughout the motion, the near patch has relative spectral error below .997 ppm against its induced initial metric and the far patch is exactly isometric to its own initial metric. The two clouds of normal segments of length at most \(R\) on opposite patches are disjoint for all material and time parameters, including their boundaries. Both signs of each ordered supporting ball also clear the other patch.

## The motion

Take \(O=(0,.112,0)\) in the canonical coordinates of the elbow. Initially the far screw has zero pitch and vertical axis through \((0,1/k,0)\). Keep both patch shapes fixed, first moving only the far patch by translating the axis center to \(O\) along the \(y\)-direction. Then rotate this patch about \(O\) around the \(y\)-axis by \(\pi/2\), so its screw axis points along \(+x\). Next, keep this axis fixed and run the near-face opening through its full curvature law, simultaneously increasing the far pitch from 0 to \(4/5\). Finally introduce the prescribed terminal height on the near shoulders up to unit amplitude. The translation and rotation are common rigid motions of the entire far patch. All four stages match in position and in spatial derivatives. Each can use a smooth time change with flat endpoint derivatives if desired.

## When the two shapes are fixed

The changed meridian initially has \(|q|\le .00003787\) on the near wings, where \(q\) is its horizontal displacement from the central initial circle. Indeed, all three shifted original meridian arguments stay below \(u_*+.065(.4B)\). Each positive shift derivative is combined with its reflected partner, their sum being two. The turning angle up to that largest argument is less than .000643, so \(|q|\le u_*\max\theta\). Its height obeys \(|z|\le .032+u_*\) by the same convex bound on speed. The original circular spine therefore bounds the full near patch by
\[
 |x|\le k^{-1}\sin(.4k)+|q|,\qquad
 -|q|\le y\le k^{-1}(1-\cos(.4k))+|q|.
\]
It follows that every point of the initial near patch is within .331525 of \(O\). The near distance to the original vertical axis is at most \(1/k+|q|<.310971\). When a vertical axis translates on the segment between its original center and \(O\), distance from a fixed point to that axis is convex in the translation parameter and bounded by its two endpoint values. During the subsequent rotation every axis goes through \(O\), so the same .331525 bound holds. All points on the far patch keep their original distance to its moving axis, at least .87671680. The two patches have Euclidean separation greater than .54519182 throughout these two stages.

## When the shapes move

Write the near spine as \(\gamma(s)\). Its angle has the sign of \(s\), with magnitude at most \(k|s|<\pi/2\). Consequently
\[
 0\le\gamma_y(s)\le (1-\cos(.4k))/k .
\]
The genuine change of the opening meridian from its spine contributes at most .00003787 in absolute \(y\)-coordinate, and \(|z|\le .032+u_*\). At the terminal stage \(|y|\le f_{\max}u_*^5<.000592\), and the projected transverse velocity is at most one in true arclength. In particular every near point stays at distance below .144706 from the fixed horizontal line through \(O\).

For the far screw let \(C=J(B/2)\), \(d=.28k\), \(p\in[0,4/5]\). Its exact radius about this line is \(\sqrt{J^2-p^2}/\omega\), with \(\omega^2/k^2=1+Cc_0/d-2c_0^2\). The signed double-root parameter \(c_0\) is at most .123 for the entire pitch interval. At the upper endpoint the defining function is positive at .123, with derivative in \(c\) equal to \(((C-dc)^2-p^2)(C-4dc)>0\) on the interval. This function decreases with \(p^2\), and starts nonpositive at \(c=0\). The directed quadrature gives \(J(.86B)>2.81963435\) and \(C<1.91325715\). The original \(J\) increases towards the far straight on both wings. Dropping the negative term in \(\omega^2/k^2\) gives a uniform lower radius bound .74855055. Thus the patches have Euclidean separation greater than .60384509 during these two stages.

For two points \(P,Q\), distance is at least the difference of their distances from any chosen common line. All four stages give \(|P-Q|>2R=.540518\). This proves the assertions on normal segments and on both signs of every ordered cross-patch rolling ball independently of nearest-point selection. Each patch keeps its previously established internal metric and two-sided normal estimates under the stated rigid placements and restrictions.

[Directed uniform radii calculation](../scripts/r940_enclose_the_separation_of_the_complete_rotating_axis_Hu_core_and_narrow_screw_shell.js) · [True near shoulders](R940-an-explicit-terminal-Hu-face-and-two-positive-width-shoulders-meet-one-ppm-and-every-local-and-ordinary-foot.md) · [Material restriction on retaining wider screw mouths](R940-an-intrinsic-shortcut-between-the-two-open-mouths-excludes-all-rigid-placements-of-the-Hu-screw-patch.md)

## An ambient realization of the actual positioning stages

The first two stages act on the whole initial material surface. For translation let \(r_z\) denote distance to the initial vertical axis, and let \(\chi\) be the quintic smoothstep from 0 to 1 on radii \([.312,.875]\), constant outside that interval. Apply \(x\mapsto x-\delta\chi(r_z)e_y\) with \(0\le\delta\le1/k-.112\). Its displacement derivative has norm at most \((1/k-.112)1.875/(.875-.312)<.663\), giving a global \(C^2\) diffeomorphism. It fixes the protected near patch pointwise and translates the entire far patch by its prescribed amount. For rotation, use the exact map
\[
 x\longmapsto O+R_y\bigl(\alpha\widetilde\chi(|x-O|)\bigr)(x-O)
\]
where \(\widetilde\chi\) uses radii \([.333,.875]\). The map preserves \(|x-O|\), so negating \(\alpha\) gives its global inverse. The radius estimates above show that the two protected patches have precisely their prescribed motion. The actual world program differentiates both maps twice in the original material coordinates.

More generally the separated pair continues as a \(C^2\) spatial isotopy after the initial turn. For any compact embedded completion of the two initial patches there is an ambient continuation carrying this completion along with them. Indeed, after a time change flattening the joins, the explicit patch velocities are continuous in time with two continuous derivatives in space on slightly extended parameter rectangles. Around each material point the surface is a graph along a fixed transverse vector and its two material parameters can be recovered locally with \(C^2\) regularity. Extend the prescribed velocity constantly in that transverse coordinate. A finite partition of unity on the moving patch images preserves the velocity on each image, and the positive uniform cross-patch gap permits disjoint neighborhoods for the two extensions. A compactly supported ambient velocity field so obtained has a \(C^2\) flow; uniqueness carries every prescribed material point to the stated position. A specific metric error and the required magnitude of reach on the connecting world surface still require estimates on the extension.

[Complete initial placement and its material two-jets](../scripts/r940_place_both_narrower_Hu_cores_and_build_the_complete_physical_shoulder_between_them.js)

## A thick closed completion is ruled out at the end of this particular rigid turn

Immediately after the quarter turn and before opening the near face, take the two marks on the upper wing with \((s,u)=(-2/5,.0589)\) and \((-2/9,.86B)\). They belong to the two protected patches. Let \(e\) be their unit chord direction and let \(a_i=|N_i\cdot e|\).

For any completed compact embedded surface with reach at least \(r\), a unit-speed minimizing geodesic between these marks has ambient curvature at most \(1/r\). Its angle with \(e\) starts at least \(\beta_0=\arcsin a_0\) and ends at least \(\beta_1=\arcsin a_1\). From each end this angle can decrease at speed at most \(1/r\). If the chord \(d\) exceeds \(\pi r\), the intervals of lengths \(r\beta_0,r\beta_1\) from the endpoints are disjoint. Integrating \(1-e\cdot\dot\gamma\) on them gives
\[
  d_{\rm new}\ \ge\ d+r(\arcsin a_0-a_0+\arcsin a_1-a_1).
\]
This uses the geodesic on the entire completion, including any possible shortcut through the longitudinal end caps.

At zero pitch the two initial marks on the far shell at \(s=\pm.4\) and \(u=.86B\) already have chord exceeding 1.68302567. Hence every completion that satisfies its own \(D_0/10\) reach requirement has reach greater than .16. At the selected middle time the actual new chord exceeds 1.04366280, and \(a_0>.25726492,\ a_1>.88445250\). With \(r=.16\) this gives \(d_{\rm new}>1.07626939\).

For the initial comparison, subdivide the upper material shoulder between the selected depths into 4,000 equal cells. Give longitudinal increments proportional to positive integers \({\rm round}(65536/J_i^2)\), summing exactly to \(8/45\) after rational normalization. Here \(J_i\) is the directed upper bound for the changed radius factor on that cell, obtained from the unmodified monotone profile with its certified shift. The speed \(H\) in the transverse coordinate is at most one. Summing the square roots of the squared cell widths and squared upper longitudinal lengths gives \(d_{\rm initial}<1.05523478\). The checker bounds the endpoint normals from the meridian tangent, and uses 32 positive terms of the power series for \(\arcsin a-a\).

It follows that any closed completion containing this middle placement has relative spectral error greater than **.0402645** against its initial metric and greater than **.0197349** when both endpoint tensors may be compared to an arbitrary common metric. Thus the full-time cross-patch normal separation proved above coexists with a finite obstruction to filling the intervening region at the required reach and metric. The obstruction identifies a specific intermediate placement for the construction to change.

[Directed endpoint normals, initial diameter and short material path](../scripts/r940_bound_the_intrinsic_cost_of_the_two_endpoint_normals_of_the_Hu_quarter_turn.js)

## A synchronized motion changes the obstructed intermediate world

A second motion uses exactly the same two material patches, the same opening and terminal height profiles, and the same final pitch. Run the near opening and the far pitch increase simultaneously up to time .8. Interpolate four far-patch controls at 19 rational times: tilt about \(y\), \(y\)-coordinate of the axis center, roll about the screw axis, and axial displacement. The source stores the four controls in units of \(10^{-5}\), except that the initial \(y\)-coordinate is exactly \(1/k\). The rigid placement acts on the canonical coordinates in the order: subtract the original axis center, roll about \(z\), translate along \(z\), tilt about \(y\), and add the new axis center. Thus the roll and axial shift preserve the screw radius about its final axis but change the locations of the two mouths.

An independent directed computation certifies
\[
 |X_{\rm far}-X_{\rm near}|> .54560619 >2(.270259)
\]
for all time and all points of the two patches. In each of 216 time intervals, it bounds the pitch-dependent screw radius below by bisection at the largest pitch and the lower endpoint of \(C\). To bound the near radius it integrates the actual signed longitudinal angle and its two tangent components over 96 cells on each side. The angle derivative is \(k(1-t)/(1+t(e^{6s}-1))\) during opening. The two transverse contributions are enclosed by \(|q|\le .00003787\) and \(|z|\le .0909\). During the terminal height change, the projected longitudinal displacement from the initial seam position is bounded by the transverse arclength and the true height is bounded by .000592. With tilt \(\alpha\) and axis \(y\)-coordinate \(y_c\), the near squared radius in these bounds is \((x\cos\alpha-z\sin\alpha)^2+(y-y_c)^2\). All 18 interpolation intervals have a positive margin; the smallest certified margin occurs inside the second interval.

The endpoint-normal test above also determines the controls of this second motion. On an independent grid of 50 times and 11,198,750 near/far pairs, the largest ratio of chord plus the two endpoint angular costs to the length of an evaluated initial material path was .921296 or less. For this diagnostic each transverse interval used the initial meridian speed and radius. Trial paths have longitudinal slope proportional to \(Hc/[J\sqrt{J^2-c^2}]\). Interpolating two slopes to obtain the prescribed net longitudinal increment bounds the path length above by the corresponding convex average. Both ways around the closed meridian were evaluated. These finite path comparisons guide the transition, and the separate directed computation gives the all-time cross-patch separation. The surrounding annulus and both longitudinal end caps still require their own fixed-metric and reach estimates.

[Exact control values and directed separation calculation](../scripts/r940_enclose_the_full_Hu_opening_with_a_synchronized_axis_roll_and_two_real_translations.js)

## Recovering both registered endpoint tangents rules out the synchronized placement at time .8

The synchronized cross-patch clearance and the preceding endpoint-normal comparisons both hold. There is nevertheless a separate obstruction on the intervening shoulder at time .8. It uses the directions of the registered radial coordinate in the two protected interiors.

Suppose a closed completion has both endpoint metrics within \(\epsilon=10^{-6}\) of the same positive tensor and has reach at least \(D_0/10\). The preceding initial chord already gives reach greater than \(r=.16\). Write \(b=\sqrt{(1+\epsilon)/(1-\epsilon)}\) and \(a=1/b\), so new lengths on each material path lie between \(a\) and \(b\) times the initial length. On the upper shoulder use initial transverse arclength \(\rho\); the metric is \(d\rho^2+J_m^2ds^2\) with \(1\le J_m<2.83\). Select the two marks at \(s=.35,\ u_A=.035,\ u_B=.88B\). Their initial radial length \(\ell\) is at most \(1.070840615\).

Take a length minimizer on the material rectangle with longitudinal endpoints \(\pm.4\) and transverse endpoints \(u_A-.005,u_B+.005\). The straight material radial path bounds its new length by \(b\ell\). A path touching a longitudinal edge has initial length at least \(\sqrt{\ell^2+4(.05)^2}\) by the Euclidean coordinate projection in \((s,\rho)\). One touching a transverse edge has length at least \(\ell+2(.0048)\), because the near buffer has \(H\ge\cos(.000643)\) and the far buffer has \(H=1\). Each alternative exceeds \(b\ell/a\). The minimizer is therefore an interior geodesic of the proposed surface. This restriction removes any dependence on the unknown longitudinal end caps.

Let \(P\) be a point at new arclength \(h\) along this geodesic from one endpoint. Measure its transverse displacement \(d_\rho\) towards the other endpoint and its change of longitude \(d_s\). Comparing the lengths of the first segment and the remaining segment to their initial transverse projections gives
\[
 h/a-\Delta\le d_\rho\le h/a,\qquad
 |d_s|\le\sqrt{2h\Delta/a},\qquad
 \Delta=(b/a-1)\ell .
\]
For example, the first segment has material length at most \(h/a\); the remaining segment has material length at most \((b\ell-h)/a\) and at least \(\ell-d_\rho\). If \(P_*\) is the registered point at the same longitude and initial transverse distance \(h\), the straight path in \((s,\rho)\) bounds its world distance from \(P\) by
\[
 b\sqrt{2(2.83)^2 h\Delta/a+(\Delta+h/a-h)^2}.
\]
Since the true geodesic has ambient acceleration bounded by \(1/r\), its endpoint tangent differs from the actual registered world secant to \(P_*\), divided by \(h\), by at most this last expression divided by \(h\), plus \(h/(2r)\). At the terminal endpoint use the secant towards that endpoint in the direction of traversal.

Take \(h_A=.02\) and \(h_B=.015B\). Both comparison points lie strictly inside their respective protected patches. At time .8 the near radial secant is exactly vertical. For the far secant the checker integrates its projection by enclosing the physical radial derivative along the interval from \(.865B\) to \(.88B\), using the stored rotation, roll, and translations. The two tangent-error bounds are .103916 and .101566. The unit-speed tangents projected onto the chord direction are respectively below \(-.81489974\) and \(.04559185\). Their angles with the oriented chord are therefore at least \(2.4\) and \(1.43\) radians. The true chord exceeds .76318497, larger than \(.16(2.4+1.43)\). The two nonoverlapping angular costs force the geodesic length above **1.10949413**, while the initial radial path forces it below **1.07084169**.

This excludes the synchronized placement at one ppm on the actual shoulder. A replacement can change the relative screw axis, its pitch or the world directions in one of the two protected regions. The two positive patchwise metric results and their directed all-time separation remain available as individual inputs.

[Directed finite-strain radial endpoint and length calculation](../scripts/r940_exclude_the_synchronized_Hu_terminal_placement_by_the_two_registered_directions_of_a_short_radial_geodesic.js)
