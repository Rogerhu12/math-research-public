# Two complete positive horizontal supports on the lowered polar surface

[Run 47436455644, job 145402742820](https://github.com/Rogerhu12/math-research-public/actions/runs/47436455644/job/145402742820) measured two new physical support functions and varied their spatial mixture and both material coordinates. Both auxiliary supports have a strictly positive support function and horizontal curvature radius for every height and angle. The resulting complete surface has large true principal curvature and signed normal-ball penetrations on both independent layouts. It fails the static carrier requirements.

The input was the complete [474330 surface](2026-12-04-47433052707-moving-the-certified-contact-points-of-the-complete-lower-polar-annulus.md) with the noncircular cap at height 1.65 and the frozen rotational metric, SHA-256 `6f1735952787217068cceacdd71ebbb781af4c143675a7be5751d810740cb668`. The stored coefficients, the two parent function definitions and the transition formula determine the position between sample points.

## True cut and auxiliary support

The fixed cut heights were 0.4909378474344476 and 1.5655849299168783. At the lower cut the archived two-variable inverse for height and horizontal normal angle did not reach its stopping tolerance. The run used the positive kernel average of the support of the projected lower rim hull plus a disk there. The upper cut was obtained directly on the noncircular cap. Its 1,024-angle pilot gave minimum height speed 0.3070663, minimum chart determinant 0.2449467 and minimum section curvature radius 0.3188628. The lower inverse failure only concerns the numerical inverse used here.

The two endpoint banks had upper angular degree 80 and used 2,048 angles. Their Fejér kernels had widths 20 and 76. In the horizontal normal angle the section position is $h n+h_\theta t$. Each end-bank pair and its interior spline controls underwent four new spatial LP proposals. The selected controls were reduced to fractions 1/16 and 1/32. The stored dyadic endpoint coefficients were checked on every angular cell with 100-bit Arb arithmetic and a derivative bound. Convex blending in height and the quintic B-spline subpartition extend the inequalities across the whole strip. For the first auxiliary support $h>0.4139$ and $h+h_{\theta\theta}>0.0467$. For the second $h>0.4115$ and $h+h_{\theta\theta}>0.1189$. Convex mixtures inherit both positive lower bounds.

The original two end circles spanned heights [0.4939378474, 0.4999940659] and [1.5109882820, 1.5625849300] on the 2,048-angle check. The actual position mixes the original horizontal log radius and the new one with a quintic transition beginning at 0.5029940658 and ending at 1.5079882821. The transition widths are 0.15 and 0.18. The original complete fields apply outside that interval. The separately proved hard-shoulder height bound 0.50 is below the lower transition. The upper disk and both measured complete end circles are retained.

## Actual metric and tube readings

Three distinct joint directions gave twelve proposed amplitudes. Five failed the sufficient global material derivative bound before physical evaluation. Two of the other seven were accepted, with amplitudes 0.22 and 0.50. The final derivative bound for the new material perturbation was 0.6228754.

| Layout | Points | Relative Gram error | Relative Gram eigenvalues | Largest absolute principal curvature | Horizontal normal-tube support margin at 0.36 | Maximum origin radius |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| First | 56,277 | 3.5202910 | [0.0326483, 4.5202910] | 350.39184 | 0.0725337 | 1.7584475 |
| Second | 69,715 | 3.5200143 | [0.0331007, 4.5200143] | 378.59274 | 0.0727846 | 1.7584256 |

The sampled composed chart determinants were at least 0.65848 and 0.65766. Applying the complete inverse chain to the composed coordinate jets agreed with sequential inversion through order two to within $1.0\times10^{-13}$. Maximum world movements from the parent were 0.6104730 and 0.6106325. Against both hard components and the reflected lower half, the maximum observed inward/outward penetrations at radius 0.36 were 0.3585096/0.3583327 and 0.3589339/0.3587125. The maximum intrinsic/extrinsic Gauss curvature discrepancies were 1437.32 and 1454.60. The two certified central support charts are single valued. The actual transition, common metric and full tube require their own estimates.

## Reproducible fields

The run used trigger `06de6532feda812345a572ee1e8284c99853c617`, [configuration](../computations/20261204-half-shoulder-two-positive-horizontal-supports-and-full-material-metric.json) blob `d0f02f1ca7ce7f35691267932904fbe352c7a553`, [entry](../scripts/r938_construct_a_complete_horizontal_support_surface_and_fit_both_material_coordinates_to_the_frozen_half_shoulder_metric.py) blob `b8389e9453209eecd400e8075b53760889bfa984`, [physical inverse](../scripts/r938_evaluate_general_horizontal_support_sections_and_recover_the_true_spatial_jet_in_world_azimuth.py) blob `96e984058e3ea8441e3177a9e8c04b42e58ae128` and [joint variation](../scripts/r938_fit_two_material_coordinates_and_the_physical_height_support_to_one_rotational_metric_on_the_lowered_polar_surface.py) blob `a26d3ff5d98b29bfa8df631aacc9bb3e9dc7c84f`. The inner calculation took 29.287086368 seconds. Artifact 15896101057 has 42,112,352 bytes and SHA-256 `e035e25fa556d59a600d4bdd6a981ea9f26f84240620166d45194a5304eff440`.

| Object | Bytes | SHA-256 |
| --- | ---: | --- |
| Complete function definition | 9,142 | `0002b57b5c253e96d48f3a9892e923633cfebabb2e50792e662eaeda710b44c5` |
| Complete first layout | 18,488,772 | `6a982f101dd3d0c7ce246bdaf83ae2b7964adc47482922f30c9014af484b0498` |
| Complete second layout | 23,657,355 | `5fbe9374e58fb3eab5fd8d38e6aec7acb867e0f0d0a2d9c20510c8f81d01ad2f` |
| Summary | 16,863 | `d8612d0d019a444353ef6fd3c0eace766326bfe2a97d1e7a38a32506b886b7f7` |

Each layout contains all six Cartesian derivatives in both coordinate systems, the two full coordinate jets, the measured normal, realized Gauss curvature, the target physical scales and the inverse normal angle wherever the auxiliary support was evaluated. The function definition retains both complete complex banks, both controls, the selected shape mixture, the two material maps and their basis, the dependent object hashes, the cut heights and the collar transitions.
