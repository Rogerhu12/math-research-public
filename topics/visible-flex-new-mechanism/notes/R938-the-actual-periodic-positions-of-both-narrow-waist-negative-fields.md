# Periodic position recovery of the two narrow-waist negative fields

**Status: numerical evidence; no continuous metric or reach certificate.**

The shared material has $g=dt^2+p(t)^2du^2$ and terminal coordinate $T=0.33111583628845487$. The physical waist has $R=.31$, $b=.21$ and a smoothing width of $.04$. Both original physical fields cover the full circumference and reach $T$. Integrating the unit angular field reduced the sampled relative Gram error substantially. The finer field still gave a largest relative Gram operator norm of $5.74853291\times10^{-4}$. The two second angular derivatives at common material labels differed by up to $16.4166$. These returns do not supply a thick physical outlet for a cap.

The [periodic angular frame theorem](../results/R938-a-periodic-unit-angular-frame-gives-a-true-position-and-a-uniform-Gram-bound-on-the-negative-strip.md) constructs a position $Y$ with $Y_u=pE$, where $E$ is the normalized circumferential tangent. The mean vertical position follows the normalized transverse velocity. The angular primitive subtracts the actual smooth waist tangent before integration so that the boundary remains the original registered curve. Each source field defines one continuous radial Hermite and angular interpolation. The native and doubled readings below evaluate this identical definition with different angular and meridional quadratures. The two source fields come from independent developments of the same physical boundary and intrinsic metric.

| Source angles | Reading | Largest relative Gram operator norm | Largest actual principal curvature magnitude | Largest $|Y_t-T_{\perp}|$ | Least normalized singular value |
|---:|---|---:|---:|---:|---:|
| 1,536 | native | 0.00248070188 | 11.7497945 | 0.0164762237 | 0.999232961 |
| 1,536 | doubled | 0.00248812117 | 11.7497945 | 0.0164759920 | 0.999230427 |
| 3,072 | native | 0.000580389615 | 27.2002827 | 0.0182531658 | 0.999736504 |
| 3,072 | doubled | 0.000574853291 | 27.2002828 | 0.0182529833 | 0.999739267 |

On the doubled evaluation of the finer definition the largest absolute Gram entries in the orthonormal material basis were $7.43998573\times10^{-5}$, $5.47473246\times10^{-4}$ and $6.66\times10^{-16}$. The greatest operator error occurred at the outlet near $u=4.710343672667508$. At this label the signed entries were $(5.34559883\times10^{-5},-5.47473246\times10^{-4},0)$. The actual material point was approximately $(-.00210733,-.58630659,.29194346)$. The original radial position of the same parent had a sampled angular Gram discrepancy of $.0597432262$ using a Fourier angular derivative. Position recovery removes much of this radial integration error, while the angular field retains a measurable incompatibility.

At the finer recovered outlet the meridional speed differs from the projected transported velocity by up to $.01825298$. The material-frame pivots stay above $.99994$ in the doubled reading. The largest sampled absolute principal curvature is $27.20028277$. The half-turn supplies an actual upper-strip chord of length $2.78520434$. Adding the horizontal reflection supplies a labelled chord of length $2.86745446$ for the reflected pair. These are sampled position and curvature measurements. An enclosure would be required to infer a rigorous reach exclusion.

The center-speed test allowed any single real vertical speed at the outlet while holding the angular field fixed. It intersected the quadratic inequalities for the operator norm and the mean-square range allowing a tolerance of $10^{-6}$. The floating-point intersection was empty on the actual finite labels in each of the four readings. In the finer doubled reading the positive root for exact *mean* squared speed gave a sampled operator discrepancy of $.000570010272$ and the negative root gave $.934228112$. The wider tolerance interval was included in the full intersection test. Changing the center speed would define a different position.

The greatest fixed-label differences between the doubled evaluations of the two source fields were as follows.

| Physical quantity | Largest difference | Material $t$ | Material $u$ |
|---|---:|---:|---:|
| $Y$ | .000248160874 | .3311158363 | 4.708298365 |
| $Y_t$ | .00592065874 | .3265170052 | 4.716479596 |
| $Y_u$ | .00776828391 | .3311158363 | 4.720570211 |
| $Y_{tt}$ | 1.53674803 | .3265170052 | 4.708298365 |
| $Y_{tu}$ | .689891827 | .3265170052 | 1.578977558 |
| $Y_{uu}$ | 16.4165668 | .3311158363 | 4.712388980 |

## Scientific archive

The computation used the two verified returns of run 47036887562, jobs 144015230730 and 144015230351. It reused the shape fields without integrating their curvature PDE again. The reconstruction source was blob `658a0f4310a8ac44195671b86bcc9fe90eb04ccc` with SHA-256 `341eb608f915e3a45e820ffbed92357ba0faa2ef3913e6b9df21bb61172f31eb`. The configuration blob was `d6c62b9030d69e218aa2368135ae68ed23283ba1` and the workflow blob was `35e071187a4571af0e29f5ddfaa6327bdc227f9a`. Public run 47041332521, job 144030111777, executed commit `fdeff168ad630edcfe860790330378150282d785`. Its measured entry cost was 55,954,557,834 ns and included the inner 54,998,074,943 ns. The summary has 445882 bytes with SHA-256 `6d5b0eea9586d246244416f068eedcf154d2f9c9b11aaa7f897ee09277b9c7b1`. Artifact 15689711506 contains 69038173 ZIP bytes with SHA-256 `1a2e588e5229e8a9aee6a06c7659571e1f4cf417980a64f667e1b3fc7fba7f90`. [Official job](https://github.com/Rogerhu12/math-research-public/actions/runs/47041332521/job/144030111777)

| File | Bytes | SHA-256 |
|---|---:|---|
| fixed-angular-position-0.npz | 8187919 | `5685490139ccb0dd39558b58a6764316fe9b219a76f4de951832750cceb8e47b` |
| fixed-angular-position-1.npz | 18165623 | `30a05900fbd884f77b8facb9266a8541cda30e6fcf1573a3f34a6b7d1d39e04a` |
| true-angular-jets-0-0.npz | 10789020 | `70a5d29efe53001b50ee3ec1c5ff8a01831d782d6e2898e925600933d40f7343` |
| true-angular-jets-0-1.npz | 10749171 | `688b77b842242467d0f6f4d7a8558a0f52bb97c0391aae1b10837f52c8996ac3` |
| true-angular-jets-1-0.npz | 10988093 | `deeb1787fb356f23c00c9dde8e6dd347db47b4237d98fb4f4885610d696ea730` |
| true-angular-jets-1-1.npz | 11245694 | `cfbe9daf69897d6914585e6005a55c69da35bceaee2acbd9f448f79c7f4c54ec` |

The local lower shoulder remains a fixed-boundary approximation. No full-time closed sphere, embedding, reach bound, or macroscopic image change follows from this computation.
