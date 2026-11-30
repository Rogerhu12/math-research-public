# Three phase-resolved physical positions on the R382 initial metric

Run 46381866167, job 141722644677, used trigger `b7c242148e82d276e0a9671fba8765ba94131b93`, workflow `9eaf16fcb6ab9faff1298460ef2632321afdb74f` and scientific tree `904904e0d9bfab1aac2fdfdc2e2d05424e322b82`. The input seven files and all 32 previously selected position groups were reconstructed. The last parent group was `27e2a74b45ac15308d8dfc3d211f82b676a9bdd486d890c06a06a25c8d9b844b`. The complete material metric was `f09b868cc9aac557a4ab8cfe38614d56f9f4568f5ed9aa3926534580813374ce` throughout. Its bridge part was `f7a1254899f2ea8777101335f2cac5a3b3c18be357762cf7dddda0cb8fd90f39`.

At each sampled physical phase, `3f95_strong_true_phase_position_jacobians.py` forms the actual two tangent columns of the current position, including every already accepted spacetime group. The operator uses the complete initial-phase metric, including its mixed entry, at the shifted material angle. Each three-dimensional position increment has zero endpoint two-jets. The time-interpolated coefficients vanish at the initial phase. The maximal error in reproducing the solved nodal coefficient vectors was below $1.06\times10^{-18}$ on each level.

| Accepted group | Radial spans | Spatial angular modes | Nonzero phase nodes | Amplitude | Maximum on the four original observation grids |
| --- | ---: | ---: | ---: | ---: | ---: |
| Parent, 32 groups | | | | | 0.00107214184824 |
| `8acf229bd21ff84bd2bd941c4f79993bfff4d434f49c3725bb281b25384e7ab9` | 72 | 24 | 12 | 1/64 | 0.00107160614955 |
| `0815c25037700011e1cca2e81c20e61ea5a7f36214f3a8947c0cd9a3190a6239` | 96 | 32 | 18 | 1/8 | 0.00106677185177 |
| `764d3d7d86f6571abbedfd37f7830fd12573c1598b3deddc92899d0be72e9b3c` | 128 | 40 | 24 | 1/64 | 0.00106501076759 |

All three selected increments included the correction from the priced physical eigenvector rows. All 54 LSMR solves reached the 300-iteration cap. Their relative linear fits lay in $[0.4213,0.6392]$. On the last level the uncorrected trial at amplitude $1/1024$ already raised the fourth grid peak from 0.00106677185176 to 0.00106680293124. The selected increment lowered all four peaks to 0.00106327957867, 0.00105871000885, 0.00106094486904 and 0.00106501076758. The sampled geometric quantities at that field included maximum absolute principal curvature 8.173997, minimum support 0.354781, maximum norm 1.736292 and mixed diameter bound 3.589084.

These figures measure the finite observation grids and sampled geometry of the actual 35-group field. R382 supplies the earlier continuous complementary-piece bounds. The all-phase Gram and reach of the new bridge still require continuous certificates.

[Original workflow run](https://github.com/Rogerhu12/math-research-public/actions/runs/46381866167)

