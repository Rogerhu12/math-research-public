# The smaller initial metric and the fixed lid exclude every placement of the middle Enneper disk

Take the actual \(q=.8352,\ H=2.0048,\ R=.47,\ a=.9416,\ \ell=.9426,\ r_s=.47005,\ \tau=.0001,\ e=.0004,\ c=.05\) reference with the raised radial floor described in [the complete small-body certificate](R940-all-smooth-core-balls-and-both-edge-fans-against-the-lower-solid-close-for-the-smaller-saddle.md). Keep its initial material distances and its stationary lower lid. At phase \(t=\pi/4\), prescribe only that the marked upper disk equals \(QF_t+b\) for some proper rotation and translation, with \(F_t(z)=U_{-t}F_0(e^{it}z)\). No joint choice of these six parameters is compatible with a closed embedded receiver of reach at least \(D_0/10\) and a common two-sided squared-metric tolerance of one part per million at both times. In particular this exclusion applies before prescribing any bridge, its curvature sign, a terminal pose, or the amplitude of the motion.

The result concerns this initial metric, the fixed lower material component, and the original associated marked disk at the specified middle phase. A physically different upper embedding, as opposed to a rigid copy of this member of the associated family, changes the hypotheses. The [initial two-control-point proof](R940-a-short-weak-meridian-excludes-the-prescribed-terminal-pose-on-both-complete-raised-enneper-reference-spheres.md) and the [tilt-or-travel condition](R940-a-released-enneper-cap-on-either-raised-reference-must-tilt-or-move-its-pole-away-from-the-static-opening.md) separately cover the two original reference sizes under their own hypotheses.

## Physical path inputs

Let \(B=q^3/3,\ n=2q/(1+q^2),\ m=(1-q^2)/(1+q^2)\). At upper material rim azimuth \(u\), let \(P,N\) be the actual initial position and outgoing normal, \(C=P-RN\) the actual parallel center, \(\rho=|C_h|\), \(e_\rho=C_h/\rho\), and \(w\) the outward horizontal unit normal to the planar upper rim. Use the 86 azimuths \(u=\pi/2+j/100,\ 3\pi/2+j/100,\ -21\le j\le21\). Every one satisfies \(.0016<\rho<.45\), below the .55 start of the radial raise, and \(w\cdot e_\rho>0\).

