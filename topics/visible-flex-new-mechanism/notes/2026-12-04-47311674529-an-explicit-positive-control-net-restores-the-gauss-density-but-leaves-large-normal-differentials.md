# An explicit positive Gauss density survives every angular control guard on the frozen smaller-core reference

The complete finite registered Gauss frame on the fixed `59903` metric now has an admissible initial density. The selected angular Bernstein lower estimate is 0.359996723849 and the maximum height modulus estimate at the 104 guarded conformal stations is 0.801406473435. The nonnegative radial spline basis extends the first estimate throughout the radial interval. Both are binary64 evaluations. The control formula also restores the two boundary height moments to within $6.30\times10^{-17}$ in two radial quadrature orders. The two independent material scans give normal differentials of 162.10 and 162.67. The legal reference height remains out of range for the resulting angular primitive. [Official run 47311674529, job 144968349894](https://github.com/Rogerhu12/math-research-public/actions/runs/47311674529/job/144968349894).

## Twelve new initial densities

A common interior angular control is obtained from one radial moment, after fixing each end value and its radial derivative. The two listed widths are fractions of the complete conformal interval. Three of the twelve constructions passed both chart guards. The selection minimizes the larger measured normal operator over its two world-longitude grids. The earlier unsuccessful 25 feasibility programs and earlier spherical maps supplied no new evaluations in this run.

| Index | Left width | Right width | Lower density | Guarded height modulus | Two normal maxima |
|---:|---:|---:|---:|---:|---|
| 0 | 0.003 | 0.008 | 0.359997 | 0.801406 | 171.726 / 172.458 |
| 1 | 0.015 | 0.08 | 0.359997 | 0.801406 | 158.111 / 158.175 |
| 2 | 0.04 | 0.15 | 0.332847 | 0.801406 | 319.103 / 303.712 |
| 3 | 0.08 | 0.2 | -0.612724 | 1.213730 | outside guard |
| 4 | 0.14 | 0.2 | -0.757633 | 1.418449 | outside guard |
| 5 | 0.2 | 0.2 | -0.072901 | 1.602384 | outside guard |
| 6 | 0.28 | 0.2 | 0.359997 | 1.687115 | outside guard |
| 7 | 0.38 | 0.16 | 0.359997 | 1.717305 | outside guard |
| 8 | 0.48 | 0.16 | 0.359997 | 1.727358 | outside guard |
| 9 | 0.55 | 0.12 | 0.359997 | 1.730549 | outside guard |
| 10 | 0.64 | 0.09 | 0.359997 | 1.732832 | outside guard |
| 11 | 0.73 | 0.08 | 0.359997 | 1.734118 | outside guard |

## Five distinct directions and 25 finite trials

The selected index was 1. Each exchange used 112 actual normal-operator rays. The sufficient matrix cone had a protected budget of 169.2475774815. The finite amplitudes are the chart step for the row multiplied by 1, 0.6, 0.28, 0.1 and 0.035. The five chart steps were 0.6762409423, 0.5386374357, 0.3962564274, 0.6523634710, 0.6941439901. Every direction has its own saved coefficients and a distinct active matrix. All trials retained the positive density and height guards. No trial met the physical improvement and matrix separation tolerance simultaneously, so the return stopped after this exchange.

| Direction | Active rows | Added rows | Actual two-grid worst normal, descending amplitude | Smallest matrix violation | Direction SHA-256 |
|---:|---:|---:|---|---:|---|
| 0 | 472 | 160 | 615.559, 369.923, 173.424, 146.968, 154.115 | 1.398942e+1 | `dd29a4ca3e16d73001c89e4a0be94baaa238fdcdabc262ebe1e90ea074e86d0e` |
| 1 | 632 | 138 | 462.087, 276.827, 133.447, 148.712, 154.740 | 1.221731e+1 | `25a3496ee577292a9eb35bba396b7ba33ae66056f818b035b2d076c7b01eef23` |
| 2 | 770 | 133 | 106.395, 116.227, 136.899, 150.251, 155.358 | 8.718082e-1 | `2a9e01fd590695d897f6e8f6cd36b093bf8a0c183672870bf9e2384f42ae471e` |
| 3 | 903 | 200 | 61.243, 92.731, 124.176, 145.196, 153.516 | 9.177351e-4 | `d382974c93b5e4be47f25e3b72ffadf1f1993260aaee7d20e83c256c252f6bab` |
| 4 | 1103 | 193 | 72.790, 98.189, 125.599, 145.334, 153.504 | 9.790583e-4 | `cb6bae07d5554912780f2c591e2913378da1afa3a40c4f7295be92475cff9809` |

The fourth direction at amplitude 0.6523634709613291 reached a true working-grid maximum of 61.24289617, with matrix violation 35.03603207. That unselected finite field can be reconstructed exactly from the saved direction and initial controls for an independent physical check. The sufficient cone rejected this step. Its working-grid improvement alone does not determine the physical maximum on the independently registered material grids.

## What the selected field gives in material coordinates

| Material array | Maximum curl | Curl RMS | Maximum normal differential | Angular period quadrature | Primitive relative Gram error |
|---|---:|---:|---:|---:|---:|
| 285 × 347 | 39.9401033 | 2.0504596 | 162.0994152 | 1.5938e-5 | 371.447076 |
| 285 × 512 | 39.9171271 | 2.0493906 | 162.6685844 | 1.3873e-13 | 370.613019 |

The preferred pole is `(1.974e−8, 5.815e−6, 1.76907819534)`. The original shoulder comparison gives maximum differences of 2.345e−5 in the Gauss direction, 0.002101 in its radial derivative and 0.014372 in its angular derivative. The corresponding right-core differences are below 8.57e−13, 8.21e−11 and 7.31e−10. The direct finite-area identity has discrepancy at most 2.40e−14 on the two layouts. These figures concern the reconstructed boundary functions and the auxiliary frame. A closed spatial immersion with the required metric and reach remains open.

On the first world-longitude grid the new concentration is at `(y,Θ,u)=(.02167627342,1.77973786513,2.04820871487)`, with density 1.30738745, height slope −6.75982796 and fixed-longitude material velocity −25.5162041. A separate stored row at `(.51382445585,4.91890554361)` has angular normal column `(1.07057710,−12.18799533)`. Its norm exceeds 12.18 in this evaluation. This last figure is a numerical obstruction to keeping this field as the actual normal when changing the radial speed alone under the complete tube-area angular bound. A strict exclusion would require an outward enclosure. [Earlier concentration and control-feasibility run](2026-12-04-47309496455-the-short-return-normal-spike-comes-from-radial-relabeling-and-angular-height-slope.md).

## Reproducibility

Trigger `8ec83d2db86d7cc933aef2b86c8ca26f0d2af4f0`, scientific entry blob `c53eca6ed949217e7508247a10e6d090217854e1`, analytic control source `8d12e0f5118b95d0d610905142ec57ac2fdab105`, configuration blob `36a42d8ede1437f68f58666ba2e84a95c6617ded`, workflow blob `5d6dfdd93f65104a1a3211012bb71bdd511e40f2`. The original registered frame is `1b13bcc41315943a4cec5289af61a6e53cb8af1fa70fd9e16fa12dc48c5f7eb7`. Load it with the selected 2,899-byte `selected-global-y-gauss-frame.npz` (`e35cca31fc1dc4cc8dc0f376a7519fccae67bb4d2767b6d4bd17b7f36884deef`) using `GlobalDensity.load`. The independent full material record `selected-global-y-gauss-frame-whole-field.npz` contains 21009000 bytes, SHA-256 `c053b937534f612a5ff8f06cba684555178bf3ae7115156c98bb37f689d2bf61`. The 36,705-byte summary has SHA-256 `253436594fd9bf2847f7fb4d0bdfbc559bf9e2e09335f8df978d5d32d9ee7033`. The 20,820,324-byte artifact 15828433955 has SHA-256 `2bc9cd705a551308b6868a43e55531359f94c2dc6c6cc6563ef018198ae14ed5`. The outer measured time was 14542669930 ns, including the contained scientific interval of 13899912899 ns. [Official artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47311674529/artifacts/15828433955).
