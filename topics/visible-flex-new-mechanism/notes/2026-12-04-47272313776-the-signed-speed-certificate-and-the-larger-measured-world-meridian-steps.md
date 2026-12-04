# The registered meridian has a certified speed above 0.716 on the preceding field; normal-ball pairs limit larger bends

**Numerical and enclosure result.** On the exact same selected wide-bridge controls `03ea711d43c6aede01c0dc1b3c66130a2f21472f8ce6f794b821bf3d39b2dbfd`, the lower bound for the meridian register derivative at fixed world azimuth improves from .00025055 to .71664075. The new enclosure sums all overlapping fields with their signs before bounding their ranges. The earlier near-zero lower bound came from the absolute-value estimate. The previous material map, physical image and reference reproduce on both stored layouts. [Preceding field](2026-12-04-47270967378-the-localized-right-meridian-and-the-conservative-latitude-speed-bound.md) · [Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47272313776)

The sole direction came from stage 3 of that run, member `local-physical-and-coordinate-direction-2.npz`, SHA-256 `6b42d8ae20611950a9f0b86973e9e1bb65c81b0661f81e267ee3fb8c7855c139`. Its archived parent plus its accepted amplitude reproduces the selected controls bit for bit. The program tested 28 new coefficient vectors. It solved zero linear programs and repeated zero previously tested amplitudes. For the three cumulative fields, every original radial knot and transformed window knot enters the common subdivision. Each span is bisected. In 12 angular cells of $y=\cos(2\phi)$, exact Chebyshev-to-Bernstein conversion and outward integer product bounds at scale $2^{96}$ control all real points. The strict domain certificate passed for 25 vectors. A nonpositive lower control on the other three gives an inconclusive enclosure.

| Starting point | Physical, latitude and azimuth multipliers | New amplitudes | Domain certified | Passed both complete working-layout guards |
|---|---|---:|---:|---:|
| Original stage-3 parent | $1,1,1$ | 9 | 8 | 2 |
| Selected `03ea` | $1,.18,.18$ | 7 | 6 | 1 |
| Selected `03ea` | $.45,1,1$ | 7 | 6 | 0 |
| Selected `03ea` | $1,0,0$ | 5 | 5 | 0 |

Each of the 25 certified fields received independent work and guard readings. Both fixed-world curvature peaks and a joint material score using Gram, ordered phase and the 10% radius window had to avoid an increase on each layout. Each side of the physical normal ball also had its separate guard. The selected amplitude was .009 in the second row. Its full-domain bounds are $a_s|_\phi>.71591049$, $\Phi_u>.43736983$, $\eta_s|_\phi>.22954657$ and $R/R_{\rm previous\ world\ image}>.90256195$, with the previous world image here denoting the recentering field `a95304cb`. The complete centered radius upper bound remains $6895011029504229/4503599627370496$. The curvature design limit is 3.26583932.

| Finer independent reading | Previous field | Selected field |
|---|---:|---:|
| Material Gram error | .60609096 | .60609634 |
| Ordered phase error | 1.58833616 | 1.57905311 |
| Material curvature | 25.23699 | 25.08949 |
| World curvature at ordinary saved stations | 25.28077 | 25.13294 |
| Largest augmented fixed-world curvature, at $.99196458,0$ | 28.00221 | 27.83269 |
| Fixed-world mirror at $.993,0$ | 27.70801 | 27.53187 |
| Supplementary fixed-world normal-ball penetrations $(-,+)$ | .04348006 / .13712033 | .04299113 / .13798396 |
| Excess of the 10% radius lower window over its ball ceiling | .10561559 | .10542393 |

The signed certificate allows moves much larger than the preceding triangle estimate. The .20 fully coupled trial attained fixed-world curvature 24.30004 and decreased the joint material score on both layouts. The negative ball penetration on the guard rose from .0410954 to .0549993. At .52 in the second row the fixed-world curvature was 18.60971 and both material scores again fell, but that penetration reached .0856338. With the labels fixed, the .70 trial reached 15.57124 and .1024392. These are measured alternative fields. Their worsening normal-ball pairs distinguish them from the selected geometry. At .028 of the second row, only the independent fixed-world guard for the normalized negative ball rejected the field. Both of its world ball-center penetrations decreased on both training layouts. The two ball measurements have different chord normalizations.

The finer ordinary layout has minimum area .31758760, sampled meridian height speed .40375880, and sampled antipodal diameter 3.04595358. Its six finite-source seam discrepancies include $2.6471\cdot10^{-5}$ in the mixed derivative at the shoulder. The positive-area and coordinate-order proof covers the finite registered annulus. Continuous reach, common metric and the complete moving carrier retain separate requirements.

Run 47272313776, job 144837622659, was triggered by `1988134ea61665d0437c1c5f514ba7638f7e0701`. The program used 169,631,063,302 ns inside a 170,428,106,998 ns subprocess. The 30,837-byte selected file has SHA-256 `3d234cb276c66ff86decc9c08b3bd87ef8180c6e2ab24482e26742a7e4246300`. The held files have 2,281,209 and 4,836,803 bytes and SHA-256 `45a2fc2b714fbda2169936cafa822dedc9e0d991836501ffa0578cf9717e3ff6` and `71ee08db9346a4f6f14513dea6a126d7471c7eac71d10e94690d449a4ec822c9`. The 237,346-byte summary has SHA-256 `1fb2c48063eaf781b59e1fda990f58d7e665e254b6740bd10a98cb0196adc26c`. Artifact 15811053433 has 7,233,713 bytes and SHA-256 `6d3204b2bc3e706710c1eb74febbe3edb4a96d8e5d8ea96efa570aa627b784ad`. [Pinned inputs and new amplitudes](../computations/test-larger-wide-meridian-motions-with-signed-cell-coordinate-certificates-20261204.json)
