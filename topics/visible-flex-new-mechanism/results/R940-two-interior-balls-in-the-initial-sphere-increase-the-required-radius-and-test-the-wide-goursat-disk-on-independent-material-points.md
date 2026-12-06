# Two initial interior balls force a larger radius on the physically fitted upper disk

Let a closed embedded initial sphere have diameter \(D_0\), with the required reach of at least \(r_*=D_0/10\). For two initial material points write \(d=P-Q\), \(v=N_P-N_Q\), using the outer normals. The two open balls of radius \(r_*\) centered at \(P-r_*N_P\) and \(Q-r_*N_Q\) lie inside the bounded component. This follows first for each smaller offset and then by a limit. The diameter of the closed bounded solid equals the diameter of its boundary. Consequently
\[
 |d-r_*v|+2r_*\le D_0,\qquad
 r_*\ge\frac{|d|^2}{\sqrt{(d\cdot v)^2+(64-|v|^2)|d|^2}+d\cdot v}.
\]
The denominator is positive for distinct points. Every pair provides a lower bound on the radius that must be available in every frame. This computation also applies when the initial bridge changes and these two initial positions and normals remain fixed.

For the smaller Enneper reference use the positive strong-axis rim and the point \((-\ell,0,-2g-e)\) on the actual bottom flat. Here \(H=2.0048,\ q=.8352,\ \ell=.9426,\ r_s=.47005,\ e=.0004\), and the rounded-lip width \(g\ge r_s\). The two normals are \((-n,0,m)\) and \(-e_z\), where \(n=2q/(1+q^2)\), \(m=(1-q^2)/(1+q^2)\). Put \(p=q-q^3/3\). At \(r=.463\) the exact lower bound on \(|d-rv|^2-64r^2\) is
\[
 (\ell+p+rn)^2+(H+q^2+2r_s+e-r(1+m))^2-64r^2
  = \frac{327716891855384413258649}{10118240356445312500000000}>0.
\]
The positive root of the same lower quadratic exceeds .46351754736798 by exact bisection. This is a necessary lower bound for \(D_0/10\) and is distinct from the .4699 radius certified for the original complete shape. The stronger tests below use .463.

## What remains fixed when the outer sectors of the upper disk change

The earlier [all-placement exclusion](R940-no-proper-rigid-placement-of-the-middle-enneper-disk-can-match-the-smaller-initial-metric-and-fixed-rounded-lid.md) used every one of 73 analytically prescribed upper positions and normals. The next three Goursat data sets preserve the open square \(|\Re(e^{i\pi/4}w)|,|\Im(e^{i\pi/4}w)|<.60\) in the stationary disk, where \(w=e^{it}z\) for the marked input \(z\). For \(t=\pi/4\) this leaves the pole, both complete inner 24-point rings, and the four *diagonal* outer labels. The previous pole bound obtained from the two axial rim labels can no longer be used. The two opposite .67\(q\) inner weak-axis labels still have midpoint equal to the actual middle pole. The extra initial radial cap segment to the original weak rim has length at most \(.33q(1+q^2)\). Using the two original weak meridians and the opposite fixed opening points gives a pole radius less than 2.09 after the common-metric tolerance.

There are actual point placements satisfying the resulting finite 53-by-646 necessary system at radius .397. One has pole \((.082944,-.405504,1.564507)\) and rotation
\[
  \frac1{1883}\begin{pmatrix}183&866&-1662\\-542&1623&786\\1794&402&407\end{pmatrix}.
\]
All the stored necessary upper balls, lower chord bounds, signed point balls, oppositely signed pairs and vertical tangent budgets are rechecked as integer inequalities at this point. Two further placements were recorded in charts 0 and 1 of run 47650119240. The proof of passage for a particular placement is independent of whether other chart cells are excluded. [Retained-square checker](../scripts/r940_check_only_the_exact_natural_square_of_the_three_new_wide_goursat_saddles_against_the_fixed_lid.py)

