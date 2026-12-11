# R1846. Whole-movie integrals, actual tangent balls and calibrated geometric variations

## Complete independent audits of the retained four movies

The input is exactly the four completed R1838 movies. Their sources and four NPZ files are checked by SHA256. No fitting iteration is repeated.

The first native audit integrates the northern parameter domain and doubles the result using the central material involution. It splits every spline cell and the additional formula transitions .65, .73, 1.8 and the pole translation profile length. Fourteen additional tail intervals extend to meridian coordinate 15. The two quadratures use 6 Gauss nodes with 192 angles, and 10 Gauss nodes with 320 angles. Both use 13 cosine-spaced times.

The normal is N=(F_q cross F_y)/sqrt(EG-f²), and the second form is II_ij=N dot F_ij. Thus the signed mean curvature H is negative on a round outward-oriented sphere. The integrated quantities are area, integral H dA, integral K dA and signed enclosed-volume expression integral F dot N dA/3.

The following are the complete time ranges returned by the 10-node quadrature. They are numerical diagnostics with a finite polar truncation.

| word | area range | total mean curvature range | Gaussian integral range | volume range | maximum Gaussian integral error |
|---|---|---|---|---|---|
| 0 | 0.02794383453919025 | 0.03015061035162958 | 8.843770160638087e-11 | 0.8093947023366184 | 5.782219147931755e-11 |
| 1 | 0.030217636894501965 | 0.0240662494517494 | 6.289813114790377e-10 | 0.7812368810885069 | 4.0307845949882903e-10 |
| 2 | 0.030760668351110354 | 0.023454293647077407 | 8.732570222491631e-11 | 0.7442192812254653 | 8.119016570162785e-11 |
| 3 | 0.03468212141132199 | 0.024642703684918388 | 3.045419205705002e-08 | 0.7554996265201037 | 1.5787879448225794e-08 |

The area and total mean curvature variations remain much larger than the accuracy required for a fixed full metric. For the current family, which has differentiable time dependence on the open time interval and strong C² endpoint limits, exact isometry would make both quantities constant. This statement does not assert a conservation theorem for every merely continuous path in the strong C² topology. R1812 gives the time-regularity distinctions. Volume is recorded as a geometric observable, with no imposed volume-conservation constraint.

The Gaussian integral approaching 4π is a useful consistency check on the spatial jets and integration. It supplies no uniform metric estimate or embedding certificate.

## Actual sampled normal balls

The audit constructs the full closed sampled cloud using both northern points and their central negatives. At every one of 17 uniform times, each sampled point is tested against the nearest sampled point to each of its two tangent-ball centers. The three tested radii are .32, .30 and .28.

The nearest-point search includes the entire sampled closed image and the source point itself. A negative margin detects a violation. A nonnegative numerical margin cannot certify all unsampled pairs.

| word | time | radius | side | distance minus radius | point separation |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.32 | -1.0 | -0.00021692616733987036 | 0.03518507893901085 |
| 1 | 0.0 | 0.32 | -1.0 | -0.00011255686600442072 | 0.15785571208817992 |
| 2 | 1.0 | 0.32 | 1.0 | -0.0002985633439302471 | 0.10047873995712853 |
| 3 | 0.375 | 0.32 | 1.0 | -0.00020516184354307798 | 0.06401185036627337 |

All four movies have an actual sampled violation at radius .32. The source and target indices and their Euclidean separation remain in every full output row. At radius .30 the second and third words have substantially fewer sampled violations, but this smaller diagnostic radius does not replace the required quantitative threshold. The curvature data independently exclude certification of the requested tube for these states.

## First variation and the corrected weight handling

For a true variation W of the closed material map, the geometric formulas under this sign convention are

$$
 \delta A=-2\int H(N\cdot W)\,dA,\qquad
 \delta\mathcal H=-\int K(N\cdot W)\,dA.
$$

Writing l, m, n for the actual second-form entries and delta=EG-f² gives the independent metric expression

$$
 \delta\mathcal H
 =\frac14\int
 \frac{n\,\delta E-2m\,\delta f+l\,\delta G}{\sqrt{\delta}}\,dy\,dq.
$$

A third calculation differentiates the actual integrand
(G l-2 f m+E n)/(2 sqrt(delta)), including the variation of N and all spatial second derivatives of W.

