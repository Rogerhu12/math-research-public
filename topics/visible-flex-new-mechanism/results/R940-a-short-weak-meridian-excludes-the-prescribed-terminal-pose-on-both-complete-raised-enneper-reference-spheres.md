# A short weak meridian excludes the original terminal pose on both complete raised spheres

Consider the actual \(q=.8352\) and \(q=.865766\) Enneper receivers with their respective original raised floors, true inward quarter, and fixed flat opening of radius \(a\). On the marked upper disk the map is \(F_t(z)=U_{-t}F_0(e^{it}z)\), with \(F_0(z)=(z-\bar z^3/3,H+\operatorname{Re}z^2)\). The flat opening stays fixed. At the material labels \(z=iq\) and \(P=(0,a,0)\) the final separation at \(t=\pi/2\) is
\[
 d=\sqrt{(a-y)^2+(H+q^2)^2},\qquad y=q-q^3/3 .
\]
For the smaller receiver the original intrinsic distance is below 1.614 and \(d>2.719\). For the larger it is below 1.707 and \(d>2.925\). These short paths exclude any continuous or discrete family with the prescribed initial metric and these two terminal material positions even when the whole free bridge is allowed to change. Comparing both frames to one arbitrary common metric with relative squared-metric error \(\epsilon\) gives
\[
 \epsilon\ge\frac{d^2-U^2}{d^2+U^2}>.47914,\quad .49253,
\]
respectively, using the unrounded directed initial path upper \(U\). This conclusion leaves the geometric reach and displacement certificates for the original nonisometric movies intact. It does not apply to a different relative upper-cap pose.

## The explicit material path

On the initial weak axis put \(m=(1-q^2)/(1+q^2)\), \(n=2q/(1+q^2)\), \(\alpha=\arcsin m\). The original upper parallel center is at radius \(\rho_0=y-Rn\) and height \(z_c=H-q^2-Rm\). The physical meridian is in its original reflection plane. The horizontal domain contains the complete segment from the origin to \(\rho_0\). Indeed its smooth Jordan boundary has \(x=\cos u(q+2Rq/(1+q^2)+q^3-4q^3\cos^2u/3)\), whose bracket is positive. The only intersections with the \(y\) axis are the two weak endpoints. Both \(\rho_0\), .17851904 and .15470266, are inside the unraised circle of radius .55, and exceed the respective neck radius.

Write \(L=\pi r_s/2+\tau\) for the quarter arclength, \(\gamma\) its turn angle, \(w'=\cos\gamma,\ d_0'=\sin\gamma,\ w(0)=d_0(0)=0,\ w(L)=d_0(L)=g\). The weak rim intersects the original reflected quarter's inward parallel at the unique \(l\in(0,L)\) satisfying \(\rho_0=a-w(l)-R\sin\gamma(l)\). This radius decreases strictly throughout the interior. The floor center there has height \(2g-d_0(l)+R\cos\gamma(l)\). The first true circular fan has arclength \(R\alpha\), the vertical curtain follows down to that center height, and the second true fan has arclength \(R(\pi/2-\gamma(l))\). Its endpoint is exactly the outer reflected quarter at \((a-w(l),2g-d_0(l))\). Following the remainder of the reflected quarter and the full lower quarter to the fixed opening adds \(2L-l\). Thus
\[
 U_{\rm path}=R\alpha+z_c-2g+d_0(l)-R\cos\gamma(l)+R(\pi/2-\gamma(l))+2L-l.
\]

