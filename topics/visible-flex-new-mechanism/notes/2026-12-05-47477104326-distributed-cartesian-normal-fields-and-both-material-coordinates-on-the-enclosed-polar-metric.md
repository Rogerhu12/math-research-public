# Distributed Cartesian normal fields and two material coordinates on the enclosed polar metric

Official run 47477104326, job 145539065100, accepted 45 of 48 new directions on the complete static polar surface. Both ordered normal-ball penetrations and the single-capacity residual decreased. The largest relative metric error and the largest absolute principal curvature increased from their values on the inherited surface. The measured spectral error, signed-ball penetrations, and diameter-scaled curvature exceed the completion budgets.

The physical input is the original half-length negative shoulder, the nonround cap at height 1.65, and the terminal annulus of run 47470700809. All 48 directions used its selected positive conformal reference, SHA-256 `e4831c20135c28a3692ae51785a4b6c008b25027b9533202df8feb5df26bff46`. The two stages fitted 45 distributed Cartesian displacement fields associated with a smooth spatial normal, 92 local spatial parameters, and both material coordinates. The physical columns used the full derivative of the fitted normal multiplied by its varying amplitude. The restored openings and independent surface samples retained their original two-jet definitions.

| Quantity | Inherited, layout 1 / 2 | Terminal, layout 1 / 2 |
|---|---:|---:|
| Maximum relative eigenvalue error | .150931 / .150796 | .158318 / .158263 |
| Maximum absolute principal curvature | 3.27072 / 3.27076 | 3.28046 / 3.28041 |
| First ordered normal-ball penetration | .010252 / .010252 | .008546 / .008556 |
| Second ordered normal-ball penetration | .002135 / .002135 | .001460 / .001458 |
| Sampled antipodal diameter | 3.58601 / 3.58602 | 3.60016 / 3.60016 |
| Two-boundary energy lower diagnostic | .027352 / .027496 | .026107 / .026249 |
| Fixed-reference squared capacity residual | 38.1154 / 37.4196 | 36.2375 / 35.3817 |
| Physical quadrature area | 12.0334 / 12.0364 | 12.0624 / 12.0653 |

The first stage accepted 20 of 22 proposed directions, the second 25 of 26. The rejected directions encountered finite covariant curvature and chord constraints, measured curvature or ordered-ball guards, or a failure of the joint objective to decrease. The last shape moved by .006740 relative to the start of stage two. Its minimum sampled material Jacobian relative to the start of that stage was .99636. The final ball test used radius .360016. Its leading signed intrinsic Gauss-moment amplitude was .18683 / .18627. Holding the final material coordinates fixed and freeing both radial metric factors still leaves a sampled lower spectral error .13442 / .13425. The two layouts contain 56,277 and 69,715 surface samples.

At stage one the measured linear strain RMS .12085 became .10208 under pointwise free normal elimination and .07179 after also fitting two labels. The actual globally smooth displacement and label subspace gave .08177 in this linear model. The maximum free fitted-normal error was .13314 / .12890. The nonlinear metric measurements in the table use the actual complete fields.

At the terminal physical surface, a separate positive conformal metric adjustment reduced the squared capacity residuals to 35.5099 / 34.6343. It increased the measured spectral errors by at most $2.32\times10^{-9}$ and leaves the annular modulus fixed. Its radial quadrature area is 12.18482 versus the inherited 12.08305. A directed enclosure on 624 radial cells places its curvature between $-2.137$ and $2.629$. The two-ended mean-shape windows overlap. Relative to the inherited radial metric the largest increment coefficient is .013011. This newly selected metric supplies the next calculation. The 48 physical directions above all used the earlier metric. The capacity and boundary-field diagnostics use numerical quadrature.

The archive is `15916547627`, 175699821 bytes, SHA-256 `5771be60e40f5fff4b3da8816764597eb9dbf13580086cee627df99cb41a9140`. It contains all 48 proposals, both stage definitions, Cartesian and material fields, and both recomputed boundary-field arrays. The terminal definition `principal-stage-1.npz` is 17982 bytes, SHA-256 `a5728dd90d320e89c55d052eb5cbcf20209d0f757934c9e4e6afefd47961e7bb`. The terminal Cartesian archives have SHA-256 `2ac7bb44708c3f4cba3944c61ff986c801dda8a4e24ca71b8f6ba4628dff5668` and `d0a49f7b9dba71b34b3da75f36adfe74da9b6e92c017c92b1f681880619185d7`. The new metric file is 1477 bytes, SHA-256 `94afc829581b1fb47bc571ee37b448c479655b06eb384b7402de1aef6eeb5df6`. The source blob is `55220039be6bf917f5153f10b83e974e106f1359`, trigger `a0e56fa14d391cfda252d3195307460947282192`, input SHA-256 `45d88827d1afe9350324357486a47ff5081981947ba9b6d80ac4a65156c3eacb`. The measured scientific time is 3027.36 seconds. [Official calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/47477104326)
