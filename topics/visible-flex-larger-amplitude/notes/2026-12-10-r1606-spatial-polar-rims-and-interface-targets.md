# R1606 boundary computations on the complete original polar disks

The [spatial interface theorem](../results/R1606-cartesian-boundary-positions-and-frames-of-four-moving-isometric-disks.md) uses the exact metric of R1600 and all of the original R1604 radius, gradient and normal bounds. The scripts below use the R1604 profile and directed Taylor evaluation. All source identities, input choices and original output hashes are given here. The numerical output files are retained as native Actions artifacts.

## Full spatial rim propagation

[Literal verifier](../scripts/r1606/physical_rims.py), 11,401 bytes, Git blob `cdefb99786f91cdb5e2584f8431b9f8c66e15133`. [Run 48576649085](https://github.com/Rogerhu12/math-research-public/actions/runs/48576649085). The integer input is $8X$. All four runs integrated 1,024 full quarter-rim angle cells and 128 closed parameter intervals, as well as the individual initial and terminal parameter. Output is `physical_rims.json`.

| $X$ | Job | Coordinate and tangent certificate | Output SHA-256 |
|---:|---:|---|---|
| 3 | 149258855749 | All nodes and angular cells, all amplitudes | `5d2d67c631856696943b3541b852454214201026d257edbf35dc2b2c399a27c5` |
| 3.25 | 149258855612 | All nodes and angular cells, all amplitudes | `7c960b3ab17d366b437aaf295587957631f88fad0776cfb85b9412a7b5188ca8` |
| 3.5 | 149258855856 | All nodes and angular cells, all amplitudes | `97beb45547517d26937bd8ba9abddea5db5065a861c65b564da50d4e72e30257` |
| 4 | 149258855052 | All nodes and angular cells, all amplitudes | `1d3f7eda75117ed5bc9513ad9ee140b56deeb920cb812195843665d14c3140a8` |

## Fixed physical cap polynomials

At $X=4$, the original R1604 run 48572760571 supplied its finest 9 by 9 solve for the three original amplitudes $0,.16,.28$. The precise parent is artifact 16417858903, ZIP SHA-256 `7a4eed288dc3868c80a30f2f91d9125fb169a693ceb968827046fa34e5ebed90`, with internal `disk_to_normal.json` SHA-256 `0944f307262a81dc0f7d37e9eea79116b2919a82f340873f5117705b08e05db0`. Selection keeps $j=0,2,4,6,8$ and $i=0$ through $6$, divides by $e^2-\alpha^2$ and rounds to $10^{-10}$. The exact resulting coefficients constitute the [three retained physical barrier inputs](../scripts/r1606/normal-words.json). The [standalone launcher](../scripts/r1606/check_retained_words.py) evaluates these exact words with the original verification kernel, so the proof can be reproduced without the parent artifact.

The [comparison verifier](../scripts/r1606/certified_normal.py) is the complete corrected source `2398d2302d625edf23a1e0782ef265aec3c6604b`. Its original input reader recovers the same rational words from the parent. The original source `ac354cb670cedf6fe635187a614a904bb2ed4eb8` is recovered by replacing the two consecutive lines `dp=[i*p[i] for i in range(1,len(p))] or [A(0)]` and `t=horner(p,mid)+dy*horner(dp,y)` by the one equally indented line `t=horner(p,mid)+dy*horner(deriv(p),y)`. The [first comparison](https://github.com/Rogerhu12/math-research-public/actions/runs/48577016033) selected and saved all three original inputs, then stopped each word before any covered boxes because a constant radial mode returned a Python Fraction zero to Arb addition. The [corrected comparison](https://github.com/Rogerhu12/math-research-public/actions/runs/48577857527) changed that zero to an Arb zero. All three unchanged words certified the strict signed residual and both positive Hessians over the entire disk. In both runs the output identifier denotes `certified_normal.json`. Input hashes denote the original compact per-pose serialization `rational_input.json`.

| $\alpha$ | First job and output hash | Corrected job and output hash | Rational input SHA-256 |
|---:|---|---|---|
| 0 | 149260153923, `327063be156f7dec47494e6c76c84626abaf3258f28308e7624ed9fc3204988a` | 149263147276, `201c637f376519a45086d5fcc4f4b188bc636f37e105c260aaa426667106808d` | `fad0c30654578ffacc7d462e9ac891d446224d425de51ce0ad08891b973d762e` |
| 0.16 | 149260154790, `e091a9f300ca90e190c95caff69045923f3a41cde6356e1146fa6a1f1a90cbf8` | 149263147444, `ba0240b1f9f29d8cc96b20320a2d84de3ec1272ad7f5d625d09321bea45cec68` | `fcc7f8ffa3ae701358774ca3d4e94e5f367654230bbb966f54b46f0c6a1086df` |
| 0.28 | 149260154863, `dabd4639cb960460ba0331803911b2e5dd8b9e9795b5b75372b9d6ef68f2ea2e` | 149263146858, `4299398f3922bb7959cf52e5b94f74932dcf7a6e08082b51defeb35f48cab055` | `191ad92ae592e3ed489190c0f6d45df5bd83645a71db243a789361a69daeee10` |

## Numerical interface and orientation checks

[Interface function](../scripts/r1606/interface_target.py), Git blob `1e2dbea1cd4aaa513d844c7ef11bec5dabf49d2b`, uses the R1604 physical normal source `4dc1019c9a4cf98053adc628f9a6421a2b07c03c`. Define `obj = RimTarget(4)` and call `obj.evaluate(alpha,q)`. The optional `prior_file` accepts the original output for that cut. The finest original independent normal grid has 224 angles $2\pi(j+.187)/224$ and is Fourier-corrected for this shift. The eight actually fitted amplitudes are $.332,.331,.32,.28,.24,.16,.08,0$.

[Native check](../scripts/r1606/check_target.py), Git blob `d490936c01a4f810ae47c7952aefe0231880768c`, [run 48578066921](https://github.com/Rogerhu12/math-research-public/actions/runs/48578066921), job 149263870650, output `target_checks.json` SHA-256 `33010574a5976da21c895348dff0c00bed6ef70a093cb97869debcf66ebb485d`. This used the plain barrier midpoint, all four cuts and all eight amplitudes, with a grid of 1,001 labels crossing all mirror axes. The initial coordinate differences in $F,F_x,F_q$ at cut 4 were at most $5.387\,10^{-8},1.436\,10^{-9},4.113\,10^{-9}$. Across those amplitudes the supplied frame's three Gram entries differed from the initial metric by at most $1.777\,10^{-15}$. The centered position-difference estimate of $F_q$ differed from the returned tangent by at most $1.592\,10^{-7}$ at cut 4 and $3.268\,10^{-5}$ at cut 3. These last tests compare numerical representatives of the cap interface. They do not certify the metric of an interpolated annulus. The continuous brackets follow from the directed calculations above.
