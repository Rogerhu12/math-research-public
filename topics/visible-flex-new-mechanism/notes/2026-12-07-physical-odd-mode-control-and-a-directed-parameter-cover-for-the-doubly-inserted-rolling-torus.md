# A spatial core warp reduces odd density modes and exceeds the curvature limit

The physical core was changed by $(x,y,z)\mapsto(x,y,z+x\sum_{i=1}^2 c_i\psi_i(y))$ before applying the existing horizontal shear and rolling the 1.003 normal ball. Both windows vanish on $|y|\le0.075$, so the two complete marked flat cylinders have their former dimensions. The two transition widths are 2.65 and 4.30. Each transition uses the degree-nine $C^4$ smooth step. Central inversion and reflection in $y=0$ still act on the resulting surface.

The four freely varying physical parameters were the bend radius, curved-side length, and the two warp coefficients. The optimization targeted physical area, marked period and the signed $(1,1)$ and $(1,2)$ area-density harmonics. The angular symmetries allow one real constraint per odd harmonic after normalizing the origin. Four successive phases used degree-four harmonic coordinates. The final held calculation used degree six. Its terminal imaginary Fourier coefficients were 0.001228829 and 0.001582742. The real parts were below $1.5\cdot10^{-11}$. At the initial state both moduli were below $1.5\cdot10^{-11}$.

| Phase | Bend radius | Side | First coefficient | Second coefficient |
|---|---:|---:|---:|---:|
| .25 | 2.1520230 | .3471972 | −.0471613 | .0187016 |
| .50 | 2.1554345 | .3363112 | −.0961009 | .0537479 |
| .75 | 2.1574413 | .3300000 | −.1369519 | .0752967 |
| 1 | 2.1575188 | .3300000 | −.1600000 | .0518735 |

The final training area residual was 0.33112255 in physical area units. The final period residual was $-2.044\cdot10^{-6}$. On 39744 independent physical sites the two implementations of position, normal and first derivatives agreed within $1.71\cdot10^{-13}$. Their full spatial second derivatives gave principal curvatures ranging from −1.26293141 through 0.99024933. At working radius 0.993348 the ordinary tangent-ball margin reached −0.01534953, and the opposite-ball margin reached −0.01543568. The measured terminal diameter was 10.07110482. The earlier global curvature and reach bounds belong to the unwarped core. These two windows have exhausted their utility at this amplitude.

[Physical warp and independent spatial jets](../scripts/r940_cancel_the_first_actual_odd_longitudinal_area_modes_by_warping_the_spatial_core_away_from_its_two_full_flat_cylinders.py) is blob `edda9fef8ad5a5a637c701067e3c2c4adb541ead`. Trigger `d6d4ddfdf233e12bca446d63597d93a032ca8d98`, run 47917261166, job 146970441906. Artifact 16104212187 has 12548220 bytes and SHA-256 `f8ecdb6a6adb62fad9446ea40588f6c05f0c6f6051b0f74666d39459afa69580`.

## The unwarped area-regulated region

On the unwarped family, a separate directed computation covered the entire rectangle $2.106\le B\le2.151$, $0\le\beta\le0.048$ by 384 parameter boxes. It keeps the full flat-cylinder circumference and width fixed, and encloses the unique side parameter solving the physical area equation strictly between 0.34 and 0.51. At $B=2.151,\beta=.048$, the side is $0.353427509\pm6.38\cdot10^{-10}$ and the normalization scale is $1.00000141953409\pm4.10\cdot10^{-15}$.

The normalized trigonometric moments of the real meridian radius and uniform bend angle were evaluated with exact rational beta-function factorial ratios. The order-ten square-root remainder is bounded by $(L-2\pi R)z^{11}/(1-z)$ with $z=|\sin\beta|+\sin^2\beta$. The short smooth bend transitions are positive excess tangent-angle measures, and their supports and the actual ripple slope bound the remaining integrals. The existing uniform derivative of the side area bounds the root error by its residual divided by 37.9.

The original degree-seven fields on both radius faces were transferred to periodic integer Bernstein controls with denominator $2^{44}$. All identified edge coefficients agreed as integers. Reconstructing the five stored fields changed nodal values by at most $2.85\cdot10^{-14}$. At 33 phases, the two endpoint controls on each face were interpolated linearly and used as genuine variational test functions. No new harmonic solve was used. The smallest numerical margins in the two sufficient dual inequalities were $1.87616\cdot10^{-5}$ and $2.48036\cdot10^{-5}$. The physical parameter cover is directed. The signs of these energy integrals over all real phases still require a directed conductivity quadrature.

[Physical area enclosure](../scripts/r940_enclose_the_true_area_regulated_torus_spine_side_and_both_flat_dimensions_by_exact_meridian_and_turning_angle_moments.py) is blob `05885fda371b94aa364bc2d108548b6f0784465f`. [Integer periodic field transfer](../scripts/r940_test_common_period_halfspaces_with_quantized_periodic_Bernstein_fields_and_validated_physical_spine_parameters.py) is blob `e1fce5b4c0dfd6b725253adadd0f197c904e9050`. Trigger `f904fc167a50d892357b84d2d25eb1b3585020b7`, run 47917702279, job 146972040559. Artifact 16102887500 has 2418015 bytes and SHA-256 `b6682e411da7a0db6e3ebd5da77de5cfa0ff67cf5659f96671dbc24070d34c8a`.