The true endpoint-ramped turn obeys \(0\le r_s\gamma'\le1\). Hence \(0\le w(l)-r_s\sin\gamma(l)\le L-r_s\pi/2=\tau\), \(g\ge r_s\), and \(d_0(l)-l\le-r_s(\gamma(l)+\cos\gamma(l)-1)\). The sine of the terminal angle at \(l\) is at least \((a-\rho_0-\tau)/(r_s+R)\). Taking a certified lower bound \(\gamma_*\) for this angle, monotonicity of \(\gamma+\cos\gamma\) gives
\[
 U_{\rm path}\le R\alpha+z_c-r_s+R\pi/2+2L-(R+r_s)(\gamma_*+\cos\gamma_*).
\]
All bounds in the table below follow from rational comparisons with alternating Taylor bounds for sine and cosine and the Machin identity for \(\pi\). The terminal chord squared is rational. No shortest-path assumption about this meridian enters.

| Marked radius | Upper bound for \(\alpha\) | Lower bound for \(\gamma(l)\) | Arclength upper | End chord lower |
|---:|---:|---:|---:|---:|
| .8352 | .17912 | .94695 | 1.614 | 2.719 |
| .865766 | .14365 | 1.08586 | 1.707 | 2.925 |

## Three stations allow large changes in the initial surface

Keep the same two initial and final marked endpoints. Let a proposed initial closed surface contain the original strong high point and a point of the original static bottom plane. The diameter height bound and the required normal tube then give reach \(r_*=.36\) or .38, respectively, as conservative lower bounds. Suppose its image passes within \(\eta=.11\) or .12, respectively, of three designated intermediate stations of the old curve. No correspondence between material labels is assumed at these three stations.

Parametrize the old path with speed at most one on the interval \([0,U]\), using the rounded arclength upper in the table. Let \(s=U/4-\eta/2\) and choose successive subinterval lengths \(s+\eta,s,s,s+\eta\). The four chords through the three nearby new points are at most \(s+2\eta=U/4+3\eta/2\). Each is less than \(2r_*\), so the reach chord–arclength bound gives a new intrinsic distance at most \(8r_*\arcsin((U/4+3\eta/2)/(2r_*))\). Both exact rational tests give
\[
 U/4+3\eta/2
 <2r_*\sin\big(d_{\rm low}/(8r_*\,1.000002)\big),
\quad 1.000002>\sqrt{1.000001/.999999}.
\]
Consequently the original terminal hard pose is still excluded at one part per million. In particular, global Hausdorff distance of at most \(\eta\) to the original initial body suffices, even with unrestricted interior registration and a newly selected common metric. This corollary assumes the specified initial hard points and sufficient initial reach. A conforming new initial surface using the original relative terminal pose must avoid at least one of those three balls.

## Reproducible numerical discovery and exact verification

The smaller body's full initial graph connected 18,530 actual surface vertices by 3,716,776 directed short edges and tested 385 marked upper labels against 4,898 upper/lower labels at 25 phases. Each edge used the certified initial reach to upper bound material travel. The strongest finite cross witness used 47 edges, initial length upper 1.614374765 and final chord 2.719388747. The coarser graph gave the same distinct violation. The exact axial proof above supersedes the floating-point path. Hard outer-roll samples are restricted to the true circular arcs of the smoothed eccentric support, and the bottom points are on the true static flat.

The [graph source](../scripts/r940_screen_the_actual_intrinsic_paths_of_the_smaller_closed_reference_between_the_moving_enneper_disk_and_the_fixed_true_lid.py) ran as 47646120574, job 146071339537, artifact 15985809324, 17,626,005 bytes, SHA256 c85da6cb95a48a90305b3f30156281521e3fba5b511bc10f889081b9c80c726d. The independent [exact rational calculation](../scripts/r940_bound_the_two_weak_axis_material_paths_on_the_actual_smaller_and_larger_raised_cores_and_allow_their_initial_surfaces_to_change.py) ran as 47646687445, job 146073158178, artifact 15986457310, 1,401 bytes, SHA256 c197e8aa5e15fcbf9432ddaf8be014c940e8ec61bcb5fd8488d6b9e3af91ae4d. The margins in the last strict chord comparison exceed .01467602 and .01677959. These two tests require no new floating-point surface evaluation.

## A separating material circle can increase the distance in a different initial metric

Consider a new embedded initial sphere with the same prescribed weak upper and lower points. Suppose that a simple closed material curve separates these points on the sphere and that every point of its image has cylindrical radius at least \(s\) about the fixed vertical axis. Write \(p,a\) for the horizontal radii of the two marked points and \(\Delta z\) for their vertical height difference. If \(s\ge\max(p,a)\), their distance in this new initial metric satisfies
\[
 d_{\rm new}\ \ge\sqrt{(2s-p-a)^2+(\Delta z)^2}.
\]
Indeed every rectifiable path between them crosses the separating curve. If its first crossing is at radius \(\rho\) and height \(z_*\), the portions on either side have lengths at least the Euclidean norms of \((\rho-p,z_P-z_*)\) and \((\rho-a,z_*-z_L)\). Their sum bounds the norm of the sum by the triangle inequality. The same argument covers a nonplanar separating curve, a change in azimuth, and paths that enter either of the hard pieces. For a separator with \(\rho=s\) and a specified height, the two separate norms give a more precise bound.

For the smaller receiver \(p=q-q^3/3\), \(a=.9416\), \(H=2.0048\), \(q=.8352\) and \(\Delta z=H-q^2\). The original end pose gives the same horizontal position at the marked weak upper point and height \(H+q^2\), so its chord to the stationary hole mark has square \((a-p)^2+(H+q^2)^2\). Subtracting that square from the new squared lower bound gives exactly
\[
       4\bigl[(s-a)(s-p)-Hq^2\bigr].
\]
Consequently every \(s>(a+p+\sqrt{(a-p)^2+4Hq^2})/2\) gives an intrinsic initial distance strictly exceeding the prescribed end chord for this pair. In particular \(s=2\) suffices. Indeed \(p<.642,\ q^2<.698,\ H<2.005\) give \((2-a)(2-p)>1.0584(1.358)>1.437\) and \(Hq^2<1.400\). A separating circle of radius two has diameter four. Its height can vary with bearing if needed for a smooth meridian or for clearance from the actual lower lid.

This gives a design condition on a genuinely changed initial surface. The previously certified raised floor has its own shorter paths. A receiver with the new separating curve still needs its full diameter and reach bounds, a compatible connection to the two material collars, all remaining distance tests, and a continuous deformation on one metric. In particular the direction of the lower flat collar constrains the final turn of any meridian reaching it.

## Moving the cap pole around a displaced opening preserves the exact hard marked amplitude

Use the smaller \(q=.8352\) disk with both end shapes given by the original Enneper formula. Give the pole any common height \(H_*\ge1.9748\) at the two ends. Place its initial horizontal projection at \(d\), with \(|d|\le.29\). Rotate the upper body about the fixed vertical opening axis by \(-\pi/2\) at the same time as the intrinsic disk phase advances through \(+\pi/2\). The final horizontal pole is \(d_1=U_{-\pi/2}d\). The lid remains fixed. Write \(A=q^2,\ p=q-q^3/3,\ L=\ell+g\), where \(g\ge r_s=.47005\) is the true width of the stationary rounded lip. The infimum of the uniform marked error after all rigid maps, restricted to the complete upper disk and stationary lid, is exactly \(2A=1.39511808\).

To prove the lower bound, take any \(Q\in O(3)\) and translation. Its vertical row \(v=Q^Te_z\) has vertical coordinate \(c\) and horizontal norm \(\sqrt{1-c^2}\). Twice the uniform error bounds the range of the vertical marked discrepancies, which absorbs the translation. The two axial material pairs have initial horizontal displacements \(\pm p e_x,\pm p e_y\) from their common pole. Their initial height offsets are \(+A,-A\), with the signs reversed at the end. Their own vertical range therefore yields
\[
  2E\ \ge\ 2A(1+c)+p(|v_x|+|v_y|)
       \ \ge\ 2A(1+c)+p\sqrt{1-c^2}.
\]
For \(c\ge c_*=(4A^2-p^2)/(4A^2+p^2)\) this is at least \(4A\). For smaller \(c\), take one final weak high mark and an extreme point at height \(-g\) on the true horizontal outer rim. At this height the convex planar section contains the centered disk of radius \(L\). The loss from the initial horizontal pole is at most \(|d|\sqrt{1-c^2}\). Thus
\[
 2E\ \ge\ (H_*+g)(1-c)+A(1+c)+(L-|d|)\sqrt{1-c^2}.
\]
The right hand side is concave on \([-1,c_*]\). Its value at \(-1\) exceeds \(4A\). The rational bounds \(.64<c_*<.66,\ .697<A<.698\) give at \(c_*\) a lower bound of
\((1.9748+.47005)(.34)+.697(1.64)+(.9426+.47005-.29)(.75)>2.81>4A\).
These estimates apply to all proper and improper alignments.

For the upper bound on the hard material set use the single pure translation \(d_1-d\). The initial and final disk then have identical horizontal positions for every material parameter. The height difference has magnitude \(2|\operatorname{Re}z^2|\le2A\). Every stationary lid label has discrepancy \(\sqrt{2}|d|<2A\). This proves the claimed equality even with the whole upper disk available as marked data. It gives the lower bound \(2A\) for a closed completion and pays its prescribed thirty percent amplitude whenever \(D_0\le 2q^2/.3=4.6503936\). A larger diameter requires additional moving labels or a change to the given end shapes. The displacement of the pole at intermediate times does not enter this exact endpoint computation.


## Exact marked displacement for six tilted initial disks

Let \(U_t\) denote rotation about the fixed vertical opening axis and \(B=R_x(\alpha)\). Give the initial pole horizontal coordinate \((0,h)\) and height \(2.0048\). The upper map at time \(t\) is \(U_{-t}\) applied to the original initial translation and the tilted disk evaluated at material parameter \(e^{it}z\). The stationary lid retains its complete lower marks. Take any of \((\alpha,h)=(\pm.08,0),(\pm.17,0),(\pm.08,.04)\) in radians and physical units. Its hard marked endpoint displacement, over all orthogonal alignments and translations, is exactly \(2q^2=1.39511808\). This also holds when the true roll extent \(g\) of the lid varies in \([.465,.471]\), with unchanged opening radius, static planar support and vertical side length.

Write \(B_1=U_{-\pi/2}BU_{\pi/2}\), \(w=B_1 e_z\) and \(v=Q^Tw\) for an arbitrary comparison \(Q\in O(3)\). The initial axial projection \(c=v\cdot Be_z\) determines the same lower bound \(2A(1+c)+p\sqrt{1-c^2}\) for twice the error, since in the final projection \(w\) the four upper extrema have their height differences reversed. Translations cancel in their range. This covers \(c\ge c_*\) exactly. On its complement use the 48 upper marks at radii \(.4q,.75q,q\) and sixteen actual bearings per radius. For each mark compute \(w\cdot Y-v\cdot X\). At each of three true stationary levels add the upper and lower support values of \(w-v\) on the centered disk contained in that level's planar convex hull. The radii and heights are respectively \((a,0),(\ell+g,-g),(\ell,-2g-e)\). These extremes give a lower bound on the range of the discrepancies for every \(v\) in a direction box. The physical half-space support bound remains valid if the extremal point lies on the boundary of the planar convex hull.

Each of six signed cube faces is radially normalized. In the order of the six input signs \(+.08,-.08,+.17,-.17,+.08\) with offset, and \(-.08\) with offset, the numbers of final boxes paid by the analytic cone and the support comparison are \((43,95),(43,95),(76,143),(76,143),(44,103),(43,95)\). Exact rational parameter areas sum to six for every input. No boxes remain. The interval calculation covers the full roll-width interval at once.

For the matching upper bound align the two poles and apply \(Q=B_1B^T\). The upper horizontal map in disk coordinates is unchanged and the remaining normal displacement is bounded by \(2A\). Each stationary lower point lies within \(3.4\) of the initial pole. Its error is at most \(4\sin(.17/2)\,3.4+\sqrt2\,.04<2A\) by the triangle inequality for the two small rotations and the horizontal pole displacement. Run 47654459138, job 146097581583, stores the full six signed direction covers in artifact 15989209300, 3,799 bytes, SHA256 9f945d256083bf474ab3f818858f76f74279a5860d2d052fcb74f1c354eb51d4. The earlier broad cube normalization stopped at a nonfinite interval before producing a cover. [Directed comparison spheres](../scripts/r940_close_the_exact_tilted_marked_amplitude_by_covering_only_the_directions_outside_the_algebraic_axial_cone.py)

## True hard diameter and rolling pairs for changed initial poses

For the original \(.47005\) roll, seventeen changed or baseline initial poses were tested using a separate directed disk cover. At each upper label \((X,N)\) and lower witness \((Y,M)\), put \(d=X-Y,\ v=N-M\). If a closed completion has reach at least \(r=D_0/10\), its two inner balls give \(8r\ge |d-rv|\). In particular,
\[
 r\ \ge\ {|d|^2\over \sqrt{(d\cdot v)^2+(64-|v|^2)|d|^2}+d\cdot v}.
\]
Each reported necessary radius is a directed lower bound from actual marks. The sufficient checks independently use \(r=.465\), the whole upper disk and all six signed cross-component distances to the true lid. The circumferential top envelope and the flat lower envelope include all stationary lid bearings. The diameter upper enclosure includes both components and their inward balls. The unknown bridge needs a separate diameter bound.

| Actual initial change | Directed hard diameter upper bound | Six cross checks at .465 |
|---|---:|---|
| \(d_y=.025,.055,.08\) | 4.65038501, 4.65029690, 4.65023049 | Full disk covered in all three cases |
| \(\alpha=+.08,-.08\) | 4.65003787, 4.65038716 | Full disk covered in each case |
| \(\alpha=+.17,-.17\) | 4.64933238, 4.64997444 | Full disk covered in each case |
| \(d_y=.04,\ \alpha=+.08,-.08\) | 4.65016713, 4.65018713 | Full disk covered in each case |

A horizontal shift \(d_x=.05\) already gives \(r\ge.466818\), hence \(D_0\ge4.66818\). The exact hard amplitude \(2A\) alone cannot pay its thirty percent requirement. With \(d_x=.08,.14\), actual opposing balls penetrate by more than .0119315 and .0307735 at the corresponding necessary radii .468826 and .472915. The poses \(d_y=.20\) and \(d_y=.29,\ d_z=-.03\) also produce a strict hard collision at their necessary radii .464703 and .462984. At \(d_y=.10,.14\) the verified penetrations instead use the design radius .465. In the latter case the independently proved necessary radius is only .464026. These two design-radius failures carry the narrower conclusion. Run 47653146942 contains the exact parameter areas, the material witnesses, their signed tests and the retained partial boxes. [Directed initial-pose checker](../scripts/r940_certify_the_entire_shifted_initial_upper_disk_against_the_rounded_lid_and_enclose_its_required_radius.py)
