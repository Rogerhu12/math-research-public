# Expanded Cartesian refinement from the R454 complete field

The fixed R395 reference metric, retained 216-panel band, native three-chart polynomial, material chart and both Cartesian R454 corrections are unchanged. A third Cartesian displacement uses 44 radial spans and angular order 14. Its 41 free cardinal cubic slots each carry 15 even horizontal coefficients, 14 odd horizontal coefficients and 15 even vertical coefficients. All 1,804 real controls enter the actual coordinates. Both radial ends have zero position, first derivative and second derivative. The common material map and the inherited opposite chart identification therefore still give a closed \(C^2\) family.

The calculation recovered the material coefficients with SHA-256 `30c4e1a54538057bc77cd0623360c052d37df0e40894151fb4fa2002c2c58e77` and retained the original `2f501936` and `e296e81f` Cartesian coefficients. On the first fit grid, six nonlinear accepted steps produced `361e13d1458220ef9f0fe62d73190e82e76f99e75ef2f3bc286d9b33924ab16f`. Five more steps on the second fit grid produced `3361cc2803266afa41fe3a96fdf242a455cb44fabf9f1c914fa823fa5c309013`. In the table, R454 is evaluated with the third displacement identically zero. All entries are direct sampled generalized Gram errors.

| Grid and angular offset | R454 | New position |
|---|---:|---:|
| First fit, 53 by 91, .287 | .08326608719123427 | .08286735118536624 after the first six steps |
| Second fit, 83 by 133, .417 | .08318402682578098 at that stage’s entry | .08281468228798214 |
| Independent, 117 by 192, .118 | .08333336358849722 | .08301735044346398 |
| Independent, 141 by 227, .631 | .08345348494432075 | .08306321564804023 |

On the last independent grid the new maximum absolute principal curvature was 2.6049689713962363, twice the maximum radius was 3.828065926171775, and the largest principal curvature on the selected positive-target-curvature flat-shoulder portion was −.005121728206569474. Its metric peak occurred on chart 5 at \(t=.23677811550151975\) and angle 4.861330919318317. These are observations on the new field. R454's own normal-tube and diameter bounds apply to its previous physical image.

A separate directed evaluation on the actual R454 parent includes both old nonzero Cartesian corrections. At the exact binary64 input \(t=.227\) in chart 5, phase zero, angle \(12682\cdot2\pi/16384\) and dyadic direction \((1,-.484375)\), it yields \(\varepsilon_{R454}\ge .08345893258973704\). The displaced reference arclength was in [1.877058314898232,1.8770584879574088] and the far flat seam in [1.6307515357073612,1.630751585397609]. Both mark terms vanish at this material point. This lower bound is available for an independent continuous upper bound on the next physical field.

The production driver is `3f95_short_waist_d2_r454_spatial_continuation.cjs` at `5b88f078e20eb4c2f3757bb683387d47d325a4b3` with physical kernel `48823748162ce72bb669efe5e610ce8e27d2bb57`. Run it with the R454 input root and a temporary output JSON path. The driver verifies the coefficients of the actual ancestor records before evaluating the first new step. Different platforms must bind their own realized coefficients to subsequent evidence.
