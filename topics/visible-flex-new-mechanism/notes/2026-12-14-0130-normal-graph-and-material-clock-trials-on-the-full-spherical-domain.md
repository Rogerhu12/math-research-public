# Scalar normal displacement and material coordinates on the 142-piece spherical input

**Numerical evidence only.** Use the [unscaled closed motion](../results/R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md). Its original middle supplies the unchanged metric $g$. The new physical positions are $Y=F+H$ and the material comparison is $G(Y)$ against $\Psi^*g$. This is the reverse change of labels, giving the intended final map $Y\circ\Psi^{-1}$. The tests use the full upper octant with mirror continuations. The evaluation is sampled. The current trials do not establish uniform bounds.

## Joint sparse fits with a polar coordinate change

[Script](https://github.com/Rogerhu12/math-research-public/blob/bb0afc501353b5de828914153c03f5e7e398fade/topics/visible-flex-new-mechanism/scripts/r940_a_scalar_normal_displacement_and_a_material_clock_on_the_142_pieces.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/bb0afc501353b5de828914153c03f5e7e398fade/topics/visible-flex-new-mechanism/computations/20261214-normal-displacement-on-the-original-142-pieces.json) in [run 49191441899](https://github.com/Rogerhu12/math-research-public/actions/runs/49191441899), artifact 16708990238 SHA-256 b9ada26ae40b4320bca76cf0a1616b99a7846918bb55f24283fe9ed28640b992. The summary normal.json has SHA-256 7a79770b42f1b90ab6756bfde6a5ecaafa5c70fc6b1bf9b065cf280c2d8aabfc. The workflow checks out the original motion reader and shape parameters at 5a3e01d67b6b721dc58cb136a7a8f2decede9e8a. The same archived physical controls are restored by the checksums in that workflow.

Each physical B-spline coefficient has one free signed displacement along the initial normal of that pose sampled at a nearby grid site. Its Cartesian components are reflected before synthesis, keeping $C^2$ splines even where the actual normal is only $C^{1,1}$. Add three separate polar height controls. The independent material fields in meridian coordinate $s$ and angle $\theta$ include both the isotropic and traceless diagonal linear changes in Cartesian polar coordinates. Use the additive coordinate displacement at the waist and the corresponding Cartesian displacement near the pole with the transition in the script. The shifted metric uses bicubic Hermite interpolation of the actual middle with first derivatives from its two-jet and cross derivatives from finite differences.

Solve jointly by weighted normal equations for the three Gram entries, with a linearized focal penalty including the eigenvalue denominator and the change of normal. The material matrix is taken at zero shift and the physical one is updated at each trial. Use the original radial knots and 48 or 96 angular intervals. The fitting sites use three radial offsets and 192 angular intervals. The checks below use six offsets and 384 angular intervals. The piece index is zero-based in the first half and the clock is local. The table gives the last of five steps for the 96-interval fields. Peak and RMS refer to the spectral error in ppm, the displacement is in millionths of the original physical length unit, and focus is the largest absolute principal curvature times $.2986651$.

| piece | local clock | original peak | revised peak | original RMS | revised RMS | displacement | focus |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 95.439 | 226.335 | 76.800 | 41.784 | 470.706 | 1.241145 |
| 15 | 0.5 | 72.588 | 100.097 | 42.333 | 18.314 | 303.446 | 1.397684 |
| 41 | 0 | 96.962 | 141.568 | 52.456 | 28.568 | 307.769 | 4.346762 |
| 43 | 0.5 | 82.818 | 123.096 | 51.702 | 25.519 | 305.235 | 1.530161 |
| 51 | 0.5 | 58.120 | 57.534 | 22.303 | 10.994 | 177.540 | 1.012780 |
| 58 | 0.5 | 52.932 | 75.117 | 28.882 | 15.547 | 261.141 | 1.280478 |
| 63 | 0.5 | 45.535 | 75.754 | 27.269 | 12.925 | 211.036 | 1.030874 |
| 69 | 0.5 | 35.778 | 29.684 | 24.099 | 6.322 | 152.385 | 1.000636 |

All eight RMS values improve. At piece 69 the sampled peak improves too. The [geometric correction window](../results/R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md) requires displacement at most 107 in these units and focus at most one. Each listed trial fails both sufficient tests. In fact each also has a sampled local curvature violation. At piece 41 the largest curvature occurs near $s=.0198$, $\theta=0$. In the next trial the spectral, displacement and focal windows are imposed as separate constraints, with the [Jacobi clock](../results/R940-a-local-quadratic-metric-test-and-a-Jacobi-clock-on-the-original-142-piece-motion.md) evaluated directly at the old sites.
