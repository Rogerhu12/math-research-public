# Focal bounds and first global normal contacts on the cropped rational torus

The fixed spatial controls, endpoint displacements and initial diameter of this rational movie are given in [the integer surface construction](../results/R940-an-exact-cropped-periodic-biquintic-torus-has-two-certified-terminal-displacements-and-a-fixed-material-metric-obstruction.md). Its working radius is \(4741/5000=0.9482\). The continuous initial diameter bound requires at most 0.9481581. Every subsequent check here uses exactly this polynomial movie.

The first all-time focal calculation covered 144,384 original time/material cells. Each contains a pair of endpoint tensor-product Bernstein nets for the two tangents and three second derivatives, elevated to a common bidegree. The actual time interpolation sweeps the entire segment between these nets. A fixed dyadic invertible material basis on each box orders the two central principal directions. A second, nearly orthogonal dyadic world map is charged by its integer singular-value bound. Subtracting a constant tangent vector from each transformed second derivative leaves its normal component unchanged. Both matrices \(G\pm r\,II\) are then bounded over the whole subpatch. The initial directed verifier visited 16,932,814 boxes. The certified volume in uniform material and affine time-segment coordinates is exactly \(18566682008/18924699648\), or 98.10819909 percent. The 1,159,475 surviving subboxes have differing subdivision depths. Their count and their volume give different statistics. Native run 48036599203 saved all eight lists separately.

A sharper verifier visits only boxes needed for these recorded leaves. With transformed tangents \(a,b\), write \(n=a\times b\), with positive vertical component \(n_z\). It suffices to check \(n_z G\pm r\,n\cdot D^2X\) positive definite. Each entry is a polynomial of degree at most four in the shared derivative variables. At a fixed central jet write \(a=a_0+u,\ b=b_0+v\). The linear and quadratic normal increments are \(u\times b_0+a_0\times v\) and \(u\times v\). The metric change similarly decomposes into two linear terms and a quadratic product. The constant and all signed linear terms in the full matrix entry are combined **on each common Bernstein coefficient**. Convexity of the positive-semidefinite cone gives a lower bound for their tensor-product interpolation. Products of two or more increments, raw derivative enclosures and arithmetic error are charged separately. This reuses the geometric cancellation of rotating tangent and curvature directions.

The remote check has two distinct goals. At the initial phase it must exclude every pair of distinct parameters forming a double normal of length at most \(2r\), including any zero chord at a self-intersection. For a later first loss of strict reach, once the initial and all-time focal tests are valid, it is sufficient to exclude a double-normal chord of length exactly \(2r\). A shortest material geodesic of length \(\ell<\pi r\) cannot have its chord perpendicular to its initial tangent when \(|\kappa|<1/r\). The initial-tangent projection is bounded below by \(\int_0^\ell\cos(s/r)\,ds>0\). The certified material-graph paths from the [time-chord bound](../results/R940-temporally-affine-coordinate-pieces-have-a-quantitative-macroscopic-displacement-cost-under-a-common-metric.md) thus discard entire close material-patch pairs, including the diagonal.

For the other pairs the two physical positions and each tangent are enclosed by their own continuous nets. Distances use both axis-aligned boxes and the directed projection on the central difference vector. To test perpendicularity at the first foot, decompose \(d\cdot T=d\cdot T_0+d_0\cdot(T-T_0)+(d-d_0)\cdot(T-T_0)\). The first two terms use a common endpoint in time. The two terms involving the first foot use common spatial Bernstein coefficients before taking the range. The last term has an explicit quadratic error. A time split is performed at both feet together. Spatial splits are independent. This distinction is needed to avoid a test between different surfaces in the movie.

[First directed focal kernel](../scripts/r940_enclose_both_principal_curvatures_over_every_spacetime_patch_of_the_fixed_biquintic_cropped_torus.py) · [Correlated focal remainder](../scripts/r940_test_only_unresolved_torus_focal_boxes_by_a_correlated_bernstein_taylor_bound_on_both_shape_matrices.py) · [Initial double feet and first-event verifier](../scripts/r940_test_every_remote_double_normal_and_the_earliest_rolling_contact_of_the_cropped_rational_torus.py)

