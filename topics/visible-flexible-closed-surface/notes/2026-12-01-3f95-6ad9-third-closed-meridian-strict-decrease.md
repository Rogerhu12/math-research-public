# Third strict whole-metric decrease on the marked meridian

On the original R395 metric and the f000 material chart, eight new physical position updates give
\[
 \epsilon(6\mathrm{ad9})<0.091358429435
        <0.0947472769964<\epsilon(5\mathrm{bef}).
\]
This continues [the two previous whole-surface comparisons](2026-12-01-3f95-5bef-second-closed-meridian-strict-decrease.md). The new Cartesian spline uses 36 radial spans and angular order 13 for 1,353 coefficients. All three earlier physical increments enter the parent exactly once. The two batches of four accepted steps have cumulative fourth-field hashes `aac7efb9654d43c616c434317af6ddff100b56f9875d2d921bc0707f5c7d5882` and `6ad9a8302adf7febeca65e12626153ab18bfef1868e36ec6c8c5903db7060d62`. The final position contains the latter fourth field.

The new proposal prices the true signed Gram and curvature rows after the best feasible trial of a step. Each existing parent affine row is transported to the trial by adding its derivative applied to that physical increment. New rows use the trial's actual six jets. One more finite-dimensional exchange is solved on their union. The original parent and the new trial are both eligible for the final nonlinear comparison. Six of eight accepted steps used that combined set of rows. Two used the full normal-equation direction with a signed Rayleigh correction. The first training grid was 43 by 74 at offset 0.263. The second was 53 by 91 at offset 0.707.

| Independent grid | Offset | Generalized Gram peak | Maximum absolute principal curvature | Twice largest observed radius |
|---|---:|---:|---:|---:|
| 98 by 154 | .127 | .08739430740 | 2.605425662 | 3.828019409 |
| 127 by 191 | .743 | .08739025923 | 2.606056779 | 3.828239695 |
| 193 by 227 | .419 | .08743887924 | 2.606012626 | 3.828219565 |

The whole-domain computation uses the signed fourth-difference estimate with 1,024 angular nodes per circle and 2,048 reference panels. Its five levels have tested/paid counts 176/66, 220/25, 390/222, 336/335 and 2/2. The 650 paid leaves exhaust all complement charts with dyadic radial numerator 13273736040497248972947137341947904 at denominator \(2^{112}\). The bare gate 0.091 and full marker allowance 0.0003584294345785501 include all times after rotation and reflection. The retained R443 band is separately below 0.6 ppm. The direct parent witness is at chart 5 and phase zero, with binary64 radius 0.5126152980877391, angle \(3752(2\pi)/16384\), and Rayleigh vector \((1,0.10546875)\). Its material meridional coordinate lies above 2.22410345841631, outside the marked flat chart.

The new position has a separate diameter enclosure \(D<3.83114054671\). Its two identified marker chords differ by more than 0.10332251474. The full normal-tube certificate is a separate computation.

```sh
node scripts/3f95_short_waist_d2_curvature_priced_positions.cjs INPUT exchange INPUT/new-exchange-wide.json
node scripts/3f95_short_waist_d2_joint_exchange_gram.cjs INPUT 6ad9-complete.json
```

The aggregate V8 directed certificate has SHA-256 `57c14d5f990ea5e736b4279459bdb706ce64f0cacc62a4abdd22d0f5e1a910b9`. Parent and child hashes, material map, and retained band are checked before the independent Node consumer starts.
