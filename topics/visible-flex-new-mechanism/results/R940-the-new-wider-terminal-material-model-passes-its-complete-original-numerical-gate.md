# The new wider terminal material model passes its complete original numerical gate

This is a newly solved finite material-coordinate model on the retained actual terminal body. It has not yet been accepted as an actual nonlinear change.

## Unchanged physical input and genuinely new material basis

Both original fourth-material layouts of the cap-corrected terminal body from run 47590795780 are retained in full: layout 4 has 3,519 points and layout 5 has 6,208, for 9,727 total. Their original reference tensors are unchanged. The reconstructed Gram arrays equal their stored Gram arrays in the actual floating calculation. The complete four-stage parent is the 141,194-byte family with SHA256 `d45022a854aad6b1fca5f0261a528a2684bb0080b36e302daca97a2ef0d9b22c`.

The new layer has support [.004,.996], 24 angular functions and its own radial knots. The parent's four layers retain their original [.012,.988] support and 16 angular functions. There are 2,113 new variables, 19,454 complete two-dimensional spectral Lorentz cones, and 1,711,312 stored constraint nonzeros. All original points are included. The larger support makes 138 and 194 points, respectively, active that were fixed by the original material basis. This is not a rerun of the old model.

## Actual returned finite solve

Run **47599354200**, job **145923747714**, returns **Solved** in 37 iterations. The solver reports 5.605766013 seconds; the measured scientific solve is 5.834450696 seconds and the complete model stage is 6.847592098 seconds.

| Quantity | Returned value |
|---|---:|
| Complete original baseline peak | 0.6848988155399255 |
| Model epigraph | 0.5723411012563588 |
| Direct complete linearized spectral peak | 0.572341118413954 |
| Original required numerical gate | 0.00000002 |
| Measured numerical gate | 0.000000017157595177952345 |
| Uniform coefficient rescaling | 1 |
| Signed primal-dual gap | 0.00000000015126855323899235 |
| Maximum stationarity residual | 0.0000000024826702915703436 |
| Maximum primal-equation residual | 0.000000010826330221203051 |
| Minimum actual Lorentz margin | -0.000000017157595177952345 |

The slightly negative computed Lorentz margin is reported explicitly and passes the unchanged numerical gate. It is not presented as a directed exact finite feasibility proof. The coefficient-box certificate uses exact rational arithmetic on the literal stored coefficients, gives derivative norm below .69 and determinant at least .0961, and keeps exact identity outside the new support.

The accepted-for-actual-trial flag is true; the actual-nonlinear-step-accepted flag is false. There were no new physical evaluations, old-grid repetitions, material inversions or PDE solves in this stage.

## Retention and required actual continuation

The [source](../scripts/r940_solve_a_new_wider_support_terminal_material_model_on_both_complete_retained_fourth_stage_layouts.py), blob `3f79f79b86963bfcb9113b018f9e229146b2d7d8`, is pinned by the [configuration](../computations/20261206-one-new-wider-support-terminal-material-model-on-the-complete-four-stage-parent.json), blob `56adbf2121965743d9b41bcfabad57cc35947937`. The run was triggered at commit `a8f86fea56c3e1cef724f539deb08fbce66746b8`.

Artifact **15965984809**, 18,937,612 bytes, SHA256 `eb50edd420cfa67757e25af082ae062d4e53d67ee0892c9ecfc03883d33061aa`, retains the entire original affine model, all primal/dual/slack values, the complete two layouts and the original solver status. Its proposed family has 20,018 bytes and SHA256 `b52666ae5df32dcf411b86ff78dceb7e2f1be7227f54bd5f5aba7551ca1f8447`; summary.json has 7,822 bytes and SHA256 `2d0f511541ef2c354f1cffe6b9ca9b6423ddd75d4c13915499f70b7dcfa0370a`.

The next actual map must be evaluated as the full physical movie after all four parent layers after this independent new layer. Its two bases have different dimensions: their coefficient arrays must not be concatenated. Every new physical six-jet must be retained, original points must be reused exactly when encountered, and both complete layouts must meet the original sufficient-decrease rule before acceptance. Even a successful actual step would leave the continuum common-metric, whole-time and convergence requirements open.
