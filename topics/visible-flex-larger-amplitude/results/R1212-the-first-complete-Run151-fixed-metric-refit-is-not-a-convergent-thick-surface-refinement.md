# R1212. The first complete Run151 fixed-metric refit is not a convergent thick-surface refinement

2026-11-30 UTC. These are actual finite results from the original Run151, not a new experiment or a reduced budget. The full unreturned suffix remains running. The first completed cap-and-rim refit accepts all six proposed steps, but its independently evaluated metric error increases from about 0.0111 to 0.0150. The returned curvature and signed-pair witnesses also fail the required tenth-diameter tube. Acceptance of a restoration direction is therefore not evidence of convergence to the requested fixed metric or feasibility of the whole surface.

## 1. Original experiment and complete observation identities

Run `46468074047/1` uses source commit `2daf5e9683da298ee0b1f499b6f2e0bd8f9187bf`. Its actual cap-and-rim, joint-cartesian and signed-sheets child PIDs are respectively 2751, 2767 and 2772. The complete original source, frozen parameters, all physical rows, candidate trials, and original three-family schedule remain in `computations/run151-r1165-geometry-bundle-request.json` and its complete-delivery companion. Nothing here retargets g, changes geometry, replaces a candidate, reduces a solver budget, or terminates a run.

The complete original small observation snapshots read for this conclusion are:

| Original note in notes/ | Observation UTC | Whole bytes | Git blob |
| --- | --- | ---: | --- |
| run151-r1165-geometry-bundle-cap-and-rim-46468074047-1.json | 18:19:39 | 73532 | 09faf74f01cc1f53917b499275b06b097089809d |
| run151-r1165-geometry-bundle-joint-cartesian-46468074047-1.json | 18:16:19 | 73023 | 89397b1a0c24b811a81a02d4a9b13512f42901cb |
| run151-r1165-geometry-bundle-signed-sheets-46468074047-1.json | 18:12:53 | 54672 | f4104b1e446c5e4650e811647c0959132c0c9817 |

Those are full original observation objects. Raw scientific reports, field archives and meshes remain in the original runner with their whole identities. They were not downloaded whole or split into readable pieces to evade the read limit. The current notes may advance; the immutable blobs above identify exactly the evidence used here. Each family's own original g remains fixed; values are not substituted between families.

At these snapshots cap-and-rim has returned all six training stages, frozen level 00 and refit 00; joint-cartesian has returned all six training stages and frozen level 00, while refit 00 is still in progress; signed-sheets has returned five training stages, with its sixth still in progress. These observations are neither a terminal return nor the entire requested refinement schedule.

## 2. Completed training and the first frozen remeasurement

The table reports maxima over each complete returned doubled spatial evaluation and its reported times. The principal-curvature and ordered-pair columns are inverse-length quantities in the original physical coordinates. The metric column is the reported relative Gram operator error.

| Family and completed return | Accepted / iterations | Metric error | Principal absolute maximum | Ordered-pair inverse |
| --- | ---: | ---: | ---: | ---: |
| cap-and-rim training stage 05 | 10 / 10 | 0.011075898102247288 | 1.0803339376630752 | 1.0751734818738965 |
| cap-and-rim frozen level 00 | no fit | 0.011066803004126971 | 1.079981669099123 | 1.0751734818738965 |
| cap-and-rim fixed-metric refit 00 | 6 / 6 | 0.015002026973895178 | 1.0884577102152504 | 1.0839690212764188 |
| joint-cartesian training stage 05 | 10 / 10 | 0.01230202308215594 | 1.0977562460706103 | 1.0973955498567913 |
| joint-cartesian frozen level 00 | no fit | 0.012319090468747455 | 1.0966910047587073 | 1.093548873997876 |

For cap stage 05 the metric maximum occurs at phase 1, outgoing chart `(a,u)=(1.235,2.6310838473814515)`, doubled vertex 14768. The curvature maximum occurs at phase 0.96875, lower-cap chart `(1.2416152247403505,-0.09771723740649756)`, vertex 6591. The largest ordered-pair value occurs at phase 1 between lower-cap labels `(1.2519620182798534,-0.09853154771821838)` and `(1.3550100400100678,-0.1066416029132866)`, vertices 2708 and 2812.

For joint stage 05 the curvature maximum occurs at phase 0.953125, lower-cap label `(-1.2916269799510054,-0.20457361632761084)`, doubled vertex 6701. Its largest ordered-pair value is at that same phase, between lower-cap labels `(-1.2403719410640608,-0.1964556156796898)` and `(-1.3424659925369113,-0.21262572488268164)`, vertices 2671 and 2775.

The doubled sampled initial diameter is 9.86725183834482, so even this sampled diameter requires radius at least 0.9867251838344822; the separately declared design radius is 0.99. The reported curvature values exceed the reciprocal of the weaker sampled requirement. These are finite floating-point obstruction witnesses for the returned candidates, not interval-certified estimates of the exact continuous extrema. The exact geometry definition nevertheless makes clear why the failure matters: for a smooth surface a radius-r normal tube requires every absolute principal curvature to be at most 1/r. Passing other finite checks cannot override a failed curvature value.

At phase 1, cap stage 05 has held ratio 0.20064129655027654, grip ratio 0.20309545482687902, zero reported grip motion, whole-initial-PL marked distance 1.9797782022336046, and quotient lower bound 0.025509879749075183. Joint stage 05 has held ratio 0.20064949416110742 with the same reported grip ratio. Both doubled mesh records report zero face-orientation errors. These finite successes neither prove all-time embedding nor pay the failed fixed metric or tube.