The radial segment to each such point actually lies in the core footprint. By reflection, write \(s=|\cos u|\) near the positive weak axis and \(A=q+Rn,\ D=q-Rn\). Its boundary coordinates in the first quadrant are
\[
 X=s(A+3B-4Bs^2),\qquad Y=\sqrt{1-s^2}(D-B+4Bs^2).
\]
For \(0\le s\le .26\), the exact lower bound \((A+3B-12B(.26)^2)(1-(.26)^2)(D-B)-X(.26)8B(.26)>0\) gives \(X'Y-XY'>0\). Here \(X\) is increasing on this interval, and \(Y'\le8Bs\). For \(s\ge .26\), \(X\ge\min(X(.26),X(1))>.45\), since \(X\) is concave there. Each chosen near-axis ray therefore has its first outer intersection at the stated point. The normal image of its unraised radial floor meridian is the actual reflected quarter. In particular the materials used for these paths are present in the original closed receiver.

Put \(L=\pi r_s/2+\tau\). With the same turn \(\gamma(l)\), accumulated widths and drops, and endpoint shift \(g\) as in the weak-meridian proof, the exact source quarter parameter satisfies \(\rho=a-w_0(l)-R\sin\gamma(l)\). The actual path from the rim to the fixed opening point \(a e_\rho\) consists of the upper fan arc, vertical segment, lower fan arc, and the remaining reflected and lower quarter segments. Its length is
\[
 R\arccos(N_h\cdot w)+C_z-2g+d_0(l)-R\cos\gamma
 +R\arccos((w\cdot e_\rho)\sin\gamma)+2L-l .
\]
Both fan arcs use the original exposed minor normal arcs. The inequalities \(r_s\le g,\ 0\le w_0(l)-r_s\sin\gamma\le\tau,\ d_0(l)-l\le-r_s(\gamma+\cos\gamma-1)\) bound this expression using only the interval \((a-\rho-\tau)/(r_s+R)\le\sin\gamma\le(a-\rho)/(r_s+R)\). Each angular term has its own outward bound; in particular the negative standalone cosine uses the *upper* sine endpoint.

The 73 upper labels consist of the pole and 24 evenly spaced angles on each of three marked radii \(.35q,.67q,q\). The 646 actual lower labels lie on the flat opening, the two true circular arcs of the eccentric outer rim, their upper and reflected lower rolls, and the actual bottom flat. At the two omitted smoothing directions only the true hole point is used. The cap path to each of the 86 rim marks is a material straight segment, of exact length
\[
 |z-v|\bigl(1+(|z|^2+z\cdot v+|v|^2)/3\bigr)
\]
in the metric \((1+|z|^2)^2|dz|^2\). Continue around the stationary hole circle, from the hole along a straight segment in the spatial flat to its outer circular branch, along its true roll, and, where needed, across the bottom flat. The top segment is in the convex outer support and stays outside the hole because its initial radial derivative is nonnegative. The minimum over the 86 resulting upper bounds is still a genuine upper bound \(U_{ij}\) for the initial distance. No numerical graph shortest path enters the proof.

The [directed input verifier](../scripts/r940_enclose_every_actual_hard_label_the_unraised_nonaxial_material_prices_and_the_endpoint_tangent_losses_for_integer_pose_certification.py) computes all 47,158 such upper bounds, upward in units of \(10^{-6}\). It encloses every coordinate of the 73 initial-to-middle upper labels and normals and of the 646 lower labels and normals to less than two units from a named integer. For the actual endpoint ramps it encloses the first two integrals on 128 intervals, uses the exact plateau primitive, and uses the reflected quarter for the remaining endpoint. Its 8,193-entry table bounds \(r(\arcsin v-v)\) from below on the unit interval. Run 47649009790, job 146080508106, artifact 15987486898, 141,082 bytes, SHA256 c8574a8913828a4302acf4a7d5b8d3144166f6433f14bdd90cb5c86aba5c9476.

## Necessary inequalities for any closed receiver

Use \(r=.397\). The distance between the strong initial rim mark and the opposite bottom point gives \(D_0^2\ge(\ell+q-q^3/3)^2+(H+q^2+2r_s+e)^2>100r^2\). Denote \(K=1.000002>\sqrt{1.000001/.999999}\). The new upper point \(X_i\) is within \(KU_{ij}\) of every fixed \(Y_j\) in intrinsic and extrinsic distance. Every old cap-to-lid chord is at least \(H-q^2>\pi rK\), already from its vertical projection. Hence every new cap-to-lid chord is at least \(2r\). Otherwise the reach chord–arclength bound would give a new intrinsic distance below \(\pi r\), contradicting the old distance and the metric comparison.

The unit exterior normals of these particular patches are \(N_i=QN^{\rm cap}_i\), \(M_j=N^{\rm lid}_j\); their relative sides are fixed along the required continuous movie. Each of the four point/normal-ball distances must be at least \(r\). Both opposite-side ball-center distances must be at least \(2r\). An inward open ball is contained in the bounded component, and an outward open ball is in its complement, which proves the latter condition. No disjointness assumption is made on two same-side balls.

A true shortest material curve between these endpoints has length above \(\pi r\), speed one and spatial curvature at most \(1/r\). In a fixed vertical direction it loses at least \(r(\arcsin v-v)\) at an endpoint with \(v=|N_z|\). This follows by integrating the maximum projection of a unit tangent starting orthogonally to the endpoint normal and turning at speed at most \(1/r\). The two terminal half-lengths are disjoint. The absolute vertical separation is consequently at most \(KU_{ij}\) minus the two corresponding losses.

## Complete rigid-pose and translation cover

Use pole-relative upper coordinates and the world pole \(c_0\) as the unknown translation. At \(t=\pi/4\) the two weak marks have midpoint \(c_0\), because their relative vertical heights vanish and their horizontal coordinates are opposite. Their fixed partners on the opening are opposite as well. The previous explicit paths give \(|c_0|\le K(1.614)<1.614004\).

Four normalized-quaternion cube charts cover all of \(SO(3)\): choose a largest coordinate, make it \(+1\) before normalization by changing the common sign, and put each other coordinate in \([-1,1]\). For every dyadic cell its center rotation has an **exact rational matrix**. If the smallest dot product of the center unit quaternion with the eight normalized corner quaternions is \(c>0\), the solid circular cone of this aperture contains their whole convex hull. Thus, throughout the box, a vector of length \(v\) moves by at most \(2v\sqrt{1-c^2}\) relative to the center rotation. The program compares the squared corner dot products as integers and rounds all resulting angular displacements upward. For the ellipsoidal tangent loss it rounds the possible normal projection downward; for an opposite-side ball it also accounts for the rotation of its actual offset center. The 20-micro-unit Euclidean allowance exceeds the combined signed-center input and rational-matrix rounding errors. Source and destination coordinates are individually enclosed to two micro-units, and each rotated signed-center approximation has the extra norm and integer-product allowance written in the source.

For each necessary upper distance the world translation lies in a closed ball. On a horizontal translation box, use the smallest horizontal separation to enlarge its vertical interval; intersect these intervals and the separate vertical tangent restrictions. For each forbidden small distance use the *largest* horizontal separation, rounding the radius of the forbidden open interval downward. Only a strict open cover can discharge an entire remaining height interval. The [signed 64-bit translation checker](../scripts/r940_cover_all_translations_of_an_uncertain_cap_rotation_by_spherical_shells_with_integer_endpoints.cpp) adjusts the trial square root using integer squares. Its subdivision is over continuous real boxes. The \([-2.359296,2.359296]^2\) start contains the complete already bounded horizontal projection. The strongest strict shell test may use all the input labels; earlier tests use subsets of these same necessary inequalities.

| Quaternion chart | Discharged rotation leaves | Last depth | Exact covered chart fraction | Translation boxes checked |
|---:|---:|---:|---:|---:|
| 0 | 3,221 | 5 | 1 | 173,188 |
| 1 | 7,911 | 6 | 1 | 739,818 |
| 2 | 3,431 | 5 | 1 | 179,941 |
| 3 | 8,023 | 5 | 1 | 673,880 |

All four lists of unresolved cells are empty. Each disjoint leaf contributes \(8^{-d}\) at depth \(d\), yielding one per chart. Therefore the entire proper-rotation group and all three translations are excluded, including poses that pass none of the previously fitted rotation centers. The [integer rotation checker](../scripts/r940_certify_full_rotation_and_translation_boxes_of_the_smaller_ennneper_middle_disk_by_exact_integer_shells.py) and its [workflow](../../../.github/workflows/r940-certify-all-proper-placements-of-the-smaller-ennerper-disk-at-the-middle-phase.yml) consume the directed inputs without re-evaluating the geometry.

Run 47649187109 used jobs 146081061850, 146081061939, 146081061893 and 146081061575 in chart order. Their artifacts are

| Chart | Artifact | Bytes | SHA256 |
|---:|---:|---:|---|
| 0 | 15988000055 | 7,953 | 6b1250d62719a80fa6093dfb1a4fca149e04781190b85e13488494b1e7ece3d8 |
| 1 | 15986938766 | 19,251 | 1be33eefe40c93584301f7bc8a64135c2b77428e2f1011d34084a9fbb5e94b68 |
| 2 | 15986828772 | 8,464 | 319f173bb9b326e87b002219ef6347c460373db732b0c1897909150aa496a629 |
| 3 | 15986943615 | 19,616 | 4866cadfbcafe6bbdcd2beb37d7b0fd9ff74e1300eda6aee16bc38b61b71016a |
