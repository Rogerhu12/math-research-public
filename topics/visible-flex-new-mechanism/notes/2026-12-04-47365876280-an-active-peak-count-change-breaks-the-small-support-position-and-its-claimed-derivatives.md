# A local audit finds a persistent position jump in the active-peak small support

[Run 47365876280](https://github.com/Rogerhu12/math-research-public/actions/runs/47365876280), job 145155378498, evaluated only a new local neighborhood of the failed physical plane foot. It retained all 49 sampled positions and their six analytic jets. The previous complete layouts, collar chunks, clocks, optimizations and normal-ball programs were not reevaluated.

At raw coordinate (a,phi)=(.021765070102039725,4.512292796750347), the purported original support has first-derivative norms 6.33187469 and 2.07495019. Central position differences do not converge to those derivatives:

| Step in raw coordinates | Largest position difference from the center | Radial first-derivative error | Angular first-derivative error |
|---:|---:|---:|---:|
| 3e-5 | .000710391218 | 8.95441 | 8.23506 |
| 3e-6 | .000558059590 | 89.9451 | 89.6245 |
| 3e-7 | .000541729808 | 899.790 | 899.534 |
| 3e-8 | .000540079535 | 8998.229 | 8997.980 |
| 3e-9 | .000539914324 | .00002269 | 89982.376 |

The physical spherical-band coordinate lies between .0094943 and .0144166, entirely below the .04 control support. All 49 points therefore have zero radius correction. The actual and original position and derivative diagnostics coincide to rounding. Changing the radius-control coefficients cannot repair this local defect while retaining that frozen collar.

## Why changing the detected candidate count changes the actual definition

The lower contracted curve has two almost adjacent coarse candidates at the central point, indices 11984 and 11982. Their maximized stations are 4.595918481962311 and 4.595156073299529. Their refined support values are .2033527892585146 and .20335279010177834; both second derivatives are strictly negative on this finite read. Neighboring points have only one coarse local maximum, or exchange the order of these two. The upper curve has one candidate in this neighborhood.

The stored kernel selects the two largest detected local maxima. If only one is detected it uses that branch alone. When two are close it uses the compact smooth maximum with half-width .004. This formula has Gamma(0)=.000546875 and maps coincident center vectors C to C+Gamma(0)n. Consequently deleting a near-duplicate detected candidate changes the position formula by a nonzero normal contribution. Fixed-branch analytic jets do not include a change of the discrete candidate list. A smooth local maximum of the true continuous center curve was not established by the coarse candidate rule.

The finite difference table is numerical evidence of this failure on the present definition. It is not an interval isolation of its precise switching locus. It is sufficient to reject this evaluator as the claimed C2 continuation and to stop the failed physical-foot recovery. The old sampled curvature and signed-ball readings remain numerical facts at their stored sites; they do not certify a continuous surface between them. The same caveat applies to descendants using this unchanged support evaluator, including the radius fields, angular-velocity operators and two physical-collar material grids. Independent hard donors and proofs not using this branch selection are unaffected.

## Height statistics from the retained material grids

No fresh old-world geometry was evaluated. The saved first layout contains 24 nonpositive height derivatives Z_s, with minimum -46.1205496. The second has 42, with minimum -44.7371771. Their maxima are 268.4705482 and 278.1663460. A positive height clock at fixed old material angle is therefore not justified by those saved arrays. The existing exact circle-action and positive area-coordinate results R930 and R933 remain available for a genuinely smooth new spatial input.

The fixed-center analytic entropy support in the [473295 record](2026-12-04-47329575513-the-direct-analytic-convex-world-controls-curvature-but-misses-the-hard-joins-and-material-metric.md) has a fixed candidate set and a positive support-radius identity. That identity and its six-jet implementation are already paid; they are being reused with new narrow temperatures, the current .255 radius, the two original contracted rims and the true physical donor-return charts. The old .26/.002/.0002 bodies and their failed hard joins will not be rerun. A new geometric definition must pay its own hard-collar and common-metric conditions.

## Complete receipt

Trigger 36cbd044b840fb4bf2e04c90536f391696539d0f; entry 61403897d057a6919b3aa9e538330f1fcfd9c2ab; source SHA-256 0bdd49361d86b1df2dbf916f45c639891b7bd92ce1bc89df8ed6bd99e073393c; config SHA-256 2155d1985ea323860fd746cc93100f4e2078bddd4dd25963f256b297db3cf0fe. Summary 8457 bytes, SHA-256 661e69116bee2e41979ef55fbf944279c2546a1c01ae915c97f173e1a6383120. Science .188918292 seconds, outer .670422365 seconds.

Artifact 15857540170 contains 22850 bytes, SHA-256 7650769832f1f09ad2b28f48b72b048a0732cf35d3be12f4985b5f2f5533ad1f. It preserves:

| Member | Bytes | SHA-256 |
|---|---:|---|
| local-small-support-position-and-six-jets.npz | 13986 | 8948c8ea0f081e0b609a9f22fdcdc8dcb9f7fa567c5f08e936b5490f4f46edde |
| local-support-peaks-0.json | 15671 | ebc0aa94f59c2caa1969e108c854499e43f31dd2792de5241bac442db96ad508 |
| local-support-peaks-1.json | 12593 | 60ae61356e5b5e40825913765db493c0cec74b0a6fb856e575ffa74978013c0c |
