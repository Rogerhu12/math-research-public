# The attained chiral Hu initial sphere cannot reach the material-amplitude target while both caps retain the central slab

Fix the upper initial cap from the saved complete chiral Cartesian field, and use its isometric reflected or centrally inverted copy for the lower cap. Keep the registered exterior, including the two circles of radius \(1.06\) at height \(\pm0.315\), fixed after rigid compensation. Its outer cylindrical side has radius \(R_e\in[1.35,1.351)\), so \(D_0\ge2.70\). At the terminal time allow arbitrary embedded cap positions with the upper cap in \(z\ge0.270\) and the lower one in \(z\le-0.270\). Assume both surfaces have reach at least \(D_0/10\), and both first forms lie between \(1-\epsilon\) and \(1+\epsilon\) times one positive material metric, for \(\epsilon=10^{-6}\). Then
\[
 \sup_p |F_1(p)-F_0(p)| < 0.810\le 0.30D_0 .
\]
Consequently this whole class fails the required material amplitude. Only the endpoint metrics and the two endpoint reaches enter. The time dependence, interior registration and shape of each terminal cap may be arbitrary under these hypotheses.

## Paths from the actual initial surface

Put \(R=0.270\), \(K=\sqrt{(1+\epsilon)/(1-\epsilon)}\). The induced intrinsic distances satisfy \(K^{-1}d_0\le d_1\le Kd_0\). The reach chord–arc estimate gives \(d_0(x,y)\le 2R\arcsin(|x-y|/(2R))\) for \(|x-y|<2R\). It applies to the entire closed surface and does not require the shortest route to stay in one cap.

Take 15,841 actual initial upper points and 40 fixed rim anchors. Cover each stored Cartesian position by a world ball of radius \(\xi=0.000002\). The numerical neighbor selection only chooses edges. For each chosen edge, coordinates are rounded to multiples of \(2^{-25}\) and their squared differences are added as integers. The square-root upper tick plus the two position allowances is rounded up to a \(2^{-18}\) chord length. The interval arc cost is rounded up to units of \(2^{-28}\). All chosen true chords are shorter than \(2R\). The symmetric positive graph has integer path sums that stay below \(2^{50}\). Its distances \(L_{ij}\) yield actual initial path length upper bounds between vertex \(i\) and anchor \(j\). On this graph the largest increase over the preliminary floating-point distance table was below \(0.000675\).

At vertex \(i\) test a proposed displacement size \(b>0\) in one common unit direction \(e\). With exact initial point \(x_i\) and true anchor \(a_j\), the required inequalities are
\[
 2b(x_i-a_j)\cdot e\le K^2L_{ij}^2-b^2-|x_i-a_j|^2,\qquad
 (x_i+be)_z\ge h.
\]
If \(x_i\) lies below a proposed terminal floor, replace \(h\) on the tested segment by \(\min(h,(x_i)_z)\). A putative larger displacement would pass this test at \(b\): the segment begins in all the path balls and ends in all of them. The calculation uses the stored positions, increases \(L_{ij}\) by \(2\xi\) plus a rounding allowance and lowers the tested floor by its coordinate allowance. Each coefficient of \(e\) is rounded down on a \(2^{-25}\) grid; three units added to each upper halfspace constant cover those roundings on \([-1,1]^3\). Integer dyadic boxes are discarded by a lower bound on one linear row or by their exact squared-distance range from the origin. Exhaustion of these boxes excludes every unit direction.

## From the vertices to every material point

On each cap join successive true rings by triangles, closing the first ring to the true pole. Connect the last inscribed regular polygon to its actual rim by the plane ribbon. Complete this closed comparison surface with the same actual exterior. For one triangle with true vertices \(v_i\), longest edge at most \(D\), let \(\mu=D/\sqrt3\). For \(y=\sum_i\lambda_i v_i\) in its convex hull,
\[
 \mathcal V=\sum_i\lambda_i|v_i-y|^2
     =\sum_{i<j}\lambda_i\lambda_j |v_i-v_j|^2\le\mu^2 .
\]
Some \(v_i\) is at distance at most \(\mu<R\), so \(p=\pi(y)\) is the unique nearest point on the initial surface. If \(t=|p-y|>0\), its direction is normal. The reach supporting-ball inequality with that normal gives \(2Rt\le t^2+\mathcal V\). Thus \(t\le t_{\max}=R-\sqrt{R^2-\mu^2}\). This formula also covers \(t=0\).

The nearest-point image of the closed comparison surface is the whole actual initial sphere. Indeed, at the actual equatorial radius \(R_e\), take \(o=(R_e-R,0,0)\), the inward offset by \(R\) of the true hard point \((R_e,0,0)\). Hence \(o\) is interior and has distance \(R\) from the initial surface. The positive horizontal ray from \(o\) meets only the original outward cylindrical side, once transversely. All upper triangle vertices have positive height (their stored minimum is \(0.315\)), and the lower triangles are in the opposite halfspace. The two polygon ribbons also avoid that ray. The closed comparison surface has winding number one, even if some of its cap triangles overlap. The segment from each \(y\) to \(\pi(y)\) avoids \(o\), since \(y\) is in the open \(R\)-tube and the entire segment has distance less than \(R\) from the initial surface. Winding is preserved, so the projection has nonzero degree and is onto. The fixed exterior projects to itself. On the two narrow polygon ribbons, the distance to a fixed rim vertex is at most \(2(1.06)\sin(\pi/320)+2\xi\); the displacement of its projected material point is less than \(0.083350\) by the two endpoint distance inequalities. Here the ribbon can be taken as the union of the circular segments between each chord and its short arc; the nearest of the two arc endpoints is within that bound throughout the segment.

