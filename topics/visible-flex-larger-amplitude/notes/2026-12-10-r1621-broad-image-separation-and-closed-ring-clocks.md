# Two actual images, their full normal layers, and material clocks on the closed broad torus

The terminal pair in [R1621](../results/R1621-a-positive-unlabelled-hausdorff-separation-on-the-full-broad-quarter-screw-stroke.md) is on the exact [R1607 broad family](../results/R1607-two-macroscopic-quarter-screw-torus-families.md). The original [uniform focal and initial diameter bounds](../results/R1617-the-broad-quarter-screw-torus-has-a-uniform-focal-radius.md) use the same coefficients. The fixed-geometry certificates below preserve all 20 physical numbers. The later changes of ring shape and material coordinates are separate physical inputs.

## The diameter pair and endpoint curvature experiments

[`quarter_screw_true_two_point_diameter_witness.py`](../scripts/r1621/true-image-diameter-pair.json) encloses both selected material vertices by the stored R1607 directed quaternion integrator, the R1617 actual turning law and 16,384 outward meridional intervals. In native run 48605886736 the independent original pairs at $h=0,1$ give lower bounds $2.957477979361$ and $3.460967786610$. Only the terminal lower bound and the R1617 initial whole-body upper bound enter the unlabelled Hausdorff estimate.

[`quarter_screw_unequal_image_curvature_invariants.py`](../scripts/r1621/endpoint-curvature-invariants.json) ran in that same matrix. Its one initial directional Rayleigh quotient at $(r,q)=(9/64,33\pi/80)$ exceeds $3.295030499$. The eight terminal words target the binary threshold $3.285$ over the first quarter. Six complete angular parts pass. Two parts leave lengths $.00299739837646484375\pi$ and $.0109004974365234375\pi$. Consequently those endpoint curvature tests provide a local initial witness and a partial terminal cover. The diameter proof uses neither terminal curvature comparison nor uniqueness of an extremum.

## The full three-dimensional normal tube

On the closed family write $N$ for the oriented unit normal of the original meridian and angular coordinates. By R1617 the normal cylinder has positive local Jacobian at every point through $|t|\le .2985$. It suffices to control the two true endpoint images globally. In cylindrical coordinates $(\rho,\theta,z)$ set the transverse center to $(c_\rho(\theta),c_z(\theta))$. Where $\rho>0$, positivity of
$$
N\cdot\bigl(X+tN-(c_\rho\cos\theta,c_\rho\sin\theta,c_z)\bigr)
$$
makes the two angles $\theta$ and $\arg(\rho-c_\rho+i(z-c_z))$ local coordinates on the parallel surface. Indeed the joint kernel of the two angle differentials in ambient space is the transverse radial direction. A nonzero normal pairing excludes that kernel from the tangent plane. A compact connected local diffeomorphism to the flat torus is a covering. Absolute degree one gives a single sheet and an embedding of that physical layer.