The first audit's auxiliary finite-difference test had a programming error. Its unpacking assignment replaced the one-dimensional meridian Gauss weights by the already scaled two-dimensional integration weights. The subsequent two perturbed integrals introduced an extra array dimension and mixed unrelated latitude rows. The resulting large finite-difference discrepancies are invalid. They remain in the original logs. The 13-time integral tables preceded that reassignment, each quadrature began with fresh weights, and the separate normal-ball tests were unaffected. The position solvers never used this audit variable.

The second native audit keeps its integration weights separate. It checks the scaling identity

$$
 \mathcal H=-\int K(F\cdot N)\,dA
$$

and the rotational identity integral K(F cross N) dA=0. At time .37 with 16 Gauss nodes and 480 angles, the four scaling discrepancies range from 3.20e-14 to 5.93e-12.

For the same genuine random coefficient direction, normalized by its actual maximum six-jet magnitude, the three returned mean-curvature variations are

| word | normal-speed formula | metric-cofactor formula | direct two-jet formula |
|---|---|---|---|
| 0 | -0.0021841129614934727 | -0.002184112961493549 | -0.002184112961493008 |
| 1 | -0.0018289588239152447 | -0.0018289588239154058 | -0.0018289588239136833 |
| 2 | -0.00030178964202831995 | -0.0003017896419740524 | -0.00030178964156446167 |
| 3 | 0.0004774249683613822 | 0.0004774249684545374 | 0.0004774249693007062 |

The direct central differences at physical steps 1e-3 through 1e-4 agree with these formulas to the displayed numerical accuracy. All seven tested step sizes remain in the output. Each perturbed position derivative is also compared with the exact linear coefficient field.

An additional independent meridian-position test evaluates the same map at y-h and y+h with h=2e-5. At ten off-knot latitudes, the first-jet errors are below 1.41e-8 and the second-jet errors below 2.91e-7. These are finite-difference checks of the actual position function. They are consistent with the second-order truncation error and are not interval proofs.

## Reproducible original returns

The [original integral and ball producer](../scripts/r1846-whole-integrals-and-balls.py) is preserved with its documented auxiliary-weight bug. The [correct variation producer](../scripts/r1846-closed-variation-calibration.py) retains the independent corrected checks. Both load the original R1838 definitions before their old iteration entry points.

The first [native run](https://github.com/Rogerhu12/math-research-public/actions/runs/48723679900) contains four artifacts named larger-whole-film-invariants-and-normal-balls-WORD-48723679900. The file whole-movie-integrals-and-balls.npz contains case, integrals, normal_balls and mean_curvature_variations. The last field preserves the rejected original auxiliary test.

| word | bytes | SHA256 |
|---|---|---|
| 0 | 4167 | d9cd480f6c7a73428751789fc37d09036e735eabe7372366e5ee5ea7bdc08c2e |
| 1 | 3935 | 3b9dda5d4b06920eb1b41c5bf1efcc4729b663fdcdc38e71e87ef7776583d3cb |
| 2 | 3901 | 0a402a3b1d46b3960eef05c11f25a80975219ea601fbdf6cce246a93dd78b958 |
| 3 | 4406 | 288b758d354bf92230069af5b19240ce572a45408b44c3d2b432f36bdda4c058 |

The second [native run](https://github.com/Rogerhu12/math-research-public/actions/runs/48725922812) contains larger-closed-mean-curvature-variation-calibration-WORD-48725922812. The file closed-mean-curvature-variation-calibration.npz contains case, variations, y, first_error and second_error.

| word | bytes | SHA256 |
|---|---|---|
| 0 | 1837 | 9ff02ad5edf319a6afd900e261ce2f5a715f5345b89d29cac8332818a6b95ef1 |
| 1 | 1856 | afc8e7c9da23825c6fffd806c3563c93070d685a3fd79f590f50f5b2da1945eb |
| 2 | 1848 | 9d63368f33cbfc155dd694eae1535d04daedbe73a94e368349b94632d8f26e07 |
| 3 | 1847 | 74cf80da59421f9381c4534e14660da6622f2bee8d8a7d27b787c4bc4c682f8d |

The complete original sources, all quadrature rows, all 102 normal-ball rows per word, and every calibration row are retained in the native artifacts. The audits add necessary geometric diagnostics. They do not close the fixed-metric or reach gaps.
