# Two actual Cartesian continuations with shared global integrals

**Numerical evidence.** Both calculations start from the same retained Cartesian coefficients and distributed two-integral correction described in [the physical global correction](R940-the-actual-cartesian-global-invariants-and-the-resolved-curvature-direction-test.md). They solve distinct complete local equation systems. The common area and total mean curvature remain optimization variables.

Run 48728336488 uses the full potential Hessian and norm equations. Run 48729690172 uses the Gauss and norm equations. Each run saves its actual accepted coefficient arrays and independently evaluates nine times after each stage.

## Final independently sampled physical quantities

| Quantity | Hessian equations | Gauss equations |
| --- | --- | --- |
| Maximum Hessian residual | 0.27783307936973894 | 103.61263815583477 |
| Maximum old norm residual | 0.03742313701918217 | 0.0714536814638782 |
| Maximum sampled focal quantity | 1.3968099831975351 | 1.2232306852727106 |
| Initial sampled enclosing radius | 1.4945284679732642 | 1.495713170042059 |
| Minimum integral-root derivative singular value | 0.9712307438300838 | 0.8621823538386041 |
| Independent area integral difference | $1.521\cdot10^{-6}$ | $2.300\cdot10^{-6}$ |
| Independent total-mean-curvature difference | $1.676\cdot10^{-4}$ | $8.042\cdot10^{-5}$ |

The Gauss branch has maximum unscaled Gauss residual 2.668101053909278. Its initial derivative test, with central-difference step $10^{-6}$, gives relative Gauss discrepancy $7.17\cdot10^{-11}$ and norm discrepancy $5.13\cdot10^{-10}$. At step $10^{-7}$ the full residual derivative discrepancy is $7.15\cdot10^{-11}$. These checks concern the tested actual direction.

The reported focal quantities above one and the incomplete metric error bounds are genuine outstanding constraints. No new whole-family geometric certificate or common-metric certificate is asserted.

## Saved inputs and outputs

The Hessian run uses [its physical implicit-family script](../scripts/r940_solve_the_full_cartesian_area_potential_with_two_implicit_global_invariants.py) and [its parameters](../computations/20261211-entire-cartesian-metric-with-implicit-area-and-total-mean-curvature.json). It produced artifact 16496480605 with archive SHA-256

`30900a111e1667ca18b1607a6e355cf64291098b6e0ccce546883d38f34b2b76`.

Its final file `cartesian-implicit-1.npz` has SHA-256

`9646ac3b6491a3ee4974e2fe98d474b823c6e34163cd7e108c9babccb31377d2`.

The Gauss run uses [the two-scalar Cartesian script](../scripts/r940_solve_the_whole_cap_metric_from_the_potential_norm_and_actual_gaussian_curvature.py) and [its parameters](../computations/20261211-two-scalar-metric-equations-on-the-actual-implicit-cartesian-cap.json). It produced artifact 16496356098 with archive SHA-256

`f4ff44f6d9995c19d8a75c3f8522ec7111213c564a2d573dd6a846efb355eb5c`.

Its final file `gauss-norm-1.npz` has SHA-256

`0f0c568e624506292469687b4b2c294a85918cb86de6669a67b14465acf556d8`.

## The actual successor

The Hessian output supplies the current Cartesian successor because its attained potential and first-derivative residuals provide a controlled starting state for the angular-curl formulation. The full retained physical coefficients are read from the file above. The successor uses [the direct material-angle equations](../scripts/r940_control_the_complete_material_metric_by_the_potential_norm_and_angular_curl.py) and [physical spline-panel integrals](R940-physical-spline-panel-quadrature-for-the-actual-cartesian-cap-integrals.md).

The correction now uses radial Gauss order 12 and 16 angular subdivisions per physical spline span, with an independent 24-by-32 evaluation. The common physical Fourier representation has 12288 nodes. The initial-diameter penalty is applied only at time zero. Full focal and contact constraints continue to be evaluated on the actual fields.

The [continuation source](../scripts/r940_continue_the_actual_cartesian_cap_with_panel_integrals_and_material_angle_curl.py) and [parameters](../computations/20261211-actual-cartesian-cap-curl-with-refined-physical-integrals.json) retain every accepted physical coefficient. This changes the equation system and integration rule after the saved optimization. It does not replay either preceding search.
