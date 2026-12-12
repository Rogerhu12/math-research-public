# Continuous distance and diameter from a closed triangle mesh with actual vertices

Let \(S\) be a connected, closed \(C^2\) embedded surface in three-dimensional Euclidean space, oriented by the outward normal, with reach at least \(r>0\). Let a closed oriented abstract triangle mesh have actual vertices \(v_i\in S\) and affine position map \(Y\). For a face \(F\), let \(h_F\) be its longest chord. Assume \(h_F<r\) throughout. Put
\[
 \delta_F=\frac{h_F^2/3}{r+\sqrt{r^2-h_F^2/3}}.
\]
The starting mesh need not have been obtained by a particular material chart. The winding and slope conditions below are finite tests on the vertices and, for the second test, their oriented surface normals.

## A second-order enclosure of all true points

For \(y=\sum\lambda_i v_i\) in a face we have \(\operatorname{dist}(y,S)<r\). Write \(p=\pi_S(y)\) and \(d=|y-p|\). When \(d>0\), \((y-p)/d\) is normal. Applying the two-sided tangent-ball inequality at \(p\) to all three vertices and taking their barycentric average gives
\[
 2rd\le\sum_i\lambda_i|v_i-p|^2
       =d^2+\sum_i\lambda_i|v_i-y|^2,\qquad
 \sum_i\lambda_i|v_i-y|^2
 =\sum_{i<j}\lambda_i\lambda_j|v_i-v_j|^2\le h_F^2/3.
\]
The smaller root gives \(d\le\delta_F\). Let \(a\) have nonzero winding for the physical triangle chain and distance greater than \(\delta_F\) from each respective face. The straight homotopy \(Y\to\pi_S Y\) avoids \(a\); by degree and connectedness, \(\pi_S Y\) must be onto \(S\). In particular every *true* point occurs as the projection of some face point and the same two-sided Hausdorff estimate holds. If the winding is one the induced topological degree to the outward-oriented \(S\) is one. Indeed a closed embedded oriented surface has winding zero outside and one inside, and the winding of the composite through it is the product of the two degrees.

For a rapid lower distance screen take the chord joining marks \(A,B\) as the height axis. At a plane of height \(z_j\) let \(d_j\ge0\) be any lower bound for the distance to the chord axis of every surface point on that plane. One may minimize over the part of each physical face in the enlarged slab \(|z-z_j|\le\delta_F\) and subtract \(\delta_F\), then take the smallest nonnegative resulting bound (or zero). The map from space to \((z,\operatorname{dist}(\cdot,\mathrm{axis}))\) is 1-Lipschitz. Every path must cross the successively ordered heights, so its length is at least that of the upper concave polygonal envelope of \((A_z,0),(z_j,d_j),(B_z,0)\). To verify the last assertion, the chain of exposed envelope vertices has nonincreasing slopes. The gradient of its length with respect to each interior ordinate is nonnegative. Convexity of length and the lower ordinate constraints bound every competing polygon from below; the envelope itself realizes this value.

## A global piecewise affine potential on the actual surface

Let \(n_F\) be the oriented unit face normal, \(N_i\) the outward normal on \(S\) at \(v_i\), and
\[
 u_F=\max_{i\in F}|n_F-N_i|+\frac{h_F/\sqrt3+\delta_F}{r},
 \qquad c_F=\frac{1-u_F^2/2}{1+\delta_F/r}.
\]
Suppose that \(c_F>0\) for all faces and the winding test gives one. The outward normal is globally \(1/r\)-Lipschitz in the ambient chord distance: the interior/exterior balls at \(p,q\) satisfy \(|p-q\pm r(N_p+N_q)|\ge2r\). Add the squared inequalities. For any \(y\) in a face the variance bound gives at least one vertex with \(|v_i-y|\le h_F/\sqrt3\). Hence \(|n_F-N_p|\le u_F\). The differential of nearest projection is the orthogonal tangent projection followed by an inverse normal-offset shape operator. Its smallest singular value on the material face is at least \(c_F\), including at limiting points on its edges.

