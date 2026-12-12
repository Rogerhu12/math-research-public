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
