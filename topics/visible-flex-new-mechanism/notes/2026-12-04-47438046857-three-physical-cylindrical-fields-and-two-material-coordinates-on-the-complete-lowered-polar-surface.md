# Three physical cylindrical displacements reduce both measured curvature peaks

[Run 47438046857, job 145408182341](https://github.com/Rogerhu12/math-research-public/actions/runs/47438046857/job/145408182341) moved the horizontal radius, physical azimuth and physical height of the complete [474330 polar surface](2026-12-04-47433052707-moving-the-certified-contact-points-of-the-complete-lower-polar-annulus.md). Two independent material-coordinate fields also moved on the same frozen rotational metric. Two accepted steps displaced the surface by 0.005035. The independent principal-curvature peaks fell from 4.38981 and 4.40825 to 4.19084 and 4.19013. The measured inward and outward ball penetrations also fell. The final relative Gram errors were 0.18658 and 0.18683. This surface fails the curvature, contact and metric requirements.

## Recovery of the physical donor and the variation

At physical height 0.4909378474344476 on the original lower shoulder, the earlier simultaneous Newton inversion failed its stopping tolerance. The new run solved height on each material meridian first, then solved the scalar horizontal normal-angle equation. At 1,301 original material labels the smallest successive angle increment was 0.0008810878. At 73 independently requested normal angles the maximum angle residual was $5.513\times10^{-11}$ and the height residual was $7.844\times10^{-14}$. The smallest sampled chart determinant was 0.326379 and the smallest horizontal radius of curvature was 0.371947. This establishes numerical recovery of those actual section points. It does not substitute a full-angle injectivity certificate.

In physical cylindrical coordinates the new map is $(R,\phi,z)\mapsto(R+dR(z,\phi),\phi+d\phi(z,\phi),z+dz(z,\phi))$. All three functions use clamped quintic splines in physical height with endpoints 0.504 and 1.506. The radius and height use even cosine modes; the azimuth uses the corresponding sine modes. These functions retain the two vertical mirrors and the original open donor collars. The reference lapse, material radius and polar cap at height 1.65 were held fixed. The new material map is composed after the existing two registered coordinates.

The calculation formed three different LP directions. Their working sets contained 418/419, 411/413 and 401/400 points from the two layouts. Five amplitudes were proposed per direction, and one amplitude failed the sufficient global map bound before physical evaluation. The first two directions each accepted amplitude 0.13. The last five trials gave no accepted change. All final measurements used every saved spatial point. The centered finite-difference check selected the first 53 probe positions, where all tested control fields vanished. Its zero residuals do not verify any nonzero variation. The full-mesh measurements below are independent evaluations of the actual spatial functions through second order.

## Full physical and material measurements

| Quantity | Original first mesh | Final first mesh | Original second mesh | Final second mesh |
| --- | ---: | ---: | ---: | ---: |
| Physical points | 56,277 | 56,277 | 69,715 | 69,715 |
| Relative Gram error | 0.1843242 | 0.1865797 | 0.1793685 | 0.1868235 |
| Maximum normalized shear | 0.1714597 | 0.1537013 | 0.1717466 | 0.1540695 |
| Largest absolute principal curvature | 4.3898067 | 4.1908321 | 4.4082474 | 4.1901223 |
| Inward ball penetration at $r=0.36$ | 0.0574446 | 0.0568274 | 0.0574669 | 0.0567919 |
| Outward ball penetration | 0.0173233 | 0.0141710 | 0.0174031 | 0.0141152 |
| Minimum horizontal tube support margin | 0.0684557 | 0.0685889 | 0.0683935 | 0.0685278 |
| Maximum origin radius | 1.7900237 | 1.7897440 | 1.7899827 | 1.7897440 |
| Maximum Gauss curvature discrepancy | 8.53719 | 8.42247 | 8.49720 | 8.36294 |

The original and final Gram values in this table both use the actual material coordinates of the saved spatial meshes. The previous run also measured a separately chosen material mesh, giving the second-layout value 0.179496 there. The new final composed Jacobian minima were 0.825194 and 0.823754. The final relative Gram eigenvalue ranges were [0.8134203, 1.1717243] and [0.8131765, 1.1700432]. Neither spatial layout provides an all-point curvature or reach certificate.

## Reproducibility

The trigger was `38ec8da84ea411b5a0854384a469b7154f3635d6`. The [physical derivative module](../scripts/r938_move_the_entire_lowered_polar_surface_in_three_physical_cylindrical_coordinates_and_recompute_its_material_and_curvature_variations.py) has blob `458608f20acab5b80ca73512f710929b485f51d0`, the [complete optimizer and measurements](../scripts/r938_fit_three_global_cylindrical_displacements_and_both_material_maps_to_actual_bending_and_contact_of_the_lowered_polar_surface.py) have blob `fc5ec4d74101baa09a658eb0cff1b6d2182dd930`, and the [configuration](../computations/20261204-three-physical-cylindrical-fields-and-both-material-coordinates-on-the-contact-corrected-polar-body.json) has blob `04da2d53740dbb015ab9d6e5e8549ce02f3d2849`. The calculation took 56.414906187 seconds. Artifact 15894764430 has 40,554,163 bytes and SHA-256 `3c18a892e287405ed75f6fa3f639607cb56df1448d721665f5d5bc585eb70917`.

| Object | Bytes | SHA-256 |
| --- | ---: | --- |
| Complete function definition | 2,835 | `56f7bbc465bde421269523c8b99ee8d5b9b9b71d90adf20473ab3bc1a10f0ba6` |
| First physical and material array | 17,784,381 | `5aafb94c000afac017079fd84d82c7dc520c4f3dc33fd8afa2e019e7172dd414` |
| Second physical and material array | 22,797,468 | `43684de59024f65dcc045e0ffad34c63be5a2738709131e80f5a11342a863fa8` |
| Summary | 6,834 | `633baa3821dc2df4f8ed0f0916c5ec317746bc43281b8c7079c2e12f717078de` |

The definition stores all five coefficient fields and knots and both parent hashes. Both full arrays store all six Cartesian derivatives in both coordinate systems, both material two-jets, the actual normals and principal curvatures, the reference radius and lapse, and the selected ordered contacts.