The map \(\pi_S Y\) is a homeomorphism. On the interior of each triangle it has positive Jacobian. Along an edge the two adjacent oriented faces give a local homeomorphism. At a vertex the derivatives of its cyclically ordered edges give a cyclic list of nonzero tangent rays at the target; consecutive positive oriented angles lie in \((0,\pi)\), since the differential on each closed face has positive determinant. Their sum is a positive integer multiple of \(2\pi\). It is the local degree by restricting to a sufficiently small link and using the face derivatives. Thus every local degree is positive. The total degree is one, forcing exactly one preimage everywhere and local degree one. Compactness gives the stated homeomorphism.

Any continuous scalar \(H\) affine on each physical triangle with \(|\nabla_F H|\le c_F\) therefore gives a globally 1-Lipschitz function on \(S\) by composition with the inverse of \(\pi_SY\). The face slope bound extends across edges by continuity and the finite piecewise-\(C^1\) local charts (equivalently by the weak gradient bound in a material coordinate ball). In particular \(d_S(v_a,v_b)\ge |H_a-H_b|\). For two side vectors with Gram matrix \(G_F\) and vertex differences \(\ell=(H_1-H_0,H_2-H_0)\), the finite test is \(\ell^\top\operatorname{adj}(G_F)\ell\le c_F^2\det G_F\). The continuous certificate holds for any verified list of heights. Sparse second-order cone optimization only proposes such a list; an independently enclosed global scale makes any finite output feasible. A route of true vertices on the other pose gives the complementary upper sum \(\sum 2r\arcsin(|v_{i+1}-v_i|/(2r))\) under the same positive-reach premise. A ratio \(q>1\) between the first lower and second upper bounds forces common relative metric error at least \((q^2-1)/(q^2+1)\) for the specified actual labels. [Boissonnat, Lieutier and Wintraecken, Theorem 1 on intrinsic metric distortion](https://doi.org/10.1007/s41468-019-00029-8).

## Keeping the barycentric weights through ambient deformation and parallel offset

A separate unconditional diameter test starts with a parent whose reach is already proved. For every \(p=\pi_SY\) retain its face barycentric weights and set
\[
 e=\Big|p-\sum\lambda_i v_i\Big|\le\delta_F,\qquad
 q^2=\sum\lambda_i|p-v_i|^2\le h_F^2/3+\delta_F^2 .
\]
Apply the physical change \(Z=s(\Psi(X)+dN_{\Psi})\) with \(s>0\), \(\|D\Psi\|\le L\), \(\|D^2\Psi\|\le b\), a proved raw reach \(R>0\), and \(|d|<R\). The transformed discrepancy \(e'\) and root mean square \(q'\) for the *same* weights satisfy
\[
 e'\le s(Le+\tfrac12 bq^2+|d|Lq/R),\qquad
 q'\le sL(1+|d|/R)q .
\]
For the first inequality Taylor-expand \(\Psi(v_i)\) at \(p\) and use Cauchy–Schwarz for the barycentric mean of \(|N_\Psi(\Psi(v_i))-N_\Psi(\Psi(p))|\). The preceding global normal Lipschitz estimate applies with \(R\). For the second inequality use it before taking the root mean square. These two numbers can be propagated through successive physical layers. Every final image point is within the corresponding \(e'\) of a convex combination of final vertices. Its full diameter is consequently at most the diameter of the finite transformed vertex set plus twice the largest propagated discrepancy. This proof requires a mesh first on the certified parent; later mesh edges can exceed a conservative propagated reach.
 
[Actual endpoint solver and directed calibration](../scripts/r940_lower_bound_the_true_marked_spherical_intrinsic_distance_by_a_global_calibration_on_a_projecting_triangle_sphere.py).


## A positive six-window screen fails the continuous lower distance test on the actual two-layer sphere

The two rescaled endpoint amplitude multipliers were \(1.25,0.35\). The two selected raw radial labels are the positive normalizations of the stored binary directions. A separately enclosed pair of initial world points gives \(D_0>7.09527\), so any completion with the required reach has \(r=0.7087\) available. The actual 71-vertex terminal route for the first edge has directed upper bound \(6.81\pm0.00384\). The initial calibration on 5,120 triangles gave \(6.35482489477\). On 20,482 triangles the directed mesh thickness bound was \(0.00898804525\), the minimum projection singular value exceeded \(0.95427365664\), and the wound-origin clearance exceeded \(1.32404040\). After multiplying the exact dyadic heights by a certified scale below \(0.99920349994\), the initial intrinsic lower bound is \(6.82589090289543\). The calculation using the unrounded directed values gives a common relative metric error floor greater than \(0.00249\) under the required reach and these labels. The sign applies to the original material correspondence between the two endpoints. All three pairs had passed the earlier forward/reverse chord and route windows, whose smallest positive slack was \(0.02196007\). The globally calibrated *lower* distance finds the incompatibility missed by those windows.

The complete dyadic potential, face indices, raw ray arguments and scale are stored for both meshes. The [physical controls](../computations/20261212-full-triangle-projection-and-directed-continuous-intrinsic-distance-of-the-changed-three-mark-configuration.json) and [solver](../scripts/r940_lower_bound_the_true_marked_spherical_intrinsic_distance_by_a_global_calibration_on_a_projecting_triangle_sphere.py) also verify the closed oriented links and source winding, enclose every physical vertex and true normal, and check the final scale against every face. Native run 48946354984, artifact 16605151029, ZIP SHA-256 cc4e43bee4f71739203ec6c8638690c1c55b5b0e9aba8d732dfe9534edbea6b0.

## A different three-layer movie passes the true marked and unmarked thresholds

A third time-dependent physical field was added at actual focal contacts. The barycentric bound on the full initial diameter, first computed with 5,120 parent faces, was \(7.31303117830\). On 20,480 parent faces the maximum parent chord was \(0.19312838260\), and the largest resulting three-layer interpolation error was \(0.06272680921\). Keeping the local face errors when taking directional widths, 2,791 signed representative directions and their antipodes yielded \(D_0<7.195073499631\). The actual initial parent and all three physical stages use enclosed reciprocal radial positions, true outward normals and the stored endpoint scale/parallel constants. A discrete directional width upper bound is multiplied by \((1-1/30^2)^{-1}\), since normalization on each cube face gives angular covering radius at most \(\sqrt2/30\).

The rigorous lower three-point displacement is \(2.166284728795\) for both rigid signs, and \(2.166284728795-0.3D_0>0.00776267890\) in the directed witness calculation. The true terminal chord exceeds \(7.51539090275\). Thus the unmarked Hausdorff distance over all rigid alignments is greater than \(0.16015870156\). The bridge that linearly interpolates each layer's endpoint normalization while keeping the third layer's Gaussian time factor has reach at least \(0.04290770880\) for the entire interval. The intermediate Steiner-normalized time sections have a separate finite curvature audit; neither statement certifies the required \(D_0/10\) tube. The \(0.00249\) lower metric bound above applies to the two-layer object. The three-layer positions require their own distance certificates.

[Three-layer geometry controls](../computations/20261212-directed-parent-triangle-diameter-of-the-spherical-three-layer-focal-repair.json) and [directed diameter and marks](../scripts/r940_certify_the_new_initial_diameter_both_geometric_marks_and_three_layer_bridge_by_propagating_the_actual_parent_mesh.py). Native run 48946788218, artifact 16605710799, ZIP SHA-256 8392bd8c257f412fd5a9600a3b7e802c245ec4b0dced15da372416f13330128e.


## The other two edges matter on the focal-repaired sphere

Both independent meshes of the three-layer object have 20,482 faces. Their largest Hausdorff thickness bounds are \(0.009180520\) and \(0.021853104\); the smallest projected singular values exceed \(0.9527930251\) and \(0.9117683844\). The proved initial chord exceeds \(7.03119\), so the task reach implies that \(r=0.7025\) is available. Each of the following intervals uses its own directed full-surface scalar calibration and the actual route of that edge. Printed lower endpoints are rounded down and upper endpoints up.

| marked edge | initial intrinsic interval | terminal intrinsic interval |
|---|---:|---:|
| 1–2 | [6.82437674, 7.01204572] | [6.68999229, 6.80693948] |
| 1–3 | [3.35526520, 3.41336620] | [4.41550061, 4.49836485] |
| 2–3 | [3.48152558, 3.60853384] | [3.60565514, 3.65414239] |

Edge 1–2 already forces relative metric error greater than \(0.00255733709\). The reverse comparison on edge 1–3 forces error greater than **\(0.25183803075\)**. Edge 2–3 has overlapping intervals. Thus this fixed pair of physical endpoints cannot attain the required metric accuracy with these three material correspondences and the requisite tube. Its positive complete bridge, checked strict material amplitude and unmarked image separation remain valid. The six true distance intervals replace the earlier chord-window screen as inputs for changing the two physical shapes and selecting different triangles.

[Physical controls](../computations/20261212-directed-all-three-intrinsic-sides-and-both-directions-of-the-focal-repaired-physical-sphere.json) and [six directed evaluations](../scripts/r940_enclose_all_three_intrinsic_sides_at_both_ends_of_the_three_layer_focal_repaired_sphere.py). Native run 48947071237, artifact 16605287371, ZIP SHA-256 49e2e80ed024523b6474d9427171da0597b538bb14bf3bed033d8a21438e56ae.


## Moving all six material directions and both physical spheres

A successor used the actual three-layer surfaces as input. On a graph of 10,242 true spatial positions per surface, it examined all three intrinsic-route lengths together. The initial 642-direction search supplied a shortlist of 30 pairs of triangles. For every trial of the twelve independent angular variables it recomputed the six shortest graph paths. Two accepted changes moved all three labels on each surface. The solver then placed eighteen physical vector fields along the competing paths, allowed different effects at the two endpoints, and accepted two changes of both spherical shapes. Each change was followed by the same area and total-mean-curvature normalization and by a new initial-diameter calculation.

On the independent 17-clock, order-59 evaluation, the two endpoint graph-distance triples were \((6.92350176,3.35601777,3.61428637)\) and \((6.83058841,3.38024576,3.69513144)\). The largest difference was \(0.09291336\), compared with \(0.09994978\) before the two world changes. These are graph estimates using short spatial chords and the target reach, not certified intrinsic intervals. The largest absolute normalized principal curvature on this evaluation was \(0.98413173\), and the smallest support surplus was \(0.19034632\). The chosen weights \((0.44,0.38,0.18)\) gave \(2.06265642\) for each rigid-motion sign, below \(0.3\) times the sampled initial diameter \(7.09833408\) by \(0.06684381\). Other material witnesses can be tested on an actual full registration.

For each of the 10,242 positions, the three computed distances to its own labels give a point of a three-dimensional coordinate image. The two directed sampled Hausdorff distances between these images changed from \(3.02502020,3.01366784\) to \(3.02235609,3.00611822\). Thus improvement of the three marked sides leaves a large observed mismatch away from the three sources. The complete positive registration uses the [distance-coordinate criterion](./R940-projecting-finite-landmark-distance-images-recovers-a-single-global-material-clock-and-bounds-its-full-metric.md); the sampled coordinate discrepancies above give neither a continuous Hausdorff enclosure nor its metric conclusion.

[Physical and marked controls](../computations/20261212-three-real-intrinsic-sides-select-new-spherical-labels-and-drive-both-physical-endpoints.json) and [source](../scripts/r940_select_actual_triangles_by_all_three_intrinsic_distances_and_change_both_worlds_along_their_competing_geodesics.py). Native run 48948595529, artifact 16606220717, ZIP SHA-256 e0a8baa2ff71017f499fc77019ccc4b22c9ee8f37b28d9a2787097adc7f69a5a.