## Complete all-time focal result

Native run 48038004484 took exactly the 1,159,475 saved subboxes from the first pass. Its 101,125 prefix tests covered 722,255 original outstanding leaves at their ancestors. The rest required 437,422 correlated tests, including descendants. All eight jobs returned zero unresolved cells. Every spatial point on all 47 closed time segments therefore satisfies both strict focal inequalities at the fixed radius (4741/5000). The remaining global calculation examines double-normal pairs. Initial bottlenecks require the entire interval of chord lengths up to twice the radius. Subsequent first events require equality.

| Group | Native job | Restored leaves | Unresolved | Artifact |
|---|---:|---:|---:|---:|
| 0 | 147379842030 | 239566 | 0 | 16157671147 |
| 1 | 147379841957 | 212946 | 0 | 16157976279 |
| 2 | 147379841947 | 106710 | 0 | 16156098699 |
| 3 | 147379841993 | 59675 | 0 | 16156279286 |
| 4 | 147379841996 | 88158 | 0 | 16157692094 |
| 5 | 147379841949 | 156530 | 0 | 16157306862 |
| 6 | 147379842012 | 176953 | 0 | 16158165242 |
| 7 | 147379842013 | 118937 | 0 | 16156762504 |

## Global rolling radius and terminal displacement

Native run 48040551000 restored the same rational controls. At time zero it tested 4,720,128 unordered material-cell pairs for the complete interval of chord lengths up to twice the working radius. Across the 47 time segments it then tested the full material product for the first-contact equality. In total the 48 passes covered 226,566,144 unordered patch pairs. The intrinsic short-path test excluded 16,886,882 pairs and the coarse directed world bounds excluded 201,826,049. The remaining 7,853,213 pairs took 8,156,275 projected-jet and subdivision tests. All eight outputs have zero unresolved pairs, including the initial pass. Their row files and signed condition reports were retained.

For clarity, the compact immersed initial surface is embedded. A pair at a self-intersection would have zero chord and satisfy both orthogonality equations. The initial short-path and remote checks exclude every such distinct pair. For a compact smooth embedded surface the first limiting radius of the normal tube is a focal radius or one half of a double-normal chord. A double-normal chord is perpendicular to both full tangent planes. Equivalently this follows by considering the first contact of the two endpoint normal disks, where each nonfocal parallel sheet has the original tangent plane. Tubes of every smaller radius embed at time zero by the initial tests above. If the family first reached the working radius from above at some later time, compactness gives two distinct feet at that radius, since the focal bound is strict uniformly. The two sheets are tangent at first contact, which yields a chord of length exactly twice the radius. The dynamic tests exclude such a pair. This argument applies across the shared \(C^2\) polynomial seams as the same compact regular material torus and spatial jets continue through each time knot.

Consequently the entire movie satisfies
\[
 \operatorname{reach}(F_t(M))\ge0.9482,\qquad
 9.4811364\le D_0\le9.4815804,\qquad
 \delta_{\rm mat}\ge2.8794732,\quad\delta_E\ge1.2917832 .
\]
Both displacement bounds refer to the same terminal time and allow every rigid motion and reflection. The continuous tube exceeds one tenth the initial diameter by at least \(0.00004196\). The initial material labels of the previously certified incompatible Gram pair still force relative error greater than \(0.149944823\) for every common SPD field. The independently advanced coordinate fields have their own geometry.

| Group | Native job | Artifact | Unresolved |
|---|---:|---:|---:|
| 0 | 147388571860 | 16158930778 | 0 |
| 1 | 147388571708 | 16158356730 | 0 |
| 2 | 147388571756 | 16157997351 | 0 |
| 3 | 147388571760 | 16157338325 | 0 |
| 4 | 147388571709 | 16157113631 | 0 |
| 5 | 147388571751 | 16159155319 | 0 |
| 6 | 147388571713 | 16159396044 | 0 |
| 7 | 147388571767 | 16157124664 | 0 |
