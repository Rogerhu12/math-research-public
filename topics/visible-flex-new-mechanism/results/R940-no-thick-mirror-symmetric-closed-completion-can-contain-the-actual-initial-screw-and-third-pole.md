# The initial screw and the relocated pole exclude every plane of symmetry of a thick closed completion

**Proved.** Consider the [three-pole material](R940-the-two-original-poles-and-a-complete-third-hemisphere-are-joined-on-one-exactly-isometric-thick-handle.md) at its prescribed initial nonzero pitch. Any compact connected embedded closed surface containing this material and possessing a plane of reflection symmetry satisfies
\[
                    D_0>10.01\,\operatorname{reach}(S).
\]
The crossing preparation may be chosen sufficiently small as in the original existence result. The limiting placement before that preparation gives the stricter coefficient 10.020. The statement holds for arbitrary topology and arbitrary additional material intersecting the putative mirror. It also applies to the [two attached returns and moving closed geodesic](R940-a-second-moving-return-band-is-clamped-at-both-ends-on-the-same-thick-three-pole-handle.md) when the new controls vanish initially. The flat polar port may be retained.

## A mirror cannot meet the connected open screw

Write the reflection plane as \(e\cdot x=b\), with \(e\) a unit vector. The intrinsic curvature of the real screw is a function of its meridian variable \(w\) alone, analytic and nonconstant. Indeed in the meridian arclength coordinate it is \(-j''/j\); a positive nonconstant periodic \(j\) cannot satisfy \(j''+Kj=0\) with constant \(K\). The regular level curves of \(K\) are therefore dense and are open arcs of the actual circular screw orbits. Their signed Frenet torsions have the same nonzero sign at this fixed pitch \(h=-.245\), since each equals \(h\omega/j(w)^2\) in a common oriented cylindrical frame. Torsion of a regular helix is independent of the chosen direction of parametrization and reverses sign under a spatial reflection.

If the mirror met any interior point of the connected retained screw, its reflected open neighborhood and its old open neighborhood would have open intersection in the closed surface. They contain the same point. The local reflection is an intrinsic isometry there and takes regular curvature levels to regular curvature levels. The torsion signs prohibit this. This proof works at a putative tangency and also at a critical latitude, by moving inside the open intersection. It only uses smoothness on the genuine analytic screw and local embeddedness of the completion. Choose the sign of \(e\) so this connected open screw lies on the side \(e\cdot x<b\). One may omit a small entire latitude neighborhood of the crossing station \(242/384\); its complementary latitude arc remains connected, and its union with the widened tongue contains all the screw feet used below.

## Two consequences of the inside and outside balls

Take any \(r\) up to the two-sided reach of the whole closed surface. The unit spherical material bounds \(r\le1\). At a retained screw point \(p\) with unit normal \(N_p\), the mirror image of the normal with exterior orientation is its ordinary reflected vector. The two balls with opposite inside/outside designation at \(p\) and its reflected point have disjoint interiors. Their center separation squared is
\[
            4[(e\cdot p-b)^2+r^2(1-(e\cdot N_p)^2)] .
\]
It follows that \(e\cdot p+r|e\cdot N_p|\le b\). For any retained point \(q\), take its inward center \(c=q-\sigma rN_q\), where \(\sigma N_q\) is the outward normal. The bounded component and its closure are reflection invariant. The ball of radius \(r\) at \(c\) and its reflection both belong to the body. Their combined width along \(e\) gives
\[
                        D_0\ge 2r+2|e\cdot c-b|.
\]
The diameter of the bounded body is that of its boundary. At the limiting reach use open balls or pass to the limit from strictly smaller radii.

For the finite sets below, put
\[
 W(r,e)=\max_{p\ {\rm screw}}\{e\cdot p+r|e\cdot N_p|\}
                -\min_{q\ {\rm retained}}e\cdot(q-\sigma rN_q).
\]
The two inequalities imply \(D_0\ge2r+2W(r,e)\). For \(r\le1\), both support terms are 1-Lipschitz in \(r\), so \(W(r,e)\ge W(1,e)-2(1-r)\). Evaluating \(W\) at 1 is an algebraic support test on the prescribed feet; no unit rolling radius for the complete screw is assumed.

## The initial direction test, including the four independent sign choices

The [reproducible verifier](../scripts/r940_exclude_every_reflection_plane_of_a_thick_closed_surface_containing_the_actual_chiral_screw_and_third_pole.js) takes 277 screw feet and twelve points on the new polar hemisphere. The screw points are midpoints of every third latitude cell of a 768-cell period, omitting the 1.2-cell vicinity of the crossing in the original 384 convention. On latitudes strictly between 312.5 and 346.5 in that convention it includes the second true longitudinal station .60. Those stations lie inside the [paid variable-width tongue](R940-the-actual-widened-screw-supplies-the-full-signed-half-unit-ball-sweep-with-both-rolling-sides.md). The outward quadrature uses 48 subintervals per cell, the fixed physical initial pitch and the original anchor \(121/192\). It carries both the world positions and normals in the true limiting polar frame. On the new hemisphere use twelve equiangular stations at tilt \(-5^\circ\) from its equator. They lie in the spherical part also after the flat-port modification, since their projected radius is \(\cos5^\circ>.8501\).

