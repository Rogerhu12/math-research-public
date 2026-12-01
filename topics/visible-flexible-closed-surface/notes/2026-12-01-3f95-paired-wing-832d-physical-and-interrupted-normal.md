# A second accepted complete physical displacement and its new linear problem

The coefficient identity of the parent was `ddf7d9b14b32a62291faa0c2c628026d80e135a22b9bb935f738647ce1308f7f`. It is the true nonlinear step from the 061c full normal-equation calculation recorded at `e448716def49c9838b5bc9227cf714cac0ea26a0`. Its complete moving-initial metric error on the independent 13-time grid was 0.488875 and the largest sampled absolute principal curvature was 3.96058.

The second displacement used the previous coupled normal direction and a new projection against 393 price rows from the actual parent. Those rows included metric, curvature, two-point normal contacts, signed second-form product and intrinsic Gaussian mismatch. An additional physical pair at chart 3, native fraction 0.3319 and the two distinct material longitudes indexed 5 and 22 on the 23-angle witness circle, had its own nonlinear test. All three world coordinates and all times changed through the same 1,620 actual coefficients. The accepted line fraction was 0.06. The coefficient identity is `832d0493fea5d5de94a5979ef81416e8b805d6fa4850f15c702e08ba9880269a`.

| Actual check | Value on 832d |
| --- | ---: |
| First fit grid, moving-initial relative Gram peak | 0.45169868553660253 |
| Second fit grid | 0.4582370477969928 |
| Independent 13-time grid | 0.45777389399676904 |
| Largest fitted absolute principal curvature | 3.937458472 |
| Largest independent absolute principal curvature | 3.929761984318668 |
| Fitted nonlocal two-point price | 3.25259756 |
| Specified chart-3 two-point price | 3.20593465 |
| Fitted positive-curvature second-form product debt | 0.99064857 |
| Fitted Gaussian mismatch price | 4.29325565 |

The exact four-material-point and complete initial-diameter proof is in `1abeee99f55dd9c8bc1262ae0bea2e2d3bad5cc0`. Uniform reach and a uniform relative Gram estimate for 832d still require separate certificates.

The next linear problem on 832d had 132,252 metric rows, 135 geometric rows, six homogeneous material constraints, hot exponent 4 and a relative diagonal ridge of 0.001. In the new matrix-free contraction the true 1,656,180 tensor basis entries were checked against the source basis. The actual test of the full normal action against the independently formed original dense action gave a relative difference of 1.286e-15. A single action took 924 ms with the contraction and 4,218 ms with the original action on the same host. The projected stationarity of the complete problem at actual iterations 100, 200 and 300 was approximately 0.00144110, 0.0000945826 and 0.0000141726374. The runtime ended before the requested 1e-8 tolerance was reached. The execution produced no further accepted physical position. The 832d child remains the last accepted one in this receipt.

Reproduction uses the position producer `scripts/3f95_strong_waist_paired_wing_project_full_gn.cjs` at `87eef380e9791de9a47d5d334cf5ab7dd4afd81a` and the next complete tensor-normal entry `scripts/3f95_strong_waist_paired_wing_tensor_gn_step.cjs` at `c9f9bdc391bd74beafe31bc8bcd3fe6a081dbbfe`. The first producer receives the complete ddf7 field, the original 061c coupled direction and the eight-degree time representation from the four-step geometry replay. The second entry calls `prepare`, `check`, then `solve` with the previous direction and its actual source identity. The complete family is still being optimized against its moving initial metric.
