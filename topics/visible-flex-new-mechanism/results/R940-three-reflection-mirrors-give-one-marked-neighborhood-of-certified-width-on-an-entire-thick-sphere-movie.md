# Three reflection mirrors give one marked neighborhood of certified width on an entire thick sphere movie

Let a time-continuous family of smooth embedded spheres have reach at least \(r>0\). Suppose three commuting spatial reflections have fixed curves forming an octahedral graph on every sphere. Assume that their crossings are transverse at right angles and that each of the twelve corresponding edge lengths is independent of time. Write \(d_*\) for the smallest edge length. The [three-mirror calibration of the actual 118-interval sphere motion](R940-positive-diagonal-world-scales-match-both-whole-mirror-meridians-and-the-marked-equator-to-the-fixed-middle-sphere.md#an-entire-118-interval-closed-sphere-motion-with-a-common-marked-mirror-graph) has precisely these lengths and six fixed vertex labels.

For \(0<h\le r/100\) and \(10h<d_*\), use the same abstract flat surface at every time: a square \([-h,h]^2\) at every vertex and a Euclidean strip of transverse width \(2h\) along each edge, with the square counted only once at the joins. There is a registration of this whole neighborhood into each physical sphere. It is an isometry on all twelve centerlines including their vertices, and its two relative metric eigenvalues throughout the flat neighborhood belong to
\[
 [\,1-17(h/r)^2,\ 1+17(h/r)^2\,].
\]
The relative error between any two registered physical metrics there is at most \(35(h/r)^2\). The comparison uses all points and all times.

## Normal distance to an entire mirror

The fixed curve of a reflection is a geodesic. On a smooth compact closed embedded sphere of reach at least \(r\), the intrinsic injectivity radius is at least \(\pi r\): the sectional curvature upper bound \(1/r^2\) gives that conjugate-radius lower bound, and in Klingenberg's alternative a shortest closed geodesic has length at least \(2\pi r\) by Fenchel's total-curvature theorem and the extrinsic bound \(1/r\) on its curvature. A unit-speed geodesic normal to a mirror, continued by reflection, runs between a point and its reflected point. If its two-sided length is less than \(\pi r\), it is their unique minimizing geodesic. Thus there cannot be two mirror-normal representations at distances less than \(\pi r/2\). Normal coordinates have positive Jacobi density there by the lower comparison with \(\cos(y/r)\). Conversely a point at distance below this threshold has a nearest foot on the closed mirror, which gives that representation.

Use \(y\) as signed normal distance and \(\ell\) as arclength on a first mirror \(C_1\), starting at an intersection with \(C_2\). The metric in these coordinates is \(dy^2+j(\ell,y)^2d\ell^2\), with \(j(\ell,0)=1,\ j_y(\ell,0)=0\). On \(|y|<\pi r/2\),
\[
 \cos(y/r)\le j(\ell,y)\le\cosh(y/r).
\]
For signed distance \(x\) to \(C_2\), its Hessian has zero eigenvalue in the normal direction and other eigenvalue of absolute value at most \(\tan(|x|/r)/r\). Both statements follow from the scalar Jacobi equation and Riccati comparison for \(-1/r^2\le K\le1/r^2\); the same bounds apply on the two sides of the mirror.

## One chart across a crossing and its four arms

Orient \(x\) so that \(x=\ell\) on \(C_1\) near the chosen crossing. The normal segment from \(C_1\) to the crossing is the corresponding subarc of \(C_1\), perpendicular to \(C_2\), so the normal-distance identification is exact. With \(c=\langle\nabla x,\nabla y\rangle\), reflection across \(C_1\) gives \(c=0\) on \(C_1\). Along a unit-speed \(C_1\)-normal segment,
\[
 \partial_y c=\nabla^2x(\nabla y,\nabla y).
\]
When \(|\ell|\le4h,\ |y|\le h\), the distance to \(C_2\) is at most \(5h\) along the entire segment. Put \(u=h/r\le .01\). Then
\[
 |c|\le u\tan(5u)<5.01u^2,\quad |x-\ell|\le5.01hu^2,\quad
 x_\ell=j\sqrt{1-c^2},\quad |x_\ell-1|<.505u^2 .
\]
The sign is positive on the centerline and cannot change while \(|c|<1\).

Choose an even cutoff \(\chi(\ell)\), equal to one for \(|\ell|\le2h\) and zero for \(|\ell|\ge4h\), with \(|\chi'|\le1/h\). For instance a clamped quintic transition on length \(2h\) has maximum derivative \(15/(16h)\). Replace the longitudinal coordinate by
\[
 s=\ell+\chi(\ell)(x-\ell).
\]
Near the vertex these are just the two signed distances \((x,y)\). Farther out, use the usual mirror Fermi coordinates. In the transition region \(|s_\ell-1|<5.515u^2,\ |s_y|<5.01u^2\); the Jacobian \(A=D(s,y)/D(\ell,y)\) has \(\|A-I\|<7.5u^2\). Its determinant is positive. The singular values of the physical chart relative to flat \((s,y)\) therefore lie between \(\cos u/(1+7.5u^2)\) and \(\cosh u/(1-7.5u^2)\). Squaring gives the announced \(17u^2\) bound. At \(y=0\), \(s=\ell,\ s_\ell=1,\ s_y=0\); the full pullback metric is exactly flat there. Relating two such matrices costs at most \(34u^2/(1-17u^2)<35u^2\).

If the \(h\)-neighborhoods of two mirrors meet, the foot on the first is within \(2h\) of the second. Its unique nearest point on the second is fixed by reflection across the first, hence is one of their actual vertices. The unique short geodesic to that foot is fixed pointwise and is a subarc of the first mirror. Thus \(|\ell|\le2h\) at any overlap, where the two charts agree exactly in their common signed distance coordinates, up to exchanging and reversing coordinate axes. If three tubes met, two distinct vertices on the first mirror would lie within \(4h\) of one another along that mirror, contrary to the edge-length hypothesis. Intervals along the same mirror cannot overlap improperly because its normal map is injective. These facts identify the common regions precisely with the vertex squares. The map varies continuously with the spheres. Isotopy extension on a slightly larger strip gives a material diffeomorphism of the full sphere preserving the prescribed labels; only the stated neighborhood carries this metric estimate. The complement has eight disk faces.

## Application to the calibrated closed motion

Use \(r=.29852346\), which the whole-time three-length calculation already certifies, independently of the continued test for the stronger threshold \(D_0/10\). The four equatorial edges each have length \(1.5932973804618084\) to the displayed precision; the remaining eight edges each have length \(2.286170309431882\) to the displayed precision. Thus the new neighborhood includes all six vertices and all marked displacements based on the equatorial axis intercepts.

* Against a single flat reference, choose \(h=.000070\). The full relative error is below .935 ppm at every physical time. The fourteen-digit length enclosures give flat reference area greater than .00345263, from \(2h\sum_e \ell_e-24h^2\).
* Against this same physical movie's own fixed initial metric, choose \(h=.000050\). The complete relative error is below .982 ppm throughout the resulting registered neighborhood, at all physical times. Both signed displacements, the unmarked image motion, diameter and normal reach depend only on the unchanged images and vertex labels.

For the piecewise-smooth \(C^2\) physical sphere, one can retain these strict numerical margins with \(C^2\) material maps as follows. Approximate the time-compact position family uniformly in spatial \(C^2\) by smooth reflection-equivariant families. One may smooth the original upper/lower material coordinates in a finite smooth atlas and average over the finite reflection group. Recalibrate the three smooth edge lengths to the actual fixed target lengths by the proved nondegenerate diagonal system; the extra scaling tends uniformly to the identity. The two-point reach criterion and compactness give every slightly smaller radius uniformly on the surrogate family. Apply the smooth construction with that radius. Comparing the original induced metrics to the surrogate induced metrics costs a uniform factor tending to one before pullback, hence also after pullback by these material maps. All marked vertices are fixed by equivariance. This gives the finite one-ppm conclusion on the original \(C^2\) physical motion. The earlier exact one-jet construction on the mirror graph is a separate statement. The fixed initial comparison is obtained by taking the same surrogate-coordinate identification at the initial time.

The constant reference on the neighborhood extends to a positive smooth metric outside it, using a slightly larger flat neighborhood and a smooth cutoff. The bounds here concern the stated width. The eight open faces and fixed-input refinement to machine precision across the entire closed surface remain open.

## The full equatorial band in the unchanged images

On a single complete mirror there are no corner-chart errors. Set \(r=.29852346\) and let \(\ell\) be true equatorial arclength. Jacobi comparison bounds the Fermi coefficient \(j\) between \(\cos(y/r)\) and \(\cosh(y/r)\). The common reference coefficient squared can be chosen as
\[
 w(y)=\tfrac12[\cos^2(y/r)+\cosh^2(y/r)] .
\]
The complete metric on this collar has error at most \((\cosh^2-\cos^2)/(\cosh^2+\cos^2)\) relative to \(dy^2+w(y)d\ell^2\). Hence half-width .000298 gives a strict bound below .997 ppm. Relative instead to the family’s own true initial metric the upper ratio is \(\cosh^2(y/r)/\cos^2(y/r)\); half-width .0002105 gives error below .995 ppm. The numerical inequalities also follow directly by bounding the Taylor series through degree six on \(|y/r|<.001\).

A separate directed computation on the original material coordinates encloses all angular positions, all 118 chords, the actual positive three-scale correction, and the first sixteen equal subdivisions of the radial spline span \(0\le v\le.008\). Physical height at \(v=.008\) is greater than .01602126 everywhere, so a normal geodesic of length less than that cannot leave this first material span. The raw all-time angular curvature enclosure on \(v\le.0005\) is \([-21.922,21.897]\). It gives the weaker half-width .00021364 against a freely chosen static profile. The reach-based bound above is sharper; neither price is based on sampling the separated mirror vertices. The [source](../scripts/r940_enclose_the_actual_gauss_curvature_through_a_registered_waist_collar_of_the_full_118_chord_motion.py) ran in 48964585229, archive 16612763445, SHA-256 bf36dbf2a1aaefad88df6ff12cb17d83fcf3bb57d9c097419ed637f1c2d71fbf. The six-vertex, twelve-edge estimate uses the earlier corner construction.
