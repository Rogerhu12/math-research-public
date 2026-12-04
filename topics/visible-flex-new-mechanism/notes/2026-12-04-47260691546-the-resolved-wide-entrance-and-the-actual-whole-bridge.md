# A nonpositive entrance suppresses the first elliptic component, while the fitted whole bridge loses area

Public run [47260691546](https://github.com/Rogerhu12/math-research-public/actions/runs/47260691546), job 144799109732, completed on 2026-12-04 at commit `1db2eaa8a54c77fc48a5d324299233cd8b8d1d94`. Starting from the two changed Bézier meridians and nonnegative fields in `79a774b8d00eb8cd07b23fc86511409ff426c9f0871b3f4c63fae895e163d155`, it used four new linear programs, twelve physical curve trials, one Cartesian surface direction, and four surface trials. It repeated none of the previous 64 curve trials. The preceding configuration failure ended before the first new direction. The measured inner cost was 27,969,660,000 ns, included in 28,493,248,352 ns outer time.

## What changed on the two meridians

The interval enclosure of the original candidate localized its first possible positive component to normalized arclength 0.001640625 through 0.00888671875, including the sign-transition boxes. The new entrance switch rises only between 0.024 and 0.059 and allows positive curvature only on branches where both signed meridian curvatures are negative. On the retained finite curves, the Arb partition certifies nonpositive intrinsic curvature from 0 through 0.19373046875 and again from 0.626064453125 through 0.98451171875. It certifies strictly positive curvature with both meridian curvatures negative on [0.19458984375000002, 0.624111328125] and [0.986416015625, 1]. Three intervening transition intervals remain unresolved. The exact dyadic cut locations are in the archived partition. The two finite hard boundaries had signed Gauss curvature approximately −0.402413 and +0.487099.

| Stage and iteration | Rows × columns | Scores at fractions 1, .45, .16 | Selected fraction | Retained work score |
|---|---|---|---:|---:|
| 0, 0 | 843 × 62 | .225542, 1.197183, 1.768631 | 0 | 2.097955 |
| 0, 1 | 843 × 62 | .343139, 1.244318, 1.782958 | .16 | 1.782958 |
| 1, 0 | 859 × 62 | .222442, 1.028094, 1.504514 | .16 | 1.504514 |
| 1, 1 | 857 × 62 | .578331, .990609, 1.316798 | .45 | .990609 |

All four linear programs returned optimal. Fraction 1 failed the origin-budget guard in every row. The physical reread gave a largest residual of .9906090864 on the second transverse-shape target. The positive-curvature joint frame–chord and two-column residuals remained +.1572979946 and +.0263134387. Physical inward and outward ball penetrations on the retained subset were respectively 0.000000747466 and 0.000907102335. Its sampled diameter lower bound was 3.0577834071. The rational Bernstein checks certified the two meridian origin bounds. At depth five both curvature checks had negative lower bounds for the curvature test polynomial. These bounds leave strict certification open. Finite meridian curvature excesses were also observed. The reread endpoint moment errors were 3.81e−7 and 3.16e−7. The arclength inverse residual was below 4.65e−14 on the checked ordinates.

## What the complete spatial map did

The Cartesian position joins finite mirror-projected rim spectra. The working direction's derivative test gave relative error 9.32e−7. Fractions 1, .5, .22 and .08 all reduced both working RMS values, while at least one full geometric guard failed on every trial. The retained displacement coefficients equal the initial ones. Two shifted grids independently sampled the same complete position.

| Quantity | First grid | Second grid |
|---|---:|---:|
| Maximum relative Gram error against the fixed quintic reference | 274.315143 | 359.231604 |
| Largest absolute principal curvature | 121411.065 | 164207.042 |
| Ordered angular-phase error | 93876.353 | 250665.289 |
| Minimum area density | .00592309 | .00364755 |
| Smallest metric eigenvalue | .0000161903 | .00000608990 |
| Minimum weighted transverse support | −1.270048 | −1.295992 |
| Sampled antipodal diameter | 3.06631176 | 3.06636813 |
| Inward / outward sampled ball penetration | .303461 / .304272 | .304076 / .304472 |

The curvature peaks occurred off axis at normalized arclength and angle (.450345, .659610) and (.300813, .725236). On the finer independent grid, the largest differences of the two actual mirror traces from the original Bézier and integrated radius model, in the order $X,X_s,X_u,X_{ss},X_{su},X_{uu}$, were (.00004375, .002629, .0004195, .290631, .024704, 9.10927) on the first mirror and (.0002052, .012124, .0002588, 1.14729, .014857, 7.51585) on the second. All these derivatives of the spatial map come from a single position. The actual mirror Gram component errors reached .002866, .001029 and 1.52e−17. Applying the normalized-frame diagnostics to the actual mirrors gave +.157428 for the positive joint frame–chord test. Their unit-speed and reference-metric hypotheses are approximate here. The measured differences of the position model's quintic $p,p',p''$ from the separate integrated meridian reference reached 1.54e−6, 1.36e−5 and .010393. The largest raw versus evaluated finite rim discrepancy was 3.75e−5, in the angular second derivative on the shoulder. These data leave a regular matched analytic seam, a whole-sphere tube and a common phase metric unresolved.

## Returned material

| Member | Bytes | SHA-256 |
|---|---:|---|
| summary.json | 63966 | `3e9e4c53c8f20edba147f2f0d2a5947e41f41434a63d6b7ea2c6fa59ae2ac1bb` |
| retained-two-physical-meridians-and-radius.npz | 31916 | `6c0c6be9149ac10b0fda50b9c0c0894b831c16995907d88dbe0519371a6ac954` |
| actual-off-axis-shape.npz | 60231 | `69cd444e2f1a5a5a6fdc22c8c9bb1d64746c0893d252f83bee3cfa9f0277c74f` |
| independent-whole-material-map-0.npz | 920487 | `5403dec04f622658aaea6b741c02d1a479fcdd2ab49213733e2c93c0060821bc` |
| independent-whole-material-map-1.npz | 2542086 | `1bae9c15f78095eca62dd7f771e920f3147564eb29bf485803ff6d0121c7719a` |
| Artifact 15805114985, ZIP | 3606271 | `28be950ff5cb389b0fdb326bfdb7a9af1315f3a8624b8609efca5398e405e38a` |

The archive includes all four successive curve checkpoints and both independent position arrays. The source configuration SHA-256 was `c09919c80e21ff0b6ebd5431b55bac4fdc6bfa8f788f186d508f36727d6ac732`.