## 3. What the accepted restoration directions actually achieved

Cap training stage 05 accepts six original Gauss–Newton directions followed by four bundle directions with declared multiplier 1. In its last iteration the evaluated training geometry violation decreases from 0.00415855247668917 to 0.003787127434514037, while `finite_geometry_feasible` remains false. Its last signed-ball shortfall is 0.0007654256291117489. The reported training metric error is 0.011070070455665269, whereas the completed doubled measurement is slightly larger.

Joint stage 05 accepts five original Gauss–Newton directions followed by five multiplier-1 bundle directions. Its last training geometry violation decreases from 0.012010549999524 to 0.009664119420461192, also with `finite_geometry_feasible=false`; the signed-ball shortfall is 0.0009588390429597915.

All ten linear solves in each of those two completed stages use 192 LSMR iterations and report stop code 7. The last augmented normal residuals are 1.6651481858318102e-5 for cap and the complete original linear history for joint is retained in its cited note. Thus these are budget-ended linear solves, not returns at the original linear tolerance.

The last complete cap bundle reports full-model gap 6.508174218555068e-8, 49 bundle members, 50 oracle calls and 85674 dual iterations; joint reports gap 6.313203154435093e-7. Both explicitly report `bundle_converged=false`. A small reported finite affine-model gap does not certify the nonlinear whole-surface metric, and it is not a claim that the bundle's own convergence criterion fired.

## 4. The actual first full refit worsens the fixed-metric error

Cap refit 00 uses its actual frozen g and original refit parameters. It completes six accepted iterations: two original Gauss–Newton directions and four multiplier-1 bundle directions. All six LSMR solves again exhaust 192 iterations with stop code 7. The final training objective is 0.0001948814639292534, training metric peak 0.014959792385488646, training principal maximum 1.0181661305040168, and training ordered-pair inverse 1.066776008672081. Its last accepted restoration reduces the currently evaluated geometry violation from 0.008683942289508417 to 0.007984469198976551, but feasibility remains false and the signed-ball shortfall remains 0.0008804238100602602.

The last bundle gap is 4.112610721765386e-8, with 49 members, 50 oracle calls and 88518 dual iterations, again not converged. The unchanged full finite evaluation includes 388180 curvature material/phase points and 776360 signed-ball rows in that bundle.

The completed independent doubled remeasurement gives metric error 0.015002026973895178 at phase 1, returning-chart label `(1.2214285714285715,2.5703939893007397)`, vertex 66669. Its principal maximum is 1.0884577102152504 at phase 1 and lower-cap label `(1.252633613931377,-0.0895901242343701)`, doubled vertex 7583. The ordered-pair inverse reaches 1.0839690212764188. Its finite held and grip ratios remain above 0.2, but its metric error is over fifteen thousand times the required 1e-6.

The original six coordinate-jet differences against the original fitted field are
`[0.018404244603670808,5.524164285671864,0.02816757870166649,18532.707343254042,19.787626616957496,0.25989319503817915]`
over 17 phases. These are the source's coordinate-jet norms, not an invariant curvature certificate. They certainly do not supply a small C2 difference or refinement convergence. The same values against the preceding refit are expected here because this is the first refit. No time or spatial uniform convergence is inferred.

## 5. Whole raw identities and remaining work

| Original runner report | Bytes | SHA-256 |
| --- | ---: | --- |
| cap stage-05-return.json | 2057573 | b323e54664f49588721447f2974a95f5efb3d894b1ee9eb878afeaf21d746ce5 |
| cap frozen-level-00-return.json | 533906 | 99ae5dfdc34aa8cfec1ee72d8079b0ed1fb48fbf531ceedcbf4d011f73b86d23 |
| cap fixed-metric-refit-00-return.json | 561509 | 75d500a4a9a873d142c84623b9b6c3e70edb1c7292b16df4fea75ffed1b482b1 |
| joint stage-05-return.json | 2051475 | 24061addbe3b2b16a8353aff10365198863a3753117acc5371779f233908ee8f |
| joint frozen-level-00-return.json | 531987 | 17057a06dfeec48eb1dfaabd74915b0b364a78e5433d5d79cedb06deda14e848 |

Cap stage 05 has coefficient word SHA-256 `66f8dea4f32f0b6331db014f327b0e9851987a28bdaec6a1b292b7f310c5de00`; its complete 45150-byte field archive has SHA-256 `eba3a7f469aa06d492b624c3dd61c0884e231f943f107822a46796bbb3779ada`. Cap refit 00 has word SHA-256 `32c509aee32742912d11674b34823594f3e5a924e3ea11d69ee61ad01d747031` and 45150-byte archive SHA-256 `1e97a2013a3e34db935385dad87cade99c668a4a94d7188870022719b81a7fe7`.

The actual snapshot leaves the rest of every original frozen/refit schedule unreturned. No future result is inferred from these prefixes, and neither an impossibility theorem for the original g nor a failure of all possible solvers is claimed. The new R1193 fixed-g experiments 152 and 153 have different whole inputs and cannot inherit success or failure from 151. Their own original schedules continue, as do 148 and 150. The research task remains open: the fixed metric, true all-time tenth-diameter tube, genuine refinement and final whole meshes must still be obtained together.
