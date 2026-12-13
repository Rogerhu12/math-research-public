# Oppositely curved rigid panels and flat edge extensions on the two-disk screw surface

Start with the [two complete moving meridians](./R940-two-disjoint-complete-meridians-divide-the-moving-thick-screw-into-two-disk-filling-problems.md), its original 1.20 material arm, exterior line and actual screw over the whole interval −.245≤h≤1.557. The connected genus-one surface with two boundary circles admits additional rigid panels of material area **greater than 2.62**, positive Gauss-curvature integral **greater than .64** and absolute negative Gauss-curvature integral **greater than 2.38**, at every time. These three bounds refer to the added panels alone and hold for arbitrarily small requested common metric tolerance. The initial diameter stays below 8.655, the two-sided rolling radius is .87, and both previous marked inequalities remain strict.

Four compact portions of the free side edges also have genuinely developable continuations. Their total longitudinal length exceeds 7.1986. The straight generators admit an explicit curvature-controlled range, and a single flat reference chart works across all times. Global rolling for these edge continuations is proved on some common positive width. The two remaining disks still need a thick filling with their complete common metric.

## Two different profiles sharing each rigid cylinder

Write R=.87, a=.90. At each of the two material stations w=121·4π/192 and w=4π/192 use the same frame O=X−aN, E=unit((X−RN)′), J=E×N and n(θ)=N cosθ+J sinθ as in the two-meridian certificate. Relative to O the ideal spherical panel is

    Y=a(cosφ n+sinφ E),    ν=cosφ n+sinφ E.

Take the **positive** axial half of the spherical windows below. The ideal negative-curvature panel lies on the other side of the same cylinder. It is a patch of the inner side of a ring torus with major radius 2a and minor radius a,

    Y=(2a−a cosφ)n+a sinφ E,    ν=cosφ n−sinφ E,    −p≤φ≤0.

The table lists (θ start, θ end, p) in degrees. Overlapping windows on one wing are taken in union.

| Station | Sphere | Inner torus |
| --- | --- | --- |
| 121/192 | (85,180,4), (180,275,4), (115,240,8), (170,190,12) | (90,180,32), (180,270,32) |
| 1/192 | (140,200,4), (200,280,4), (180,250,7) | (145,250,23) |

The physical meridian uses the previous nearly circular convex template Γ, including its small straight attachment interval. Retain the original short rigid cylinder on both sides. On its positive wing use Γ+wνΓ+(d+z)E, with w′=−sinβ and z′=cosβ. On its negative wing use Γ+wνΓ−(d+z)E, with w′=sinβ, z′=cosβ. The parameter is actual profile arclength. Ramp β′ smoothly from zero to 1/a in an arbitrarily short interval and then keep it at 1/a, starting with β=0. The angular coordinate is inherited from the planar template. Smooth the outer boundaries inside the stated windows and shorten their angular and profile ranges by arbitrarily small amounts. One can use a smooth taper through each corner of the stepped outline. These two wings belong to the fixed rigid template in its moving spatial frame, so their full metric is exactly static. The old flat junction is a positive angular distance from these windows.

The actual principal curvatures have magnitudes |β′| and |κΓ cosβ/(1+wκΓ)| and the area element is (1+wκΓ)du dℓ. The published template has κΓ<1/.89. On the positive side w differs uniformly from a(cosβ−1) by arbitrarily little. Even at 12 degrees the second radius exceeds .889 before such a small perturbation. On the negative side w≥0 throughout. All new pieces and small extensions of their edges have a strict .88 focal radius. With the indicated choice of exterior normal, the signed curvature measure of the two wings is respectively +κΓ cosβ β′ du dℓ and its negative. The turning measure of the convex templates tends weakly to the circular turning measure, by monotonicity and uniform convergence of their tangent angles. Thus the cutoffs, small straight arcs and smoothing of the corner windows preserve any strict lower bound below the following limiting values.

| Added integral | Lower endpoint | Upper endpoint |
| --- | ---: | ---: |
| Integral of positive K | .640874209635 | .640874209639 |
| Integral of the absolute value of negative K | 2.380842659137 | 2.380842659140 |
| Sphere area | .519108109804 | .519108109807 |
| Saddle area | 2.105718245041 | 2.105718245045 |
| Total area | 2.624826354846 | 2.624826354852 |

Here an angular span Δ at latitude p contributes Δ sin p to the corresponding Gauss integral. The spherical area is a² times this number, and the saddle area is a²Δ(2p−sin p). No vanishing-width limit is imposed on the angular or profile widths of the retained panels.

## True centers for the old surface, the arm and both panels

