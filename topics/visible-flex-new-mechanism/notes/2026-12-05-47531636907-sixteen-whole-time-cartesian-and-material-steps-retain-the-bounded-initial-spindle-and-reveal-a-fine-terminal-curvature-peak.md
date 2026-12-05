# Sixteen whole-time physical and material updates on the reduced-lift spindle

We kept the true bounded initial body of `47527370240` and the reduced upper-cap lift $0.14685992698940398$ from [the endpoint tangent-plane test](2026-12-05-47530794564-both-actual-tangent-planes-reduce-the-admissible-polar-lift-of-the-single-continuous-spindle.md). Three nonzero time anchors control an actual Cartesian displacement and a separate forward two-dimensional material registration. The anchors occur at physical times $.25,.625,1$. The zero-time controls vanish and the positive quintic time interpolation gives one spatial map and one material registration for every time in $[0,1]$. Each physical support is contained strictly between the two hard open collars. The original two hard metrics, the displaced poles and the material waist markings are therefore retained.

The optimizer accepted all 16 newly computed directions. Twelve were accepted with amplitude .014 and four with amplitude .003. During the 100 attempted amplitudes, 35 crossed the global derivative check, 49 worsened curvature beyond the allowed amount, 23 worsened the finite ordered-ball comparison and 34 failed the objective decrease. Some failed amplitudes triggered several checks. The normalized objective decreased from 2.346463241 to 2.155471575. The finite-difference errors for a selected physical and material Gram derivative, a signed principal curvature derivative, and the full area gradient were $4.74\,10^{-11}$, $1.67\,10^{-12}$ and $1.52\,10^{-10}$ respectively.

| Physical time | Complete fine material Gram error | Fine curvature peak | Relative fine annulus area error |
|---:|---:|---:|---:|
| .125 | .077157 | 2.805983 | .000588 |
| .25 | .406417 | 2.816216 | .007139 |
| .375 | 1.261860 | 2.805379 | .020875 |
| .5 | 2.292580 | 2.805632 | .038262 |
| .625 | 2.773248 | 2.805821 | .056826 |
| .75 | 2.732559 | 2.805501 | .071153 |
| .875 | 2.729481 | 2.832279 | .077825 |
| 1 | 2.730936 | 2.871815 | .078918 |

The eight-time Gram peaks were 2.774755 and 2.773248 on the two complete material layouts. The late focal discrepancy appeared on the finer layout; the coarser final curvature was 2.805162. The largest sampled physical displacement relative to the uncorrected moving surface was .0089934. For test radius .357 the coarser terminal layout returned a positive ordered-ball depth $3.154\,10^{-7}$. Both ordered depths were negative on the eight selected fine layouts. These measurements do not provide the required complete normal tube or a common metric at the requested tolerance.

The three ambient derivative bounds were .290930, .271318 and .214544, and the three normalized material derivative bounds were .068052, .067710 and .054181. Time interpolation preserves their strict global invertibility bounds. The complete material Hessian at forwarded labels was recovered by subtracting the second derivative of the coordinate map contracted with the common tangent frame, followed by multiplication by the inverse material Jacobian on both slots. Both Cartesian two-jets, the moved one and the actual initial one, are saved at each corresponding point on both layouts.

Run `47531636907`, job `145709916167`, completed the scientific step in 1519.737 s. Trigger `f7da4af9739998b9dd596cb42018dadec8f0b415`, source `86ec8810721948efdd6438240588f2f7c67d96ee`, physical/material core `6a999a303911d0f7c22d897540dd3759c73d9394`, configuration `5b395fa9af0b3a94a12569f44318ee79c11648e7`. Artifact `15939055459`, 42,952,024 bytes, SHA-256 `937712f1b57690fbc8d6edaebf33bb9e6e3125e517af7bec4ae7fbd9f8405418`. The complete three-anchor physical and material array file `complete-common-time-physical-and-material-controls.npz` is 7,096 bytes, SHA-256 `2361f5469f87bcd1db99e325b06264c44262c8ac970656a0ea73d83541f8c6ff`. Its complete common-coordinate evaluator is `r939_restore_both_whole_time_spindle_corrections_in_their_true_common_material_coordinates_against_the_same_bounded_initial_metric.py`, blob `1fb746fa66130b47acae23e3293aa232572026ca`, stage `joint`. The [separately fitted horizontal motion](2026-12-05-47533265578-eighteen-real-horizontal-section-steps-reduce-both-boundary-energy-and-area-errors-and-expose-a-middle-curvature-peak.md) uses the same initial induced metric and has its own shape controls.