Three actual wide Goursat rims with trace strengths .006, .10 and .30 were subsequently evaluated from the stored level-640 inverse characteristic tables at the true middle material angles. All 20 released rim positions and normals were restored to the geometric tests, then the six pose parameters were fitted from three of the admitted placements. The smallest measured full-row violations were respectively .26970565, .26291400 and .10235668. For the .30 case the leading contact was a pure upper length bound from \(u=5\pi/12\) on the rim to lower label 43. The sign and both physical endpoint covectors were saved. These are local pose fits. The certified exclusion of every placement for the old complete hard disk does not transfer to them. Run 47650900195 preserved the three full material-pressure artifacts 15988017781, 15988261477 and 15987448990. [True-rim shape and pose stresses](../scripts/r940_fit_the_actual_three_changed_goursat_rims_to_the_fixed_subdisk_pose_windows_and_record_all_endpoint_stresses.py)

The later four-trace solve physically changed a much larger part of the disk. It used 32 trace coefficients, with the smallest onset .12, and six pose coordinates. Five finite steps reached a measured maximum of \(-.00262993\) at level 560 on the original material labels and radius .397. Its measured upper displacement was .23334454 and its normal change was .6248286. These new fields and traces are in run 47651508205, artifact 15988935365, 47,389,696 bytes, SHA256 85aecfa9d43c994ae1a34d481234efa3133c9b3f9a0faf6f0c8598bb5860334f. [Four-trace solve](../scripts/r940_match_the_actual_middle_saddle_to_its_full_material_distance_window_using_four_independent_characteristic_trace_functions.py)

## Independent material labels, stronger balls and direction-dependent tangent loss

Keep the original initial material reference, or choose the upper trace amplitudes to vanish in the initial frame and retain the stated initial path budgets. Write \(L_0\) for an actual upper bound on an initial intrinsic distance, \(k=\sqrt{(1+\epsilon)/(1-\epsilon)}\), and take \(k\le1.000002\) for the prices. For the lower chord test use the initial Euclidean distance \(d_0\) of this particular material pair. At radius \(r=.463\) the lower bound on the middle chord is
\[
               2r\sin\min\{\pi/2,d_0/(2kr)\}.
\]
This uses the short-chord intrinsic-distance bound for a surface of reach \(r\). Pairs with \(d_0<\pi kr\) receive the smaller bound in this formula. Oppositely signed ball centers always require distance at least \(2r\).

For each real unit vector \(w\) we also impose
\[
 w\cdot(X-Y)+r\bigl(\arcsin|w\cdot N_X|-|w\cdot N_X|\bigr)
             +r\bigl(\arcsin|w\cdot N_Y|-|w\cdot N_Y|\bigr)\le k L_0 .
\]
Here every available upper price is greater than \(\pi r\). Along a unit-speed shortest geodesic the Euclidean tangent turns by at most \(1/r\). The two endpoint losses apply on disjoint half intervals when the actual length is at least \(\pi r\). For shorter lengths each loss is integrated only over the applicable half interval. The resulting upper bound on projected displacement is nondecreasing in total length, so evaluation at the available \(kL_0\ge\pi r\) yields the displayed inequality even in that case.

Run 47652042171 recovered the actual stored .30 inverse solution and its full new input controls, with no new characteristic solve. At the original 73 upper and 646 lower labels, the point-to-point upper price still passes by .00262993. The oppositely signed centers of upper label 57 and lower label 141 have measured separation smaller than \(2r\) by .17063566. The pairwise lower chord and direction-dependent tangent tests exhibit violations of .11806129 and .13280401 respectively.

An independent midphase read used 448 material upper points and 1,088 lower points. The upper radii are \(.12+i(.8352-.12)/6\) for \(0\le i\le6\), with 64 angles on each ring. The lower rim uses 64 half-step bearings, an actual opening point, twelve upper or lower roll points, and four bottom flat points at each bearing. All new material paths are priced by 110-bit Arb along the original 86 meridians. The strongest measured violation was .21973097 at upper 434 and lower 1003 for \(w=(-.75368646,-.58369716,.30208333)\). The direct upper chord alone violated its price by .07046483. The largest oppositely signed ball-center deficit was .17408213. These quantities are evaluations of the stored finite Goursat reconstruction, with the analytic radius and price bounds as inputs.

For a definite seven-phase continuation, freeze the changed stationary Goursat disk on the tested middle subinterval and evaluate each rotated material point at \(e^{it}z\). The pole moves from \(He_z\) toward the stored middle pole with weight \(\sin(2t)\), while the rigid angle uses that same weight on the logarithm of the fitted middle rotation. The observed maximum violations in chronological order from \(t=\pi/16\) through \(7\pi/16\) were .56109, .60358, .45462, .21973, .39357, .58240 and .83629. Other pose trajectories or other physical disk deformations remain available. The strict initial radius estimate still needs revisiting if the initial upper pose or its strong-axis normal changes.

