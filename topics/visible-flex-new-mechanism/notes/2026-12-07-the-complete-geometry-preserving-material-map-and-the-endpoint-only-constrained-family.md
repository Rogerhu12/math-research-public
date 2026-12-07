# The complete geometry-preserving material isotopy was actually evaluated

The exact finite-piece definition is the [Gaussian registered translation followed by the true nearest projection](../results/R940-finite-registered-translations-and-true-nearest-projections-give-a-complete-geometrically-feasible-material-isotopy.md) of the entire certified analytic sphere. The actual run evaluated all 5,008 registered reference points and their first material differentials through 64 fixed pieces, saving 17 time sections. Its image remains the same entire sphere. This provides a geometrically feasible seed; its metric does **not** remain fixed.

## Original execution and data

Run **47782703347**, job **146505278849**, trigger `de753e7dab879c675df18e8979e058a59c6fbcde`, source blob `aa478f8b5f8269e56d2837ec831bff911631895a`, completed in **490.515862172 s**. The original earlier attempt 47782275693 stopped at its first marker-projection batch because NumPy 2 requires an explicit trailing singleton dimension for a batched vector right-hand side. It completed no material-map step. The corrected execution is the unique completed scientific calculation.

Artifact **16042329837**, **9,370,248 bytes**, SHA-256 `613fb53a3241eb03b2479a8395585053c288346a39c00957d3d09bd1cec34d4b`, contains `complete-geometry-preserving-material-map.npz`, the step bounds, every projection report and the original receipt. The NPZ retains the full original reference and basis data, fixed marker grid, Gaussian coefficients and width, actual material positions and the two true tangent columns at all saved times. It does not replace the material map by a time interpolant.

## Actual map checks

The Gaussian width is .65. Over the 64 steps, the largest sum of cardinal coefficient norms is .1888978923. With the separately certified reference reach .45728, the minimum sufficient invertibility margin is .3871404575; the resulting minimum single-step projected tangent bound is .2739672627. These coefficient calculations currently use floating arithmetic. A directed root and coefficient enclosure is still required for a numerical certificate of their exact defining constants.

Each projection solves both Phi(y)=0 and y+lambda grad(Phi(y))=z. The largest observed level and normal-equation residuals are 1.4982e-9 and 1.5000e-9; the largest dual mean residual is 3.000e-10. The maximum accumulated marker error is 7.268e-10. The independent two-tangent first-step finite-difference errors are 4.249e-8 and 6.425e-8 at difference step 2e-5. The differential uses the full 4-by-4 KKT inverse, including the true analytic Hessian.

The composed material Gram eigenvalues range from .0646839254 to 14.6329275354 on the saved actual field. The relative current-mean common-metric peak is **1.9349751047**, RMS **.3217716709**. Thus preserving the geometric image successfully avoids the previous folded initial shape, but it does not solve the metric equation.

The initial and final marker projection errors are .000185328920 and .000185603661. Subtracting these from the previously established unprojected two-orientation-branch bound gives the numerical endpoint lower estimate **1.3046589814**, with margin .0190719814 over .3 times the certified reference diameter bound 4.285290. This endpoint transfer remains subject to the directed projection enclosure.

## Whole-family problem now used

The physical family is F_t = B_t composed with Psi_t. The material metric is evaluated using DB_t D(Psi_t); curvature and normal balls are evaluated using the true six-jets of B_t on the complete fixed reference sphere. Both calculations use the same ambient coefficients.

Only the initial and final eight marker positions are constrained. The intermediate marker trajectories are released. Let L_alpha be the temporal interpolation functions, D the positive coefficient scaling, and P_0 and P_1 the exact endpoint marker nullspace projectors. Set

C(t) = sum_alpha L_alpha(t) D P_alpha Z_alpha,

where the two endpoint controls use their respective projectors and every interior control uses the identity. At the two ends, B_t fixes the actual projected markers exactly; the initial shape remains free away from them. The zero coefficient family keeps the already feasible image and requires no movement lift.

Source `e8ea392e03a5cf6f849df86e7fbccaab6c21d3b3` implements this complete representation and a constrained quadratic direction. Curvature, tangent pencils, rank, non-self normal-ball partners and initial diameter have raw inequality rows even before violation. Nonlinear trials recompute actual geometry on both work and independent whole point sets. The common-metric objective contains no geometry penalty that could purchase a curvature violation.

The seed has delta_E=0. No common-metric family, continuous reach after physical deformation, or unmarked extrinsic motion is claimed here.
