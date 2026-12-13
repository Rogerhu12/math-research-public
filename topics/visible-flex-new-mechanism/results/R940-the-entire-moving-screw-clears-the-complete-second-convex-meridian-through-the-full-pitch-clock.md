# The full pitch clock clears the complete second convex meridian

The closed material meridian of length \(8.55\) at latitude \(88/192\) on the three-pole handle satisfies the two opposite-center tests of radius \(R=.866\) against the entire original central screw curve. This holds for every \(h\in[-.245,1.557]\), in the common physical coordinates of the [six varying convex sections](R940-a-second-full-length-meridian-on-the-three-pole-screw-has-a-uniform-finite-contact-window.md). The old curve parameter runs through its full period \(4\pi\). The signed pairs at the common attachment attain distance \(2R\). Away from that attachment both signed tests are strict.

The [physical-center checker](../scripts/r940_compare_complete_clocked_convex_profiles_to_the_original_screw_and_the_wide_sweeping_material_tongue.js) encloses an old signed center over each requested latitude and pitch cell. In the second-meridian frame write it as \((x,z)\), with \(x\) in the plane of the convex section \(K\). The squared distance to the opposite signed center curve of parallel radius \(l=.90\pm R\) is
\[
           z^2+(\operatorname{sd}_K(x)-l)^2 .
\]
Here \(\operatorname{sd}_K\) is negative inside \(K\). Direct interval comparison and the common-anchor quadratic estimates handle two classes of cells. On the remaining cells the code checks stationarity along the old **closed** latitude curve, with pitch fixed. It encloses every active plane support normal by 96 angular bins and differentiates the displayed expression using each surviving normal. This test only excludes the location of a global minimum. If \(\operatorname{sd}_K>0\), the projection onto the convex body is unique. If \(\operatorname{sd}_K<l\), the displayed expression is locally bounded above by the smooth expression from any support attaining the signed distance at the candidate point, with equality there. Thus a local minimum requires every such active expression to be stationary, also at a switch of supporting normals. The case \(\operatorname{sd}_K=l>0\) has unique exterior projection. Classification on a subdivision never adds a boundary to the physical latitude.

The [full-clock driver](../scripts/r940_cover_the_whole_pitch_clock_of_the_second_closed_convex_material_meridian.js) starts each of 24 pitch groups with all 384 old closed latitude cells and both signs. Each unresolved parent sign is passed to *both* closed pitch children, and to every smaller latitude cell it contains. Division and normalization exceptions retain the complete unclassified parent address. The [actual configuration](../computations/20261213-second-convex-meridian-whole-clock.json) allowed depth 12. The deepest visited node was at depth 11. The native log records the complete tally.

| Quantity | Count |
| --- | ---: |
| Pitch visits | 18,952 |
| Resolved terminal pitch cells | 9,488 |
| Latitude and sign visits with completed arithmetic | 3,695,506 |
| Accepted near the anchor | 464,873 |
| Accepted by direct separation | 1,891,352 |
| Excluded by stationarity | 10,251 |
| Unresolved addresses at exit | 0 |

The latitude-visit count includes intermediate addresses subsequently subdivided. The 24 independent roots account for \(2\cdot9488-24=18952\) visits. The checkout was `384744b1ef6b2ee034cc951c5ea50e27566b34f9`. The [native job](https://github.com/Rogerhu12/math-research-public/actions/runs/49094957275/job/151019726320) contains one zero-residual report for every group 0 through 23. The [artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/49094957275/artifacts/16672275301) has SHA-256 `be921f36f5dcf9f4e73cbe9838e23cdb4bceedd176639b75664050375617f0f8`.

Together with the already certified [.805-wide sweeping tongue](R940-the-closed-convex-meridian-clears-the-entire-sweeping-tongue-of-the-three-pole-handle.md), the [three polar components, initial center diameter and separation of the two compression disks](R940-the-second-convex-meridian-clears-all-three-poles-and-its-compression-disk-stays-on-one-side-of-the-first.md), this completes the old-piece comparisons for the entire second section. The common tangent foot has the [positive quadratic margin](R940-a-second-full-length-meridian-on-the-three-pole-screw-has-a-uniform-finite-contact-window.md). The positive-width seam must still be made in one common material registration. The two complementary regions must also be filled with the full tube and metric bounds. The separate [fourth pole panel](R940-a-round-disk-of-angular-radius-eighteen-degrees-on-the-moving-fourth-pole-panel.md) uses its own component comparisons.