On each of the six cube faces, choose a candidate pair and one of the two top signs using the center direction. With the same witnesses on the entire cell, verify at its four corners that
\[
 (p\pm N_p-q+\sigma N_q)\cdot v>4.010 |v|.
\]
Position and normal intervals are enclosed by integer boxes at scale \(10^6\). Each signed lower projection is positive and its square is compared with the squared right side using exact integers. For the real difference vector, the left side is linear and the right side convex in \(v\); hence a successful four-corner test gives the entire cell and all positive multiples. Subdivide failures. The bottom screw and bottom sphere are allowed to choose separate orientation signs.

| Bottom screw sign | Bottom sphere sign | Visited cells | Accepted leaves | Unresolved |
|---|---|---:|---:|---:|
| + | + | 98 | 75 | 0 |
| + | − | 106 | 81 | 0 |
| − | + | 94 | 72 | 0 |
| − | − | 66 | 51 | 0 |

Consequently \(W(1,e)>4.010\) in every unit direction. We obtain
\[
       D_0 \ \ge\ 2r+2W(r,e) \ >\ 6r+4.020\ \ge\ 10.020r
\]
in the limiting placement. The actual relative polar-frame preparation converges to this placement in first jets while the indicated screw stations avoid its crossing window. Choose the preparation so that \(W(1,e)>4.005\) uniformly for all four sign choices. This proves the claimed strict bound for the genuine data. The argument used only the initial screw and the twelve small polar stations, so auxiliary pieces and external moving joints have no effect on the exclusion.

## A positive distance from reflection symmetry

For a fixed such initial material there exists \(\eta>0\) such that **every** closed completion satisfying \(\operatorname{reach}(S)\ge D(S)/10\) has Hausdorff distance at least \(\eta\) from its reflection in every plane. This conclusion is conditional on the class of completions being nonempty and gives no numerical value for \(\eta\).

Otherwise take completions and planes with those distances tending to zero. The spherical patch bounds each reach by 1 and hence each diameter by 10; the fixed separated material marks provide a uniform positive lower bound on reach. After a subsequence the sets converge in Hausdorff distance and the planes converge: their normal directions are compact and their offsets are bounded by the presence of a fixed point in the common bounded region. The limit is a compact connected embedded \(C^{1,1}\) surface, still containing the prescribed smooth pieces, invariant under the limiting reflection. For detail, uniform two-sided reach supplies uniformly sized small-slope tangent graphs with uniform \(C^{1,1}\) bounds about any limiting foot. Limits of these graphs give a surface without boundary; the local sheets are unique throughout a smaller ball by the same normal-tube bound. Their ordinary two-point rolling inequalities pass to the limit. Equivalently the projection-radius lower bound is preserved by Hausdorff convergence. Thus its reach is at least its diameter divided by ten. The prescribed material interiors are open in the limiting surface by invariance of domain. The preceding chirality and directed-ball argument applies verbatim and gives a contradiction.

The same compactness argument applies to a sequence which only approaches the prescribed material in spatial \(C^2\), with the retained spherical patch then giving reach at most \(1+o(1)\). For the witnessed asymmetry the actual spatial metric on the filling and the later time path are both free. A finite construction of a closed return on this hard input must already break all plane reflections at the initial time.

## The only proper overlaps are horizontal half-turns, and their two physical ball signs fail

Let \(U\) be the open unmodified nonzero-pitch screw in the initial material, including the widened tongue and with the small crossing latitude removed. Consider an ambient rigid symmetry \(A\) of a compact embedded closed completion. Suppose \(AU\cap U\ne\varnothing\). This intersection is open in the closed surface. The regular intrinsic curvature levels and their torsion first force \(A\) to preserve ambient orientation. A circular helix germ determines its axis as an actual unoriented line: its nonzero constant curvature and torsion determine the axis direction and the projected circular center. On this screw all these axes coincide. Thus \(A\) preserves the actual screw axis as a line.

