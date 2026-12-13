# One moving disk, a rigid upper cap and a complete flat annulus on a thick closed sphere

A closed sphere of initial diameter \(D_0<9.96\) and reach greater than one throughout contains a complete intrinsically flat moving disk of material radius \(3.64\). Its upper cap, including a complete flat annulus and an upper disk of radius \(2.25\), moves as one rigid material piece. Six material points force terminal discrepancy greater than \(3.79\) under every Euclidean rigid motion. Arbitrarily late there are poses of positive unmarked discrepancy as well. The open return region between the front disk and the cap is one annulus.

If the upper disk is also given the material quarter turn, the complete flat middle annulus may accept an arbitrary common angular phase with exactly the same metric. In this version even an arbitrary time-dependent, nonconvex planar cylindrical cross section at the last pose cannot resolve the original short bridges at error \(0.085\). Both assertions use the same closed physical carrier family. The free return annulus in the first version also has a short route specific to the present initial shape.

## Two material midpoint pairs and the pole

Write \(M\) for the largest error of any of the specified labels after an orthogonal map \(O\) and a translation. For a pair of labels with initial and terminal half-chords \(v,v'\) and material midpoints \(m,m'\), the mean of the two squared errors is
\[
                 |Om+b-m'|^2+|Ov-v'|^2.
\]
Consider two pairs whose initial midpoints have heights \(0,Z_0\) on the vertical axis and whose terminal midpoints have heights \(Z_1,0\) on that axis. If the two changes of half-chord length are at least \(\Delta\) in absolute value, subtracting the midpoint errors gives
\[
  M^2\ \ge\ \Delta^2+\tfrac14|Z_0 Oe_z+Z_1e_z|^2
  \ \ge\ \Delta^2+Z_0Z_1(1-\tfrac14|Oe_z-e_z|^2).
\]
Suppose additionally that the central disk mark and a second axial mark are separated by \(H_i e_z\) at the two poses, \(i=0,1\). Then \(H_0|Oe_z-e_z|\le 2M+|H_1-H_0|\). The two bounds are valid for either determinant of \(O\). For a fixed common height \(H\) they give \(M^2\ge(\Delta^2+Z_0Z_1)/(1+Z_0Z_1/H^2)\). For example \(H=3.64,\ Z_i>3.058,\ \Delta>2.62\) already force \(M>3.08\).

Use the [deep disk generators](R940-turning-a-flat-disk-across-a-deep-bend-forces-both-displacements-under-every-isometric-return.md) with lower radius \(a=3.64\), upper radius \(b=2.25\), inward offset \(R=1.003\) and vertical tip separation \(d=3.94\). The unfolded disk turns through a quarter circle inside its circular material domain at the lower end. Use \(u_L=1.018+.001t\) downstairs and \(u_U=1.018\) upstairs. The four endpoints of the two orthogonal material diameters of the lower disk give the midpoint pairs above. At one pose the transverse diameter has half-chord length \(a\) and midpoint at the bottom, and the longitudinal tips have half-chord length \(u_L+o(1)\) and midpoint height \(Z_a=a+u_L(1-\pi/2)+o(1)\). The roles exchange at the terminal pose. The two other marks are the lower middle point and the upper pole. Thus \(Z_i>3.058,\ \Delta>2.62,\ H_0>8.667,\ |H_1-H_0|<.001\) after sufficiently small preparation. Substitution at \(M=3.79\) contradicts the bound. An open piece of curvature \(1/u_L(t)\) on the lower generator, together with [the countability argument for rigid images](R940-turning-a-flat-disk-across-a-deep-bend-forces-both-displacements-under-every-isometric-return.md), supplies positive unmarked discrepancy in every sufficiently late open time interval. The marked inequality persists there by continuity.

## The complete upper cap and its flat material ring

