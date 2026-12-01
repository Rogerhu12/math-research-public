# Three independent times on the opened R395 meridian

The input uses the same complete fixed R395 metric and the material chart `235212138d4118d52ebd5a16e8451cad025401c1a4245dfc244e37627de2805e`. The physical family contains the native `d15d7827` field, the `9ac32734` band and all six earlier physical additions. The field of R460 allowed the former band to move. Its continuation `196262a5` keeps the same coordinate normalization. A further position `187bcfde` improves the complete metric upper bound to 0.04750000000000001.

## Two curvature obstructions on actual closed fields

The 32-span, order-9 correction on top of `187bcfde` accepted 8 steps on three layouts. Its nine-group field is `7b60020dd3cb66f93c9c81f8f55557f82fa4c9f1b7904a1b23ebcc98b40e6d8e`. At native chart 5, binary radial value 0.8747321428571428, angle 14965/16384 turns, the material direction (1, 0.03204345703125) gives absolute normal curvature greater than 2.72346515. At the separate latitude 0.45209821428571434 and one quarter turn, two unmarked antipodes give diameter greater than 3.69278794. Thus the product of the largest absolute principal curvature and the diameter exceeds 10.05717. The reach-to-diameter ratio is less than 0.099432.

Starting from the same nine-group field, two independent sets of 1,120 physical spline coefficients at times 0 and π/2 accepted one nonlinear step each. Their concatenated little-endian coefficient digest is `d7d24416a703038e1bca258281ab16084906ec26415e1125e19c9a382fcadfed`. The two training peaks decreased from 0.02323883 to 0.02089125 and 0.02090634. The first independent layout instead increased at time 0 from 0.02324588 to 0.02372158. At that time the actual chart-5 point (0.8726785714285714, 0) has absolute normal curvature greater than 2.91215928 and the antipodal pair above has distance greater than 3.69411783. The product exceeds 10.75785. Both lower bounds use the six jets of the named fields, an outward tangent-plane normalization and a fixed finite Rayleigh direction. The signed-radius tube estimate for an older position does not apply to either of these fields.

The older price grids added the knots in the three complement tables. The 216 original radial pieces of the released outer band live in a separate table. The coarser whole-meridian training lattices missed the peak near 0.873 despite sampling this band.

## Three physical time nodes and all outer knots

The new experiment starts directly from `7b60020d`. Each of the times 0, π/4, π/2 has an independent 40-span, order-11 Cartesian spline with 1,365 real coefficients. All 216 outer-band pieces contribute their knots to the fitting grid together with the old complement knots, axial angles, four true stationary markers and the original material metric pulled through the same chart. The frozen earlier spatial additions remain in the evaluated position. In the rotating frame the new displacement between nodes is the convex combination with parameter `x³(10−15x+6x²)` at normalized local time x. This gives zero first and second time derivatives of that displacement at the joining nodes.

Each node solves the regularized system for the three true whitened differential Gram components. The lower Cholesky band has 139 subdiagonals. Cubic radial support gives at most four consecutive radial indices. Reapplying the original weighted Jacobian and its transpose to the computed solution verifies the relative residual independently of the band matrix. Signed Rayleigh constraints from actual nonlinear trials are retained during the corrected search. The three nodes gave respectively 66,873, 68,120 and 66,877 physical sites and residuals 2.18e−14, 1.90e−14 and 1.81e−14 or smaller.

The concatenated coefficient digest is `9b4b9f4598111ea926595237eb8dfba1568c75bc85faee5353de68fb8aba2a08`. The three digests in temporal order are `94dc7e90453f5ccb82510b70a8eae3349d3f7e4f7580dcb326836864b24668d1`, `16ac481bc52b6acabcfa08c80b5692180c5cd7e26a97e37772c2e775bd5fd07c` and `7d501866bb19c2c7d51901bbdfa2afac03c413d99785dd40d53afc9dad181fc5`. All three training peaks decreased from 0.02352943 to 0.02112956, 0.02112970 and 0.02112988 respectively. The corresponding maximum sampled absolute principal curvatures decreased from 2.73662011 to at most 2.63501102. Complete metric and normal-tube claims for this time-dependent field require separate continuous bounds.

## Reproduction

From the R460 field directory including the `1962` and `187b` controls, run the following with the scripts on the Node search path indicated by `S`.

```sh
node "$S/3f95_short_waist_d2_ninth_contact_solve.cjs" "$D" "$D/187b-to-7b60-open-ninth.json"
node "$S/3f95_short_waist_d2_independent_phase_positions.cjs" original "$D" "$D/coarse-times.json" 2 36 10
node "$S/3f95_short_waist_d2_opened_band_curvature_witness.cjs" "$D" "$D/coarse-times.json" "$D/two-curvature-witnesses.json"
node "$S/3f95_short_waist_d2_independent_phase_positions.cjs" full "$D" "$D/all216-three-times.json" 3 40 11
node "$S/3f95_short_waist_d2_independent_phase_positions.cjs" observe "$D" "$D/all216-independent.json" "$D/all216-three-times.json"
```

The proof reader verifies the exact coefficient digests. Runs with different floating arithmetic identify their resulting positions separately before applying the directed consumers.