Job 146090075378 stored both full midpoint observations and all active rows for the other phases in artifact 15987789579, 47,146,171 bytes, SHA256 72a215a3d42c6f6a4d4d66f6f3fb6c9646a39382ec2bf31fd303f9aaeef75304. The new-finite test uses the measured upper coordinates and normals, signed lower coordinates, exact material labels, all directed path prices, the pairwise chord thresholds, and the world tangent-test directions. [Independent radius and material checker](../scripts/r940_price_the_matched_goursat_disk_with_the_self_consistent_initial_radius_and_new_material_chords_in_seven_phases.py)


## Maximizing the endpoint projection over the complete direction sphere

For an ordered pair write \(d=X_i-X_j\), \(n=N_i\), \(m=N_j\) with oriented unit normals, and \(U\) for the available marked length price. For \(U\ge\pi r\) the preceding endpoint loss tests every \(w\in S^2\) using
\[
 h(w)=d\cdot w+\ell_n(w)+\ell_m(w),\qquad
 \ell_n=r(\pi/2-\theta-\cos\theta),\quad\theta=d_{S^2}(w,\{n,-n\}).
\]
For \(0<\theta<\pi/2\) the two eigenvalues of its spherical Hessian are \(r\cos\theta\) and \(-r(1-\sin\theta)\cot\theta\). The equatorial derivatives match to second order. Its pole is a downward cone whose superdifferential is the tangent disk of radius \(r\). These statements also give the geodesic second derivative upper bound across the nonsmooth pole, by one-sided differentiation along any great circle.

For a proposed upper bound \(T>\pi r\), the part of the sphere where \(h\) could exceed \(T\) lies in \(C=\{w:d\cdot w\ge T-(\pi-2)r\}\). Each loss is at most \(r(\pi/2-1)\). This positive-height cap is geodesically convex and its complete objective has geodesic second derivative at most \(-\lambda\), where \(\lambda=T-\pi r>0\). Consequently every \(w\in C\) and every supergradient \(g\) there give
\[
 \max_{S^2}h\le\max\{T,\ h(w)+|g|^2/(2\lambda)\}.
\]
Indeed one integrates the second derivative inequality along a minimizing geodesic to the maximizer and maximizes \(|g|s-\lambda s^2/2\). At a pole, the known superdifferential disk allows subtraction of up to \(r\) from the norm of the other gradient terms.

On the previously stored middle reconstruction, the finite material labels and prices from the preceding section now have the following directed bounds for \(\max_{i,j,w}(h(w)-U_{ij})\). The physical normals in the finite records are normalized before use. Every retained Cartesian binary64 coordinate and price is read as its exact dyadic number. The input retains the original numerical characteristic reconstruction.

| Material pairs | Previously sampled maximum | Directed full-direction interval | Lower-bound witness |
|---|---:|---:|---|
| \(73\times646\) | .13280401 | [.136371, .136484] | (68, 604) |
| \(448\times1088\) | .21973097 | [.222185, .222298] | (434, 1003) |

The maximizing witness directions are approximately \((-.733122,-.612909,.294746)\) and \((-.730187,-.584044,.354569)\). Directed evaluation at each witness gives the stated lower endpoint. An integer coordinate enclosure eliminates pairs beyond the proposed upper threshold using \(|d|+(\pi-2)r\). The remaining 973 and 3,803 pairs pass the strong concavity test with 100-bit Arb. Both unresolved lists are empty. This covers the continuous sphere of projection directions for every listed material pair. Other material points and reconstruction errors require their own estimates.

Run 47653983585 returned jobs 146096089906 and 146096090162. The original-label artifact 15989816386 contains 55,889 bytes with SHA256 7f33700a8ebc51d2e8d43edc8a417efccd98c9906cc21fef322a5c4964d578d6. The new-label artifact 15989417309 contains 208,914 bytes with SHA256 597b435c4592175991ec2ca8e3f08b01183844fd59ecacd89d9e36db1b084942. Each contains the witnesses and a count of every accepted or unresolved pair. [Full-direction verifier](../scripts/r940_bound_every_spatial_tangent_projection_between_two_oriented_material_points_by_one_strongly_concave_spherical_cap.py)