For an embedded middle family, any first self-contact of one of its immersed parallel endpoints is tangential. The equal-normal case gives the same middle position at two distinct material points. The opposite-normal case requires exact coincidence of the two six-component pairs $(X+tN,N)$ and $(X'+tN',-N')$. Compactness and local regularity exclude convergence of the two parameters to one material point. Thus the terminal layer degree, the middle embedding and those six-component exclusions together would imply all-time endpoint embedding. The orientation and volume-degree argument for the whole normal cylinder is in the [R1617 note](2026-12-10-r1617-focal-radius-and-material-ring-development.md).

The following inputs retain both accepted and outstanding cells. Restore the literal UTF-8 modules from each linked package's `files` field. Parent sources in scripts/r1607, scripts/r1611 and scripts/r1617 are those of the R1617 note. The software versions are Python 3.12, numpy 2.2.6, scipy 1.15.3, python-flint 0.8.0, numba 0.61.2, and jax 0.5.3 for the material developments.

- [`quarter_screw_continuous_frenet_atlas.py`](../scripts/r1621/true-continuous-frenet-frame.json), native 48601084231, eight words. Each part covers $1/8$ of the real time interval. The common edge arrays use 256 time nodes per unit, 256 angle cells per quarter, 8,192 directed integration steps and quantization at $2^{-34}$. Successive rotations and their time derivatives bound the interpolation error between all these nodes. The complete position and frame arrays stay in the original Actions archives.
- [`quarter_screw_endpoint_material_enclosures.py` and `quarter_screw_certify_mid_surface_and_terminal_layers.py`](../scripts/r1621/full-toroidal-projection.json), native 48602510969, twenty words. The first sixteen cover both angular halves for each of the eight time intervals. The last four cover both halves for each of the two terminal layers. The azimuthal trigonometric center has four-fold horizontal symmetry and alternating height. The subdivision preserves area in the time and angular variables and each test includes both complete meridian halves. Whole middle words 12, 14 and 15 passed on this first tree.
- [`quarter_screw_interval_opposite_normal_endpoint_pairs.py`](../scripts/r1621/first-opposite-normal-pairs.json) and [`quarter_screw_certified_winding_of_normal_endpoint_charts.py`](../scripts/r1621/terminal-material-loop-degree.json), native 48605856031. An integer axis-aligned tree compares all radial pairs for each time, two longitude intervals, relative quarter and endpoint sign. There is no nearest-neighbor restriction. The first sixteen trees certify between 91 and 97 percent of their owned parameter volumes. The three further words use integer ray crossings of enclosing boxes for the two actual material circles. Middle and outer terminal layers have angular and meridional columns $(1,0),(0,-1)$ in this convention. On the inner layer the initial computation resolves the azimuthal winding only.
- [`quarter_screw_centered_toroidal_support.py` and `quarter_screw_finish_toroidal_chart_rectangles.py`](../scripts/r1621/centered-toroidal-support.json), native 48607047448. The 34 words partition precisely the outstanding rectangles of the preceding chart calculation. Each uses the exact unit normal in $N\cdot(X-C)+t$, a centered angular Taylor bound, and a separate fixed-time directed frame on the terminal layers. In all 34 original scalar returns, 32 words finish and both remaining words belong to the same early middle sector. Those two lists contain 1,292 and 1,156 cells, with combined time-angle area $.004669189453125$. The native assembly in run 48609663807 checks each saved list against its parent.
- [`quarter_screw_uncentered_true_endpoint_antipodes.py`](../scripts/r1621/all-relative-endpoint-antipodes.json), native 48607239703. The 32 words partition the outstanding six-component rectangles from the first opposite-normal calculation. Expressing both members in one physical Frenet frame removes a common translation and reference-axis uncertainty. The second and third relative powers of the quarter map are evaluated as a single rigid transformation. Thirty-one original scalar returns have zero outstanding cells. Only word 1, half 0 retains 985 rectangles with volume .000002041459083557129. The native assembly in run 48609663807 checks all 32 files. The complete per-word ZIP identities and job returns go with this numerical record.

## Material ring lengths and mean shear

[`quarter_screw_material_ring_length_and_mean_shear.py`](../scripts/r1621/physical-ring-length-and-mean-shear.json), native 48605909718, used all three original closed Fermi ring families of the R1617 note. A common length scale on each ring and a zero-mean arclength clock prescribe the angular entry in the continuous construction. A further integrated material phase matches the angular mean of the mixed entry. A physical section can still have nonzero pointwise shear and incorrect transverse stretching.

Word|Largest sampled relative Gram operator at the terminal state|Angular entry error|Mean shear error|Sampled maximum curvature|Sampled ordered normal radius
-|-:|-:|-:|-:|-:
0|.773432|.0002720|$1.09\times10^{-8}$|8.835|.11928
1|.693674|.00000683|$4.12\times10^{-9}$|10.128|.10205
2|.832858|.0008877|$1.30\times10^{-8}$|10.829|.10108

All three finite material developments retain a sampled full-orbit discrepancy above $.218D_0$. The pointwise three-component check fails in all three. The angular and mean-shear identities concern their continuous coordinates. The displayed finite evaluation includes angular interpolation error and supplies no ppm certificate.

## Original numerical records

The publication artifact contains the original small scalar records, including the parameter words, original job and artifact identities, full SHA-256 for each ZIP, archived output fields and any unsettled cells. The Git tree retains the exact executable text above. Restore local dependent archives after expiry by producing the listed parent NPZ files under the same original constants and subdivision, then point the download routine to those files. The meridian, curve and center coefficients are in the corresponding original scripts.

- Run 48601084231, numerical record `a7ccbf44d6e91f2976e1fd6585ddb3246295ef81f678df819d70bcb1f6a6015c`, source `429d33cb5708abf9b80cd9dcc3bfe0eff0c634fe`.
- Run 48602510969, numerical record `ed29f3e23feed94eb46024467df3727049c94d57011cd93067f135f463205ec7`, source `72d2f1ef54061ea9d7493c15061d961a09deaf55`.
- Run 48605856031, numerical record `33e8536303aed82f6f62e015e20bffef4ec5c8a60a862edb7e5fa70524f2acef`, source `5e07dddf2513e90c128a4b77133957e935d518e1`.
- Run 48605886736, numerical record `f18c3282423cbefcf36461c343420d36d37dc25c1dd2e3dd0e8c685154410215`, source `e5a068f4600a5b05be977400a49d01cef19aa9ce`.
- Run 48605909718, numerical record `00f228e7c1ebe99ea0093f90d18016e579e02cdf994491d52677f2e9ada7b2cc`, source `b85ba423686b9204d97cf1c0151e674b906378f5`.
- Run 48607047448, numerical record `b48709ce67c9a22a3097ce351f69e1c8bc245400c2d3e96ac9d8d5e1ea08c485`, source `4e6eefcc0147b08cbee4c9b5b9f18961a3f27f40`.
- Run 48607239703, numerical record `55b15aac3303e622ec59c3e66c66ef4a3f0db3a5d47b59c5d419b1572944eab4`, source `aa2b1a5537d56cac70419efdc1367e238d5dc248`.