Use its original cylindrical frame, with physical axial coordinate \(z\), lifted angle \(\phi\), and \(\lambda=h/\omega\). The full screw projects to the meridian \(\Gamma(w)=(r(w),\zeta(w))\), where \(\zeta=z-\lambda\phi\). This is a bounded regular real analytic periodic curve on the *lift*. The defining trigonometric data and positive cylindrical radius are analytic. The signed square root defining \(\zeta'\) stays analytic through each turning station: the certified unique nondegenerate maximum gives an exact double zero with positive analytic residual, and the sign switches there. Positivity of the meridian Schur complement implies \((r',\zeta')\ne(0,0)\). The original \(4\pi\) closure and \(2\pi\) sign change of \(\zeta'\) were proved on this same meridian. Euclidean arclength therefore parametrizes it analytically on the real line, including self-crossings. Two congruent open parameter arcs agree after an arclength shift with either sign of the parameter. Analytic continuation extends the equality along all arclength. One can choose a regular image arc away from isolated branch crossings, or take the two local parameters of the actual surface patches before projecting.

If \(A\) preserves the axial direction, it rotates through an angle \(\tau\) and translates by \(b\) along the axis. Select a real lift of \(\tau\) on the open intersection. The meridian map translates the second coordinate by \(b-\lambda\tau\). Boundedness of the whole continued meridian forces \(b=\lambda\tau\). Boundedness of the orbits of \(A\) on the closed surface forces \(b=0\). Since \(\lambda\ne0\), \(A\) is the identity.

If \(A\) reverses axial direction, it acts by a planar reflection in the transverse plane and reverses \(z\). With a lift of its transverse angle chosen on the open intersection, it has the form
\[
 H_\tau(x,y,z)=\big(x\cos\tau+y\sin\tau,\ x\sin\tau-y\cos\tau,\ C+\lambda\tau-z\big),\qquad \tau\in\mathbb R .
\]
The second meridian coordinate goes to \(C-\zeta\), so bounded continuation fixes \(C=\max\zeta+\min\zeta\). The meridian symmetry \(w\mapsto w+2\pi\) gives \(C=\zeta(w)+\zeta(w+2\pi)\) at any station. Keeping all real \(\tau\) includes every change of lift.

The [half-turn verifier](../scripts/r940_test_every_overlapping_rigid_copy_of_the_three_pole_initial_screw_by_its_diameter_and_opposite_ball_centers.js) uses the same 277 screw and twelve cap feet as the direction test. It transforms them back into the original screw frame by the actual anchor, including its translation. One screw-to-cap squared distance is greater than \(52.5722\). Any completion with reach at least \(D_0/10\) therefore admits radius .70 on both sides, and the remaining true spherical material gives \(D_0\le10\). The axial coordinate of the first screw foot has absolute value less than 7, \(|C|<4\), and \(|\lambda|>.24\). Its distance from its own half-turned image bounds \(|\tau|<(10+14+4)/.24<128\).

For each closed parameter interval the code selects one pair of actual feet or one pair of actual .70-center sites using the midpoint. Interval operations then check one of two inequalities on the whole interval:
\[
 |p-H_\tau(q)|>10.001,\qquad
 |p+.70N_p-H_\tau(q-.70N_q)|<1.399.
\]
In the second test both old feet belong to the connected screw, so their inside/outside designations are opposite for either global orientation. An isometry of the closed surface preserves its bounded component, and genuine opposite centers must be separated by at least 1.40. The first alternative exceeds the maximum allowed initial diameter. Starting with the full interval \([-128,128]\), 235 visits gave 58 diameter leaves and 60 opposite-center leaves, with maximum depth 12 and zero unresolved intervals. These strict margins absorb the arbitrarily small actual polar-frame preparation. The retained analytic screw itself is unchanged outside the crossing neighborhood.

It follows that **every nonidentity ambient symmetry of a qualifying initial completion takes \(U\) to an open set disjoint from \(U\)**. In particular, pairing two banks by rigid copies that overlap on an open part of this true screw cannot close the material with the required reach. For any two distinct ambient symmetries their images of \(U\) are disjoint, by applying the result to their relative isometry.

The group is finite with an explicit bound for arbitrary orientable closed topology. Write \(r=D_0/10\). Integrating the normal Jacobian over offsets \((-r,r)\), using \(K\ge-r^{-2}\) and the three-dimensional isodiametric inequality, gives
\[
 \tfrac43r\,\mathrm{area}(S)\ \le\ \mathrm{vol}(S_{(-r,r)})
 \ \le\ \tfrac{\pi}{6}(D_0+2r)^3,\qquad
 \mathrm{area}(S)\le 2.16\pi D_0^2\le216\pi .
\]
The [widened material tongue](R940-the-actual-widened-screw-supplies-the-full-signed-half-unit-ball-sweep-with-both-rolling-sides.md) alone has area greater than 1.7352 and stays away from the crossing window. The disjoint images therefore imply \(|\operatorname{Sym}(S)|\le391\). For a genus-one completion the total Gaussian curvature vanishes and the first coefficient in the volume formula is \(2r\), giving \(\mathrm{area}(S)\le144\pi\) and **at most 260 ambient symmetries**. This still permits finite groups whose distinct screw copies occupy disjoint parts of the surface.