Write \(v_i'=F_1(v_i)\), \(p'=F_1(p)\) using the material identification. Define
\[
 c_+=\frac{\arcsin z}{z},\quad z=\frac{D+t_{\max}}{2R},\qquad
 c_-=\frac{\sin v}{Kv},\quad v=\frac{D}{2RK}.
\]
For each vertex \(|p'-v_i'|\le Kc_+|p-v_i|\). Between any two vertices \(|v_i'-v_j'|\ge c_-|v_i-v_j|\). For a terminal chord shorter than \(2R\), the latter follows by applying the arc estimate at the terminal time and the distance comparison. A longer chord already exceeds the asserted lower bound. Consequently
\[
\begin{split}
 |p'-\textstyle\sum_i\lambda_i v_i'|^2
 &=\sum_i\lambda_i |p'-v_i'|^2-
      \sum_{i<j}\lambda_i\lambda_j|v_i'-v_j'|^2\\
 &\le (Kc_+)^2t_{\max}^2+
        [(Kc_+)^2-c_-^2]\mu^2 .
\end{split}
\]
Adding \(t_{\max}\) and the square root of the last line to \(\max_{i}|v_i'-v_i|\) bounds the displacement at \(p\). The correction is of order \(D^2/R+\sqrt\epsilon D\) on small triangles.

For the actual 31,520 upper triangles the directed longest-edge bound was \(0.043163\); the largest rounded correction was \(0.003167\). At each vertex the tested displacement was \(0.810\) less the largest incident triangle correction, with one further \(10^{-6}\) subtracted. The minimum tested displacement was \(0.806832\). Both \(h=0.278\) and \(h=0.270\) excluded all directions at all vertices and left zero triangles unresolved. Reflection gives the same test below. [Directed paths, integer feasibility and complete spatial cover](https://github.com/Rogerhu12/math-research-public/actions/runs/48825000667). The original Cartesian positions and preliminary path array used as input are available in the [initial cap archive](https://github.com/Rogerhu12/math-research-public/actions/runs/48817973982), ZIP SHA256 ba19cf4b0777a4ddc741632971bf0319fe29931f86041bff26dabe6b13f3b5b0.

## The original Cartesian position allowances

The radial middle solves \(r_{xx}=2ar_x+(x^2-7/5)r\), \(a=\sqrt{18/5}\), with the prescribed right data. A Taylor enclosure of \(r,r_x\) from \(x=1.15\) to \(-1.15\) sets the actual scale \(\lambda\). The forward central pass propagates the same state and integrates \(\lambda e^{-2ax}r_x^2\). Each step uses full-interval Taylor coefficients for its last remainder, with the state enlarged by the exponential row-norm bound on that step. Throughout the retained central piece \(r_x>0\) and \(|dh/dr|<8\). An approximate inverse in \(r\) is used only to select a central point: its enclosed radial mismatch, times eight, encloses its height discrepancy.

Each of the ten strong slope pieces uses composite midpoint integration of \(q/\sqrt{1-q^2}\) with an interval enclosure of its second derivative and the complete factorial remainder. Both weak connectors together contribute below \(10^{-25}\) at the accuracy used here. The heights include the same full radial primitive that defines the spatial field. The 25-control quintic Cartesian splines are evaluated through de Boor values and derivative bounds at uncertain radial arguments. Angular values are evaluated at the actual \(2\pi j/160\) with all eight frequencies, and all three finite rotations of the central plate are included. For every one of the 15,841 true vertices the Euclidean error from the supplied position is at most \(4.519718\,10^{-8}<\xi\). [Directed physical positions](https://github.com/Rogerhu12/math-research-public/actions/runs/48827836103) · [Full position source](../scripts/r940_enclose_the_true_hu_initial_cap_coordinates_at_every_vertex_of_the_whole_material_displacement_test.py) · [Material transfer source](../scripts/r940_transfer_the_hu_material_station_displacement_bounds_through_a_whole_closed_projected_control_mesh.py). The actual chiral initial parameter array and the radial input are the [saved initial chiral field](https://github.com/Rogerhu12/math-research-public/actions/runs/48788746159), ZIP SHA256 8b80f1138ef737d91a3ac915fe6d0dee2468ea5b307e041d6fae04fc4de1f60f, and the [two-lobe radial input](https://github.com/Rogerhu12/math-research-public/actions/runs/48757041447), ZIP SHA256 05532c5bcd5525a120a2d8a2706f442ea36fc6d664f0569af299a9716af9f924.


## A geometric source of the slab and a signed curvature test

If the lower terminal cap is the reflection of the upper one in the equatorial plane, the slab hypothesis follows from the stated reach. The upper cap starts on the positive rim and cannot contain a point on the equatorial plane, since such a point would coincide with a point of the other cap. If its smallest height \(a\) is less than \(R=.270\), it attains this value in its interior, with vertical normal. The reflected material point at distance \(2a\) lies on this normal. The reach inequality \(2R|n\cdot d|\le |d|^2\) gives \(a\ge R\). This covers arbitrary interior registrations of two mirror images.

For an exactly isometric \(C^2\)-continuous family let \(P\) be the integral of \(K\,dA\) over the material points of the upper cap whose oriented second form is positive definite. Use \(II_{ij}=n\cdot X_{ij}\) with the orientation continued from the initial upper cap. Both \(K\) and \(dA\) are fixed at each material point, and a definite second form with fixed positive determinant keeps its sign throughout the motion. Thus \(P\) is a material invariant. At a \(C^2\) graphical terminal cap over the disk \(|x|\le R_c\), suppose \(n\) points upward, the entire boundary has height \(H\), and the minimum is \(H-\Delta\) at \(x_*\), with \(\Delta>0\). For every slope vector \(p\) satisfying \(R_c|p|-p\cdot x_*<\Delta\), the function \(z(x)-p\cdot x\) attains its minimum in the interior. Its graph normal there is \((-p,1)/\sqrt{1+|p|^2}\) and its Hessian is positive semidefinite. The Gauss image of the zero-determinant points has zero spherical area by the area formula for the \(C^1\) Gauss map. Therefore the full spherical area of these normal directions cannot exceed \(P\). In slope polar coordinates the area is
\[
 \int_0^{2\pi}\left(1-\frac{d(\alpha)}
                    {\sqrt{d(\alpha)^2+\Delta^2}}\right)\,d\alpha,\qquad
 d(\alpha)=R_c-x_*\cdot(\cos\alpha,\sin\alpha).
\]
The integrand as a function of \(d\ge0\) has second derivative \(3\Delta^2d/(d^2+\Delta^2)^{5/2}\ge0\). Averaging gives
\[
 P\ \ge\ 2\pi\left(1-\frac{R_c}{\sqrt{R_c^2+\Delta^2}}\right).
\]

For the present \(R_c=1.06,H=.315\), reaching heights .270 and 0 demands \(P\ge.00565427\) and \(P\ge.26031406\), respectively. Three quadratures of the actual Cartesian second form on the chiral initial cap gave \(P=.15872478,\ .15858066,\ .15859019\). The last has 309 angular stations and degree-21 Gaussian quadrature on each radial subinterval. The upward projection of every sampled oriented normal exceeded .283. The full oriented quadratic form enters the sign test. Outside the two-lobe interval the cap is a rigidly placed radial graph with a nonpositive oriented angular curvature. These finite quadratures leave the .270 floor undecided and give no directed certificate for the zero floor. The capwise signed-invariance argument requires exact isometry throughout time, beyond the endpoint metric hypotheses of the main displacement bound. [Physical curvature integral](https://github.com/Rogerhu12/math-research-public/actions/runs/48835967606) · [Reproduction source](../scripts/r940_price_the_gauss_area_that_can_support_a_downward_excursion_of_the_actual_chiral_hu_disk.py).


## First crossings with the lower as well as the upper bounds on chords

Suppose the metric and reach hypotheses hold at every time and the chosen exterior points are fixed in one continuous rigid compensation. Let \(i\) be a true upper material vertex and \(a\) any such fixed point. If \(\ell\) is a verified lower bound for their initial intrinsic distance, then at all times the true chord obeys
\[
 |F_t(i)-a|\ \ge\ 2R\sin\!\left(\min\!\left\{\frac{\pi}{2},\frac{\ell}{2RK}\right\}\right).
\]
Indeed a chord shorter than \(2R\) obeys the reach chord–arc inequality, and the new intrinsic distance is at least \(\ell/K\). The initial ambient chord supplies one lower bound for \(\ell\). For any upper point and any lower point there is a stronger bound which uses the actual fixed exterior. Every curve joining the two caps traverses the fixed annulus from its upper to its lower rim. It crosses the equator there at radius \(R_e\ge1.35\), so this part has length at least \(2\sqrt{.29^2+.315^2}>\pi R\). In particular every such opposite-cap chord has length at least \(2R\). This applies to the fixed lower rim even if the lower interior moves, and to the whole lower sheet when that sheet is fixed.

At a vertex put \(x=F_0(i)\). If its displacement reaches \(b\), continuity gives a time at which \(F_t(i)=x+be\) for one unit vector \(e\). A fixed point with proven forbidden chord radius \(d\) imposes
\[
 -2b(x-a)\cdot e\le |x-a|^2+b^2-d^2.
\]
These halfspaces enter the same direction problem as the upper path balls. This use of an actual first crossing is important since the complement of a ball need not contain the straight segment between two feasible positions. \(b\) can be taken from the already certified triangle thresholds, so a uniform vertex conclusion implies the complete material bound by the same interpolation argument.


The direction inequalities use the same integer grid and a \(2.1\,10^{-6}\) position allowance for each snapped physical point. The original stored rim path bounds were increased by .000676 plus position and rounding allowances, using the existing directed graph audit. Surviving trial directions select further genuine fixed feet. A surviving direction only leaves the vertex unresolved.

| Fixed part | Upper-height condition throughout the motion | Excluded upper vertices out of 15,841 | Unresolved upper triangles out of 31,520 |
| --- | --- | ---: | ---: |
| Exterior | None | 10,017 | 11,811 |
| Exterior and lower reflected initial cap | None | 10,467 | 10,924 |
| Exterior and lower centrally inverted initial cap | None | 10,495 | 10,870 |
| Each of these three choices | \(z\ge.225\) | 13,233 | 5,379 |

The real upper pole still has a downward direction surviving all six tests. For a fixed lower cap in \(z\le-.315\), any upper cap in \(z\ge.225\) has upper-to-lower separation at least .54. Its local focal bounds, ordinary same-cap contacts, fixed-exterior contacts and full first form still require verification. [Directed two-sided first crossings](https://github.com/Rogerhu12/math-research-public/actions/runs/48843934020) · [Source](../scripts/r940_exclude_first_crossing_of_the_hu_displacement_sphere_with_both_sides_of_every_path_to_the_fixed_exterior.py). The ZIP with all unresolved material labels has SHA256 6726ce5a3b32388b52927a54058f6dcf893d1a5d6ccfb537b07b269b2563a5eb.


## A single rigid comparison on the whole sphere when the lower cap is fixed

Keep the same true upper initial cap, fixed registered exterior, all-time metric window and reach. If the lower cap is its equatorially reflected or centrally inverted initial copy and is fixed pointwise, an arbitrary upper-cap motion under these conditions satisfies
\[
 \delta_{\rm mat}<0.810\le .30D_0 .
\]
There is no height or graph condition on the moving upper cap. One comparison works at every time. Translate the entire initial sphere by \(d=(0,0,-5/8)\) for a reflected lower cap, or \(d=(0,0,-1/2)\) for a centrally inverted lower cap. The fixed lower cap and exterior pay exactly \(|d|\).

For a true upper vertex \(i\) retain the previously certified incident-face threshold \(b_i\). Initially \(|F_0(i)-(F_0(i)+d)|=|d|<b_i\). A crossing therefore has \(F_t(i)=x_i+d+b_ie\), \(|e|=1\). Each fixed anchor \(a\) bounds this point from above by the original material path length. Its exclusion radius from below is computed from the **untranslated initial pair** \(x_i,a\); the comparison shift appears only in the center of the tested shell. For every fixed lower foot, the initial separating annulus gives the stronger lower bound \(2r\). On the numerical sphere the redundant floor \(-5\) already follows from the certified initial coordinates, \(|d|\le .625\) and \(b_i\le.810\). Subtracting the same \(d\) at each vertex and its projected face point leaves the variance transfer of the earlier proof identical. The rim ribbon costs less than \(.083350+|d|\).

| Lower initial cap fixed throughout | Upper height throughout | Comparison translation in \(z\) | Excluded upper vertices | Upper triangles unresolved |
| --- | --- | ---: | ---: | ---: |
| Equatorial reflection | unrestricted | \(-.625\) | 15,841 / 15,841 | 0 |
| Central inversion | unrestricted | \(-.5\) | 15,841 / 15,841 | 0 |
| Either fixed lower cap | \(\ge .225\) | \(-.046875\) | 15,841 / 15,841 | 0 |

The unrestricted reflected case exhausted 1,006,420 integer boxes. Each full pass used one fixed shift for the entire cap. For the centrally inverted lower cap the initial pass left 18 vertices incident to 102 triangles. At these 18 vertices all 15,841 actual fixed lower feet and both hard rim tests entered the halfspace system. The same half-unit translation excluded all remaining directions. The previous 15,823 completed vertices and their exact thresholds carry over without a change of center. The two unrestricted rows exclude the requested material amplitude for either specified fixed lower cap. [All eighteen retained sites and all fixed lower feet](https://github.com/Rogerhu12/math-research-public/actions/runs/48867025989) · [Source](../scripts/r940_certify_the_eighteen_remaining_material_stations_for_the_same_half_unit_translation_of_the_hu_sphere.py). Independent motion of both chiral caps requires further constraints. [Complete directed test and unresolved labels](https://github.com/Rogerhu12/math-research-public/actions/runs/48860979665) · [Reproduction source](../scripts/r940_certify_the_hu_material_amplitude_against_one_common_translation_of_the_entire_fixed_lower_sheet.py). The saved vertex-list archive has SHA256 3ec2fb87457f182c32f053413a932616291179720b9786b80a55f872b738fef8.


## A quantitative departure from reflected motion

Keep the original initial cap and registered exterior and allow both terminal caps to move independently. Write \(S(x,y,z)=(x,y,-z)\), let \(U,L\) be their terminal images, and put \(\eta=d_H(U,SL)\). This distance uses the two images without matching their individual material points. The true distance between any upper and lower point is at least \(2R=.54\): the material route must traverse the fixed exterior and the exterior contribution alone is longer than \(\pi R\), as in the directed two-sided crossing test above. For \(\eta<2R\), every upper point at height \(z\) has a lower point at chord distance at most \(2|z|+\eta\). Thus \(|z|\ge R-\eta/2\). Connectedness and the positive rim give \(z\ge R-\eta/2\) throughout \(U\); the lower cap obeys the reflected inequality. In particular, an upper point reaching \(z=.225\) requires \(\eta\ge.09\).

For the actual 15,841 registered initial vertices the stored minimum height of .315 and the proved coordinate allowance give the lower bound \(H=.314998\). For each actual upper terminal vertex \(y\) and its initial position \(x\), form the comparison point \(y'=x+\lambda(y-x)\), where \(\lambda=(H-R)/(H-R+\eta/2)\). Both endpoints of that segment satisfy every upper path ball about the fixed true rim; \(y'\) has height at least \(R\). The first directed test in this article therefore gives \(|y'-x|<b_i\), where \(b_i\le .810\) was the threshold at this vertex. The vertex-to-surface estimate is applied to the actual terminal vertices \(y\). Its certified incident-face correction had a further \(10^{-6}\) allowance at every vertex, so
\[
 \sup_p |F_1(p)-F_0(p)|\;\le\; .809999+\frac{.810}{2(H-R)}\eta
 \;<\; .809999+9.001\,\eta\qquad (0<\eta<.54).
\]
The fixed exterior contributes zero displacement. The same bound below follows by reflection (and a horizontal half-turn when the initial copy is centrally inverted). Hence \(\eta\le10^{-7}\) excludes the required material amplitude. The comparison points are used only inside convex path balls; no auxiliary surface or tightened terminal reach is assumed.

## Moving the centrally opposite caps through the midplane

Keep the hard side and take the lower cap to be the negative of the moving upper cap in centered coordinates. The upper cap starts from the recovered chiral initial sphere. Its radius is below 1.106977. This bound uses the 15,841 previously enclosed vertices, integer upper square roots of their squared radii, the original vertex allowance, and the .00116 closest-projection allowance for the material triangles. The hard side retains its separate diameter estimate. The computation uses the existing whole initial diameter ceiling 2.774474.

For an antipodal pair the larger of the two registration errors is at least its value at zero translation. Suppose the common rigid error were at most \(b\). Reflection in the equatorial plane fixes the hard equator pointwise. After composing an improper registration with this reflection, the resulting rotation has angle at most \(2\arcsin(b/2.70)\). Indeed a horizontal unit vector perpendicular to its rotation axis attains the full displacement on the true hard equator of radius at least 1.35. For a true initial mark \(x\) and terminal mark \(y\), let \(x_s=(x_1,x_2,sx_3)\) and \(\beta_s=\angle(x_s,y)\). Each sign therefore gives the necessary inequality
\[
 |x|^2+|y|^2-2|x||y|\cos[(\beta_s-2\arcsin(b/2.70))_+]\le b^2
\]
for its corresponding registration. This test uses one rotation and translation for the entire closed surface.

The new field displaces each recovered upper latitude by \(t^2(3-2t)\chi(r)d\) and takes its central inverse below. The cutoff is constant near the pole and has zero position and first two derivatives at the hard rim. Twelve of 48 actual terminal changes exceeded the two-sign target on the sampled marker. One gave \(x=(.01646636,-.00001786,1.00440023)\), \(y=(.00041215,.37999978,0)\) and a material lower estimate .83834675, above .8323422. The independent eleven-time, 149-angle evaluation found relative Gram error 3.747403, focal ratio 76.425, antipodal foot ratio 305.3564 and an actual sampled inter-cap chord of .00164734. These failures preclude using this terminal installation for continuation with the required metric and tube. The wider-spaced sample had missed the strongest contacts. [Physical installation and evaluation](../scripts/r940_move_both_opposite_hu_caps_across_the_slab_and_test_a_common_rigid_motion_on_the_actual_material_marks.py) · [Candidate arrays](https://github.com/Rogerhu12/math-research-public/actions/runs/48875537390), ZIP SHA256 7b1922f97af9da179085a959d74eaed368a6c8b715857b92c185dda642b9dd8d.

### Moving both caps by an invertible deformation of space

For a unit horizontal axis \(a\), radius \(s=|x|\), and constant \(\alpha\), let \(\Phi_\alpha(x)\) rotate \(x\) around \(a\) by \(\alpha\chi(s^2)\). The cutoff is one on the inner closed ball and zero outside radius 1.059, with two vanishing derivatives at each join. The radius is invariant and \(\Phi_{-\alpha}\) is the exact inverse. Oddness preserves the central pairing of the moving caps, and the hard annulus is fixed. A centrally symmetric compact surface has diameter \(2\max|x|\), so applying this field at time zero also preserves the original diameter exactly. The comparison metric in each trial was induced by its own new initial surface.

Eighteen of 144 motions exceeded the material threshold in the equator-and-marker test. The selected motion changed the two endpoint angles by \(-.86\) and \(+.86\) radians, giving a lower material estimate .95722763. The initial and terminal positions extend to a continuous spatial motion by changing the rotation angle along the original moving upper field. All six spatial jets were reconstructed. Applying the explicit inverse to the tested jets recovered them to relative error \(7.22\times10^{-14}\). On 12 independent times and 151 angular stations, the new complete relative Gram error reached 296.0763, the focal ratio 159.7253 and the opposite-cap foot ratio 14.07394. An inter-cap chord had length .03252647. These measurements rule out this selected change at the prescribed tube radius. [Implementation](../scripts/r940_transport_the_actual_chiral_hu_caps_through_one_odd_ambient_rotation_with_a_variable_initial_surface.py) · [Actual fields](https://github.com/Rogerhu12/math-research-public/actions/runs/48876493190), ZIP SHA256 2477bd8d8afe9aef26093dde7da7e022f09ee2ed9a0bbcef7b91d292896bfaaf.

### The signed support-area test with an overhang below the rim

Suppose the embedded upper disk meets the plane \(z=H\) only inside the closed rim radius \(R\) and every point of height \(z\ge H\) projects into that disk. Assume the true rim joins the flat open exterior with the matching orientation and jets. Then attaching that planar exterior gives a proper embedded oriented plane. An interior point \(p\) with \(z_p=H-\Delta\) produces an interior minimum of \(z-v\cdot x\) for every \(R|v|-v\cdot p_{xy}<\Delta\). Each such minimum has height below \(H\), because the inequality is strict on the rim and every point of height at least \(H\) projects into the closed rim disk. The ray from the minimum in the direction opposite \((-v,1)\) stays strictly below its supporting plane and below \(H\). It reaches the lower component of the extended surface, which agrees with the lower component of the horizontal plane at infinity. Thus the oriented normal at the minimum points toward \((-v,1)\). Almost every such slope gives a positive-definite point, by the area formula for the Gauss map. This makes the earlier material invariant \(P\) applicable even when the cap below the rim has overhangs. A cap contained in the centered ball of radius \(\sqrt{R^2+H^2}\), with \(H>0\), meets the needed projection conditions.

For \(|p_{xy}|>R\) the slope integral has integrand \(F(d)=1-d_+/\sqrt{d_+^2+\Delta^2}\), with \(d=R-|p_{xy}|\cos\theta\). Pair opposite directions. When both arguments are nonnegative, convexity gives \(F(d)+F(2R-d)\ge2F(R)\). If one is negative, the sum is at least one, which is at least \(2F(R)\) for \(\Delta\le\sqrt3R\). Thus the same lower bound \(P\ge2\pi(1-R/\sqrt{R^2+\Delta^2})\) holds throughout this range. Without the orientation argument the same calculation bounds the mass of both definite signs combined.

### The initial diameter and material points on the rounded side

The smooth convex core has height .05. If its maximum radius is \(s\), its horizontal supporting normal gives maximum radius \(s+.29<1.351\) on its .29-parallel. Every point on the hard part therefore has centered norm at most \(\sqrt{1.061^2+.025^2}+.29<1.351295\). Together with the complete soft-cap bound 1.106977 this yields
\[
 2.70\le D_0 < 2.702590,\qquad .30D_0 < .810777 .
\]
The earlier numerical tests used the larger proven diameter ceiling. The severe focal and antipodal failures of both tested crossings persist for every required radius at least .27.

The equatorial radius of the rounded hard side can exceed 1.35. Its lower bound suffices for the rotation-angle estimate. The 80 equatorial stations in the earlier first-crossing halfspace calculations were treated as true points of radius exactly 1.35, with a coordinate allowance \(2.1\times10^{-6}\). The whole-side construction alone does not justify that accuracy. The anchored upper-path test with a .270 slab floor uses genuine rim material and remains valid. The seven full covers below use just the two true rims and, when the lower sheet stays fixed, true lower-sheet vertices. [Material-feet calculation](../scripts/r940_use_only_true_rim_feet_and_test_the_radius_window_on_both_moving_hu_caps.py).


### Certified positive-definite Gaussian area on the chiral initial disk

Let \(V=X_r\times X_u\), \(J=|V|\), and \((b_{11},b_{12},b_{22})=V\cdot(X_{rr},X_{ru},X_{uu})\). The density restricted to the upward-oriented positive-definite part is
\[
 {\bf1}_{b_{11}>0,\ b_{22}>0}
 \frac{\max(0,b_{11}b_{22}-b_{12}^2)}{J^3}.
\]
The orientation here agrees with the ordered \(r,u\) coordinates continued from the fixed planar rim. Both signs of \(II\) need to be distinguished. Outside the deformed two-lobe interval the old circular profile and its rigid core have nonpositive oriented angular curvature, so they contribute zero.

The whole interval estimate uses the saved quintic Cartesian controls, their de Boor derivatives and the analytic-germ radial core. On each radial band the derivative-control polygon of the next degree bounds radial spline variation from the midpoint. The trigonometric coefficients include both the turning frame and the two ordinary angular derivatives. The cross product and the quadratic numerator are enclosed on each full angular arc. An undecided sign contributes the positive upper bound. The two covers were:

| Continuous material cells | Upper bound on \(P\) | Lower bound on \(J^2\) in the nonradial interval |
| ---: | ---: | ---: |
| 258,494 | .370834699 | .00282758 |
| 1,385,456 | .216462564 | .00297070 |

In the finer cover the squared horizontal radius of the initial nonradial part is at most 1.093119. An exactly isometric continuous motion keeps \(P\) fixed. If an upper cap with this initial metric satisfies the rim-plane projection conditions above, the lower bound for a depth \(\Delta=.315-.02932\) is strictly larger than .216462564. Consequently its minimum height is greater than .02932 at every such time. In particular the cap cannot reach the zero plane under these conditions. The claim concerns exact isometry; a single relative Gram error tolerance gives no pointwise second-jet identity. [Positive-definite Gauss-area enclosure](../scripts/r940_certify_the_total_gauss_area_of_the_upward_definite_part_of_the_actual_chiral_hu_initial_disk.py) · [Actual enclosure](https://github.com/Rogerhu12/math-research-public/actions/runs/48878285657), ZIP SHA256 3b421f10252491a313bf097d98172aa36444cba9af4bc5c8d514fd6448fa0fc4.

### The oriented area also constrains frozen refinements with a crossing at a varying time

Fix the actual \(C^2\) initial embedding \(X_0\), its induced metric \(g\), the registered rim and a common lower reach \(r>0\). Consider continuous movies starting at \(X_0\) whose whole-space, whole-time relative Gram errors \(\epsilon_j\) tend to zero. To make the height hypothesis closed under uniform limits, assume, for example, that the entire upper disk projects inside the closed rim disk, also at the proposed crossing. More generally it suffices that the limiting crossing disk satisfies the rim-plane conditions of the preceding section. A crossing at height at most .02932 in every movie is then impossible. This statement allows the crossing times to depend on \(j\).

The fixed waist anchors the maps in world space. All frames are equi-Lipschitz and their values have a common compact bound. Each movie traces a nonempty compact connected set in the uniform topology on material maps. A subsequence of these sets has a Hausdorff limit in the compact closure of all frames. This limit is connected and contains \(X_0\). Every member \(F\) is a uniform limit of selected frames. The [ambient chord compactness argument](R940-one-global-mean-curvature-equation-characterizes-the-frozen-metric-sphere-carrier.md) gives
\[
  2r\sin\!\min\{d_g(p,q)/(2r),\pi/2\}\le |F(p)-F(q)|\le d_g(p,q).
\]
In particular the material map is injective and lengths of rectifiable material curves are preserved, by subdividing each curve into arbitrarily short pieces. The converse chord bound gives reach at least \(r\).

Here \(g=X_0^*e\) requires only \(C^2\) regularity of the initial world for the compactness step. In the graph of \(X_0\) over its tangent plane at \(p\), take the two material points \(q_\pm\) with tangent-plane coordinates \(\pm hv\), \(|v|=1\). The radial graph slopes are \(O(h)\), so \(d_g(p,q_\pm)\le h+Ch^3\), while \(d_g(q_-,q_+)\ge2h\). The parallelogram identity and the chord bound give
\[
 |F(q_+)+F(q_-)-2F(p)|^2
 \le 4(h+Ch^3)^2-4r^2\sin^2(h/r)=O(h^4).
\]
When using a fixed regular \(C^2\) chart, its symmetric coordinate endpoints have tangent-plane projections that differ by \(O(h^2)\) from the corresponding opposite vectors; the uniform Lipschitz bound absorbs this difference. The second-difference estimate, local mollification and polarization give a uniform \(C^{1,1}\) bound on every smaller chart for the maps in the limiting set. Thus convergence *within this set* in \(C^0\) implies convergence in \(C^1\).

At an interior point \(p\) of a smooth initial cell with \(K_g(p)>0\), all these exact isometries are smooth on a smaller positive disk by [the positive-curvature interior theorem](R940-regularity-of-an-exact-weak-limit-on-positive-disks-noncharacteristic-negative-annuli-and-their-parabolic-seams.md). Their oriented second forms there have a definite sign. This sign is locally constant as the map varies in the limiting set. Indeed, use the oriented tangent plane at \(p\) of one map as a projection plane. All sufficiently \(C^1\)-close maps are graphs on a common smaller Euclidean disk. Each graph has Hessian of the same definite sign throughout that disk. A uniformly convergent sequence of convex graphs is convex, and a sequence of concave graphs is concave. A strictly convex limiting graph cannot also be concave, and conversely. The common orientation is the material orientation fixed at the rim. Connectedness now forces the initial sign at every such \(p\). This sign refers to the orientation of the surface; the normal need not point vertically at every material point.

The initial spline and analytic pieces have only finitely many seam curves. In each limiting map these curves have a Gauss image of area zero by the \(C^{1,1}\) bound. On the smooth material cells the weak Gauss equation gives \(K_g\) almost everywhere and the Lipschitz Gauss-map area formula applies. Points of zero Jacobian and points where the Gauss map is not differentiable have image of area zero. At almost every slope used by the preceding supporting-plane test, a minimizing point with nonzero Gauss Jacobian has definite second form of the specified orientation. It follows that the same .216462564 upper mass applies to every limiting frame. A uniformly convergent subsequence of the crossing frames would have a point at height at most .02932, contradicting the strictly larger supporting-plane lower mass at that depth. No common modulus of continuity in time is needed. This compactness obstruction supplies no numerical lower bound at a prescribed finite \(\epsilon\).

### A shared normal at a maximum of the material displacement

Fix a comparison translation \(a\). At the first time the maximum of \(|Y(p)-X(p)-a|\) over the whole closed material surface reaches some \(b>0\), let \(p\) be a maximizing material point and \(e=(Y(p)-X(p)-a)/b\). Its material differential vanishes, hence \(dY^\top e=dX^\top e=u\) in the same coordinates. If \(\ell G_X\preceq G_Y\preceq hG_X\), set \(s=|e\cdot N_X|^2\). The oriented unit normals, with either choice of sign, satisfy
\[
 \max\{0,1-(1-s)/\ell\}\le |e\cdot N_Y|^2
 \le\min\{1,1-(1-s)/h\}.
\]
Indeed \(u^\top G_X^{-1}u=1-s\) and \(u^\top G_Y^{-1}u=1-|e\cdot N_Y|^2\). If both positions are compared to a third material metric at error \(\epsilon\), the factors are \(\ell=(1-\epsilon)/(1+\epsilon)\), \(h=1/\ell\).

At that actual extremum all fixed hard feet \(A_j\) must admit *one* unit vector \(n=N_Y(p)\) satisfying \(|n\cdot d_j|\le |d_j|^2/(2r)\), where \(d_j=X(p)+a+be-A_j\). Additional feet are allowed whenever the same pointwise relation to \(Y(p)\) is known, for example its antipodal image in a registered centrally inverted pair. For any real coefficients \(\alpha_j\),
\[
 |e\cdot n|\le \left|e-\sum_j\alpha_jd_j\right|
        +\sum_j|\alpha_j|\,|d_j|^2/(2r).
\]
Thus a single set of coefficients can exclude a full direction box. If the direction box is within \(\delta_e\) of \(\bar e\) and every true \(d_j\) is within \(b_j\) of \(\bar d_j\), the right side is at most
\[
 \left|\bar e-\sum_j\alpha_j\bar d_j\right|+\delta_e+
 \sum_j|\alpha_j|\left[b_j+\frac{(|\bar d_j|+b_j)^2}{2r}\right].
\]
One must enclose the initial normal and initial position at the actual maximum. An isolated stored vertex attaining its own displacement threshold need not have a stationary material derivative. For a projected triangular face one may take the nearest of its three vertices as in the covering proof. Its Euclidean distance from \(X(p)\) is at most \(\mu+t_{\max}\). The corresponding intrinsic arc and initial normal change are bounded using the old reach. These errors enter the lower normal bound and \(b_j\) before testing a direction box. The existing vertex-only first-crossing computations use the original position inequalities.

### The required change in normal at a nontranslated elliptic peak

Fix two exact isometries \(X,Y\) of the same metric, in an oriented positive-curvature material cell where their second forms have the same definite sign. This holds for the exact connected family above. Suppose \(b=\max_M|Y-X-a|>0\) is attained at an interior point \(p\) of the cell; put \(e=(Y(p)-X(p)-a)/b\). If \(e\cdot N_X\) and \(e\cdot N_Y\) have the same nonzero sign, \(Y=X+a+be\) on a neighborhood of \(p\). In fact \(f=e\cdot Y\) and \(h=e\cdot X\) satisfy the same height equation
\[
 \det\nabla_g^2 h=K_g\det g\, (1-|dh|_g^2).
\]
The Hessians \((e\cdot N)II\) are on the same definite branch. Subtracting the equations gives a homogeneous linear elliptic equation for \(f-h\), with the averaged cofactor as principal matrix and no zeroth-order term. The strong interior maximum principle makes \(f-h\) constant on a neighborhood. There the bound on the full vector norm forces equality of the three coordinates after the one translation.

If the frames are real analytic on the cell, the conclusion also holds when \(e\) is tangent. In that case \(e\) is tangent for both maps by the first-derivative identity above. Along any material geodesic through \(p\) the second derivative of the squared displacement there equals \(2|dY(v)-dX(v)|^2\). It must be nonpositive, so the two tangent frames agree. Their oriented normals also agree. Differentiating once more along this geodesic and using the vanishing of the third derivative at a maximum with zero second derivative yields
\[
 B_Y(v,v)B_Y(v,w)=B_X(v,v)B_X(v,w),\qquad dX_p(w)=e .
\]
Each definite binary quadratic is irreducible over the reals; neither linear factor is zero identically. The quadratics must be proportional, the squared factor must be one, and their common definite sign selects equality. Thus the displacement after subtraction of its constant value vanishes through order two.

For clarity, write this last displacement in the initial moving tangent plane plus the initial normal, with covariant tangential coefficients \(Z_i\) and normal coefficient \(\varphi\). Use linear material coordinates centered at \(p\) in which \(B_X(p)=sI\), \(s=\pm1\). If there is a first nonzero homogeneous jet of degree \(m\ge3\), its tangential part solves the homogeneous Euclidean Killing equation, so it vanishes. Its normal part \(\varphi_m\) is nonzero. The order \(m\) term of the exact metric identity is
\[
 \operatorname{sym}D Z_{m+1}=s\varphi_m I .
\]
Products of two displacement derivatives have order at least \(2m-2>m\). These plane equations give the Cauchy–Riemann equations for \(Z_{m+1}\) and the compatibility equation \(\Delta\varphi_m=0\). In the fixed world direction \(e\), the order \(m+1\) term equals \(w\cdot Z_{m+1}-s(w\cdot x)\varphi_m\). Both terms have zero circular mean because \(m\ge3\). Their difference is nonzero: if it vanished identically, differentiation in direction \(w\) and the strain identity would give \((w\cdot x)\partial_w\varphi_m=0\). A nonzero homogeneous harmonic polynomial of degree at least two cannot be constant along this direction. The nonzero zero-mean term takes both signs, contradicting the maximum. Analyticity now gives the translation throughout the component. The tangent-case assertion here is restricted to the analytic frames.

Consequently a genuinely nontranslated maximum on such an analytic elliptic cell requires
\[
 e\cdot N_Y=-e\cdot N_X\ne0,\qquad (e\cdot N_X)B_X\succ0,\quad(e\cdot N_Y)B_Y\prec0 .
\]
The equal absolute projections follow from stationarity and the common metric. The reverse definite signs would give a strict minimum of the height difference. In particular the angle between the two oriented normals is at least \(2\arcsin |e\cdot N_X|\).

There is also a direct thickness restriction on the needed terminal normal. For the properly extended upper disk above, suppose \(z(p)\le H\), \(n_z(p)<0\). A downward vertical ray starting at \(p\) enters the positive side of this oriented plane. Far below the entire disk it lies in the negative side. It therefore meets the actual upper disk again at a strictly lower height; the added plane of height \(H\) cannot furnish this second point. The reach inequality at \(p\) gives
\[
 z(p)-\min_{\rm upper}z\ \ge\ 2r\,(-n_z(p)).
\]
The downward-normal requirement and the .02932 height floor act on the same terminal point. For instance, if the initial normal is vertical upward and \(e_z<0\), the required projection \(e\cdot N_Y=-e_z\) implies \(n_z\le1-2e_z^2\) by a scalar projection on \(e^\perp\). Thus \(z(p)-.02932\ge .54(2e_z^2-1)_+\) at a nontranslated analytic elliptic maximum of this type. For an actual tilted initial normal use \(m=-e\cdot N_X\); the greatest possible terminal vertical component is \(m e_z+\sqrt{(1-m^2)(1-e_z^2)}\). A material mark need not be a maximum. These conditions identify the normal and positional loads for a proposed cap and do not supply an isometric completion by themselves.


All downward directions give a sharper geometric inequality. If \(w_z<0\) and \(n\cdot w>0\), the ray \(p+\lambda w\) enters the positive side and eventually returns to the negative side. For \(z(p)\le H\) its next intersection is on the actual upper cap. Reach gives \(\lambda\ge2r(n\cdot w)\) and hence \(z(p)-z_{\min}\ge 2r(n\cdot w)(-w_z)\). For \(n\ne e_z\), choose \(w=(n-e_z)/|n-e_z|\). The resulting bound, also immediate if \(n=e_z\), is
\[
 \boxed{\,z(p)-z_{\min}\ \ge\ r(1-n_z(p))\,}.
\]
Above \(H\) the upward ray in direction \(-w\) instead gives \(z_{\max}-z(p)\ge r(1-n_z(p))\). Either one-sided bound holds on the other part of the cap whenever the ray meets the rim plane inside the disk and hence misses the added exterior. These comparisons concern the true support balls of the original embedded cap.

For the certified Hu mass, every actual upper point below height .270 in an exact motion satisfying the projection hypothesis must therefore have \(n_z>1-(.270-.02932)/.27>.10859\). At a nontranslated analytic elliptic peak with vertical upward initial normal one obtains \(z(p)-.02932\ge .54 e_z^2\) for \(z(p)\le H\). More generally replace \(n_z\) by the largest value compatible with \(e\cdot N_Y=-e\cdot N_X\), as calculated above. The physical-pose search takes its initial normal and Gaussian curvature from the registered Cartesian two-jet at each proposed material mark and evaluates the low cap aperture and both signs of each contact on every newly constructed frame.

### The two genuine rim circles and a necessary radial change

Use only the registered circles of radius 1.06 at heights \(\pm .315\) for the hard-rim vertices. In the fixed-lower cases one can additionally use the true lower-cap material vertices. All cap coordinates, intrinsic paths, normal-ball inequalities, and source triangles have the same enclosures as in the all-material displacement proof above. The lower bound \(R_e\ge1.35\) for the outer side suffices for \(D_0\ge2.70\). The following independent covering uses no equatorial comparison balls at nominal radius 1.35.

| Upper and lower cap conditions | Vertical translation in the rigid comparison | Angular boxes | Unresolved source triangles |
| --- | ---: | ---: | ---: |
| Arbitrary upper cap, fixed mirrored lower cap | −.625 | 1,005,476 | 0 |
| Arbitrary upper cap, fixed centrally inverted lower cap | −.5 | 3,740,960 | 0 |
| Upper cap in \(z\ge .225\), fixed mirrored lower cap | −.046875 | 2,450,017 | 0 |
| Upper cap in \(z\ge .225\), fixed centrally inverted lower cap | −.046875 | 2,450,017 | 0 |
| Both caps free, registered material radii preserved | 0 | 398,017 | 0 |
| Both caps free, registered material radii vary by at most \(1/32\) | 0 | 423,913 | 0 |
| Both caps free, registered material radii vary by at most \(1/8\) | 0 | 542,161 | 0 |

Each row covers all 15,841 initial vertices and transfers the strict displacement bound to all source triangles. In the last three rows the only barrier feet are on the two true rims. The first-crossing argument applies independently to both caps and uses the same identity rigid motion in their material comparison. Thus, if the hard exterior stays registered, the permitted common-metric error and reach hold along the motion, and the required material amplitude is attained, some time and some registered material point satisfy
\[
 \bigl||F_t(p)|-|F_0(p)|\bigr|>1/8 .
\]
The norm uses the center of the fixed circular ports. In the two fixed-lower cases the rigid comparison instead gives uniform material displacement less than \(.810\le .30 D_0\) even with no height restriction on the upper cap. The more restrictive height rows allow the smaller comparison translation shown. The certified full-cover output is available from [the actual two-rim run](https://github.com/Rogerhu12/math-research-public/actions/runs/48877927153), ZIP SHA256 fcdb3c13dc0875923d1f09c5e91ea3cc177dc8d41df141cd82a380ca828a8b1f.

### Jointly changing the position and normal of both caps

On the actual 54-step plate and 25-layer velocity field, 176 material marks and 446,160 proposed displacements were tested against the circular exterior. The search retained three initially elliptic and three other marks and fitted 36 complete centrally opposite cap pairs. Each fit uses a smooth rotation and translation at every latitude. The independent calculation retains the radial and angular second derivatives and evaluates the metric, signed chord tests and focal ratios over ten times.

The best of these 36 candidates sends its chosen upper mark to \((.115232,.190813,.073887)\) and realizes the prescribed terminal normal there to floating-point precision. Its sampled signed material lower bound is .82498398. The all-time independent peaks are 2.50961143 for the relative metric, 18.38842 for the focal ratio, 33.53015 for opposite-cap chords, 18.12049 for same-cap chords, and .957913 for fixed-rim contacts. The closest sampled antipodal-sheet chord is .01601646.

The sampled terminal displacement maximum instead lies at radial label .05638329 and angular index 59 of 64. Its displacement is .95555396, its initial Gaussian curvature is .09410797, and the old and new normal projections on the displacement vector are respectively −.974699 and −.974729. This identifies a second material location and an opposite-cap contact that a single prescribed mark leaves uncontrolled. A continuum maximum was not certified for this numerical candidate. The saved physical poses and all ten sections are available from [the actual 36-cap comparison](https://github.com/Rogerhu12/math-research-public/actions/runs/48885665550), ZIP SHA256 5145145a2ed3afadc8f99bcc29403f45af733cd94df321b7a1b23bc8325ad8c7.

### The centered interior ball and its outward rolling centers

Let \(S\) be a compact embedded closed surface of reach at least \(r\), and let \(d=d(0,S)>0\). If \(d_H(S,-S)\le\eta<r\), take any minimizing \(p\) and put \(c=p-rp/d\). The line through \(0,p\) is normal at \(p\); the open ball \(B(c,r)\) is disjoint from \(S\). Choose a point of \(S\) at distance at most \(\eta\) from \(-p\). The triangle inequality gives
\[
 |2d-r|=|-p-c|\ \ge r-\eta .
\]
Consequently \(d\le\eta/2\) or \(d\ge r-\eta/2\). For a Hausdorff-continuous family with the same \(r,\eta\), initially enclosing \(0\) at distance at least \(r\), continuity selects the second interval throughout. This gives an interior ball of radius \(r-\eta/2\) and, at every genuine outer normal,
\[
 |Y(p)+rN(p)|\ \ge\ 2r-\eta/2 .
\]
Indeed the open outer rolling ball cannot meet the interior ball. The conclusion is equivariant under translating the chosen center; a continuous moving center is also allowed if the symmetry estimate uses that center throughout.

For a centrally symmetric embedded sphere with \(0\) off the surface, its bounded closed region is a topological ball. Central inversion maps this ball to itself. Its only possible fixed point is \(0\), so Brouwer's theorem puts \(0\) inside. The two antipodal nearest feet then give \(d\ge r\) directly. In a centrally paired material sphere the antipodal labels are distinct, so injectivity excludes \(0\) from the surface. In the 36-configuration test above the selected mark already has radius less than .235, whereas the required rolling radius is at least .270. This single material point rules out the required tube on that actual configuration independently of the sampled chord search.

For a single embedded sphere the initial-time assumption can also be removed. With \(\eta=d_H(S,-S)<r\) let \(\pi\) be the nearest point projection onto \(S\), and \(f:S\to S,\ f(p)=\pi(-p)\). Then \(\pi((1-t)p-t f(p))\) deforms the identity to \(f^2\): the segment lies at distance at most \(|p+f(p)|\le\eta\) from \(S\). Hence \(f\) and \(\pi|_{-S}\) have degree of absolute value one. Deform \(-S\) to its projection along the normal fibers. For any point at distance greater than \(\eta\) from \(S\), the winding number is unchanged under this deformation. At an interior such point the result has absolute value one and is therefore one, using the outward orientation of the embedded sphere. At an exterior such point it is zero. Such inner points exist on every normal fiber at inward depth \(a\in(\eta,r)\). Thus both bounded regions have the same membership at all these points.

Suppose \(d\le\eta/2\). Choose a closest \(p\in S\) to 0. The normal line through \(p\) also contains \(-p\), including the case \(p=0\). For the outer normal \(N\) at \(p\), the segment from \(p-aN\) to \(p+aN\) has endpoints respectively inside and outside both surfaces. Its intersection with \(-S\) at \(-p\) has outward normal \(-N\). Any other intersection on that segment is at distance at most \(a+2d\le a+\eta<2r\) from \(-p\) on the same normal line. Either open rolling ball of \(-S\) rules out such a second point. A unique transverse crossing from inside to outside must have positive normal projection on the oriented segment; the actual projection at \(-p\) is negative. This excludes \(d\le\eta/2\), so the dichotomy gives \(d\ge r-\eta/2\).

Moreover \(-\overline\Omega\) lies within distance \(\eta\) of \(\overline\Omega\), since farther exterior points are exterior to both regions. Clamp that neighborhood into \(\overline\Omega\) by the identity inside and the unique nearest boundary projection outside. Compose the clamp with inversion. Brouwer on the bounded closed topological ball gives a fixed point \(x_*\in\overline\Omega\) with \(2|x_*|\le\eta\). Its segment to 0 stays strictly away from \(S\) by the preceding estimate, so 0 is inside. Thus \(B(0,r-\eta/2)\subset\Omega\), and all its outward rolling centers obey the preceding bound, directly from that snapshot. For the reported material point, already using the proven lower radius .270, the measured deficit in \(|y|\) is .03516 and the deficit in \(|y+.270 n|\) is .13029.

There is a direct localization of any sufficiently low part of the upper cap. Let \(h\ge0\) be a valid lower bound for its minimum and assume the proper planar extension used in the downward-ray argument. At a point \(y=(y_h,z)\) with \(h\le z\le H\), that argument gives \(n_z\ge k=1-(z-h)/r\). In the centrally symmetric case the interior-ball test gives \(|y|\ge r\) and \(|y+rn|\ge 2r\). If \(z<(r+h)/2\), then \(k>z/r\ge z/|y|\). Maximizing \(y\cdot n\) over unit normals with \(n_z\ge k\) takes \(n_z=k\), with horizontal part parallel to \(y_h\). Since \(z+rk=r+h\), this implies
\[
 |y_h|\ge \sqrt{4r^2-(r+h)^2}-\sqrt{r^2-(r+h-z)^2}.
\]
For \((r+h)/2\le z\le r\) the centered inball gives \(|y_h|\ge\sqrt{r^2-z^2}\). At an actual lowest soft point below the rim, the downward-ray bound with the true minimum forces \(n_z=1\). Its horizontal radius is therefore at least \(\sqrt{4r^2-(r+z_{\min})^2}\) whenever \(0\le z_{\min}\le r\). For the true Hu data \(r=.27,h=.02932\), every material point at height .05 has horizontal radius greater than .34582, and every point at .10 has horizontal radius greater than .26732. A true minimum at or below .10 requires horizontal radius greater than .3933. These height bounds use the exact common-metric height floor in the stated proper-extension regime; the centered-ball inequalities themselves use only reach and central symmetry.

### Eliminating a whole ring of fixed rolling centers

For a candidate soft point \(y\), outer normal \(n\), and a fixed opposite center \(o\), the signed test
\[
 |y+\sigma r n-o|\ge 2r
 \quad\Longleftrightarrow\quad
 \sigma(y-o)\cdot n\ge (3r^2-|y-o|^2)/(2r)
\]
holds for either \(\sigma=\pm1\). The centered interior ball in the preceding section supplies another such condition with \(o=0,\sigma=+1\) in the symmetric case. At a true elliptic displacement peak let \(n\cdot e=m\) as above. Every nonnegative set of weights summing to one and all signed rows \(a_i\cdot n\ge b_i\) must satisfy
\[
 \sum_i\lambda_i b_i\le m e\cdot A+\sqrt{1-m^2}\,|A-(e\cdot A)e|,\qquad A=\sum_i\lambda_i a_i .
\]
Separation of convex sets gives the converse for the closed disk of projected normals; a unit normal additionally has to meet its boundary circle. The resulting two-dimensional infeasibility can be witnessed by at most three convex sets, counting the disk if it participates.

For a true complete horizontal circle of opposite centers with radius \(s\) and axial center \(o_c\), all its tests reduce to one
\[
 |y-o_c|^2+s^2-3r^2+2\sigma r (y-o_c)\cdot n
 \ \ge\ 2s\,|y_h+\sigma r n_h| .
\]
Here the horizontal origin is on the circle's axis. The left side must be nonnegative. Parametrize the possible terminal normal by \(n=me+\sqrt{1-m^2}(a\cos\phi+b\sin\phi)\). The sign of the left side and the sign after squaring are trigonometric polynomials of degree at most one and two respectively. Under \(v=\tan(\phi/2)\) their denominators are positive and the two numerators have degrees at most two and four. All hard circles and the inball therefore reduce to one ordinary real sign problem in one variable including the missing point \(\phi=\pi\). The same physical normal must serve every circle and both signs. At \(|m|=1\) it is fixed. The required data are positions and signed normals of genuine hard material, including any axial offset in \(o_c\).

### Separating the material witness from the low latitude

A new finite calculation on the actual registered chiral initial surface allows the macro marker to lie above the rim and assigns the low excursion to an independent latitude. On 176 actual marks it tested 624,624 endpoint offsets. The signed macro, height, projected radius and central-inball point conditions retained 18,092 offsets. The measured initial intrinsic paths to the true anchors reduced these to 19. None of the tested normals at these 19 sites simultaneously met the centered exterior-ball, fixed-rim chord and oblique rolling margins. No new physical cap was selected by this finite direction search. The conclusion is specific to its mark, displacement and normal grids; continuous direction elimination uses the inequalities above. The stored candidate test is available in [the two-site physical run](https://github.com/Rogerhu12/math-research-public/actions/runs/48887296102), ZIP SHA256 dc25e3973ba979926f5e0adaa4faf59045d8aa0b53b9150383c47b4a787198d7.

### Full Cartesian changes of both attained caps

Start from the saved 36-pose winner. Two independently scaled smooth vertical material profiles move the upper soft cap, with the opposite changes on the paired lower cap. Next apply a single odd horizontal map and a positive vertical scale depending on horizontal position, together with an odd horizontal height field. In horizontal complex coordinates \(w\), put \(u=|w|^2/R^2,\ \chi=(1-u)_+^3,\ R=1.055\). The horizontal map is \(w\mapsto (1+a\chi)e^{i\chi(b_0+b_1u)}w\). Its radial derivative is \(1+a(1-u)^2(1-7u)\) inside the disk and one outside. The interval \(-1<a<49/32\) makes this derivative strictly positive. The two independent material lifts can change the cross-cap position before the common spatial map. For each new position the material longitude and its two radial/angular first derivatives point to the same initial material point. Both tangent rows enter the three relative Gram entries. On the 149-angle independent evaluation the recovered parent agrees with the earlier arclength formula within \(1.16\times10^{-14}\). The nontrivial spatial map's Cartesian directional first and second derivative checks give relative differences \(3.77\times10^{-9}\) and \(6.25\times10^{-9}\).

| Physical coefficients | Relative Gram peak | Focal ratio | Opposite-cap ratio | Same-cap ratio | Terminal maximum sampled displacement |
| --- | ---: | ---: | ---: | ---: | ---: |
| Restored 36-pose winner | 2.509300 | 18.19024 | 35.35323 | 18.14565 | .955554 |
| First complete spatial fit | 1.789162 | 6.10547 | 1.13365 | 6.08635 | .708542 |
| Second complete spatial fit | 2.052871 | 5.25949 | 1.13468 | 5.24426 | .678280 |
| Third complete spatial fit | 2.086272 | 4.94283 | 1.20535 | 4.89380 | .655168 |

Each geometry column takes the peak of ten independently evaluated times. The first spatial fit has terminal area ratio .84059505, minimum centered radius .25635670 and minimum outward-center radius .51610113. Its true sampled positions improve opposite-cap separation and lose the previous one-mark amplitude certificate. The complete coefficients and all section values are preserved in [the joint Cartesian and two-lift calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/48891948076), ZIP SHA256 7de7aafa3347a945b421d53447f25dc6dbea5cdf4f16c0188cbac3665bcc1239.

### Independent complete longitude registration and the two signed rigid poses

Start from the first saved Cartesian two-cap position. Each latitude admits a positive material map \(\alpha\mapsto\alpha+\psi_t(r)\). Its three independent radial profiles vanish on open neighborhoods of the pole and the rigid rim. The registered radial derivative includes \(\partial_r\psi\,Y_\alpha\). Thirteen Cartesian and three material variables move while the initial positions and their derivatives are fixed. The independent grid has 173 physical angular samples, 128 material longitudes and held time sections. Each rigid sign uses its own nonnegative weights and a single rigid motion on all antipodally paired marks. The balanced pairs eliminate translation. The true rigid equator contributes at least the value obtained at radius 1.35.

| Physical and material field | Gram error | Focal ratio | Ordinary foot | Opposite foot | Proper witness | Improper witness |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Retained pair | 1.789519 | 6.162905 | 6.175833 | 1.133536 | .691890 | 1.051604 |
| First start, second fit | 2.853687 | 3.582728 | 3.573370 | 1.629862 | .722915 | 1.065368 |
| Second start, second fit | 2.877623 | 4.342962 | 4.284371 | 1.782093 | .762098 | 1.060481 |

The last row's largest sampled terminal displacement is .767196, below the .810777 construction threshold. The sampled rigid-rim contact ratio remains .857963. Recovery of all coefficients, marked weights and independent sections uses the [true registered continuation](https://github.com/Rogerhu12/math-research-public/actions/runs/48894422836), ZIP SHA256 9b350b3534bd2e4299af710bd54da0a8be3251ea9507d6a47ea0300e9c193107.

For a new physical crown direction, put \(R=1.055,\ \chi=(1-|x|^2/R^2)_+^3,\ v=z/\sqrt{.47^2+z^2},\ b=vb_1+v^3 b_3\). The world map
\[
 (x,z)\longmapsto \left(x+.53R\,\chi\, b/\sqrt{1+|b|^2},z\right)
\]
is centrally odd and equals the identity for \(|x|\ge R\). Its horizontal displacement at each fixed height has Lipschitz constant at most \(.53\cdot96/(25\sqrt5)<.911\), so it is a global \(C^2\) diffeomorphism for all coefficient values. The zero-height slice and both true rims are fixed. The full metric, curvature, signed witnesses and both-foot geometry are evaluated on the new position. [Physical crown map and its two-jet](../scripts/r940_displace_the_attained_upper_and_lower_hu_crowns_in_opposite_horizontal_directions_while_fixing_their_true_rim.py)

### Opposite crown translations and the signed terminal witnesses

The release of the horizontal crown translations was evaluated independently at 177 angular samples and 128 material longitudes. On this new grid the previously retained field has Gram error 2.878954, focal ratio 4.358796, ordinary ratio 4.282384, opposite ratio 1.782289, and proper/improper witnesses .762110/1.054031. A horizontal-only step changes them to 2.790779, 4.029994, 3.953056, 1.671036, and .758586/1.060919. Joint variation of all twenty coefficients in the other start reaches 2.687212, 3.623716, 3.582340, 1.515072, and .738797/1.060901. The other joint field has the smallest sampled focal ratio 3.539925. The unchanged rigid rim evaluates to .857963 in all cases. The terminal marks and geometric deficits still require simultaneous improvement. [Complete saved two-crown coefficients](https://github.com/Rogerhu12/math-research-public/actions/runs/48895120465), ZIP SHA256 4aa41014e89bc220c0bd19af1df99616766577b13eebda4c36a6a5c351f46e21.

For the next physical correction, take the two true registered tangent rows \(T\), the initial target \(g_0\), and the current oriented second form \(B\) at a chosen point \(p\). With \(G=TT^\top,\ U=G^{-1/2}T\), the symmetric tangential change
\[
 L=U^\top\big[(G^{-1/2}g_0G^{-1/2})^{1/2}-I\big]U
\]
fixes the normal and gives \(T(I+L)^2T^\top=g_0\). The finite construction caps \(\|L\|\) at .39 and recalculates \(G'=T(I+L)^2T^\top\). Clamp each eigenvalue of \(G'^{-1/2}BG'^{-1/2}\) to \([-.94/r,.94/r]\), conjugate back by \(G'^{1/2}\) to obtain \(B'\), and put \(C=T^\top G^{-1}(B'-B)G^{-1}T\). In a ball of radius \(R\) around \(p\), with \(d=x-p,\ w=(1-|d|^2/R^2)_+^4\), the literal ambient displacement
\[
 w\left(Ld+\tfrac12(d^\top C d)n\right)
\]
fixes the center, yields the selected tangent change, and has second form \(B'\) there. The value of the second derivative of the material longitude itself can be omitted when computing \(B\), since it multiplies a tangent vector even after the ambient change.

The global derivative norm of this displacement is bounded by \(\|L\|+.373R\|C\|\). The linear radial derivative has maximum absolute eigenvalue one. The quadratic cutoff is controlled by \(\max_{0\le u\le1}\sqrt u(1-u)^3(1+3u)<.371\). Its displacement norm is at most \(.21R\|L\|+.041R^2\|C\|\). At each time knot use spatially disjoint balls and their antipodes, with radius limited by the distance to the fixed cylinder. Nonnegative interpolation between adjacent time knots preserves the same Lipschitz bound below .84, and the zero initial field fixes the initial metric. A center's prescribed derivatives apply at its own knot and full gain. All transition regions, intermediate times and both types of feet still require their own evaluation. [Physical moving-patch implementation](../scripts/r940_match_the_true_registered_tangent_metric_and_both_principal_curvatures_on_moving_hu_cap_patches.py)

### The off-axis minimum raises the actual height floor to .062332

Retain the preceding exact common-metric motion, centrally opposite embedded caps, \(r=.27\), the proper extension across the level rim \(R=1.06,\ H=.315\), and the proved positive-definite Gauss mass \(P<.216462564\). The two necessary conditions apply to the *same* lowest point \(y\). At height \(z=z_{\min}\) its upward normal gives \(|y_h|^2\ge 4r^2-(r+z)^2\) for \(0<z<r\). The full directional support-plane lower bound for the Gauss mass increases with the horizontal offset in the range needed here. In particular,
\[
 \boxed{z_{\min}>.062332.}
\]
If this lowest point has height at most .065, it lies in \(.42352<|y_h|<.443\). At height at most .070 the corresponding annulus is \(.41952<|y_h|<.472\). More generally any actual upper point of height at most .080 has horizontal radius below .525, and at height at most .100 it is below .614. These conclusions use the exact mass invariant, just as the earlier .02932 floor does. They also apply to the previously specified exact refinement limit under its compactness, regularity and proper-extension hypotheses.

Here are the bounds including possible overhangs. For any upper point \((y_h,z)\) below the rim, put \(b=|y_h|\), \(\Delta=H-z\). In the slope-plane proof, the mass integrand at angle \(\theta\) is \(j_\Delta(R-b\cos\theta)\), where \(j_\Delta(d)=1-d/\sqrt{d^2+\Delta^2}\) for \(d>0\), and \(j_\Delta(d)=1\) for \(d\le0\). This last case integrates slopes to infinity. Suppose \(b\ge b_0\) and \(\Delta\ge\Delta_0\) in one of the tests below. The integrand increases with \(\Delta\). Pair two opposite cosines and write \(w=b|\cos\theta|\). Until \(w=R\), \(j_{\Delta_0}(R-w)+j_{\Delta_0}(R+w)\) is increasing by convexity. Beyond that value the pair is at least one. Each tested pair at \(b_0<R\) is below one, since \(R-b_0>\Delta_0\) in all tests and \(2(1-1/\sqrt2)<1\). The entire integral is therefore at least the circle integral at \((b_0,\Delta_0)\), even if the actual \(b\) exceeds \(R\).

To exclude \(z\le z_0=.062332\), insert \(\Delta_0=H-z_0,\ b_0^2=4r^2-(r+z_0)^2\); the older strict positive floor ensures the displayed monotonic choice. Put \(D=R^2-b_0^2\), \(C_1=1,\ C_2=R/D\), and
\[
 C_{m+1}=\frac{(2m-1)RC_m-(m-1)C_{m-1}}{mD}.
\]
Then \(C_m/\sqrt D\) is the circular average of \((R-b_0\cos\theta)^{-m}\): start with \(1/\sqrt D\) and differentiate in \(R\) at fixed \(b_0\), or integrate the derivative of \(\sin\theta/(R-b_0\cos\theta)^m\). The degree-eight Taylor lower bound for \(1-(1+u)^{-1/2}\) is valid for every \(u\ge0\) by its signed remainder. Define
\[
 L=\sum_{k=1}^{8}(-1)^{k+1}\binom{2k}{k}4^{-k}\Delta_0^{2k}C_{2k}.
\]
The mass is at least \(2\pi L/\sqrt D\). Exact rational arithmetic gives \(L>0\) and \((2\cdot3.14159 L)^2-(.216462564)^2D>.00000028265\), a contradiction. Use the same test with \((z_0,b_0)=(.065,.443),(.070,.472),(.080,.525),(.100,.614)\) to obtain the four upper radial cutoffs. Their squared comparison margins exceed .00010468, .00010709, .00016473 and .00009117. The first two lower radial cutoffs use the outward ball at the true minimum. [Exact rational evaluation](../scripts/r940_combine_the_off_axis_low_point_and_the_signed_gauss_mass_of_the_chiral_hu_cap.py)

### The entire exterior rolling ball forces a still higher minimum

Under the same hypotheses,
\[
 \boxed{z_{\min}>.073845.}
\]
Indeed if \(z_{\min}\le.073845\), the preceding mass test already puts the lowest point's horizontal radius below .525. Its whole exterior ball, centered at \(c=(y_h,z_{\min}+r)\), projects strictly inside the true rim because \(.525+.27<1.06\). It is on the positive side of the proper extended disk. At every horizontal position under its lower hemisphere, a downward ray from the interior must hit the original upper cap. These rays miss the added exterior plane. In particular the infimum of \(z-v\cdot x\) over the cap is at most \(c_z-v\cdot c_h-r\sqrt{1+|v|^2}\). If this is strictly below the minimum of \(H-v\cdot x\) on the rim, the same support-plane proof counts the slope towards \(P\).

For a slope \(v=q w,\ |w|=1\), the new slope interval ends at the unique positive solution of
\[
 d q-r(\sqrt{1+q^2}-1)=\Delta,\qquad d=R-w\cdot y_h,\quad \Delta=H-z_{\min}.
\]
For the exclusion test put \(z_0=.073845,\ \Delta_0=H-z_0\), and evaluate at that smaller depth. All relevant \(d\ge1.06-.525=.535>r\). At this depth the solution is below \(1/\sqrt2\), by substitution into the increasing left side. Implicit differentiation gives \(q_d=-q/(d-rq/\sqrt{1+q^2})<0\) and \(q_{dd}=(-2q_d+r q_d^2/(1+q^2)^{3/2})/(d-rq/\sqrt{1+q^2})>0\). The integrand \(j(d)=1-(1+q(d)^2)^{-1/2}\) is convex decreasing, since the outer function is increasing and convex for \(0\le q\le1/\sqrt2\). Pairing opposite cosines again allows the smallest horizontal radius. Use \(b=.416377970\), which is below \(\sqrt{4r^2-(r+z_0)^2}\).

Set \(a=r-\Delta_0,\ D=d^2+a^2\). Solving \(d\sin\alpha+a\cos\alpha=r\) gives
\[
 j(d)=1-\frac{ra+d\sqrt{D-r^2}}{D}.
\]
Apply \(t=\tan(\theta/2)\) on the first quadrant. With \(u(t)=(1-t^2)/(1+t^2)\), the integral becomes \(4\int_0^1 [j(R-bu(t))+j(R+bu(t))]/(1+t^2)\,dt\). The integrand is decreasing by the convex pairing. A right-endpoint sum on 16,384 equal subintervals, rounding every square root upward by integer square root and every area term downward to units of \(10^{-18}\), gives the exact lower bound .216465771446372794. This exceeds .216462564. [Integer calculation and all comparison signs](../scripts/r940_combine_the_off_axis_low_point_and_the_signed_gauss_mass_of_the_chiral_hu_cap.py)

This test also combines different actual soft points. Each exterior center \(c_i=Y_i+rN_i\) with \(|c_{i,h}|+r<R\) yields the above slope set with its own \(a_i=c_{i,z}-H\) and \(d_i=R-c_{i,h}\cdot w\). Only centers with \(a_i<r\) contribute. The pointwise maximum of the positive angular integrands gives the area of their **union**, keeping overlap counted once. Thus the same total positive-curvature budget can be evaluated against all depths and normals on an attained candidate. It remains a necessary test for the stated exact world and refinement regime.

### A common lower support surface for the initial positive-definite material

Let \(\Sigma\) be the closure of the initial upper material points with positive-definite oriented second form. For an exact \(C^2\)-continuous isometric motion these strict material labels are fixed. For every upward unit vector \(n\) with \(n_z>0\), the minimum of \(n\cdot Y_t\) on the whole upper cap equals its minimum on \(Y_t(\Sigma)\) together with the genuine rim. At a regular Gauss value an interior supporting foot below the rim support is positive-definite, using the same proper-extension orientation argument as above. The image of the parabolic set under the \(C^1\) Gauss map has zero area; regular directions are dense. Both minima are continuous in \(n\), giving the claim also at a tied or parabolic support. Thus the upward-closed convex hull generated by \(Y_t(\Sigma)\) and the rim contains the whole upper cap, and all the exterior rolling balls whose horizontal projections lie inside the rim. In particular the same *initial material labels* must supply all supporting directions simultaneously. Finite sampled labels, even with a small eigenvalue buffer, give a construction diagnostic until enclosed over the actual material surface.

There is a closed single-center consequence. Write \(a=c_z-H,\ d=R-c_h\cdot w>r,\ v=\cos\alpha\), with \(a<r\). The supporting relation gives \(d=(r-av)/\sqrt{1-v^2}\) on its positive branch. Here \(rv-a>0\). The derivative with respect to \(v\) is \((rv-a)/(1-v^2)^{3/2}>0\) and its derivative is positive for \(0<v<1\) on that branch. Hence \(v(d)\) increases concavely and \(j(d)=1-v(d)\) decreases convexly over the entire contributing range. For \(d>r\), this solution belongs to \((0,1)\) because the increasing branch reaches arbitrarily large \(d\) as \(v\to1\). The lower angular sum therefore applies at all four thresholds below. Jensen at \(d=R\) gives
\[
 c_z\ge H+\frac{r-R\sqrt{1-v_*^2}}{v_*},\qquad v_*=1-\frac{.216462564}{2\pi}.
\]
In particular every eligible outer center satisfies \(c_z>.30895\). With \(|c_h|\ge.4,.6,.7,.75\), the same angular lower sum gives \(c_z>.3410,.3844,.4156,.4345\), respectively. These bounds assume \(|c_h|+r<R\); centers outside that range continue to use the complete ordinary support tests. For the four radial thresholds the 16,384-cell area lower numerators, in units of \(10^{-18}\), are 216583937552698040, 216749401752858353, 216777433757476645 and 217000554096854396. Each is greater than the proved positive-definite material budget.

For any compact set of forced upward directions \(U\) inside the strict supporting region, let \(p_i\) be material anchors with known current normals \(n_i\). Let \(L_i(p)\) be any verified upper bound for the length of an initial material path from \(p\) to \(p_i\). Its isometric image has the same length and its Gauss image has length at most \(L_i(p)/r\). Hence the initial curvature budget can also be localized:
\[
 |U|\le\int_{\{p\in\Sigma\, :\, U\cap\bigcap_i\overline B_{S^2}(n_i,L_i(p)/r)\ne\varnothing\}}K_0\,dA_0.
\]
At regular directions every interior minimizing material foot obeys all these constraints simultaneously. The area formula on the fixed positive-definite material region counts at least one such foot almost everywhere in \(U\). This version does not require a continuous choice of supporting foot as its owner changes; it requires genuine path length upper bounds for the same material point and the true anchor normals.

### Material patches with prescribed central metric and principal curvatures

On the moving, centrally paired caps, nine disjoint feet per noninitial time section receive a compact physical correction. Its linear term targets the registered initial tangent metric. Its normal quadratic term clips both principal curvatures at the selected center. Between ten actual material times we blend the two ambient correction fields, retaining the same initial sphere and both genuine rigid rims. The global bound on the Lipschitz constant of each full-gain displacement is .84. The formation of new geometric extrema on the transition rings still has to be tested on the actual corrected surface.

The independent 179-angle physical, 128-angle material grid gave the parent the full relative Gram error 2.73950668 and the focal, ordinary-foot, opposite-foot and rim ratios 4.07881374, 4.03221152, 1.63650987 and .85796292. In the nominal .34 patch family, gain .125 gave 2.48736385, 4.21751078, 4.17321127, 1.63665040 and .85796292 respectively. Its proper and improper material witnesses were .75741059426 and 1.06040798147. The .33 gain gave Gram error 2.75347 and focal ratio 5.0309. These finite figures identify a physical tradeoff at the actual transition rings. The .125 coefficients and the full parent coefficients are retained for independent continuation. [Physical output with all centers, matrices, gains and times](https://github.com/Rogerhu12/math-research-public/actions/runs/48896122415), ZIP SHA256 a6e6bebd5e8eb98d4a17fc77688e4d0d08d7085ae29c0171907feb5739004c1c.

### The low exterior centers have a bounded horizontal diameter

At one time let \(K_z\) be the closed planar convex hull of all exterior centers \(c_h\) with \(c_z\le z<H+r\) and \(|c_h|+r<R\). For each horizontal direction \(w\), take the union of the contributing slope cones before integrating. With \(a=z-H\), its area density is at least \(j(R-h_{K_z}(w),a)\) by the preceding supporting inequality and height monotonicity. Take compact subsets and their increasing limit if an extremal center projects to the boundary of eligibility. For a nonempty hull the circular mean of its support function is its perimeter divided by \(2\pi\); a segment of length \(d\) has perimeter \(2d\). Jensen for the decreasing convex \(j\), followed by inversion at \(v_*=1-.216462564/(2\pi)\), gives
\[
 \operatorname{Per}(K_z)\le
 2\pi\left(R-\frac{r-(z-H)v_*}{\sqrt{1-v_*^2}}\right).
\]
A negative right side forces the eligible set to be empty. Half a nonnegative right side bounds the horizontal diameter, since both boundary arcs join its extreme points. At \(z=.309,.315,.33,.35\) the respective diameter bounds are \(.000504,.070445,.245298,.478435\). These upward roundings follow from \(3.14159265<\pi<3.14159266,\ .96554890<v_*<.96554893,\ \sqrt{1-v_*^2}<.26022170\). Each bound concerns one surface at one time. The physical correction evaluates the stronger directional union before averaging.

### The fixed distribution of positive Gaussian curvature gives a support-flux test

For unit \(n\) put \(s(n)=\min n\cdot Y\) over the closed upper cap including its genuine rim. Concavity of its homogeneous extension gives a positive-semidefinite tensor measure \(-(\nabla^2_{S^2}s+sI)\). Denote the trace measure by \(\mu\). At almost every direction strictly forcing an interior supporting foot, the supporting position is unique and the Gauss value is regular. Its tensor density is the inverse positive shape operator at the exposed point. A possible negative singular Hessian of the concave support function adds nonnegative mass to \(\mu\). If \(E\) consists of such directions and has spherical area \(m\), a measurable selection of their material feet uses each point at most once, because its outward Gauss normal is unique. The area formula on \(\Sigma\) and \(\mathrm{tr}(S^{-1})\ge2/\sqrt K\) give, for every \(\lambda>0\),
\[
 \mu(E)\ \ge\ L(m):=\max\left(2rm,\ \sup_{\lambda>0}[\lambda m-Q_\lambda]\right),
 \qquad
 Q_\lambda=\int_{\Sigma} K(\lambda-2/\sqrt K)_+\,dA_0 .
\]
The integrand is zero at \(K=0\). Only the fixed initial positive material and its curvature distribution occur on the right. Replacing the supremum by finitely many \(\lambda\)'s and \(Q_\lambda\) by upper enclosures preserves the lower bound.

For a unit center \(n_0\), let \(D_\alpha=\{n\cdot n_0>\cos\alpha\}\), \(0<\alpha<\pi/2\), and let \(m(\alpha)\) be any lower bound on the area of the interior directions already forced by point or rolling-ball data in \(D_\alpha\). Green's identity with \(n\cdot n_0\), followed by layer-cake integration, yields
\[
 -\sin\alpha\int_0^{2\pi} w(\theta)\cdot y(\cos\alpha\,n_0+
                           \sin\alpha\,w(\theta))\,d\theta
 =\int_{D_\alpha}(n\cdot n_0)\,d\mu
 \ \ge\ \cos\alpha\,L(m(\alpha))+
           \int_0^\alpha\sin u\,L(m(u))\,du .
\]
Here \(w(\theta)\) runs around the unit circle in \(n_0^\perp\), and \(y(n)\) is a genuine supporting point. The identity holds for almost every radius, and at regular circles avoiding singular boundary mass. It follows from \(\partial_\alpha s=\partial_\alpha n\cdot y\), so that \(\cos\alpha\,\partial_\alpha s+\sin\alpha\,s=w\cdot y\). The flux depends only on exposed positions. As an example, if the complete disk is interior and its material curvature satisfies \(K\le k_*\), integrating \(-(\Delta+2)s\ge2/\sqrt{k_*}\) radially gives
\[
 \frac1{2\pi}\int_0^{2\pi}s(\cos\alpha\,n_0+\sin\alpha\,w)\,d\theta
 \le (s(n_0)+1/\sqrt{k_*})\cos\alpha-1/\sqrt{k_*}.
\]
No initial orientation of the physical sphere is needed for this identity beyond the distinguished oriented upper cap and its actual port data.

At a unique interior supporting foot with invertible \(B_{ij}=n\cdot Y_{ij}\), a varied position \(Y+\tau V\) gives the first-order exposed point
\[
 \dot y=V-\sum_{i,j}Y_i(B^{-1})_{ij}(n\cdot V_j).
\]
This differentiates the same selected physical foot in the support-flux functional. At a tie or a parabolic foot one must retain the competing support values or use a finite difference of the support function. The signed material distribution is computed in [the curvature-quantile source](../scripts/r940_enclose_the_distribution_of_the_material_gauss_curvature_supplying_the_lower_support_of_the_chiral_hu_cap.py) from the original finite Cartesian field, with directed bounds on the radial and angular second jets.

The two complete directed curvature covers evaluated 1,706,424 and 5,386,395 cells. The finer cover bounds the positive-definite Gauss masses carried by \(K\ge2,4,8,12\) respectively by \(.105641284,.003607446,.001484435,.000691740\). It bounds \(Q_1<.000747922,\ Q_{1.125}<.002472555,\ Q_{1.25}<.009379148,\ Q_{1.75}<.067363987\). In particular the true curvature-trace lower bounds at forced areas \(.02,.04,.08,.14\) are respectively \(.02002744512422,.04252744512422,.09062085264205,.17763601371342\). The last two use substantially more of the exposed-position flux than the corresponding reach bounds .0432 and .0756. The largest cellwise point upper bound on positive \(K\), 14.820047, supplies less information here than the distribution. [Directed material quantiles and coefficients](https://github.com/Rogerhu12/math-research-public/actions/runs/48900244922), ZIP SHA256 d911d5a44969a1fe43fb8886c3b3a0350c9ea209a2448da620c700e148d883ea.

### The complete vertical shear and the material-curvature horizontal correction

The restored nine-foot .125 cap was changed by a centrally odd vertical shear on the entire projected plane. Two time functions per selected pair of spatial bump centers release both middle and terminal shapes, with identity at the initial time. All horizontal coordinates are fixed. An independent 181-angle physical grid and 128-angle registered grid priced each actual saved field. The parent gave full Gram error 2.488258, focal and ordinary ratios 4.222947 and 4.176543, a proper material witness .757435 and a finite all-ball forced area .410905. The first new field gave 2.615712, 3.800041, 3.793923 and .758688, with lowest height .081360. The third field gave 2.690672, 3.730796, 3.753729 and .763192; its improper witness was 1.062268. Its sampled positive-area requirement .437565 and low height .070602 both conflict with the necessary thresholds for an exact common-metric, thick continuation of this initial cap. The surface itself still fails the focal condition, so its rolling balls were tested as candidate constraints. The physical three-step arrays and independently priced parent are retained. [Vertical fields and all numerical positions needed to reconstruct them](https://github.com/Rogerhu12/math-research-public/actions/runs/48899151876), ZIP SHA256 6c15617cbdc7e6fe62290416ad353e75c5642631c1477cabd01ad534ebcee246.

For a genuine full horizontal chord let \(U,V\) be the normalized planar coordinates in a chosen orthogonal frame. Preserve \(V,z\) and apply three times
\[
 U\longmapsto U+.54\,(1-U^2-V^2)_+^3\,b(V,z)/\sqrt{1+b(V,z)^2}.
\]
Taking \(b\) odd in \((V,z)\) preserves the central pairing. Each step has horizontal derivative at least \(1-.54\cdot96/(25\sqrt5)>0\). Both zeros of the chord as a boundary interval are fixed through two spatial derivatives, and the extension is the identity outside the disk. This permits arbitrary bounded-height coefficients while keeping a global spatial diffeomorphism. Their physical effect at the cap is priced against both signed witnesses, the complete Gram, focal and two-foot ratios and the necessary support-flux functional. [Full-chord source and marked support-foot fits](../scripts/r940_move_the_exposed_hu_support_feet_by_an_invertible_full_chord_and_price_the_initial_material_curvature_budget.py).

### Copying whole terminal support disks into the initial Hu surface

Two horizontal directions and two successive finite corrections of each were tested on the complete vertical-shear parent. At 183 physical angles and 128 registered angles, the restored field had necessary sampled Gauss support .414119, relative Gram error 2.612733, focal ratio 3.819134 and signed material witnesses .758657 and 1.057513. The second step on the first axis reduced the support requirement to .369033, with signed witnesses .762784 and 1.051716, Gram error 2.690740, focal ratio 3.980360 and ordinary ratio 3.886936. The other axis reduced the Gram error to 2.603989, with support requirement .415153. At terminal latitude angle .18 the first axis on the construction mesh had exposed-position flux .033752 and required flux .117105 for the original initial material. These are joint finite candidate tests for the old fixed metric and the radius requirement. [Complete chord fields](https://github.com/Rogerhu12/math-research-public/actions/runs/48900865225), ZIP SHA256 a8f1fe7ef0dbe45deb10741485c3989b261d57b2aef3c1c0f9feed2b8991a2bd.

A construction with a newly induced metric takes actual *registered* terminal neighborhoods centered at supporting material labels \(p_i\). Write \(Z=F_1\). Let \(R_{t,i}\) map the oriented orthonormal tangent frame of \(Z\) at \(p_i\) onto that of \(F_t\) at the same label. On disjoint material supports take
\[
 Y_t=F_t+\sum_i\chi_i(p)\{F_t(p_i)+R_{t,i}[Z(p)-Z(p_i)]-F_t(p)\}.
\]
The material cutoffs have open cores of weight one. On each core every time has exactly the terminal metric, the terminal signed Gaussian curvature and the same oriented principal curvatures. The initial surface is genuinely changed and defines the new common target \(Y_0^*e\). The cutoff also enforces the true template chord \(|Z(p)-Z(p_i)|<.20\). Every new initial point is therefore a convex combination of points of centered norm at most \(1.106977+.20\), while the old fixed hard body retains its stronger \(1.351295\) bound. Hence the initial diameter is still \(<2.702590\). Both marked rigid signs, all contacts and the new triple Gram are evaluated afresh. The old positive-definite material budget does not bound the newly copied initial material.

In forming the complete two-jets, the old tangential terms omitted from a curvature-only computation have to be restored. For the actual normalized arc coordinate \(A(r,u)\) the new angle \(u(r,\theta)\) solves \(A(r,u)=\theta+\gamma(r)\). In particular
\[
 u_{\theta\theta}=-A_{uu}/A_u^3,\quad
 u_{r\theta}=-(A_{ru}+A_{uu}u_r)/A_u^2,\quad
 u_{rr}=(\gamma''-A_{rr}-2A_{ru}u_r-A_{uu}u_r^2)/A_u.
\]
All three coefficients multiply the true world tangent \(F_u\); mixing two positions needs all of them. The original ring provides the speed and its \(r,rr,u\) derivatives. A subsequent material phase shift contributes its own second radial derivative. [Full registered open-disk construction](../scripts/r940_copy_the_exposed_registered_centers_of_the_returned_hu_cap_into_open_material_disks_of_the_initial_sphere.py).

### Relocating a copied material disk by fitting the whole transition

Let \(T=Z-Z(p_i)\) and \(U_t=F_t-F_t(p_i)\) on one disjoint patch. For an actual rotation \(Q_t\), the displacement added to the old world is exactly \(Q_t(\chi T)-\chi U_t\). Spatial derivatives preserve this identity, including the Hessian for a fixed connection on the time slice. A weighted sum of squared position, gradient and covariant Hessian errors on the transition is therefore a three-dimensional proper orthogonal Procrustes problem. The weights may depend on the material station and direction. Including the original pose provides an explicit upper bound on this objective.

For \(w=\chi\in[0,1]\), the profile \(w+\eta w(1-w)\) with \(|\eta|\leq1\) is monotone and fixes both plateaus with their two-jets. For each candidate profile the rotation problem is exact. The actual correction uses rotation vectors of length at most .72 relative to the original frame. These vectors and the profile coefficients are interpolated between a finite set of time knots, with zero correction at the terminal time. This defines a continuous physical motion even when the minimizing rotation on an untested time slice would be nonunique. Throughout the open copied disk the initial and later tensors coincide. The transition requires its own full metric and two-sided geometry measurements. The initial norm bound of the preceding section holds for every such rotation and profile.

[Continuous physical pose and transition fit](../scripts/r940_select_continuous_rigid_poses_and_transition_profiles_for_the_returned_shared_hu_material_disks.py).

### Positive material Gauss area supplied by a copied disk

Let \(D_i\) be a closed material disk inside a copied open core, \(p_i\) an interior point, and \(Z\) the retained terminal immersion. Choose an oriented orthonormal frame \((e_1,e_2,n_0)\). In the plane with coordinates \(x,y\), intersect the half spaces
\[
 v\cdot(Z(q)-Z(p_i))>0\quad(q\in\partial D_i),\qquad
 v\cdot N_Z(q)>0\quad(q\in D_i),\qquad v=n_0+xe_1+ye_2 .
\]
Every \(v/|v|\) in this region occurs as an oriented normal at an interior minimum of \(v\cdot Z\). At a regular value of the Gauss map the second form there is positive definite. Sard's theorem and the area formula therefore bound the positive-definite material Gauss mass from below by the spherical area of the region. The argument requires positive normal orientation throughout the disk and a strict boundary support gap. It allows saddle points elsewhere in that disk. Each core is a rigid copy at every time. Its certified contribution is time independent, and contributions on disjoint material disks add even if their spherical normal regions overlap.

For example, if the \(n_0\) boundary gap is \(b>0\), its perpendicular chords have norm at most \(R\), and \(n_0\cdot N_Z\ge\gamma>0\) throughout the disk, every spherical cap of radius \(\alpha<\min\{\arctan(b/R),\arcsin\gamma\}\) centered at \(n_0\) contributes \(2\pi(1-\cos\alpha)\). Individual boundary directions can give a larger polygon. On a bounded direction set \(|v|\le B\), a bound \(M\) for the second coordinate derivative of the boundary position gives a between-endpoint support loss at most \(BM\Delta^2/8\) on a coordinate interval of length \(\Delta\). A bound for the normal derivatives similarly covers the interior orientation tests. The exploratory implementation reports its sampled polygons separately from these continuous inequalities.

### Full-cap price of the three copied material worlds

All three actual parameter sets contain sixteen disjoint material cores. In the construction grid the maximum absolute core Gram differences over the retained times were \(1.78\,10^{-15},1.78\,10^{-15},2.67\,10^{-15}\). The complete position two-jets were evaluated after fixing one finite radial longitude clock and passing its radial and mixed finite-difference test. Each candidate has its own induced initial metric. The independent 191-by-192 angular reconstruction includes all saved material centers, more radial stations, old time knots and intervening times.

| Material radius | Whole relative Gram peak | Focal ratio | Ordinary normal-foot ratio | Initial positive-definite Gauss area, quadrature |
| --- | ---: | ---: | ---: | ---: |
| Original material | 2.69223 | 3.99148 | 3.95107 | .158074 |
| .035 | 2450.03 | 4555957.27 | 7082.12 | 23.76562 |
| .062 | 246.272 | 93760.18 | 3452.75 | 1.73151 |
| .091 | 5776.24 | 45426.42 | 1483.11 | 21.36324 |

The actual initial maximal sampled Euclidean norm stays 1.104856 in all four cases. The proper signed material witness is .762764 and the improper witness ranges from 1.05543 to 1.05630. The new positive-curvature integrals include the transition rings where the physical geometry fails; they cannot be used to infer a thick solution. The successor uses the saved .091 material centers, its real source world, and the fixed longitude coefficients. It tests true rotations and transition profiles, as well as finite fractions chosen from the measured relative tangent change. A fractional copy has a separately repriced initial metric and requires a separate check of the previously exact cores. Actual open-disk data are in the numerical archive with SHA-256 6a3bd311a7793ab467919fe12db3b56013d9bd5d0a7f6a35e234eeba4825a734.
