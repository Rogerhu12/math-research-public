# The actual small polar end reaches the new middle ring

[Run 47023562656, job 143970915730](https://github.com/Rogerhu12/math-research-public/actions/runs/47023562656/job/143970915730) recovered the actual polar end of the frozen compact material, with spindle \(\sigma=0.19\) and pole height \(H=1.17\). Its open spherical patch, complete positive ramp, and entire following flat annulus supply physical data at \(t=1.471508820159193\). The remaining middle interval starts at \(t=0.10\). The radial metric and the material azimuths coincide with those in the saved compact fit. The run performed zero fits and zero previous lower-shoulder integrations.

| Angular labels / retained mode / radial steps | Known spherical overlap, position error | Known spherical overlap, shape error | Minimum sampled ruling Jacobian | Maximum change of outer positions from previous grid |
|---|---:|---:|---:|---:|
| 128 / 18 / 112 | 1.56e−15 | 6.60e−14 | 0.900362481013465 | — |
| 192 / 24 / 176 | 3.34e−15 | 8.73e−13 | 0.900362481013687 | 1.33e−14 |
| 256 / 32 / 240 | 2.89e−15 | 3.24e−11 | 0.900362481013712 | 4.23e−15 |

On the fine grid the maximum change of the outer shape from the middle grid was \(2.662\,10^{-14}\), the angular inverse residual was \(8.89\,10^{-16}\), and the largest sampled rank-one curvature on the flat was 1.00199933. At the positive-ramp outlet the independently differentiated position returned Gram errors \((1.409\,10^{-12},2.706\,10^{-13},2.019\,10^{-13})\) at radial stride 1. The maximum discrepancy in the meridional second form, obtained separately from positions, was \(3.90\,10^{-7}\) at that stride and \(5.42\,10^{-6}\) at stride 2. At the outer rim the larger of the two independent \(X_{tt}\) discrepancies was \(3.27\,10^{-9}\). The [Wiener and ruling estimates](../results/R938-the-actual-small-spindle-closes-the-entire-positive-ramp-and-outer-flat-annulus.md) give a separate analytic construction.

## The two physical sides at the same material circle

| Azimuths | \(X\) | \(X_t\) | \(X_u\) | \(X_{tt}\) | \(X_{tu}\) | \(X_{uu}\) |
|---:|---:|---:|---:|---:|---:|---:|
| 128 | 0.18690 | 0.21759 | 0.75142 | 5.10704 | 0.60292 | 6.46531 |
| 192 | 0.18704 | 0.21764 | 0.75435 | 5.10752 | 0.66496 | 14.06849 |
| 256 | 0.18747 | 0.21766 | 0.76396 | 5.10729 | 0.80464 | 35.31079 |

These are maximum Euclidean differences between corresponding material jets of the recovered polar piece and the independently interpolated positions on the previous open middle piece. The frozen middle's fine relative position Gram errors were \((0.008891,0.276778,1.374441)\). Using half its radial samples changed its \((X,X_t,X_{tt})\) interpolation by \((8.26\,10^{-5},0.08943,10.24988)\). The large second-derivative readings therefore depend strongly on the representation of that opposing piece; the angular \(X_{uu}\) reading also increases with angular resolution. The position error remains about 0.187 on all three comparisons. The two pieces do not form a matching computed surface. The returned polar data give a read-only boundary for a shorter two-sided middle problem.

## Complete return and recovery

- Source commit `4d3d59022feb49e5928e99f8a6ad602878cd9116`, [scientific source](../scripts/r938_recover_the_actual_fitted_spindle_and_flat_outlet_without_refitting.py) blob `fd53dd12724121886961398722e61e6510248047`, SHA-256 `f19c5bcfb9978c43c86eab16c0a449335db3c961e486d29214a04c5a923ce47d`. [Configuration](../computations/run-recover-the-returned-small-spindle-and-outer-matching-ring-20261203.json) `ea7a7aefa4597a7db092054d44164048176f9881`, [workflow](../../../.github/workflows/visible-recover-the-returned-small-spindle-and-outer-matching-ring-20261203.yml) `a56ac279d60cff61a308ed8ecf5af5cc8dfd32cc`.
- Parent run 47019727451, job 143958100994, artifact 15680636170, 20,239,882 bytes, ZIP SHA-256 `d65a3b0f2eb7ea95b9d3ac446eadce95ccf4eb7c492ae979006817217c426ad7`. Its 40,809-byte summary has SHA-256 `b32eeaed15ab9c7b73f0bdd58af3cfd8bfed566758bbf3fc153fdacc767eb17c`. The input configuration locks the three original files separately for the fitted field, the opposing positions, and the one rigid disk.
- Output summary 11,099 bytes, SHA-256 `783229d9b39573edde5054f626c057f51ab910ddab68a4193b4554a44a569526`. [Artifact 15681495004](https://github.com/Rogerhu12/math-research-public/actions/runs/47023562656/artifacts/15681495004), 5,835,305 bytes, ZIP SHA-256 `6030affddf379405391ebab5592ec860fda4baf241165db7eb3fd088004a0bce`. The fine `positive-ramp-256.npz` is 3,357,158 bytes, SHA-256 `988b90308f9091515897a1b6dc228c87ce33065f9d13a08f162757156718f64a`; `true-outer-rim-256.npz` is 70,812 bytes, SHA-256 `95945586be660eec4e4ec7cd258a2ae3e4d96d88915df8f0e53119ced66caac9`. The summary identifies all six per-resolution files.
- Outer scientific cost **3,590,346,406 ns**, including the script's **2,635,357,969 ns**. Package setup and parent retrieval are outside these intervals.
