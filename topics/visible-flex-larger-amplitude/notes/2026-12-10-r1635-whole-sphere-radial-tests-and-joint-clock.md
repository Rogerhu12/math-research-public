# R1635. Whole-sphere physical radial equations and two complete budgets

Both producers keep the R1600 material sphere, $e=.332$, $B=.5704$, $L=.2415$, the original five spline controls and the original induced metric. The northern coordinate covers the complete interval from the waist to the pole. The waist reflection supplies the southern material chart. The earlier $x=2$ cap coefficients are available as initial data only in the strong budget. Neither budget prescribes the physical polar boundary.

## Full scalar collocation and independent Cartesian development

[Complete producer](../scripts/r1635/d4.py), 13526 bytes, Git object `2efffc380c52163412bdde57330cb42f4157ed3e`. Restore `prior/positive_world.npz` from R1630's original `developed-deep-cap-2-48618968849`, SHA-256 `5a76b949ac271943ce51af4c3ef58e1b59befc83539216830a58f272361bcb94`. The [R1630 source chain](2026-12-10-r1630-full-physical-cap-cones-and-radial-traces.md) retains the underlying native producers. Use Python 3.12, NumPy 2.2.6, SciPy 1.15.3, one BLAS/OpenMP thread and `SCIENCE_INPUT=forward` or `backward`. The original push was `a5780616b4a4af4807f8f5c527ce3571f3aab957`, native run **48629463395**.

Seven amplitudes are traversed in both orders using both $12/7$ and $19/12$ radial/angular budgets. A physical waist cosine amplitude is fixed. The determinant, positive support and waist winding are all included. Every phase has two independent whole-hemisphere Cartesian developments, $112\times96$ and $252\times176$. The latter supplies actual spatial Gram discrepancies and the height, meridional direction and unit-normal deviations from a true flat mirror closure. All 28 original stages returned.

| $\alpha$ | Forward fine Gram | Backward fine Gram | Forward fine strong scalar residual | Forward fine waist height range |
|---:|---:|---:|---:|---:|
| 0.332 | 4.8234e-9 | 4.8234e-9 | 1.1292e-15 | 9.4430e-11 |
| 0.32 | 0.027673 | 0.027673 | 0.033768 | 0.0071428 |
| 0.28 | 0.080297 | 0.080297 | 0.14386 | 0.018913 |
| 0.2 | 0.073578 | 0.073577 | 0.18837 | 0.022350 |
| 0.12 | 0.059938 | 0.059941 | 0.13838 | 0.015637 |
| 0.04 | 0.042799 | 0.042799 | 0.13012 | 0.0058977 |
| 0 | 0.034488 | 0.034488 | 0.11670 | 0.0010718 |

The smaller basis gave terminal Gram $.115102$ on both traversals. The two refined terminal values agree near $.03449$. The known true initial control is at $4.83\cdot10^{-9}$. Every changed state misses one ppm in this budget.

## Clock shared by all physical latitudes

[Weak-moment producer](../scripts/r1635/weak.py), 7832 bytes, Git object `1c71e8b91398b4223d2ecad95821fcdc236b93b6`. It imports the exact first producer as `d4.py` and uses the same original cap input, interpreter and numerical-library versions. Use `SCIENCE_INPUT=prior` and `WEAK_WORD=quadratic` or `cubic`. Its push was `43ce93eed0694b812ac5ac0b099c45a8e54b640b`, native run **48629501221**. Its 12 actual internal material breakpoints are $x=.25,.50,.75,1,1.3,1.6,2,2.5,3.2,4,5.2,7$. It uses $C^2$ cubic B-splines, all allowed waist harmonics, the exact scalar constant elimination and one shared temporal polynomial of degree two or three for the normalized correction. Both true endpoints and the quarter-shift reversal symmetry are built into that polynomial. The two inputs have $m=4$ and $m=6$, respectively. The independent strong-grid audit has 77 radial rows plus the exact waist and 62 angular nodes in the fundamental quadrant. The full material Cartesian developments use the two original sizes above. The weak equations alone omit the support inequality during fitting. Each final development separately checks positivity.

| $\alpha$ | Quadratic world Gram | Cubic world Gram | Quadratic strong scalar residual | Cubic strong scalar residual |
|---:|---:|---:|---:|---:|
| 0.332 | 4.8234e-9 | 4.8234e-9 | 9.6053e-16 | 8.5050e-16 |
| 0.32 | 0.15144 | 1.6068 | 1.6438 | 2.7652 |
| 0.28 | 0.81383 | guard | 4.8209 | 20.271 |
| 0.2 | 2.8039 | 4.1670 | 20.504 | 8.8534 |
| 0.12 | 5.0534 | 2.7190 | 44.035 | 9.1756 |
| 0.04 | 6.5182 | 12.968 | 62.991 | 27.595 |
| 0 | 6.7078 | 14.991 | 65.364 | 31.655 |

The cubic $.28$ field loses positive radial support in both direct developments. All 14 original stages returned. They do not provide a physical fixed-metric path.

## Reproducibility

Only source, parameter and output identities are kept in the topic. The authoritative original run artifacts contain the numerical arrays.

| Native job | Output JSON SHA-256 | Output NPZ SHA-256 |
|---|---|---|
| 149449107227 | `9b5361250e1a872f989cfc505ec27bf342a41d9552fa2241aebe34893033247e` | `e2719818ce5a87464a4487a9f93fcd3a91120ef81da5874f2eebd9bcc1c17280` |
| 149449107832 | `142f8e621fea7f4707c0c56b565dffa09117d21c0f9548e7b03c4998eff33244` | `8785ccb2a40cf93f6c0f4f0a91cd169c6371a156fa30ca461299b629fa4602ac` |
| 149449240834 | `9bd9082f2db8b52de93fc5316bad496169e12f0694fee563c61ee4a37da4fa14` | `fd683f3a1f74d24cfef4dfdfed2e84322d9551675ecfa6ede4c904e00554e853` |
| 149449241710 | `1ff46e03ef8094d174bfe5869899ae72529cb1ddb3ae5b9dd01e0cf154d63e6d` | `9af476b3965e3a8ee0890eb0deb1734b76720a32f2d8d1ef754f05d5d2083b9b` |
