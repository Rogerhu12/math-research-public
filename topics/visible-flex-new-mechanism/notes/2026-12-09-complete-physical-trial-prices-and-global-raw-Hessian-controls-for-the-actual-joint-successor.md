# Complete physical trial prices and global Cartesian Hessian controls for the next actual joint continuation

The actual five-step run [48192062250](https://github.com/Rogerhu12/math-research-public/actions/runs/48192062250) returned world 28 and comparison layers 61; its full-bank and independent prices are recorded in [the actual result](2026-12-09-five-true-joint-steps-return-the-twenty-eighth-world-and-sixty-one-comparison-layers.md). All five accepted scales were 1/64. Its six full steps failed the nonlinear comparison-curvature guard before the physical world was evaluated. At scale 1/2 the comparison guard passed but the actual full-bank physical focal ratios were 1.4476–2.5436. This supplies a concrete reason to change the next proposal/acceptance bookkeeping. It does not prove that every worst point was absent from the proposal without checking its actual identity.

The already running diameter/radius continuation is **48197626254 / J147941443626**, trigger **e64f5d4a520ecedea20b0966c538e032b3095ccc**. It remains the only next physical parent. The new sources below are preparation for a successor of its actual returned world/comparison pair. They do not rerun that parent, claim its outcome, or replay any old accepted direction.

## Every actual trial supplies its physical prices

The new driver first constructs the actual trial XYZ coefficients, the same trial diameter, and the radius rounded upward from D/10. It evaluates the entire retained physical bank before testing comparison-map invertibility, global tensor positivity or target curvature. A comparison failure therefore no longer suppresses physical witnesses from that same trial.

For every Cartesian bin, the current physical focal maximum is mandatory in the next proposal. Each attempted physical world also contributes the global focal/ball/support hotspots and its per-bin violating focal, ball and support representatives. These identities survive even if the comparison gate fails or a later smaller step is accepted. They are saved in a separate actual-trial witness member and retained in the complete historical bank. Mandatory witnesses may make a proposal larger than the ordinary activity target; they are never deleted to satisfy that target.

The complete Gram prices reuse the already calculated physical geometry and use exactly the same whitened full two-sided eigenvalue calculation as the original evaluator. The full nonlinear acceptance conditions, actual map inverse certificate and global tensor-control positivity remain in force.

## A true global bound for the raw world increment

The actual free Cartesian field uses uniform cubic cardinal splines with ghost controls; it is not a repeated-knot clamped basis. Let h=2/cells and let c_ij be a vector increment control. Define

$$A_{ij}=(c_{i+2,j}-2c_{i+1,j}+c_{ij})/h^2,$$
$$B_{ij}=(c_{i+1,j+1}-c_{i+1,j}-c_{i,j+1}+c_{ij})/h^2,$$
$$C_{ij}=(c_{i,j+2}-2c_{i,j+1}+c_{ij})/h^2.$$

On every cell, the second x derivative is a convex combination of the A controls (linear weights in x, cubic weights in y), the mixed derivative is a convex combination of the B controls (quadratic weights in both coordinates), and the second y derivative is the corresponding combination of C. All these weights are nonnegative and sum to one, including the closed domain boundary. This follows directly by differentiating the actual uniform cardinal basis.

Consequently vector second-order cones

$$\|A_{ij}\|_2,\ \|B_{ij}\|_2,\ \|C_{ij}\|_2\le T$$

bound each raw Cartesian second-derivative vector by T everywhere. For a Euclidean unit direction v,

$$\|D^2\delta X[v,v]\|_2\le T(v_x^2+2|v_xv_y|+v_y^2)\le2T.$$

The factor is 2, not 1. Coefficient constraints are inserted through the actual world-variable IDs and signs. Only a stencil whose entire mapped vector row vanishes is dropped. The scale is exactly cells²/4 in the actual power-of-two grid.

This bounds the **raw incremental Cartesian field**, not the final shape, and not the full blended physical second form. The Cauchy blend contributes its own derivatives, the physical tangent frame changes, and the radius changes. Those effects continue to use the existing complete physical focal cones and the full actual nonlinear trial prices. This is a global step-regularity control, not a claimed full-surface tube certificate.

## Sources and next execution

- [Joint cones with global raw Hessian controls](../scripts/r940_form_actual_joint_world_comparison_metric_diameter_and_global_Hessian_cones.py).
- [Joint continuation with complete physical trial coverage](../scripts/r940_continue_the_actual_joint_world_with_complete_physical_trial_coverage.py).

The first successor will use these sources only with the original diameter job's single returned pair, its own D/r and every saved historical witness. A finite trust value is chosen for the increment, leaving the same full XYZ, material-map and global radial-tensor variables. An independent grid and the actual native receipt must be recorded before describing any resulting improvement. This implementation note is not a new accepted world, a continuous Gram certificate, a reach proof or completion.

The unique successor configuration is now submitted: [actual configuration](../computations/20261209-continue-the-actual-D-pair-with-complete-physical-coverage-and-global-Hessian-trust.json), raw derivative trust T=1, 48 Cartesian activity bins, at most seven new proposals and 3000 scientific seconds. It waits for **48197626254 attempt 1** and checks that run's exact trigger, pair manifest, returned D/r, source receipt and all preserved input hashes. Its new independent grid is 701×1429 with offset .371. Until the original parent completes, this successor performs no physical continuation.
