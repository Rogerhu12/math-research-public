# The two spherical distance fronts retain the end radius but miss the true height and area at excessive normal speed

The selected front has measured physical length 1.06921. Its vertical displacement exceeds the registered displacement by 0.15369 and its axial projected-area integral per turn exceeds the two-rim value by 0.08727. At the finer independent sampling the operator norm of its Gauss differential reaches 856.729, against the intended curvature bound 4. This clock and Gauss field do not supply the positive annulus. The measured failures concern this particular field on the movable clock. They leave the two genuine hard pieces available to other spatial constructions.

## Same pair of registered boundaries

The native left profile and complete cap are those of runs 47320465846 and 47321413886. The selected true polar disk has scale 0.568036293251147, cut angle 0.7289686567971111, parameter 0.99 and pole height 1.20. The original material data give the following three targets on the same pair of boundaries.

| Quantity | Value |
| --- | ---: |
| Lower and upper peripheral radii | 0.8193743055868251, 0.3783694009168971 |
| Upper minus lower vertical mean | 0.8092220796844267 |
| Lower minus upper projected area divided by a full turn | 0.15901838429888887 |

The program constructed two spherical distance fronts from the boundary normal curves. The 512 angular coefficients and 129 vertical slices gave a smallest original arrival increment 0.00344220. Monotonicity regularization changed the arrival by at most 0.000090982. The angular basis had fifteen independent functions. All selected Bernstein increments remain positive, with a minimum 1.53601e-9. The frozen end profiles and shell height here are finite representations of the registered hard data. Full spatial two-jet matching at both ends would require additional work.

## Physical trial history

One initial linear program imposed the terminal radius and minimized the remaining physical-height, length and coefficient-variation costs. Its two working fields gave heights above the target by 0.10012 and 0.10383. Their maximum normal speeds were 128152.11 and 122634.74. The physical speed dropped as low as 0.00005918 on the first working grid. An optimizer changed the clock and the entire normal field together. Every accepted state became the base of the following direction.

| Step | Selected amplitude | First and second working normal-speed maxima | Second working vertical error | Second working projected-area error |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 39987.385, 39986.353 | 0.1185443 | 0.1024466 |
| 2 | 1 | 18838.525, 18189.764 | 0.1298730 | 0.0987864 |
| 3 | 1 | 5110.081, 5578.276 | 0.1362214 | 0.0957269 |
| 4 | 0.7 | 2901.925, 3288.467 | 0.1393926 | 0.0932499 |
| 5 | 1 | 1100.625, 1271.159 | 0.1476978 | 0.0894142 |
| 6 | 1 | 586.833, 706.353 | 0.1516723 | 0.0867240 |

All six directions changed the actual base. Each was evaluated at amplitudes 1, 0.7, 0.38, 0.17 and 0.07. This accounts for six joint linear programs and thirty new physical evaluations after the one initialization. No prior core search, fifteen-front area program, Herglotz evaluation, shoulder PDE or complete spatial fit was repeated.

| Independent physical quantity | First layout | Second layout |
| --- | ---: | ---: |
| Maximum operator norm of the Gauss differential | 816.3312686452526 | 856.7287282059971 |
| Radial coordinate of that peak | 0.10018279569892473 | 0.10434751773049644 |
| World normal longitude of that peak, radians | 1.8396457334191785 | 4.980383173717316 |
| Excess height | 0.15347580833950536 | 0.1536938058311378 |
| Excess axial projected area per turn | 0.08721686646029042 | 0.08726534589652962 |
| Absolute end-radius residual | 1.8318679906315083e-15 | 1.7763568394002505e-15 |
| Physical length | 1.0689402467580698 | 1.0692111014520673 |
| Minimum meridian speed | 0.01181413566410839 | 0.0116293027539534 |
| Minimum longitude density | 0.181511509832871 | 0.1814844282860637 |
| Maximum target Gauss curvature | 7.783384299135268 | 8.070232762980364 |
| Maximum vertical period residual | 7.71084589843561e-9 | 6.413313234527575e-11 |

The maximum operator norm on the validation grids occurs close to the lower end. The independent results also place the total heights and areas well outside quadrature differences between these two layouts. This was a finite test of a continuous normal-field model. It produced neither a validated spatial annulus nor an obstruction for every possible clock.

## Recovery

Public Actions run [47327555089](https://github.com/Rogerhu12/math-research-public/actions/runs/47327555089/job/145022514297) completed successfully in attempt 1. The outer interval of 8073775838 ns includes the inner science interval of 7541112943 ns. The receipt marker is `JOINT_SPHERICAL_FRONT_RECEIPT`. Four new main commits in source, entry, configuration and workflow order are `e28abd688d90d7b699a9d970c678b03437d7aa5c`, `97301b8bef4522724b788422db6fc310e9a82071`, `b56b97435cfc774e52e79f87145c183cbb19d0d7`, `18281a131dc9f41890ea8cbf3880b97d60abfa98`. Their blobs are `e250f97374e48d44fc9876c2e977926d24a1e0fd`, `111ada6c30ac027e0726fa384391700590065df2`, `47811d36711a35504099b57bf5f8d3db416c124b`, `e22075ffe9c8003cc055c487808c70d9ac7b9982`.

| Artifact or member | Bytes | SHA-256 |
| --- | ---: | --- |
| Action archive 15837377891 | 1173340 | `5c50e7634a070b76134f107a03187d90226ccb3d6853f0a44e7ffacf90763817` |
| summary.json | 45378 | `1ee31fd36ef9a8784423185272778e43de0f911c108d5fa413132195d976b75f` |
| selected-joint-spherical-front-and-physical-clock.npz | 142784 | `db94ff49d3e7445e1baf63a5347e7dc16fb0f02c887fb37baaef3a49d88c27cb` |
| joint-front-profile-0.npz | 14104 | `8d9e267c3328c8bf940d362cb8d712d5bfc01dd6688537397a46c2ea92f30b45` |
| joint-front-profile-1.npz | 18456 | `73cd775b5acbbe0ff3cb83b4f3ee507d5ac629a62f30835ebbb858d9be683b53` |

The archive also contains all six actual direction vectors, the initial state and each accepted parameter state. The source and configuration SHA-256 values in the independent wrapper are `69d440f27d1d91097d56eb0e317baafb2c566dfcfd72ae7b2b17ba87c2102391` and `b5d17e1c60b826d01b404ec006843610b0873800d7b68d3d57e096e274c838e4`. The previous fifteen-template result is recorded in [the read of run 47325028063](2026-12-04-47325028063-the-new-supported-cap-fits-both-rim-moments-only-after-releasing-the-angular-normal-speed-in-fifteen-foliations.md).
