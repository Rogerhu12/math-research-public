# Physical endpoint evaluations on the two frozen angular fits

The actual input matrices, all meridian parameters, original fitted NPZ hashes and initial diameter and material certificates are in R1832. The compact certificate covers the entire positive half, both ends and their central inverses. The polar chart and tail are reused from the completed second run. The workflow path for all three original inputs was `.github/workflows/larger-6b811939-osc-frozen-metric.yml`, with isolated native jobs on the immutable commit indicated. The workflow pins the older geometry source and recovers the original two physical controls and every dependency. Its complete producer packages are in this directory's associated scripts. The diameter producer is shared with scripts/r1832.

## First full-sphere transfer attempt

Native run 48744717143. Trigger `589bd7ad1034165549e7b890d55f2bc0a5a8b3c1`. Producing source package `9d08b251f7edd441010cd46f20cf00ada43ac377`.

- spherical (2), job 149845344900, failure.
- spherical (0), job 149845345175, failure.

## Restored original full-sphere transfer

Native run 48745442680. Trigger `6e28f4c086b74e3bf0d4bc908ede5c387d022bd0`. Producing source package `e61ca8688466f3a3c721e6fd13b486d7d45b91f4`.

- spherical (2), job 149847782400, success.
- spherical (0), job 149847782763, success.

- directed-actual-gaussian-endpoint-tubes-2, artifact 16500553432, 926 ZIP bytes, sha256:d1c8982f69483ef66dd144ee96b0699828ed14081a07784fa018f554b3d53f95.
- directed-actual-gaussian-endpoint-tubes-0, artifact 16499993866, 885 ZIP bytes, sha256:b4ad419b0a61e8105c72e5567e40e90cae57801ca65b47b2fbb334bdb0d03926.

## Actual full-matrix compact bounds

Native run 48747013696. Trigger `045b2ae655ac952bf9b83b424b30ef0a39e9c724`. Producing source package `3999c81df42d4f1cf9a968727881b78d29ddc899`.

- spherical (0, 3), job 149853080810, success.
- spherical (2, 1), job 149853081082, success.
- spherical (0, 0), job 149853081144, success.
- spherical (2, 3), job 149853081158, success.
- spherical (0, 2), job 149853081219, success.
- spherical (2, 2), job 149853081244, success.
- spherical (0, 1), job 149853081413, success.
- spherical (2, 0), job 149853081493, success.

- actual-boosted-compact-tubes-2-2, artifact 16502465585, 477 ZIP bytes, sha256:5db489927748902eafbbcbc2d986722ff3bf16c3d5146c3ee580483e81fed1b6.
- actual-boosted-compact-tubes-0-0, artifact 16502420714, 500 ZIP bytes, sha256:7809ccca5c50eb17d8ca2e2dbcfa05c4af25c471ee726e8c7e479ca0022a22ee.
- actual-boosted-compact-tubes-2-0, artifact 16502375856, 518 ZIP bytes, sha256:f1766d926b23516cf494090eeec12375b0806f45df2f1251d4df5283cbcaf56d.
- actual-boosted-compact-tubes-2-3, artifact 16502220399, 516 ZIP bytes, sha256:6736ed00f2f701066a198dfa29d4fa2d0eaefb0b12c81c3f627e3b439c491ddb.
- actual-boosted-compact-tubes-2-1, artifact 16501655876, 517 ZIP bytes, sha256:fc00d25d2b7b1bc14752c62f46ab668a702c38f8b92c15bf233d0c085b852d64.
- actual-boosted-compact-tubes-0-3, artifact 16501516410, 498 ZIP bytes, sha256:2581ed5195c8c5eea1ffdcd79370c892be0c9ae7d9fce0222d4854ab1d428834.
- actual-boosted-compact-tubes-0-2, artifact 16501486351, 465 ZIP bytes, sha256:9502eae62f3859a965b4f82f7a8b003e3819ef1b089f5c7dc4c9a21de0907ad9.
- actual-boosted-compact-tubes-0-1, artifact 16501431531, 499 ZIP bytes, sha256:43a28f89b2c2a56ec23af914114940868a894696dd40a8f6125b9bcd65f4dab9.

The original run stopped at the first polar station, where a literal integer entered the inherited directed geometry finite check. It left no persisted compact state and no artifact. Reconstruct its entire original source package from `scripts/r1840/gaussian-endpoint-transfer-source.json` by deleting the four successive source lines beginning `# The original polar angular basis` through `old.finite=lambda`, inclusive, and replacing `checks.append([low,high,num,leaves,nr,dep]);print("COMPLETED_TUBE_REGION",word,checks[-1],flush=True)` by `checks.append([low,high,num,leaves,nr,dep])`. Encode the original single-member JSON object in UTF-8 with compact separators and no final newline. Its Git blob is `9d08b251f7edd441010cd46f20cf00ada43ac377` (5225 bytes). The replacement run uses its complete corrected source (5580 bytes). It reached both polar ranges and the limiting interval. In its original compact test the stronger sufficient pair of unboosted inequalities left 271 and 187 meridian cells unresolved. The output retained the first 50 examples per word and the total counts. The new full-matrix calculation evaluates the actual two boosted shape tensors on the compact interval only, with independent decisions for central star projection, both signed offsets and focal radius. No polar region was recomputed by this last budget.

| Word | Compact range | Number of accepted positive-projection tests | Number of accepted offset tests | Number of accepted focal tests | Unresolved |
|---:|---|---:|---:|---:|---:|
| 0 | 0 to 1 | 8192 | 11240 | 39054 | 0 |
| 0 | 1 to 2 | 8192 | 29052 | 55992 | 0 |
| 0 | 2 to 3 | 8192 | 10200 | 42254 | 0 |
| 0 | 3 to 4 | 8192 | 8192 | 27464 | 0 |
| 2 | 0 to 1 | 8192 | 11080 | 38578 | 0 |
| 2 | 1 to 2 | 8192 | 28718 | 54934 | 0 |
| 2 | 2 to 3 | 8192 | 10136 | 41266 | 0 |
| 2 | 3 to 4 | 8192 | 8192 | 27024 | 0 |

All finite tests used Arb point endpoints and closed ranges, with the actual binary64 matrix enclosed entry by entry. Native package pins and the immutable scalar outputs contain the complete tail and per-side diagnostics.