Follow the [orthogonal nonconvex carrier construction](R940-a-closed-nonconvex-carrier-with-two-perpendicular-bending-disks-and-a-complete-fixed-metric-middle-annulus.md). Put the lower extrusion along \(y\), the upper along \(x\), and use \(H=Z_a+Z_b+d\). In center height \(s=z-R\), write \(s_L=Z_a-R,\ s_U=Z_b-R,\ h=s_L+s_U+d\). Take the center solid \(|x|\le f(s), |y|\le j(s)\), \(0\le s\le h\). The true section \(f\) is the lower inward half-width for \(s\le s_L\). Smooth the circular/straight join using a common scaled unit-speed generator at the two scales \(u_L,u_U\), keeping the central arc circular and the terminal straight ray. The horizontal limiting leg width is then \(\eta=u_L c-R\) where the same \(c\) tends to one with the preparation. In particular \(\eta\) increases with \(u_L\). The initial value \(\eta_0\) is within an arbitrarily small tolerance of .015. First enlarge the radii of the protected material disks arbitrarily slightly to retain an open neighborhood for smoothing.

Put \(T=3.50,\ V=.32,\ P=.12\), so \(T+V+P=d\). For a first growth duration \(D\) let \(c_D=\eta_0+.17D^2\). Above the leg root \(w=s-s_L\), extend the width by
\[
 f=
 \begin{cases}
 \eta+(c_T-\eta)(w/T)^2,&0\le w\le T,\\
 c_T,&T\le w\le T+P,\\
 \min(b+.015,\ c_T+.17(w-T-P)^2),&w\ge T+P.
 \end{cases}
\]
At the upper end take the reflected formula for \(j\), starting from the true upper generator with constant \(\eta_0\), with variables \(D=V,\ w'=d-w\) and truncation \(a+.015\). The common plateau has the full interval \(T\le w\le T+P\). At its interior the parallel boundary is the straight extrusion of the planar rectangle \([-c_T,c_T]\times[-c_V,c_V]\) rounded by \(B_R^2\).

The truncated widths minus \(.342s^2/2\) are concave. Each smooth increasing quadratic has second derivative at most .34, a growth-to-plateau join has a downward slope jump, and the restart has derivative zero. The cap join at its constant truncation has a downward slope jump. At the extreme heights the opposite width is constant or already positive and the opening width has a square-root tangent. When the opposite width is differentiable there its one-sided support directly has the same quadratic remainder. Consequently the proof by both active horizontal normals gives \(\operatorname{reach}K\ge1/(.342\sqrt2)>2R\), including the end levels. The boundary of \(K+B_R\) is a sphere with reach at least \(R\).

The lower circular part is accommodated because its opposite free width reaches the \(a+.015\) cap. On its legs, with \(t=a-|x_{\rm dev}|\), the other free width before truncation is at least \(.17(T+t)^2\). Since \(54a/(256T^3)<.17^2\) this exceeds \(\sqrt{2at-t^2}\) away from the endpoints, with positive margin from \(c_V\) and the truncation everywhere. On the upper straight legs \(0\le t<.69\), the required transverse width is at most \(\sqrt{2b\cdot.69}<1.77<c_T\). On the upper circular part \(s_{\rm local}<.017,\ s_U>.664\); there \(c_T+.17(V+s_U-s_{\rm local})^2>2.25\). The inequality has strict margin for the protected enlargement and smoothing. Thus both complete true disks occur on the boundary.

For the initial limiting generator one has \(h<6.663,\ s_L>2.054,\ s_U>.664,\ \eta_0<.016\). The [integer diameter bound](../scripts/r940_bound_the_initial_diameter_for_an_extruded_middle_ring_between_two_hairpins.js) covers 1,333 height cells and 889,111 unordered pairs with squared center diameter at most \(63.074771\). Since \(\operatorname{diam}(K+B_R)=\operatorname{diam}K+2R\), the upper bound is less than \(9.948\) before preparation. Diameter \(<9.96\) and reach \(>1\) hold after the relative smoothing of the previous carrier. At any fixed interior part of the plateau the signed distance is that of the same extruded centrally symmetric cross section, and an invariant smoothing gives a smooth complete flat annulus with arclength and height metric \(d\sigma^2+dz^2\). A subannulus of the plateau and the entire cap above it can be translated rigidly with the upper end. Indeed all width data there are functions only of \(w\), including the upper disk and its seam. Smoothing in the translating frame on that whole region preserves the assertion. The closed remainder below this rigid cap and outside the lower disk is one annulus. Assign the two given material charts and extend the boundary clocks over the remainder as in the previous carrier.

For this initial carrier one short path prevents a nearly isometric return even with the rigid upper cap. From the positive lower longitudinal tip follow the parallel \(x\)-wall at \(y=0\) to the middle of the plateau. In the limit its length is
\[
    \int_0^T\sqrt{1+(.34w)^2}\,dw+P/2<4.30.
\]
The parallel correction on the smooth quadratic is \(-R\arctan(.34T)\); the convex corner at the start of the plateau restores \(R\arctan(.34T)\). The whole initial path can be retained with length \(<4.32\) after smoothing. At the last pose the lower tip mark has bottom height while this same rigid cap point has height \(Z_a+T+P/2>6.61\). For any regular common metric at tensor error \(e\) this forces \(\sqrt{(1+e)/(1-e)}>6.61/4.32\). Changing the initial return geometry is necessary to exploit the single remaining annulus.

## Changing the planar cross section cannot recover two short bridges

For the second registration turn both material disks through a quarter, and give the full extruded strip any common time-dependent arclength phase. The images, initial size and reach stay as above, and exactness on each of these three pieces holds. No relative registration of the two free annuli is asserted.

More generally suppose the initial upper disk is the one above. Let its two longitudinal tips have initial intrinsic distances \(l_+,l_-<.40\) from the two arclength-antipodal points on the middle cross section with \(x=0\) and opposite \(y\). Indeed their height difference is \(V+P/2=.38\); the horizontal difference tends to \(.17V^2\), and their world distance is \(<.383\). The reach-one short-chord estimate gives each intrinsic distance \(<2\arcsin(.383/2)<.40\) on the full closed sphere. The two initial cross arcs have length \(<7.43\) since the full limiting perimeter is \(4(c_T+c_V)+2\pi R<14.83\). Central symmetry survives the preparation. At the last pose the same two hard upper labels have identical oriented surface normals and are \(2b=4.50\) apart, regardless of the rigid placement of that disk.

Allow the final cross section to be any embedded regular plane loop, with either handedness, whose surface normals lie in its plane and are its planar normals, as on any extruded cylinder. Allow arbitrary registrations between the two marked points on that loop. The material cross circle itself is required to end on this loop. Write \(\lambda=\sqrt{(1+e)/(1-e)}\). The two final arc lengths are each \(<7.43\lambda\), the marked chord \(d_{\rm ring}\ge4.50-.80\lambda\) and the angle \(\theta\in[0,\pi]\) of the planar normals is at most \(.80\lambda\). The last inequality follows from \(\|dN\|\le1\) on the entire final closed surface.

In a positive orientation the tangent angle \(\phi\) of a simple plane loop turns through \(2\pi\). Of the two arcs one has net turn at least \(2\pi-\theta\). With \(T=(\cos\phi,\sin\phi)\) and \(|\phi'|\le1\), the chord on that arc is \(\int T\phi'\,ds+\int T(1-\phi')\,ds\). The first term has norm \(2\sin(\theta/2)\); the second has norm at most the arc length minus its net turn. Hence
\[
  4.50-.80\lambda\le 2\sin(.40\lambda)+7.43\lambda-2\pi+.80\lambda
\]
whenever \(.80\lambda\le\pi\). This fails for \(e\le.085\). More generally a radius \(r\) replaces the two turning terms by \(2r\sin(\theta/2)-r(2\pi-\theta)\). The argument uses the turning number even when the curvature changes sign and remains valid if the final cross section is redesigned at the same time as the bridges.