For an old signed center Cσ=X+σRN put x=(Cσ−O)·N, y=(Cσ−O)·J and z=(Cσ−O)·E. For the spherical panel the new opposite center is O+(a−σR)(cosφ n+sinφ E). The checker covers the full symmetric range −p≤φ≤p, including the positive half actually used. Write H for the maximum of x cosθ+y sinθ on a θ interval. The spherical gap uses the maximum of H cosφ+|z| sinφ for 0≤φ≤p.

For the saddle write k=a+σR. Its opposite center is O+(2a−k cosφ)n+k sinφ E. The coefficient 2a−k cosφ is strictly positive. After eliminating θ the minimum squared signed-center separation equals

    |Cσ−O|² + 4a² + k² − 4aH
      − 2k max_{0≤v≤p} [(2a−H)cos v − z sin v].

For a certified upper bound on H this expression remains a lower bound since its derivative before elimination is −2(2a−k cos v). Each angular support has only the two endpoints and possible aligned direction to check. When interval dependency is large, the program also encloses the direct sum of three squared coordinate differences over angular boxes of widths at most 5 and 2 degrees. In the cells neighboring the frame anchor, it intersects absolute center enclosures with the integral of (X′+σRN′) projected along the same actual N,J,E. Each physical arm sign is priced on all 32 consecutive straight-generator intervals.

| Family | Station | Tested pitch boxes | Positive leaves | Minimum certified squared distance less 4R² |
| --- | ---: | ---: | ---: | ---: |
| Sphere | 121/192 | 244 | 244 | >.01518 |
| Sphere | 1/192 | 256 | 250 | >.01145 |
| Saddle | 121/192 | 183 | 183 | >.09106 |
| Saddle | 1/192 | 185 | 184 | >.05791 |

All 861 leaves together cover all twelve pitch segments for every family and station, with zero unresolved leaves. The threshold 4R² is subtracted only after outward interval operations. the final binary64 residual subtraction, if rounded, cannot affect any quoted strict lower endpoint. On 118 further pitch leaves both real saddle inward-center sets have distance >1.77314 from the previously prescribed unbounded line. The spherical inward centers remain within .03 of O, so the line retains its earlier clearance. The perturbations of the actual templates can use these uniform strict margins.

At the initial time a saddle inward center is no further than .984448 from the first O or .712351 from the second. Testing the actual axial directions yields bounds 6.849188 and 6.388825 to the old screw inward centers and 5.074565 and 5.113289 to the 1.20 arm inward centers. The first check uses 1,096,320 angular subboxes in addition to its coarse cut. The two initial O's have distance <4.887, so even a pair of saddle inward centers does not enlarge the previous diameter allowance of 6.914943. At arbitrary times the O's have distance >4.80050. An outward panel center at either station is at most 1.83 from its O. the triangle bound using (2a−k cosφ)²+(k sinφ)² gives this bound on the saddle with k=.03. Hence any new pair of opposite centers from different stations is farther apart than 4.80050−1.83−.984448>1.986.

To check centers on one station, first use an exactly circular Γ and extend the wings past their material edges. The two wings and the central cylinder are one surface of revolution. Their common planar (horizontal radius, axial coordinate) profile has strictly monotone axial coordinate and both curvatures within the .88 window. Extend the planar profile at its two ends by tangent rays. For |λ|<.88 each parallel profile is still a graph, since its axial derivative is the old positive derivative times 1±λκ. At fixed axial coordinate its horizontal position changes strictly in one direction with λ, with derivative ±1/z′. This proves the two-sided radius for the whole extended planar graph. The map from space to (horizontal radius, axial coordinate) is 1-Lipschitz, and the projected signed centers are the correct planar centers because their horizontal radii are strictly positive on the actual wing intervals. Opposite open planar balls are in different components. This gives both ordinary and opposite ball inequalities of the circular model. For distinct feet the tests are strict at .87 by interpolation from the larger radius. for example the opposite-center squared gap is concave as a function of R and at zero equals the strictly positive squared chord.

For the actual templates the distant strict bounds persist by compactness and C¹ closeness. For approaching local feet, the extended profile graphs have uniformly continuous first derivatives and the uniform .88 focal bound. On progressively smaller tangent disks their graph slopes tend uniformly to zero. the graph Hessian comparison and Taylor's formula therefore give local two-sided rolling at any radius strictly below .88. Applying it first at an intermediate radius and separating the two graph-side balls gives the corresponding local opposite-center inequalities. This argument does not require uniform convergence of the second derivatives of Γ to those of a circle. The mixed inequalities above against the old screw and the arm have uniform positive margin, including both choices of signs. Consequently sufficiently small actual old transverse widths and template preparations preserve all these bounds simultaneously.

The windows avoid each rigid compression edge. The convex disk inside each meridian is still covered in its interior by its inward open balls, so the new material cannot cross it. The original two disks and their collars still admit the same thin closed completion.

## Flat material continued from four actual free edges

