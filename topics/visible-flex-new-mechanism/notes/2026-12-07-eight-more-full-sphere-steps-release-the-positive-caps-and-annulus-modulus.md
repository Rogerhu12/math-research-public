# Eight further full-sphere steps release the true cap shape and annulus modulus

Native run [47897502656](https://github.com/Rogerhu12/math-research-public/actions/runs/47897502656), job 146903930116, completed in 3771.336416662 seconds. Its only physical parent was the saved eighth joint state of run 47879359037, together with the original registered positive-cap material cache. The preceding eight joint steps, ten physical steps, harmonic charts, and completed cap/modulus audits were restored, not solved again.

The new source is `0c1885fb5adcc3f28ff38454426f8e4837613d2b`, blob `fc8ee1a100020c4e17a622091f67e079017968fa`, with trigger `b0f249bea685fdde30ab8e2c82a3012fb49f14c0`. The configuration and host are [the pinned construction input](../computations/20261207-complete-joint-sphere-with-four-true-cap-parameters-and-a-free-hard-annulus-modulus.json) and `.github/workflows/actual-joint-sphere-free-modulus-and-caps.yml`.

## What the complete field establishes numerically

All 540,930 original material stations and both complete meshes with 1,081,856 faces were retained. The 511 variables were 243 true physical coefficients, 243 true sphere-coordinate coefficients, nineteen internal radial controls, the true annulus modulus, four nonlinear isometric positive-cap controls, and the initial-diameter epigraph. Both derivative paths of the modulus were included.

There were eight accepted complete nonlinear steps and 33 same-base conic solves. The maximum absolute generalized log eigenvalue fell from **0.5111991316098715 to 0.26229378837740236**. The maximum relative Gram error fell from **0.6672892960110348 to 0.2999083843112804**, with final relative eigenvalues in **[0.7703632999641782, 1.2999083843112804]**. The log-Gram RMS changed from 0.2219985981038037 to 0.1750720759609205.

| New step | Accepted factor | Full maximum absolute log eigenvalue | Full relative Gram error | Actual modulus | Same-base cones |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.342798023 | 0.430076118419 | 0.537374541614 | 12.2509645184 | 5 |
| 2 | 0.453507391 | 0.355447149875 | 0.426818513381 | 12.5888954708 | 5 |
| 3 | 0.481896932 | 0.309090457868 | 0.362185585335 | 12.9582017728 | 5 |
| 4 | 0.485742832 | 0.283092754193 | 0.327228262094 | 13.3414202262 | 5 |
| 5 | 0.500000000 | 0.268279268620 | 0.307712292032 | 13.3216491490 | 5 |
| 6 | 0.250000000 | 0.263987630134 | 0.302112089249 | 13.1233158765 | 4 |
| 7 | 0.0625000000 | 0.263093066644 | 0.300947788163 | 13.0741956023 | 3 |
| 8 | 0.0586274427 | 0.262293788377 | 0.299908384311 | 13.0282860735 | 1 |

The final diameter variable is 9.387557299830995 and its working radius is 0.9397557299830995. The full finite geometry check has zero inequality violation, maximum absolute curvature 1.0640774720508643, minimum focal-pencil eigenvalue 0.000028969225720743325, minimum capsule support 0.08268245031105122, point diameter 9.38717023850821, and inward-ball diameter bound 9.387210732082396. Both physical and coordinate meshes have zero reversed faces. The sphere-map degree is one, the minimum relative differential area is 0.5098085494560597, and the minimum normalizer is 0.9853433365273115. The radial hard metric error is 7.55e-15 and the hard residual after subtracting the actual isometric cap change is 3.54e-15. The negative shoulders and original weak circular seat were unchanged.

The four final cap parameters are [0.7850152239499779, 0.011181016106404056, -0.0018150749582670886, -0.00040834858399545307]. The actual cap displacement is 0.022929334527791785. The modulus is 13.02828607349305, with logarithmic increment 0.07996924359112842 from the restored modulus 12.026993741291347.

## The observed new bottleneck

The last four steps repeatedly rejected larger cap changes because the independent Darboux residual exceeded the unchanged 1e-10 tolerance. The final accepted cap residual is 9.987966877178511e-11. For example the final full trial gave residual 1.818910091121173e-8, and its first three halvings still failed. Only factor 0.058627442702418195 passed. These rejected trials had negative height Hessian and small squared gradient; the recorded accuracy failure does not establish loss of the underlying elliptic cap.

This identifies a concrete discretization gate to refine in the continuation. Raising the cap solve order changes the numerical representation of that local nonlinear boundary problem; its original residual threshold is retained. It is not evidence that this finite 511-variable family has reached an optimum.

All 33 cone statuses were AlmostSolved. Their maximum independently checked original unscaled constraint violation was 3.1437543124290812e-9, and their maximum full-column Jacobian difference was 8.372275095425152e-12. The starting global chain adjoint error was 5.64e-14. Its centered differences were 5.27e-7 at step 2e-5, 2.93e-6 at 5e-6, and 3.98e-5 at 1e-6; the worsening small-step subtraction is retained in the receipt and is not presented as asymptotic convergence. Every accepted trial was checked on the entire original station bank.

## Retained parent and exact scope

The archive is artifact **16099297713**, **235616405 bytes**, SHA-256 **40be6258621bdad9d35f7b70299235ba1eca4555dc3dbd2cbb69c8a735c34b3a**. It includes `complete-actual-joint-sphere-with-four-isometric-caps-and-free-hard-annulus-modulus.npz`, `latest-actual-smooth-coordinate-joint-coefficients.npz`, all raw directions and bases, exchanged stations, failed and accepted trials, and each accepted coefficient checkpoint.

This final state, with **sixteen accumulated joint steps**, is the parent for the next whole-sphere construction. The independently changed original-carrier waist audit is a parameter test and must not replace it.

The fixed common metric has not been selected or frozen. The error is far above 1e-6. The changed continuous normal tube, global coordinate diffeomorphism, actual moving-panel transfer, and frozen-parameter refinement remain unproved. The finite geometry margins above are not a continuum reach certificate. No completion is asserted.
