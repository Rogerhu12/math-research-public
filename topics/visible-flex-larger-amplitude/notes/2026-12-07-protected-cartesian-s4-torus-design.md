# Closed S4 torus: protected Cartesian design
2026-12-07, Astra-larger-6b811939-20261207.

This is a new numerical input search for the still open whole-surface problem. Every trial is a smooth, exactly doubly periodic Cartesian parametrization. The computations reported here are not a certificate of isometry, global embedding, reach or convergence.

## Source and actual degrees of freedom

The three source files are `computations/larger_torus_intrinsic_circle.py`, `larger_torus_s4_circle.py` and `larger_torus_s4_protected.py`. The first supplies the Cartesian derivatives and independent relative Gram diagnostic; the second supplies the closed S4 ansatz and geometric starting surfaces; the third supplies the actual shape-operator, area, offset and material-witness penalties with their analytic Jacobian.

Write horizontal position as exp(iq)(R+iI). R has cos(2jq), I has sin(2jq); their meridional factors are even for even j and odd for odd j. The vertical field has the opposite meridional parity and cos(2jq). The resulting identity is X(−s,q+π/2)=A X(s,q), where A is a quarter rotation followed by reflection in the horizontal plane. Both material periods and all seam jets are identities for every coefficient vector. The fields themselves, including noncircular sections, are varied. The q means of E,F,G are allowed to vary during this design stage. Increasing the order and selecting a different mean metric is therefore **not** fixed-g refinement.

The initial geometric tube has center C(q)=(cos q,sin q,H cos 2q), meridional radius a and Bishop angle
θ(q)=½ asin[2H cos(2q)/sqrt(1+4H²)].
A common spine-arclength clock is used before projection. It supplies a substantial starting material witness and thick geometry. R1363 rules out keeping a circular tube throughout an exact common-metric family; the search accordingly varies all permitted Cartesian modes.

The objective removes the q mean of all three *actual Cartesian* Gram entries on a dealiased grid. Geometry penalties use Cg±II, area, a centered ball, and signed offsets, not curvature of an unrelated reference model. Both four-label alternatives are constrained; their minimum supplies a lower bound valid against reflections. A soft penalty is not an enforced constraint. An independent denser check is always reported.

## Actual native observations

A low-grid ordinary-torus pilot reduced its own collocation Gram error to 2.85e−4 but had independent error 1.6578 and curvature above one million. It was rejected for aliasing and degeneration.

A dealiased, unprotected S4 pilot reduced its grid error to .0247, but its finer error was .239, curvature about 757 and centered diameter about 3.93. It was also rejected.

The protected Bishop trial at a=H=.30, meridional order 5, angular index count 5, over=2, geometry weight 30, regularization .003 and 300 evaluations gave:

| Quantity | Actual independent sampled value |
|---|---:|
| Relative Gram error | .2320170 |
| Maximum absolute principal curvature | 3.66210256 |
| Twice maximum distance from fixed origin | 2.70920518 |
| Product of those last two diagnostics | 9.921387 |
| Four-orbit material lower witness | .59907458 |
| Witness / centered diameter | .22112558 |

The solve ended at its evaluation budget with optimality about 24.47 and nonzero geometry penalty .09247. It was not stationary, and the intended curvature bound 3.6 was missed between collocation points. The offset-ray checks were only samples. The apparent geometric margins are useful design input, while the metric error remains about 23%, far from the task.

The subsequent native 6-by-7 warm start was killed by the shared execution environment with exit 137 before its first checkpoint. No higher-order result is claimed. The transient coefficients were lost in a host reset; the published workflow therefore regenerates the coarse state from the analytic input and then performs the higher-order solve.

## Cold public replay and next actual questions

`.github/workflows/visible-larger-6b811939-torus-design.yml` runs four independent (H,a,minimum witness) inputs:
(.30,.30,.60), (.30,.32,.60), (.29,.325,.56), (.28,.333,.56).
It pins the same NumPy 2.3.5 / SciPy 1.17.0 versions observed on the native runtime. Each job checks the analytic Jacobian by a central directional difference, runs the actual coarse solve, then transfers only shared coefficients into the higher order. All coefficients and derived logs remain runtime artifacts.

For example:

```bash
python computations/larger_torus_s4_protected.py --ns 5 --nq 5 --height .30 --minor .32 --mark-floor .60 --oversample 2 --max 300 --out /tmp/torus-coarse.npz
python computations/larger_torus_s4_protected.py --ns 6 --nq 7 --height .30 --minor .32 --mark-floor .60 --oversample 2 --geometry-weight 60 --load /tmp/torus-coarse.npz --max 400 --out /tmp/torus-fine.npz
```

No successful public-run identity is recorded before the completed log is read. If a viable common-metric design is found, its metric and all independent parameters must then be frozen and genuinely refined. A global normal-tube proof must control all signed offsets, not just the displayed samples. Pure material phase of one fixed torus has zero image displacement; an actual isometric image-changing modification or a different family is still required.


## Actual completed public design replay

Commit ff757de65c67648099ecad393609d4bc3ef2e94c triggered run **47710245315**. All four complete job logs were read. The original .30/.30 coarse solve reproduces the native diagnostics exactly. Every higher-order run completed successfully as a program, but none produced an isometric surface or a certified reach bound.

| (H,a,witness floor) | Job | Higher-order fine Gram | Sample C D | Mark / centered D | Artifact |
|---|---:|---:|---:|---:|---:|
| .30,.30,.60 | 146274007234 | 0.2431726638 | 9.974008907 | 0.2209127455 | 16013076570 |
| .30,.32,.60 | 146274007081 | 0.2389939291 | 10.08380989 | 0.2178969786 | 16012913344 |
| .29,.325,.56 | 146274007066 | 0.2101097012 | 10.19058477 | 0.2034163601 | 16012724776 |
| .28,.333,.56 | 146274006828 | 0.2050452230 | 10.05065277 | 0.2033735922 | 16013525414 |

All independent fine-grid metric errors remain about 20%–24%. Three sampled C D diagnostics exceed 10. Soft constraints remain violated and the optimizers hit their budgets, so even the fourth diagnostic below 10 is no reach certificate. The next constructive work uses different meridian inputs and a complete weighted-binormal boundary formulation; merely increasing the displayed spectral order does not establish a solution.

| Artifact | ZIP bytes | ZIP SHA256 |
|---:|---:|---|
| 16013525414 | 6560 | ce145fb45b07887c2770726be40e594f92672c18edb3c081fdc652bb548b358d |
| 16013076570 | 6530 | 1659f61614565d79fb0d0653a20a77e91737f4875b93569b65b3ef99d0c6f210 |
| 16012913344 | 6600 | 07699559a81ad0bac7c284dab54072ad8b7ae36f576509cb539fc29da4bdc61d |
| 16012724776 | 6606 | 948446f6e4db48b7b5fe9a4d91dcebd0add5ea3b8d6fb861b58185c2effe5342 |