On either genuine s-constant screw edge let x denote physical arclength, T its unit tangent, U an in-surface unit conormal, and N the true surface normal. The boundary data are moved by an actual screw isometry of space when changing the constant s. In an oriented Darboux frame put T′=κg U+κn N and U′=−κg T+τg N, setting q=τg/κn wherever κn≠0. The surface

    Y(x,v)=C(x)+vD(x),      D=U−qT

is developable, and N stays constant along each generator. Its full Gram matrix equals that of c(x)+v(u(x)−q(x)t(x)), where c is the planar development of the intrinsic boundary and (t,u) is its planar orthonormal frame. This follows by differentiating D. its two tangential components are exactly the components of the planar generator derivative, and its normal component vanishes. The development c depends only on the old static g. Inverting each phase's planar map gives the same Euclidean metric on the developed strip. The initial curve may overlap in the plane outside a local chart. the strip can equivalently be registered in the abstract Fermi coordinates of that curve.

The only nonzero principal curvature on v=0 is −|N_w|²/(N_w·X_w), up to the common sign convention. Its value at v is divided by 1−vΛ, where

    Λ=κg(1+q²)+dq/dx = (N_ww·D)/(N_w·X_w).

Indeed differentiating N_w·D=0 gives N_ww·D=Λ (N_w·X_w). The source encloses the true normal acceleration by elementary jets in the regular zone and the difference of the two signs' second-center derivatives near the moving double root. Against the 96 full pitch cells, a first scan of all 768 latitude cells finds three full windows with |κn|>.03071. The following subarcs avoid both complete meridians, all their prepared neighborhoods, and the 1.20 arm.

| w range in units of 4π/768 | Boundary length | Slope bound | Regression coefficient bound | Absolute edge curvature bound |
| --- | ---: | ---: | ---: | ---: |
| [126,170] | >2.19608 | 4.064 | 9.542 | .97326 |
| [446,474] | >1.56080 | 1.715 | 5.862 | .96094 |
| [496,540] | >2.59360 | 2.440 | 38.714 | .79603 |
| [555,579] | >.84809 | 2.083 | 19.201 | 1.03124 |

The 13,440 signed derivative boxes imply throughout |v|≤.004 an absolute principal curvature <1/.89 on every subarc. The static boundary turning satisfies |κg|<2.176. Remove .02 arclength at either end. For |y|≤.003, the point c(x)+yu(x) has a unique generator foot within |x′−x|<.02. At x′=x±.02 its tangential displacement has the corresponding signed magnitude at least .02 cos(.02·2.176)−.003 sin(.02·2.176), while its conormal displacement is at most .003+2.176·.02²/2. Multiplying the latter by 4.064 leaves strictly less than the former. The equation (c(x)+yu(x)−c(x′))·(t(x′)+q(x′)u(x′))=0 therefore changes sign. At each root |v|<.004 and its derivative in x′ equals −(1−vΛ)<0, proving uniqueness. This establishes a common flat chart with explicit local focal bounds along more than 7.0386 units of true edge length.

For a C² match, express the old and new sides in the same boundary Fermi coordinates. The match of position, T and U gives the first jet. Matching κg, κn and τg gives all second derivatives containing the boundary tangent. The other tangential components of the transverse second derivative can be matched by using the Fermi normal coordinate on both metrics. The remaining difference is one normal second derivative. On a thin log-scale annulus interpolate between the old extension and the developed map, with |vχ′|+|v²χ″| tending uniformly to zero. The limiting normal second form stays in the segment between two forms whose absolute curvature is strictly below 1/.87. The metric error tends uniformly to zero because the two maps agree to first order at the seam. A single smooth static reference can interpolate the two metric expressions on the same small annulus. The fixed, nonvanishing main part of the developed extension remains exactly flat.

One can taper each wing away from its longitudinal endpoints. First take the old true screw edge width positive and small and fix the four disjoint compact intervals. Around the seam use the common uniformly bounded curvature and local tangent-graph argument just given. Everywhere else strict inequalities between the original, distinct feet, the rigid panels and the independent arcs persist on a sufficiently small fixed transverse width. This gives a positive globally rolling flat addition independent of the requested accuracy. The explicit .003 chart concerns the local extension. a quantitative all-pairs bound on that entire .003 width is a separate calculation. The construction does not yet give a complete thick metric filling of the two disks.

[Rolling panel checker](../scripts/r940_add_oppositely_curved_rigid_panels_to_the_two_rolling_screw_meridians.js) · [Developed edge checker](../scripts/r940_find_flat_continuations_from_the_complete_moving_material_edges_of_both_screw_disks.js) · [Directed returns and pitch addresses](../computations/20261213-opposite-rigid-panels-and-flat-edges-on-the-two-disk-screw.json).