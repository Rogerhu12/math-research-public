# Actual moving spheres with fixed targets and whole spatial collars

[Previous spectral, collar and interposed-surface tests](./R940-getting-an-entire-closed-motion-in-one-conformal-class-from-the-five-control-disk-data.md).

## Reoptimizing all nineteen controls and their weighted tensor

**Numerical evidence.** Start with the actual arrow-1.npz from the [118-chord calculation](../results/R940-a-complete-thick-sphere-motion-on-118-affine-intervals-at-914-ppm.md). Use the same nineteen-control parametrization and the same weights $.69G_9+(.31/18)\sum d_jG_j$, updating the controls and hence the metric during fitting. The trial curve is the degree-18 polynomial in the physical maps. This is distinct from refinement with the old mixture held fixed. See [the native contractions and optimizer](https://github.com/Rogerhu12/math-research-public/blob/015c9ed9b357d90d37de47a650f76bea16e89893/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/015c9ed9b357d90d37de47a650f76bea16e89893/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48947193270, archive 16614777247 SHA-256 f9c3331cb5892810df7c8d9144b4904f874ade4984d375e2532122bedc94eb9c. Both native versus vectorized relative gradient discrepancies were below $3\cdot10^{-13}$. The packed position variables number 17475. Two fitting phases each use two L-BFGS runs with a newly chosen preconditioner for each phase.

All reported peaks are on a separate grid of 240 first-half times, 213 angles and 420 radial positions. The comparison uses the actual current metric at every evaluation.

| phase | spectral peak in ppm | maximum focus | SHA-256 |
|:--|--:|--:|:--|
| input | 814.8870 | .99216257 | d42e47d6f1adba6dd8cfc9d06b4b595509417b6bf1fabe0e03ceaf07a2a23544 |
| arrow-0.npz | 568.6207 | .99774376 | b0c2ee1576c7e900eb12c8ffd39c9d7e050ebca0be3e73f6932d203285f8d399 |
| arrow-1.npz | 520.3196 | .98963788 | 9f21c3441e6174a1c6d46c9ae5f32be4f1de24abe23c791445a54b2edb08e0b8 |

The last output has sampled initial radius 1.49333605, initial axis gap .89711524 and its worst tensor sample is at the initial time, $v=.20355221$, $\phi=.41685905$. This is a useful new source for comparing a full time polynomial, Hermite segments and physical chords at fixed controls. An all-time and all-material enclosure is needed even for the current error.

## Three short physical branches with the true mark increment imposed

**Numerical evidence.** Use the five-level solution at 5.38 ppm and its unchanged full reference. Use the same free-pole correction space as in the [previous quartic insertion](./R940-getting-an-entire-closed-motion-in-one-conformal-class-from-the-five-control-disk-data.md#inserting-two-times-in-the-frozen-five-pose-problem-with-free-pole-curvatures), now in increments from one actual existing sphere. For the vector of the signed intercept difference $m$ and regularized positive normal matrix $H$, use
$$
          z=H^{-1}m/(m^t H^{-1}m).
$$
Predict by the change of the desired difference times $z$, including the quadratic correction with its $z$ component subtracted to keep the mark. Subsequent updates and accelerations use $(I-zm^t)H^{-1}$. Reassemble at the current trial and use the spectral and focal projection search with this constraint. The final scalar difference is tested to within $10^{-10}$ in floating point. There are 15120 new position variables per trial.

See [the constrained branch continuation](https://github.com/Rogerhu12/math-research-public/blob/f829f9e41791980138f86fd96d41631a5e446ab4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f829f9e41791980138f86fd96d41631a5e446ab4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48968201123, archive 16614369731 SHA-256 22e97e58588da94c1fe177604d8ddc172340b80f694c1d3c110faae7540380c3. Identifiers 0, 2, 1 correspond to the initial, middle and quarter positions. Their starting marks are .89645114590345, zero and .53392294713738. Each row gives the independent selection grid's peak and focal value for a physical shape at that mark, with output walk-$i$-$j$.npz. The whole correction relative to the anchor is stored in each file.

| $i$ | $j$ | signed increment | ppm | focus | SHA-256 |
|--:|--:|--:|--:|--:|:--|
| 0 | 0 | -0.00075 | 9.3839 | 0.995404 | 2583db8e463797aca49dbe7f800a44c69fc38e180252ff2c63500e4956535368 |
| 0 | 1 | -0.0025 | 39.4841 | 1.008985 | 908372a3e8f8b04c61d7884a784cf636970bff7d21213aa778e9dc3cdd499929 |
| 0 | 2 | -0.006 | 82.9210 | 0.999256 | 5f7416596d9838e195c569638895f8df03459c3c77945f963f9f308b804a90b9 |
| 0 | 3 | -0.012 | 198.2815 | 1.004342 | 8f6fae37ca76122145a0365ea53b807a795c576b1754830cd830fc7067b0248d |
| 0 | 4 | -0.022 | 1234.2374 | 1.077731 | ca80f7d64667eaee35d591f8b42ca6b5a11fb4a1a64f0cc023614b5089ca9a99 |
| 2 | 0 | 0.00075 | 5.5313 | 0.993474 | 9f2d4c36134f4987a6f921202251f3718c1fcb30b3f723448a31fd2970a17314 |
| 2 | 1 | 0.0025 | 22.0274 | 0.993457 | a9375c7c37690a77a4d1bbbbf99059fd72a7458ecbc9e6e0a4a8939567f00987 |
| 2 | 2 | 0.006 | 39.2612 | 0.996625 | 5ec91acab5b2e29d631925524df95678ad016fa5f0a775b5735893eee488e605 |
| 2 | 3 | 0.012 | 61.4600 | 0.995103 | ed4434131d9377bf78a9de5b8a2b1bd2bb343f5f93962e73884e4673581c7fbc |
| 2 | 4 | 0.022 | 105.2557 | 0.999289 | 175911129623bd243132ffab4514f8bb577aaefd733c7601a0d15c5e13f9f302 |
| 2 | 5 | 0.037 | 147.0579 | 1.007300 | 3a7edd86278f3521b4ce573c46e1c56f223f348d4caf510e7112d288b9ff1564 |
| 2 | 6 | 0.061 | 204.0567 | 1.026613 | e8238890aa1386fce6a6ca1c05d5f4100dcbd371e24db89cc4107df7aa72562c |
| 2 | 7 | 0.094 | 316.1571 | 1.021023 | b4551156845d5abdce2d188d38543dd6ce2dc8be35e3ab8f4f12d5e953e4e896 |
| 1 | 0 | -0.00075 | 4.3571 | 0.994527 | 4c09e6dc119f6cc19bee4f0b2758988c8d05c02c4f8f187f33bcf93617471c98 |
| 1 | 1 | -0.0025 | 7.2794 | 0.994978 | 2adc751daa0f1c483104be78f56e6d91e8a7650d80d709519809279dea929db4 |
| 1 | 2 | -0.006 | 16.0467 | 0.994957 | 2917b5177b4d2d2ed1ee8636effefbd479fada1098893568a0e00837012d9e56 |
| 1 | 3 | -0.012 | 30.5268 | 0.994810 | cedc2394a0eeb16d3041964ba581e247abf4aa6e5a3653b2948241838e561ab8 |
| 1 | 4 | -0.022 | 55.4727 | 0.996974 | b45c995cfa73eeb1d42365131e41ec9b63ee87f767c0014afdc2ac1599d7fc2f |
| 1 | 5 | -0.037 | 106.8326 | 0.999428 | 121345041a52064ae52d51ae369e97a0608139f4371043ebf6673cb962369caa |
| 1 | 6 | -0.061 | 232.8743 | 1.024024 | 3a41ff7aa2dbfb017d07734508aa8630ce5ea7b13a03a3c0553d456520309914 |
| 1 | 7 | -0.094 | 252.5502 | 1.042541 | e1b8478dfb0f8eb6517f636333a8b78e8dfaf006f697ab20db260d0ada35322f |

The first quarter-branch step reaches a distinct true mark while its sampled error falls from 4.647 to 4.358 ppm. The middle branch gets to +.012 at about 61.5 ppm without a sampled focal excess. The initial branch already fails the focal test at the second station and has a height sign failure near the pole by the fifth. Neither the spacing between consecutive stations nor the entire surface is certified in this calculation. Larger changes need more than the first tangent predictor, particularly for the initial branch.

## Holding the reoptimized tensor fixed across actual temporal interpolants

**Numerical evidence.** Use the preceding second file arrow-1.npz, all nineteen positions and the same positive weights. All the following interpolants are evaluated against this very same tensor. See [the phase comparison](https://github.com/Rogerhu12/math-research-public/blob/bc148d895b2f856c514879b572b5b62ab14e4b8e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/bc148d895b2f856c514879b572b5b62ab14e4b8e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48969927817, archive 16615072736 SHA-256 3e5b581aaab37eade47b03f6f9e1273e82e98de99326f95201dc45b1397a4f11, limits.json SHA-256 c3b241124949e7a10bc022d6d2dcb953a37ca90d01bce551b36728ed77ff2a61.

On the first half choose $n$ intervals at $t_j=(1-\cos(j\pi/(2n)))/2$. Interpolate the full physical polynomial by cubics with its true position and time derivative at both ends of every interval. Test at eleven equally spaced times per interval on 95340 sites per octant, with $R=.298685$. For the separate chords use a greedy variable time lattice with denominator 8640 followed by the same separate spatial checks and six subdivisions of each chord. The reflected half uses the quarter exchange. Values are rounded for display.

| time construction | half-interval count | sampled peak in ppm | focal ratio |
|:--|--:|--:|--:|
| Hermite | 9 | 2233.7425 | 0.9961159 |
| Hermite | 14 | 701.4200 | 0.9841811 |
| Hermite | 19 | 538.3646 | 0.9853798 |
| Hermite | 24 | 520.6976 | 0.9869806 |
| Hermite | 31 | 520.6976 | 0.9870036 |
| chord | 71 | 560.2760 | 0.9849692 |
| chord | 61 | 602.6515 | 0.9860003 |
| chord | 53 | 671.0923 | 0.9866238 |

The sampled Hermite error stabilizes above 520 ppm, close to the initial material error of the polynomial itself. The other components of the geometric checks retain the required signs on this grid. Further time subdivision alone at the very same initial position cannot alter that initial discrepancy. The direct whole-time check should retain the actual degree-18 coefficients, and subsequent spatial improvement should keep this target fixed.

## Seventh correction on the same five-sphere center

**Numerical evidence.** Use [the seventh-layer projection](https://github.com/Rogerhu12/math-research-public/blob/f94716cba53ad683fbfe063a5519056619666f11/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f94716cba53ad683fbfe063a5519056619666f11/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48967521447, archive 16615797495 SHA-256 1644db6f5d86a3c54915bb7db705f417e4a0e4a8bf28b2b599224521bc8b8f5d, local-0.npz SHA-256 3b67253f6f61b73fdf4452e578e7a647aa20f2849f71162634816c9eb49e0c18. The second input is the sixth-layer file, SHA-256 c6b31afcca687604b5dda68769ffd0e876d3db96f408309398e4b6fbcaf6683a. The first six levels and the unmodified parent remain exactly as supplied. This update has a zero middle block. As in the preceding two-sided projection, the signed strain matrices are projected by clipping both eigenvalues separately. Curvature tests are linearized for both principal signs and included in each projection. The new grid has 210 angular spans per quadrant, 630 training subdivisions, 98,856 new scalar unknowns for each of the two noncentral independent poses, and nominal focal target .9932. There are 498,490 training sites and 1,565,148 finer sites per independent fundamental disk. The latter grid participates in step selection.

| pose | input peak ppm | new peak ppm | new focal ratio |
|--:|--:|--:|--:|
| 0 | 3.22239 | 2.90059 | .994106 |
| 9 | 3.22416 | 2.59062 | .994967 |

The initial radius on the finer test is 1.493016573 to within $10^{-9}$, with positive-intercept difference .8964516174 to within $10^{-10}$. The peak at pose zero has moved to $v=.032744$, $\phi=1.51300093$ on this grid. The signed curvature limits remain useful during actual accepted steps. In particular the second accepted step at pose nine approached .9994375 before later moving back below .995. This is still a finite test at five times, with no enclosure of the new spatial fields and no path estimate.

## A third projection at seventeen times on the fixed sixteen-gap reference

**Numerical evidence.** Use [the signed strain and curvature solver](https://github.com/Rogerhu12/math-research-public/blob/5de1c608ab31d8a867fabb429c7a173dcc7a9e95/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5de1c608ab31d8a867fabb429c7a173dcc7a9e95/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48969104229, archive 16616091789 SHA-256 4e5a6bb9ca6f85038411001d005dc68c71f598bb5b65568240f4bea10342eecb, local-0.npz SHA-256 614038f44aca8fe6b670021bbe94e1c11a74f5561c396517e326ef49c28d8d1e. Start with the two levels of the [282 ppm closed positions](../results/R940-seventeen-complete-spheres-at-282-ppm-with-the-corrected-middle-metric.md), preserving their entire middle surface, including all its coefficients on the waist. Append a zero middle block and optimize the eight independent noncentral disks separately with two eigenvalue signs, nominal focal ratio .993, and the additional initial mark and radial terms. The appended angular level has 80 spans per quadrant. There are 118,090 training and 311,640 finer sites per fundamental piece. The latter sites participate in step selection. Reprice both old and new fields at the latter sites, with ppm values rounded to the precision shown.

| label | old ppm | new ppm | new largest absolute focal ratio |
|--:|--:|--:|--:|
| 0 | 256.1940 | 115.5628 | 0.9939899 |
| 9 | 218.5849 | 48.7175 | 0.9932005 |
| 14 | 212.0341 | 54.0619 | 0.9930346 |
| 4 | 210.3069 | 62.6437 | 0.9935114 |
| 2 | 221.2694 | 78.2178 | 0.9940208 |
| 6 | 204.0581 | 50.8122 | 0.9937286 |
| 11 | 207.5242 | 44.6444 | 0.9954148 |
| 16 | 181.8209 | 36.6330 | 0.9914362 |

The common center remains exact by construction. All eight corrected selection peaks are strictly below even the smallest preceding noncentral selection peak. On this grid the initial radius is about 1.49319648, the axial difference about .896540106, and the largest new strain occurs at $v=.000956$ near the waist of label zero. Continuous material tests are being run separately. The two older temporal bridge fields in each gap cannot simply be cited for this new path. Keeping the same two fields and changing the endpoints adds an affine physical position in time, whose cross terms can change both the strain and the focal bounds.

## Changing the middle or increasing the phase grid does not by itself keep the tube

**Numerical evidence.** Two comparisons to the 282 ppm control poses and their 764 ppm cubic interpolation were completed.

* [The movable-center solver](https://github.com/Rogerhu12/math-research-public/blob/5a12aeec93811bccbc0a086fe3846b499a90a2a8/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5a12aeec93811bccbc0a086fe3846b499a90a2a8/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48964105208, archive 16616546254 SHA-256 9187b97562011a0bda7ff2ab1fcf28f802ae5a890c09f97e93dcd226166baa58, local-0.npz SHA-256 ad008432f110d699b7b0f98b063a43f10d5a17584496c1c8454594402ba71f97. The third field now has 60 angular spans per quadrant, 12 more radial cuts than the second one, and an unlocked central block. On the 334,020-site check the full metric peak drops from 256.256 to 185.749 ppm, but the largest absolute focal ratio at pose zero rises from .989873 to 1.000550 at the equator, angle .2743514132. This is a different central metric and cannot be counted toward refinement of the original one. It has a worse selected peak than the separate three-level frozen calculation on its own finer grid.
* [The denser-phase solver](https://github.com/Rogerhu12/math-research-public/blob/111811c319f656c17ed11cd22588bf31c2f7eb1f/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/111811c319f656c17ed11cd22588bf31c2f7eb1f/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48966984757, archive 16616409803 SHA-256 612227f63ff17685332d30d699ae07c52dde08ebffc46b496b863c42485aa3d0. This keeps every two-level endpoint, its common central metric and the cubic port fields. It updates the four additional time fields of each quintic using 15 and then 21 interior phases. The check has 321,860 material sites and 46 phases per interval, including the endpoints. All eight output files are listed below.

| output | gap | sampled ppm | focal ratio | SHA-256 |
|---|---|---:|---:|---|
| res-0.npz | 0–2 | 390.165 | 1.0361485 | 5d68459c70dd2e70d144678e54a0a75b388cf6b00448207471c60c2402cf28b2 |
| res-1.npz | 2–4 | 272.699 | 0.9998518 | ada6bc9da52e69048b0b9c8d46e5aa9d80b9fc8c0c52390431b030a19343cf6f |
| res-2.npz | 11–14 | 232.191 | 0.9939275 | e8119ac5f21720d3ebdf3dd5739bcac568fb8aab24151bcba7d05de0823afb09 |
| res-3.npz | 9–11 | 241.374 | 0.9939275 | c47b416cd33ee7d9ec1418d33ae082f809344351480e1f7d1e019be0a852cb4b |
| res-4.npz | 4–6 | 253.108 | 0.9886875 | a8ae279b4c5daab877c9fe1ce6a18763a08bc5b23bd3610d12b520e2ee506542 |
| res-5.npz | 16–18 | 182.185 | 0.9872921 | d7f5212666655f797a32feff6f3de8170b7a638a134514a474c4c755dea76b37 |
| res-6.npz | 14–16 | 228.407 | 0.9902792 | 1528d320f6100342e4367497ab7a632b5f711c174b44fda6e40a90e90145a2f6 |
| res-7.npz | 6–9 | 234.847 | 0.9883875 | da162fd0dcdcf0ab0a6032e28b2d85c6734c8d7ae72d0fcb2337ed3c05215483 |

On the first gap the dense check of the starting fields gave 256.279 ppm and 1.031719. The updated fields gave 390.165 ppm and 1.036149, with both violations concentrated at the waist. Even on the final training phases the latter focal peak was about 1.02930. A denser incidence of time points does not repair this soft-penalty fit. The actual three-level quarter-node trial instead carries its own curvature constraints. Its initial unoptimized affine interpolation of just the new endpoint increments is itself far from adequate. At one quarter of the first gap its measured strain was about .002189 with focal ratio 1.04744 in the initialization of run 48973063748, which then stopped on a missing test-grid threshold before completing a fit. The rerun applies the same threshold to both grids.

## Independent updates of the actual polynomial at 37 times

**Numerical evidence.** Use [the material correction and in-gap repricing](https://github.com/Rogerhu12/math-research-public/blob/b9fbe79749a5de0b9af6181e48bb41e9a5d32ae4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b9fbe79749a5de0b9af6181e48bb41e9a5d32ae4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48972694052, archive 16617235713 SHA-256 6242606d1f421bdbb3b0bf0e2aab167599ddb8ebf6bfcf11e177aa21c01f4504, adjust-0.npz SHA-256 c3f31f4b7d27fc2cdec14257aa10511d9375ed68701625557343efbd507d663c. The parent is the second optimized arrow-1.npz, SHA-256 9f21c3441e6174a1c6d46c9ae5f32be4f1de24abe23c791445a54b2edb08e0b8. Its polynomial $X(t)$ and tensor $g=.69G_9+(.31/18)\sum_j w_jG_j$ stay fixed, with $w_0=w_{18}=1/2$ and the other $w_j=1$. The full polynomial, including the angular and meridional jets, is evaluated before adding the new corrections. At $t_i=(1-\cos(i\pi/36))/2$, $0\le i\le18$, use 60 angular cubic spans, 9,351 coefficients for every ordinary pose and 4,701 for the symmetric middle. Project the positive and negative strain peaks and the signed focal constraints. Extend the other half by quarter exchange. The chosen grid for acceptance includes a 169,494-site test in the fundamental piece. Here are the peaks in ppm rounded to the nearest unit.

| $i$ | before | after | selected focal ratio after |
|--:|--:|--:|--:|
| 0 | 521 | 380 | 0.995155 |
| 1 | 473 | 281 | 0.994412 |
| 2 | 461 | 266 | 0.996379 |
| 3 | 463 | 264 | 0.999441 |
| 4 | 474 | 257 | 0.998205 |
| 5 | 458 | 249 | 0.998820 |
| 6 | 467 | 250 | 0.995107 |
| 7 | 481 | 306 | 0.994902 |
| 8 | 485 | 295 | 0.997475 |
| 9 | 486 | 304 | 0.996826 |
| 10 | 494 | 291 | 0.993514 |
| 11 | 484 | 269 | 0.995429 |
| 12 | 492 | 220 | 0.995800 |
| 13 | 488 | 271 | 0.994819 |
| 14 | 490 | 280 | 0.996263 |
| 15 | 491 | 217 | 0.995407 |
| 16 | 470 | 231 | 0.992724 |
| 17 | 469 | 175 | 0.992870 |
| 18 | 120 | 44 | 0.979593 |

The first pose on this grid has outer radius about 1.49343552 and axial gap .89670030 after the update. For the entire path take $X(t)+(1-s)D_i+sD_{i+1}$, $s=(t-t_i)/(t_{i+1}-t_i)$, and test all the same sites with nine subintervals per gap. On the unperturbed path the largest strain and focal ratio are .000521083 and .988786 rounded up. On the corrected path the strain rises to .00276244 in the interval starting at index 13, at $s=4/9,v=.128328,\phi=.50650167$. The focal ratio reaches 1.01897 in the interval starting at index 14 at $s=4/9,v=.114536,\phi=0$. Thus every one of the node peak improvements is compatible with an actual deterioration of the interpolated path. In particular the intervening error cannot be assigned to chord interpolation of the parent polynomial. The two physical alternatives under test are further midpoint corrections and a common line search for the entire time spline.

## Real midpoint corrections on the degree eighteen motion

**Numerical evidence.** Keep the nineteen-control physical polynomial $F(t)$ and the original mixed target of the [610 ppm bound](../results/R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md). On the first half of time use the same nineteen independent offsets $A_i$ as in the preceding 37-time calculation. The other half is obtained by the signed symmetry. The center offset is lifted to the ordinary basis by the diagonal Gram of the signed-copy map, with a coefficient reproduction check to $10^{-14}$. In each of the 18 gaps test
$$
 F(t)+(1-s)A_i+sA_{i+1}+4s(1-s)B_i,
 \qquad t=t_i+s(t_{i+1}-t_i).
$$
We fit the 9351 real coordinates of $B_i$ separately to the middle position on the same metric, with both signs of the focal constraint. Over the 18 fitted midpoints the check set gives at most $305.798$ ppm and focal ratio below $.993557$. Reprice all fields at $s=j/20$, $0\le j\le20$, including the original polynomial at the true physical time. Without the last term the largest sampled error is $2783.488$ ppm in gap 13 at $s=.5$. With the last term it drops to $1161.187$ ppm in gap 17 at $s=.2$ but the focal ratio **rises** from $1.019002$ to $1.057102$ in gap 11 at $s=.75$ (new worst, radial coordinate zero, angular coordinate $1.52591643$). Gaps are numbered from zero. The new term alone is unsuitable. The time constraint must influence the update, for example through a common step restricted by all intermediate surfaces.

[Fit and evaluation](https://github.com/Rogerhu12/math-research-public/blob/fc7e663fb2cffe9957d0dde1bf40f5d4965d2a04/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/fc7e663fb2cffe9957d0dde1bf40f5d4965d2a04/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48975469548. Output `centers-0.npz` SHA-256 be4c17a8df60059e147163dc44d1707d168e8ff867c8576fdee2e9712a19b31c, archive 16618635985 SHA-256 80870929516de1e01e60f9014e414734aaa75d8c43203b1250bc61c80c225571.

## All eight joint steps decrease the peak on the fixed temporal grid

**Numerical evidence.** Retain exactly the [nineteen physical controls and weighted metric](../results/R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md). The actual maps on the first half are
$$
           F_{\rm old}(t)+\sum_{\ell=1}^{9351} a_\ell(t) B_\ell
$$
where the spatial basis is the reflected tensor cubic of the preceding update, with 60 angular subintervals and the 53 radial intervals in the input. These are physical corrections **after** applying the scale to the original map. Each $a_\ell$ is the interpolating not-a-knot cubic in physical $t$ through $t_i=(1-\cos(i\pi/108))/2$, $0\le i\le54$. The last vector vanishes. Continue by the mirror and quarter exchange for the second half; this preserves the original middle and gives continuity in spatial $C^2$.

The same updates are used on all independent positions. Approximate both signed focal inequalities by projecting the linearization on the upper half-line constraint for each signed eigenvalue, ramping the multiplier in the ratio band $[.949,.972]$. In addition to the equatorial intercept difference penalty, include **the same initial ray rows at every time**, testing the displacement on rays whose initial norm exceeds 1.4922 against a radial budget based on 1.493359. These rows precondition the motion and do not substitute for the initial radius or any full geometric test. At each iteration apply one goal ratio, common regularization and iteration count to all time labels, scale the first-order proposal by $u^2(3-2u)$ with $u=\min(1,(.5-t)/.042)$ and its second-order lift by the square. Use one line step for the whole array of splines and reprice the true metric, focal and embedding indicators at each intervening quarter step before accepting a decrease.

On the 217-time first-half grid with 131175 material sites per time, the peak in ppm is 521.3908, 515.0808, 488.2053, 442.2933, 411.2724, 393.2515, 382.8636, 369.8605, 369.8369. Step fractions were 0.083, 0.28, 0.46, 0.46, 0.28, 0.153, 0.28, 1. Reprice the final spline on 649 times. The largest sampled error is $369.882$ ppm near $t=.0376452832$, radial coordinate $.433316$ and angle $1.04486006$. Largest signed focal ratio $.992011$ for $R=.298772$, vertical margin $.129709$, cylinder margin $.162796$, sampled initial radius $1.493389$ and intercept difference $.89711254$. The earlier changes at the nodes had lost the tube between them. Here the recorded joint checks pass. Full intervals remain to be checked. A separate candidate obtained by four-point interpolation of the whole physical position on each span is a **different** curve and must be checked as such.

[Joint solve](https://github.com/Rogerhu12/math-research-public/blob/353c95ca5396aaf113f796516dc1baaa2c1b7ca3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/353c95ca5396aaf113f796516dc1baaa2c1b7ca3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48975664975. Output `tangent-0.npz` SHA-256 90a4a9579dbff823814138fed2141abf775858b41328a910ca4a2da1c47032ef, archive 16619300918 SHA-256 73169a0869d3c8b98e3771e91173f4b835d9a3672795b30a060a23adea910fb1.

## Sixty-five sampled whole positions with the seventeen-position metric

**Numerical evidence.** Here the comparison surface is the [fixed corrected actual center](../results/R940-seventeen-complete-spheres-at-282-ppm-with-the-corrected-middle-metric.md) of the [sixteen-gap motion](../results/R940-one-thick-closed-sphere-motion-on-sixteen-cubic-time-intervals-at-764-ppm.md). Use the eight new independent noncentral positions in [the third projection](#a-third-projection-at-seventeen-times-on-the-fixed-sixteen-gap-reference). Keep the two older bridge vectors $A,B$ in each gap as starting data. Thus for new endpoints $X,Y$ we begin with
$$
        P(s)=(1-s)X+sY+4s(1-s)(A+(2s-1)B).
$$
At $s=1/4,1/2,3/4$ independently solve for new spatial offsets, with 16548 unknowns each and both focal signs, using the 80-panel correction space. Use the signed reflection to restore the other half. The 24 fitted positions on the first half have check peaks at most 128.458 ppm and focal ratios below .995230 over 269360 sites. The earlier seventeen positions are retained. Re-evaluating between these new positions matters. In the next table, interpolate **offsets** with zero endpoint values by straight lines or natural cubic splines on this single gap and add to $P(s)$. Re-evaluate $s=j/40$, including all five knot positions of each gap. Error units are ppm and all numbers are rounded.

|Pair|Fitted interior peak|Starting curve peak|Linear peak|Linear focal|Spline peak|Spline focal|
|---|---:|---:|---:|---:|---:|---:|
|0–2|128.458|2800.307|781.908|0.997441|1018.045|1.070242|
|2–4|77.290|1453.263|451.263|1.000232|415.032|1.061321|
|11–14|52.072|1574.480|408.881|1.003231|334.105|1.014265|
|9–11|66.289|3249.098|433.463|1.022014|359.288|1.012982|
|4–6|63.208|1132.721|147.722|0.996106|108.599|0.996583|
|16–18|33.122|610.653|726.494|0.991513|648.687|0.996185|
|14–16|40.903|1682.884|344.350|0.993188|237.877|0.996955|
|6–9|56.781|979.746|112.892|0.993891|90.702|0.993891|

The two gaps 4–6 and 6–9 pass the sampled geometric checks for both interpolations with peaks below 148 ppm. In contrast neither interpolation of the offsets preserves the full set of gaps. Rebuild from the actual short chords of consecutive corrected positions.

[Interior solves and interpolation](https://github.com/Rogerhu12/math-research-public/blob/5079614698746a160f311087319fc7c87175b8f6/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5079614698746a160f311087319fc7c87175b8f6/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48974729167, archive 16619333440 SHA-256 3333b3aa54d91bd271804064e4bac09fb368306274a1f5eb7440bd337c95a633. The parent port vectors are taken from the eight files in the sixteen-gap proof, in the order recorded in the input. SHA-256 values in output order for quarters-0.npz through quarters-7.npz follow.

- 0 (0–2) a54c2818b11197238313824407440bedd3324844db1cda410ea3cfc391859df0
- 1 (2–4) 12b21254c8e24654426e112e8e432bd7f4bb55a8b0890a9feb71767adf87bd12
- 2 (11–14) 53cdef1c9cb86579a165a4f637aba967335670c15157bbb46408b9c08e068556
- 3 (9–11) 7db425c1f8625efb19758da6abbe609a5282a9750c0175d9f19d2dc5fdca6639
- 4 (4–6) af36922be839e3a5dcad12b6ef3b5406bcb390d22fed90d3aa7305670fb492e6
- 5 (16–18) a9588453e3ec2da0505ba3c407edb54dabf1945bfa513d3b74fe408fcffa4a3a
- 6 (14–16) 3e42d13ba465d005be5b801ee274235c549ed76c6976a87135a104274cba566e
- 7 (6–9) b267f2f710553a2118739bcce065a6173c1775d01611a84f36763178bfb938b4

## Eighth projection on the fixed five-position target

**Numerical evidence.** Keep the exact center of [the five-pose six-level proof](../results/R940-five-entire-spheres-at-3-65-ppm-after-a-third-strict-decrease-on-one-unchanged-metric.md) and continue from the seventh correction. Use the same two signed focal tests in the split projection on a new radial and angular tensor correction, now with 252 angular spans per quadrant, 148 additional radial knots relative to the original data and 357144 entries in the new packed vector, including the frozen block. On the selection grid of 2178540 sites per pose, reprice the parent and the update at precisely the same sites. The following results are rounded. Center and reflected copies follow by construction.

|Independent pose|Parent peak ppm|New peak ppm|New focal ratio|
|---:|---:|---:|---:|
|0|2.904458|2.658851|0.9942151|
|9|2.613327|2.362311|0.9960657|

The new initial radius on that set is 1.4930162534, the physical intercept difference is 0.89645169897 and the focal test uses radius 0.298654. A new spatial enclosure is needed to compare actual suprema. No whole-time conclusion is inferred.

[Signed solve and re-evaluation](https://github.com/Rogerhu12/math-research-public/blob/c977ab6b1d4ccb50dd817b038ad6e6723e362575/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c977ab6b1d4ccb50dd817b038ad6e6723e362575/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48972927722, archive 16620390349 SHA-256 9560631988b61bbb7722407ebdf0d03299f2236c56da1a2d3c03b4080dcc57fe. Output local-0.npz SHA-256 1306aa3907310397c06a07b867117e7776503081f247afc8b3c9072ac833b948.

## Fourth projection at seventeen times on the unaltered center

**Numerical evidence.** Keep the exact center of [the seventeen-pose two-level proof](../results/R940-seventeen-complete-spheres-at-282-ppm-with-the-corrected-middle-metric.md) and continue from the third correction. Use the same two signed focal tests in the split projection on a new radial and angular tensor correction, now with 120 angular spans per quadrant, 60 additional radial knots relative to the original data and 308940 entries in the new packed vector, including the frozen block. On the selection grid of 588744 sites per pose, reprice the parent and the update at precisely the same sites. The following results are rounded. Center and reflected copies follow by construction.

|Independent pose|Parent peak ppm|New peak ppm|New focal ratio|
|---:|---:|---:|---:|
|0|115.235223|96.156446|0.9947771|
|9|50.660931|37.184376|0.9934681|
|14|53.432582|31.762748|0.9963719|
|4|64.628568|47.261555|0.9947372|
|2|80.341806|76.463025|0.9943320|
|6|52.149984|25.029855|0.9963847|
|11|47.078807|32.000109|0.9949085|
|16|37.391528|20.599278|0.9933370|

The new initial radius on that set is 1.4932138535, the physical intercept difference is 0.89648556132 and the focal test uses radius 0.2988. A new spatial enclosure is needed to compare actual suprema. No whole-time conclusion is inferred.

[Signed solve and re-evaluation](https://github.com/Rogerhu12/math-research-public/blob/d88367f4327c20419b80f250f57f275729ad25db/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/d88367f4327c20419b80f250f57f275729ad25db/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48976809621, archive 16620128550 SHA-256 132c44cc279ee8ffecd83669fb6b069736f2e7ea57d98bac9105504a8fed0d5d. Output local-0.npz SHA-256 9fc656368ca501aac102a496956fbac899ac980b30d701db7304a7bba2089a77.

## Both polar and waist tests at degree 52 on the older fixed mixture

**Numerical evidence.** Starting at the [degree-44 output](./R940-getting-an-entire-closed-motion-in-one-conformal-class-from-the-five-control-disk-data.md#keeping-the-same-mixture-through-degree-44-with-a-separate-polar-angle-and-time-test-on-the-waist), leave the .31 mixture of the original nineteen controls and the waist data unchanged. This is the reference of the 118-interval construction, distinct from the newer mixture used for the 610 ppm estimate. Include a second dedicated polar sampling term in the spatial and temporal adjoint in addition to the separate waist grid. Compare the two updates on the same new grid including 231 angular subdivisions and 14 sites per evaluation span. The first update worsens the metric peak despite improving the polar focal maximum.

| Time degree | Modes per coordinate | Metric peak ppm | Focal ratio | Initial radius |
|---:|---:|---:|---:|---:|
|44 input|26|630.990748|.99376928|1.49335576|
|44 revised|26|632.722670|.99292601|1.49340001|
|52|29|618.501940|.99387394|1.49340209|

The final extra waist and polar terms give sampled peaks of 520.351 and 464.159 ppm respectively. The larger full-grid peak has migrated to the initial time and radial coordinate .04662511, with polar-angle coordinate .18359957. The initial intercept difference remains .897072724489. The slight increase of the focal maximum remains below one on this grid at radius .298772. This still needs the exact dependent jet reconstruction for rigorous use; the improvement is much smaller than that obtained from the fixed new nineteen-control mixture with a local time-dependent spline.

[Polar and waist solve](https://github.com/Rogerhu12/math-research-public/blob/18453b3c16d9e54e2869ec1217272e71ba3cc133/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/18453b3c16d9e54e2869ec1217272e71ba3cc133/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48962231976, archive 16621615366 SHA-256 a2d22ad03682c1832471c5fdb84df0ea4a3a7b063a19be88b87a27c89dfb595b. The two output SHA-256 values for degree-0.npz and degree-1.npz are 9365de91b97589d5c89f3f5ff407bf53baa6246bf22ed806b3776b5a1df40c4c and ee1f4ded3a8740811d028938dedab749c02bdc2dcbb94c9dfe9ab1598fa13373.

## A second temporal grid with eighty one first half spans

**Numerical evidence.** Keep the same nineteen-control motion, metric and 9351 basis vectors. First reprice the four-point cubic surrogate of the 54-span input at $0,1/12,\ldots,1$ in each span with 155661 material points per time. Its worst sampled error is 369.849905 ppm on span 13 at $5/12$, focal ratio .992809461 at the increased $R=.298832$. This surrogate is the input of the separate continuous test.

For the new 81 spans evaluate the former correction at $t_i=(1-\cos(i\pi/162))/2$, $0\le i\le81$, then interpolate on the new abscissas. The base map still has degree eighteen. Use common trial steps at 81 positions, the new .021 middle damping width and the ray price at 1.493607. On 244 time slices the input peak is 369.811325 ppm. The six accepted rounds have step fractions .28, .153, .28, .153, .46 and 1 yielding 358.748441, 355.674098, 351.938651, 351.937996, 347.142873 and 347.142872 ppm. The last gain is below a meaningful accuracy threshold. Rounds indexed 1 and 5 rejected all steps.

At 730 time slices, still 155661 sites per slice, the sampled maximum is 347.165787 ppm at $t=.0379722223$ near radius .433316 and angle 1.039324. The initial intercept difference is .897110298, sampled radius 1.493526603. The maximum focal ratio .997644284 lies on the initial pose near radius .08663 and angle .2421152. This location is separated from the present material obstruction. The height and cylinder indicators retain sampled margins above .127 and .162. The focal margin shrank considerably, so the next update must control it. No continuous bound follows from this table.

[Second joint solve](https://github.com/Rogerhu12/math-research-public/blob/db6cc82a77d75f704b474b18f8ae2e7e07189175/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/db6cc82a77d75f704b474b18f8ae2e7e07189175/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48979827372. Output `tangent-0.npz` SHA-256 e3097620df0897d016b629196eb07b9eb9050b19de7025f8fc03981539abb3d1, archive 16622070166 SHA-256 3553271b088698ad2ad0faa148b10fa9945bc1fa6acb72b55ac66a0bbd7ecd22.

## Independent short cubic corrections between actual quarter positions

**Numerical evidence.** Connect each neighboring pair $X,Y$ among the 65 already corrected whole poses by its physical straight chord $L(t)$. On each first-half quarter gap compute a fresh position correction $M$ at the chord midpoint, then start the two third-point solves from $(8/9)M$. With resulting corrections $A,B$ put
$$
 P(t)=L(t)+4t(1-t)(U+(2t-1)V),\quad
 U=9(A+B)/16,\quad V=27(B-A)/16 .
$$
These are new physical vectors on the grid with 80 angular intervals, 16548 columns. All endpoint corrections vanish, all spans use the same middle metric. Use the true inherited quarter positions, including the earlier cubic control terms. Also test $L(t)+4t(1-t)M$. Each short gap is sampled at $j/14$, $0\le j\le14$, with 269360 material sites. Here $R=.298648$. Per old half-gap the worst errors in ppm and largest absolute focal ratios are as follows.

| interval | chord ppm | quadratic ppm | quadratic focal | cubic ppm | cubic focal |
|---|---:|---:|---:|---:|---:|
| 0–2 | 1751.060 | 128.458 | 1.0011426 | 128.458 | 1.0002091 |
| 2–4 | 726.663 | 91.419 | 1.0004864 | 83.958 | 0.9951982 |
| 11–14 | 1201.054 | 100.654 | 0.9953766 | 60.085 | 0.9950027 |
| 9–11 | 1457.463 | 140.467 | 0.9965979 | 67.566 | 0.9950027 |
| 4–6 | 471.627 | 68.641 | 0.9938913 | 65.308 | 0.9938913 |
| 16–18 | 1652.625 | 56.783 | 0.9915130 | 38.452 | 0.9915130 |
| 14–16 | 1311.048 | 65.165 | 0.9931884 | 54.232 | 0.9981883 |
| 6–9 | 424.920 | 77.361 | 0.9956670 | 71.551 | 0.9938913 |

All sampled height and cylinder tests have margins above .009 and .019 respectively in the cubic family. The only sampled cubic focal failure is in the first old gap. Its worst point is in the fourth short gap at local time $1/7$, radius .073 and angle 1.54417266. The global worst sampled strain in the cubic family is at the shared three-quarter pose in that old gap. The marked waist difference is still .8965401057568. A local repair to the fourth short gap need not perturb the other 31 short gaps or the 65 actual positions. These are selection tests, without full interval coverage yet.

[Short cubic solves](https://github.com/Rogerhu12/math-research-public/blob/c3b6e5d384c77c291b1d00b4ded57640c2103b70/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c3b6e5d384c77c291b1d00b4ded57640c2103b70/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48980876759, archive 16622131412 SHA-256 a8d11ffbabd1fce24ea5c53b3ce4e3d02ffb09e4345b115c36d2f8d4c8ef148c. Files short-0.npz through short-7.npz have SHA-256 in table order

- 0 cc7c7497f6efa73a1d60fb4bcd813ace03d8018bcac810f506b497d2ee1c2671
- 1 b86b8136a31ca3d41fcfab2bcc3a29a43cd829bf589c1668d070dd8cab6d9198
- 2 04cc06985a3ba2fefe47960d39698267b65e276fc1dc51cabff0360a1289c366
- 3 bfd48acf256ef7029094021a4eef89e4b2113bf9683769f7c8df1ba6b6258709
- 4 9f808954aa5eec513ed175086b4391f262c0234a85591507fcf06268b61d7868
- 5 e793d564a4d727f71a64c5f33b2edd878f2dede602a25c25a496a112859b4c5d
- 6 eee063d58283b567ebfc15e76181987bf804d0d4fd12c26a0aa24f63c362b0f4
- 7 d8ce430d54349ddedce8d02b125b01271c03919c5d0e97c34f3e3748b2f783b8

## Fourth layer on seventeen poses leaves two parent panels

**Rigorous point inequalities and incomplete interval cover.** On the very same center as the previous seventeen-position comparison the actual third-layer upper signed error exceeds 115.56282072 ppm at $(.0009560001000000001,.19325254503691155)$ in position zero. The actual fourth-layer lower signed error exceeds 96.15644537 ppm at $(.3221080181,.7552587305905485)$ on the same position. These are exact decimal inputs priced by ball arithmetic, with the panel polynomial enclosures used for the fields and Gram tensors. The initial marked difference is between .89648556132 and .89648556133.

For the fourth layer, run the physical cubic panel test with all four time data equal, and all seven residual Bernstein coefficients equal. At target 108 ppm and radius .2988 the check covers all 480 quadrant panels, all 102 radial intervals and the nine independent poses **except** the two parent domains $(j,p,k)=(173,2,39),(174,2,39)$ in zero-based stored order. All 48960 initial radius panels passed at 1.49384. There were 31529068 reported successful leaves. The two first nondecisions were focal tests at normalized angular intervals $[.912109375,.9140625]$ and $[-1,-.998046875]$ respectively. Recursion stops on the first failed descendant in a parent, so both **whole** parent panels require further work. These nondecisions by themselves prove no violation.

[Full four-layer test](https://github.com/Rogerhu12/math-research-public/blob/2a716f936c4f67cd755e2da186cb9499bf69ae97/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2a716f936c4f67cd755e2da186cb9499bf69ae97/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48983418876. The output disks.json has SHA-256 39459e7c74f4c476437481589a41bf899e5f84dd78b5c15f126dec75e51b28ea, archive 16622284140 SHA-256 c528f93c0ffcc6b342bdccea4768f7cc897d396726afed65d96c922e9330475e.

## An independent repair strictly inside the fourth subinterval

**Numerical evidence.** Keep all 65 physical quarter poses, their time abscissas, all other short cubics, the fixed central embedding metric, and $R=.298648$. On the fourth subinterval between old labels 0 and 2, let the offset from the new chord again be $4s(1-s)(S+(2s-1)T)$. Start at the preceding short-0.npz fourth row, price both spectral signs and the signed focal forms at $1/3,2/3$ independently, apply the two signed projection solves there, then recover $S=9(A+B)/16,\ T=27(B-A)/16$ from the new physical offsets. Reprice a common step on both fields against 37 time samples and 420 angles in a quadrant on the check grid. Only the last two blocks of this row change. The independent check has the following successive records, keeping the previous iterate when the score does not improve.

| admitted step | sampled peak in ppm | maximum absolute focal ratio |
|---|---:|---:|
| old | 128.473 | 1.000426202 |
| 1 | 128.473 | .999734274 |
| .7 | 128.473 | .999430767 |
| 1 | 128.473 | .999135297 |

The final worst spectral sample is still at the left knot. The worst focal test moves to $s=1/9$, radius $.159901$ and angle near $.198220$. Height and cylinder violations are below $-.02872$ and $-.06292$. There is no remaining sampled focal failure on the combined short motion on the respective grids. These bounds do not include the variation between samples.

[Fourth subinterval solve](https://github.com/Rogerhu12/math-research-public/blob/8123e388a5a720ef9ad8255cf2a64d70005bb862/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8123e388a5a720ef9ad8255cf2a64d70005bb862/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48987260771, archive 16625376524 SHA-256 dfc0f84c18e3a6e951dfb3823d8284a60f0b8eb317fe396e05bbc170c277c64f, fourth-0.npz SHA-256 fc980d418b92813e61842d3718f63d498f35eb7ea38f984923780a059b90efca.

## Eighty-one spans with a second spatial field on the original fixed metric

**Numerical evidence, with a failed interior guard.** Start at the preceding 81-span physical spline tangent-0.npz. Add 19555 displacement coefficients per moving knot on a new 96-angle grid with 16 extra radial values. The degree-eighteen part, physical time, original comparison tensor and first 60-angle fields stay fixed. Each cycle proposes all time rows then chooses a common step by reevaluating the actual nonlinear positions at the knots and thirds on 293733 spatial feet. At R=.298832 these checks start at 355.412313 ppm and end at 311.720261 ppm after scales .28, .153 four times, two rejections and .038. The sampled first radius is 1.493542231, the horizontal gap .8971069589. The spatial peak moved from t=.15687918 on the mirror at radial .44912 to t=0 near (.23312,.512747).

The final nine-subinterval test **rejects** before covering its table. On the fifth span at fraction 2/9 (t=.0016913233466180097), radial .044 on the mirror at π/2, the sampled focal ratio .9990138727 exceeds the .9989 guard although the thirds only saw .9985217433. The Infinity recorded is this guard return, not infinite curvature. No claim on the unvisited points or continuous spectrum. This gives a location and time for repairing the true spline before rechecking.

[Second field](https://github.com/Rogerhu12/math-research-public/blob/8b347f27e89ce51aa15849a7ba30839c3950addd/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8b347f27e89ce51aa15849a7ba30839c3950addd/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48986268043. Output coupled-0.npz SHA-256 1457f6cd852f562bf7d3fffe7bdaf315d16667ccc4731f4528ce24d3968711dc, archive 16627304482 SHA-256 e41d94e840074081cbd175bd66724016a84db36f8d67ed2659b5ad023b691994.

## Area constraints on a new fourth physical field for seventeen poses

**Numerical evidence.** Keep the first three levels 24,40,80, the registration and the central metric from the [127 ppm result](../results/R940-seventeen-closed-poses-strictly-improved-on-the-same-center-to-127-ppm.md). This is a new 120-angle field, separate from the fourth field with the corrected fourteenth pose. Fit independent displacements for the eight representatives with R=.2988. For the discrete area defect A and its gradient c at the current map, use the same factored sparse matrix H as the shape step to form Z=H⁻¹c/(cᵀH⁻¹c). Replace each proposed d by d−Z(A+cᵀd), and the acceleration coefficient by the analogous correction with the true quadratic term in the expansion of area along d. This kills both Taylor coefficients of the quadrature error at a full step. Fractional steps and finite sampling have no exact area claim.

The separate check uses 482 angular subdivisions and eleven radial nodes per joint interval. The estimated central area on the two grids is 23.0608667974658 and 23.0608667977032. Below the first two columns are signed area change against the center in ppm, then the sampled full metric errors in ppm.

| id | old area | new area | old peak | new peak |
|---:|---:|---:|---:|---:|
| 0 | 0.1525204 | -0.0000816 | 115.2006154 | 101.6680170 |
| 9 | -0.5619761 | -0.0001444 | 48.6248102 | 37.0747999 |
| 14 | -0.8068127 | -0.0007549 | 53.6322777 | 32.4655826 |
| 4 | 1.1371569 | 0.0103357 | 65.1184531 | 49.0681086 |
| 2 | 1.6008336 | 0.3931808 | 78.8667639 | 77.5319950 |
| 6 | -0.1600055 | -0.0004235 | 50.6855630 | 24.9002979 |
| 11 | -0.3048121 | 0.0124831 | 46.2672754 | 32.1821551 |
| 16 | -0.3400395 | -0.0001957 | 38.3498427 | 19.5979584 |

Largest absolute area discrepancy falls from 1.600834 to .393181 ppm. Id 2 limits it, with the height test just beyond .029. Largest spectral peak 101.668017 ppm occurs at id 0. Sampled focal ratio .99578742 at id 14, initial radius 1.49319780, intercept gap .896510299. This improves the third field at the finite feet with explicit area control. The fourth field of the other solve has its own full-surface certificate. No interval area test, full-geometry check for these new maps, or time bridge is inferred.

[Area and positions](https://github.com/Rogerhu12/math-research-public/blob/5f03b242746595f2ff8ce7691ba84f606214adf2/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5f03b242746595f2ff8ce7691ba84f606214adf2/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48990553032. Output local-0.npz SHA-256 5c9b6a5f7318adfda38c59b4486e1e8302e38332d580ac83d40998a4581f1ac5, archive 16628278003 SHA-256 ba39f01318580cd6344a2901ba24e17eb8a1cc6f379ea64172e775fbbdb049d9.

## Moving the central embedding with all other independent poses at seventeen times

**Numerical evidence.** [Coupled physical corrections](https://github.com/Rogerhu12/math-research-public/blob/7c82b0d1c6ef4c02ef12576372d388a440fd4952/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/7c82b0d1c6ef4c02ef12576372d388a440fd4952/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48995653660 in run 48995653660, archive 16629124148 SHA-256 3e98701e6b38b450afaa4b9de35aa83219d6dd8b833830b89f3b03d26f2fd321, local-0.npz SHA-256 f45191b8a23ec08108d7cadd659cec03c23f0ecf3860f020fd450a59ae995410. Start at the full four-layer solution *before* multiplying the fourth field at label 14 by $19/20$. The variables are 48,014 new displacement coefficients in the 40-angle space including the symmetric central block. In a frame orthonormal for the present central map use the eight equations
$$
 E_i=G_i-G_{18},\qquad L_i h=D G_i h_i-D G_{18}h_{18}.
$$
Every coupled Douglas–Rachford iteration projects onto both signed spectral bounds and the linearized focus bounds. The normal matrix couples the eight blocks through the first block. The optional correction solves with the same matrix against the negative quadratic Gram differences. Reconstruct the central metric at **each** nonlinear evaluation, including on the independent grid. Signed exchange supplies the other eight maps and preserves the new center.

Five accepted steps gave the following measured largest errors in ppm. Each entry tests all material directions at each sampled site.

|label|18|0|9|14|4|2|6|11|16|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|initial|0|95.445|37.729|30.133|46.824|76.578|24.833|33.397|20.115|
|moved|0|84.496|64.190|83.976|68.637|82.862|59.059|60.389|53.617|

The final center increment has Euclidean coefficient norm $.00747963$. On the 441,558-site test per pose the largest focal product at radius $.29869$ was $.99910604$ or less, initial maximum norm $1.49334141$ or less and initial intercept difference $.89626724$ or more. The fit used 65,688 sites per pose and had only $71.977$ ppm at the end. This large discrepancy calls for forcing the actual high-error sites into the next linearization. The gain here uses a **different** common metric. It has no implication for fixed-metric refinement. Neither embedding nor the between-site or between-time inequalities have been certified for these new maps.

## Ninth field on the same central metric as the eight certified levels

**Numerical evidence.** [The new physical displacement solve](https://github.com/Rogerhu12/math-research-public/blob/c8f3f13c0d31d2bd753d1cb22ef36d1217864758/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c8f3f13c0d31d2bd753d1cb22ef36d1217864758/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48992335753 in run 48992335753, archive 16631216257 SHA-256 287a4be31a7723bf71c4a1cf3482abbd7e190c21af8a8e622ea4c683d29a921d, local-0.npz SHA-256 ee22e7c6f71df331922d63cfebf03c7f70a109771e7201f6cc373f0edfdf6a03. Use the eight-layer controls from the [2.898 ppm proof](../results/R940-five-complete-poses-at-2-898-ppm-and-a-strict-decrease-below-both-preceding-levels.md) and hold the entire central position fixed. This experiment differs from the joint solve with a free comparison tensor. The new displacement space has 280 angular intervals in a quadrant and 226 radial spans. The joint union of knots is used at 760,264 fitting sites per pose, with 1,761,444 sites on the second grid. The projected solve uses both signed curvature guards and the spectral guard. Five position steps at label 0 and eleven at 9 are accepted.

|label|initial test ppm|last fit ppm|last test ppm|last test peak $(v,\phi)$|largest tested focal product|
|---|---:|---:|---:|---|---:|
|0|2.6640623|2.5351387|2.5376862|$(.0156762,1.54718898)$|.99390683|
|9|2.4676194|2.1596126|2.2341922|$(.146771,.28147217)$|.99526306|

At physical radius $.298654$ the test minimum height and cylinder margins both remain positive. The test maximum initial norm was below $1.49301516$ with intercept difference $.8964519568753$. The fit and check grids place the controlling sites at quite different positions for label 9. A uniform bound smaller than the previous proved lower bound $2.65885097$ ppm requires enclosing all material sites on this same new object. Neither grid verifies the gaps in time.

## An angular knot exposes an overshoot on the repaired fourth short interval

**Numerical evidence and failed step.** [Endpoint and interior fourth-level trial](https://github.com/Rogerhu12/math-research-public/blob/4ba077edd2a9ffa56b8b8f8b22ca43368980ae6b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4ba077edd2a9ffa56b8b8f8b22ca43368980ae6b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48996375065 in run 48996375065, archive 16631286082 SHA-256 d53e109beecf94bdb21eb23306b819575889353a2d8738effd79c040c3c325a6, span-0.npz SHA-256 7f3d3b7c4dea4fb650b58eafeea569602e86144e749ed3f2e3cc4a382b4be0e5. In the [short cubic notation](../results/R940-thirty-two-of-the-new-short-cubics-certified-at-161-ppm-on-the-seventeen-pose-metric.md) add the fourth field from the [108 ppm seventeen poses](../results/R940-one-repaired-fourth-field-gives-seventeen-whole-spheres-at-108-ppm-on-the-same-center.md) at labels 0 and 2. Keep the correction zero at 4. Fit three quarter updates and eight interior updates at the two thirds of each short interval in a 120-angle physical displacement space, retaining the old short fields. The initial guess for each update interpolates displacement fields from its two neighbors. If the new third-point lifts after subtracting the linear part are $A,B$, add $9(A+B)/16$ and $27(B-A)/16$ to $U,V$ respectively.

On the first four short spans the check-grid maximum changed from 128.381 to 126.871 ppm, but at $.29869$ the largest sampled focal product rose to **1.102933** on short span 2 at local time $6/7$. In the next group, the first span already reached 1.00408. A later seed failed the height/cylinder entry guard and the second group did not finish. Independently acceptable third points need not give acceptable curvature along a cubic.

There is also a failure at the **old** short span 3, including the first repair. The new test uses 360 angular intervals per quadrant and therefore includes $\phi=\pi/16$, the tenth knot of the 80-interval grid. At $v=.1598534$, local time $1/7$, the old position gives 1.00053196 at radius $.29869$, still above 1.00039 when rescaled to $.298648$. The previous 420-interval grid missed this specific knot. These are sampled values. This issue does not affect any of the 32 spans in the linked interval proof. The next solve includes the exact angular knots in the training grid, corrects both interior control fields together under the curvature constraints sampled throughout time, and passes the result to full interval enclosure.

## A physical continuation from seventeen poses to the five-pose center fails at all six new labels

**Numerical evidence.** [Four-step continuation](https://github.com/Rogerhu12/math-research-public/blob/c8e6f84c9b2e809b7b1567d7b5fd8da3bebcfaa0/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c8e6f84c9b2e809b7b1567d7b5fd8da3bebcfaa0/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48998139176 in run 48998139176, archive 16632562040 SHA-256 68dfd3f27b112f255b161390c3d1e1f8f049402428b51d86a45e1f6b4044eb17. Start at the seventeen fourth-level positions $P_i$ with the factor $.95$ at label 14, and use the distinct five-pose positions $Q_i$ through level eight at labels 0,9,18. For an intermediate label interpolate the two adjacent values of $Q_j-P_j$ linearly in label, obtaining $L_i$. The seed at continuation fraction $s$ is $P_i+sL_i$ plus the accumulated correction, with target the Gram of $(1-s)P_{18}+sQ_{18}$. The correction space has 18,464 variables, the fit uses $640\times202$ sites and the second grid $1687\times268$. Each pose uses its own solve, with fractions $1/4,1/2,3/4,1$. The five-pose central metric is reached only at the last fraction.

|label|test ppm at $1/4$|test ppm at $1$|last focal product|last negative height test|file SHA-256|
|---:|---:|---:|---:|---:|---|
|2|4651.89|15198.58|1.344295|0.290247|df0cae61d3644e97898053406ba16fc53aaa9a641ed05a58e250f70daf420e09|
|11|141.34|1371.14|1.128367|0.031266|93527b8f83d8c49c683cfba1503552905a387b7efc75d15265e5e84d56754d31|
|4|3951.58|1360.50|1.087553|0.061376|dfe0c70b1a831b86f659baf29892eb6abf308579b59c587d60f8b2aa38ad1898|
|14|221.25|3799.14|1.116522|-0.025673|24e45b481631ed185e83fb70b4b38382752196efdcfafbdc361694da7f0b73a9|
|6|213.30|586.23|1.031854|-0.011697|4771b77b12f89c56af041874397f034d1bf21ee03303c08f215ca565d9f3ebda|
|16|123.46|1263.83|1.028852|-0.029680|764179b887d8df2dbef0a45f868667d15294be4255e04ad22e7ccc1ede05f65b|

Files carry-0.npz through carry-5.npz follow the rows. At radius $.298654$ every final focal test exceeds one. At labels 2, 11 and 4 the height and cylindrical checks also have the wrong signs. Some intermediate corrected spectral prices improved while an already violated curvature guard remained violated. This input gives no viable transfer. The result tests only interpolation of the two adjacent **spatial changes**, leaving open joint continuation of the physical positions and common metric with smaller steps or a noninterpolatory correspondence between poses.

## Joint comparison tensor and nine real displacements at seventeen times

**Numerical evidence.** [Simultaneous updates](https://github.com/Rogerhu12/math-research-public/blob/b909bbd63eff8afb1673ab3403c0ac28f8ed88ee/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b909bbd63eff8afb1673ab3403c0ac28f8ed88ee/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49003826934. Start at the fourth 120-angle position field with area projection above (archive 16628278003). Use the three old layers and this fourth one as given. The inherited continuation sentence in the JSON describes this parent. The present code adds another 80-angle field, with eight independent physical representatives and the symmetric central position **all allowed to move**. Its projection uses the signed curvature and metric cones and a free comparison tensor, with no new area rows. Use the old central orthonormal frame to express the differences from its identity. Each pair of position and tensor copies splits a spectral violation equally, the tensor copies are averaged with mirror exchange, and each position takes its own sparse implicit step. The center immersion contributes one copy and each other immersion two. Price a trial tensor at each foot by the largest residual spectral norm across the seventeen physical positions, divided by one minus the global norm of the tensor correction. A local iterative recentering retains the best result at each foot. The lower estimate uses every pair's difference norm divided by two plus their sum norm in the residual variables.

All ten steps were accepted on the independent 284,784-site table with multipliers 1,.67,.67,.67,.4,.67,.67,.14,.23,.4. The fitting table has 122,910 sites. Initial pair and eight-step upper prices are 96.3938959 and 96.4072843 ppm. Final pair, eight-step and 33-step prices are 59.2533503, 60.3356304 and 59.2804789. The largest pair price occurs at (.00252,.09478943351348514) on labels 4 and 2. The physical center increment has coefficient norm .00173023936 and its Gram shifts by 384.868524 ppm on this grid. Using the arithmetic average of the new Grams costs 102.725065 ppm. Largest focal product .997627817 at R=.2988, initial bounding radius 1.493209601 and intercept difference .896500137 on this table. Repricing the entire new center field and all intervening time gaps remains necessary. This does not establish refinement at one fixed target.

archive 16635770485 SHA-256 5f3b2795f32aa0d2776aa2837d79e0e61a3b3076016629717b16bc07192499c4, local-0.npz SHA-256 6bd5a02233f7b258ea54cf7a483e1c4d127c1b0b460c61b18cc51c4724c56cdb.

## Fifth static-middle correction with signed area matching at all seventeen times

**Numerical evidence.** [160-angle area continuation](https://github.com/Rogerhu12/math-research-public/blob/0491e047fa55d64fbf7ae8a2490bc5e4917c235b/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0491e047fa55d64fbf7ae8a2490bc5e4917c235b/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49003565738. The actual parent is the preceding area-corrected 120-angle field (archive 16628278003). Use the first four position fields in the order 24,40,80,120, leaving the reference immersion unchanged. The fifth field adds 105 radial knots to the original list. The same projected area step also prices the absolute area discrepancy in step selection. On the 965,349-site check per representative the results against this one actual central metric are as follows. Area values are signed relative to the center by quadrature. These measurements do not certify its error.

|label|spectrum ppm|area ppm|focal ratio at .2988|
|---:|---:|---:|---:|
|0|93.167967|0.00001683|0.9945615|
|9|38.226806|0.00000589|0.9919825|
|14|22.339186|-0.00001499|0.9922418|
|4|42.474136|-0.00014546|0.9922406|
|2|67.074417|-0.00047067|0.9928712|
|6|24.950369|-0.00044574|0.9966564|
|11|32.312576|0.01263348|0.9936418|
|16|21.160684|-0.00008741|0.9938986|

The maximum sampled spectrum is 93.167968 ppm. The largest absolute area discrepancy now occurs at label 11 and is about .012634 ppm. The initial radial maximum is 1.493217729 and the waist difference .896459782. The dominating area change at label 2 in the parent no longer limits the check. The limiting spectrum remains on the initial sphere, unlike the free comparison tensor experiment. archive 16636498906 SHA-256 505d41c87df8c1f04d9e76fa1518cbf1c4781ac003cb25cf7f75c3af45b141cd, local-0.npz SHA-256 0b64864a0596a0ba5acae18f226fccb25362360aafadc9d610c6b91d3c316b0d.

## Moving the middle for seventeen shapes under eight area equalities

**Numerical evidence.** [Coupled area and physical update](https://github.com/Rogerhu12/math-research-public/blob/8b5d698ade1e66caa598bc8592d55a82ddfe6cca/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8b5d698ade1e66caa598bc8592d55a82ddfe6cca/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49006695844. Start from the 40-angle common-position continuation (archive 16629124148), distinct from the preceding static-middle branch. Add a sixth level with 60 angular subdivisions and solve for 84,126 new position coefficients. Here the comparison tensor is exactly the Gram of the current physical middle at each step. All eight other area residuals are computed relative to the same middle, including its derivative.

For the linearized step $d$ let $A$ be the vector of signed area residuals and $J$ its eight-row variation with the normalizing area kept fixed at the current value. For the regularized normal matrix $H$ put $Z=H^{-1}J^T(JH^{-1}J^T)^{-1}$. Within the projected solve replace every proposal by $d-Z(Jd+A)$. For the quadratic Gram lift $b$, use $b-Z(Jb+Q_A(d))$ where $Q_A$ is the true second coefficient of the area differences, with no extra factor of two. Step selection uses a composite score including the spectrum, geometry, RMS and area, hence the spectrum can increase while area improves.

|accepted step|sampled spectrum in ppm|largest absolute area difference in ppm|
|---:|---:|---:|
|1|70.39440610|0.433211933|
|2|67.65898511|0.308827640|
|3|64.69636334|0.297623112|
|4|64.61531774|0.287581334|
|5|65.47021017|0.159277099|
|6|65.55250902|0.015788467|
|7|65.55249998|0.015788461|
|8|65.55249995|0.015788461|
|9|65.55249995|0.015788461|

On the check with 480,168 feet per representative, the final spectra for labels 0,9,14,4,2,6,11,16 in ppm are 63.200590, 55.075155, 54.886870, 62.785872, 65.552500, 59.665389, 57.092071, 51.939153. The initial radial maximum is 1.493363466, the difference of waist intercepts .896209948 and the largest focal ratio .994120498 at radius .29869. The two negative tests for height and cylinder have maxima −.01455659 and −.03172593. The reduction of the area discrepancy after step five costs under 1 ppm against the best sampled spectral step. The full-area residual and the spectral error still need an entire-domain enclosure. archive 16636607032 SHA-256 3f2f6a47eb155cf0334c742cf2ccb61e8f5eefbd419a551a77f4025e52b9951f, local-0.npz SHA-256 26e3edce00de500c7a6c47f5ae05843496fc3d7f45376748a7a4d597f8c9c2c6.

## 让五姿共同度量与两支真实位置同步变动

[五副本投影](https://github.com/Rogerhu12/math-research-public/blob/1b240b95e600f815be707423cee469ab579b47f2/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1b240b95e600f815be707423cee469ab579b47f2/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48991056413。接八层 Octave 的原始位置，母控制、前八层、原材料、时间指标 (0,9,18,27,36)/36 均不动。只增加一层 144 角格与参数表的加结点三次场，指标 0、9 各自独立，27、36 按镜像生成，18 的位置完全锁定。令 W 为 18 的 Gram，在 W 正交标架内以 X,Y 表示前两姿减单位阵。翻转 J 是角脚反序且反号交叉分量，五份残差为 X,JX,Y,JY,0。求共同中心 I+C。

1. 对 X,Y 各建独立位置增量的线性化 Gram 和有向焦点半空间，各给中心一份副本。投影到 ‖Z−C‖≤e 时把 Z−C 到谱球的余量各还一半，故 Z,C 同动。物理位置步各用自己的稀疏因子；共识步取反射对称五份平均，中央的副本投到以零为心的球。松弛 1.62。二次 Gram 项用原因子补偿，再用真实新位置复算选步。
2. 审计中心从五份平均起，迭代 C←平均(Z−Π₁(Z−C))，Π₁ 是半径 1 ppm 的谱球投影。即使没收敛，max‖Z−C‖/(1−max‖C‖) 仍是该离散表的可行上估；任两份之差的范数除以 2 加两份之和的范数是任意共同度量的下估。这里全用双精度，不能取代严格包围。
3. 原位与新位同一张 971280 脚检表，八轮中心上估从 2.856747103 经六个单位步、0.4 和 0.017 降到 1.841354987 ppm。额外 60 轮定价得新下、上估 1.78034834、1.83269842 ppm，纯平均 2.29001779。原位仅在 (.027065,0) 的 X 与 JX 就给 2.42252035，新位最重抽查对转到 (.110273,.26344076327124444) 的 JX 与 Y。固定旧 W 的检表峰反增至 3.19147353，所以这里不是同一 W 的延续。新位检表 R=.298654 时最大焦比 .99854017，初径半径最大 1.49301604，末腰差 .89645173。尚须全域共同中心、闭合几何和时隙证书，未达 1 ppm。

archive 16627068804 SHA-256 016ff517b8fbc83018be59fed0843201e39ee4baf79c12eaf02208bd3dc05aa5，local-0.npz SHA-256 2bf043888aa427f0384f4d9ec5eede6b925dcb9c1cf73f4b73033d7a5ca0954b。重算由参数内两父输入及其登记链开始。

## A denser uniform tenth field misses the high sites in the five-pose update

**Numerical evidence.** [Tenth layer with the center still free](https://github.com/Rogerhu12/math-research-public/blob/757d654a100f27ec493c70c6d15a058d0b4033f4/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/757d654a100f27ec493c70c6d15a058d0b4033f4/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48999868336. Start with all nine physical levels including the two-pose correction and use the same five material times. The central immersion remains fixed. The proposals use 210 new angular intervals and 420 training subdivisions with four radial points per joint interval. All twelve cycles are rejected after checking physical positions on 1,160,424 feet per representative. For example the first full step gives 1.737792 ppm on the fitting set and 1.991753 ppm on the other set. At fraction 0.4 the two prices are 1.648643 and 1.902999. The lowest checked trial value, at fraction .008 on cycle 7, is 1.8414697357, above the starting 1.841354987 for the same eight center iterations. Thus all new coefficients remain zero. Sixty center iterations on the unchanged five positions give the sampled interval (1.78034833,1.83269842) ppm with the pair at (.110273,.26344076327124444) still active. The fivefold arithmetic average costs 2.290482. archive 16633319683 SHA-256 4f3cae861023651c9d22f2b102c7990ebccf92a9c2899758f47cfdf47efd9f95, local-0.npz SHA-256 88e43c2c9447515fc2564619608869087c8d9a3bce7c3a8312e30bf967f9898a. Use the separately seeded union of high sites for the next physical solve.

The independent interval check of the nine-level arithmetic average with 504 angular panels ([coarse Taylor pass](https://github.com/Rogerhu12/math-research-public/blob/093bfd0a36ea7e5a5b35702c7bea360a2e0799f0/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/093bfd0a36ea7e5a5b35702c7bea360a2e0799f0/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49000242860) stopped at the positive-turn enclosure, before pricing the joint metric. [Narrower angular panels](https://github.com/Rogerhu12/math-research-public/blob/4101ab5d19ea830ad3f1667484100966391948c9/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/4101ab5d19ea830ad3f1667484100966391948c9/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49013114231 uses 2520 panels and knot subdivision. No result is inferred here from the failed pass.

## Moving all three independent immersions at the tenth level

**Numerical evidence.** [Free central physical correction](https://github.com/Rogerhu12/math-research-public/blob/2b5dd620b12ea4fbc33a76022962e4135322319e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2b5dd620b12ea4fbc33a76022962e4135322319e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49000345058. Start as in the preceding test but add the central symmetric displacement block to the unknowns, retaining a separate common metric. The three independent displacement projections share the average with weights 2,2,1 after reflection of the first two. Use 168 angular intervals for the correction and 408 fitting subdivisions. On the first full step the estimated spectrum falls to 1.575296 ppm on the fitting sites, but rises to 1.968598 on the independent 1,109,304-site grid. The best such trial over twelve cycles and backtracking has 1.84178251 on cycle 6 with multiplier .008. The starting 1.841354987 is smaller, hence zero change, including at the center. The sampled lower bound is now 1.781630929 at (.110182,1.3073555635236522), the 60-iteration upper price 1.832698414. archive 16634497400 SHA-256 51f28aac99910c5bfc5fe03b32adb0dd34c4b47cddc928d78b9e3d61cda54cc1, local-0.npz SHA-256 395406d2eb911503202528708ec79e69654b1f4de0ce89525da1f3932194b26f.

[Four intercept continuations](https://github.com/Rogerhu12/math-research-public/blob/787817e92289374d4fef27992e5e6dda84fb14ab/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/787817e92289374d4fef27992e5e6dda84fb14ab/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49015798090 instead starts at levels through eight, with the original central metric frozen. The tangent constraint prescribes the change in the difference of two intercepts. With its linear step fixed, two applications of the same constrained inverse compensate the quadratic and cubic Gram coefficients while prescribing zero further intercept changes. The trial price uses actual cubics, not truncated Gram data. No positive length is inferred before testing.

## Restoring the polar basis in the scattered five-pose test

**Failed numerical attempt.** [Joint angular grid of all parent levels](https://github.com/Rogerhu12/math-research-public/blob/8835c1162ea3edc3756f76ae4b3f51013754cc02/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8835c1162ea3edc3756f76ae4b3f51013754cc02/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49009702388. This test aborts before any displacement is tried. The routine constructing the angular union reused the radial knot variable for integer angular indices, so the factors of the two polar basis rows were read from angular integers. Even the middle radius was then reported above 494000. These numbers give no geometric information. The earlier single-uniform-grid 210 and 168 angle tests do not use that replacement. [Corrected angle indices](https://github.com/Rogerhu12/math-research-public/blob/0dbe501cbc649d053c34eaecdacbaec1e0f238f0/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0dbe501cbc649d053c34eaecdacbaec1e0f238f0/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49022234450 keeps the knot array and restores the old basis. The plan in that source selects pairs of reflected sites using the maxima of both signed curvatures and of the spectral error on all levels plus a stratified background. A result requires a separate check after the sparse updates.

## Forty-three actual chords connecting the fourth initial embedding to the third second label

**Numerical evidence.** Reuse only the first position and three interior quarter positions of the [previous trial](#an-angular-knot-exposes-an-overshoot-on-the-repaired-fourth-short-interval), ending instead with the third version of label 2 for the join to the next parent interval. This discards both sets of inner cubic corrections and retains the physical positions at the five new vertices. The target is the same central metric. Connecting those vertices by straight segments in embedding space costs 1781.09, 1221.31, 1517.07, 1339.70 ppm respectively on the quarter sample. Bisect a failing segment in the physical coordinates and solve again for the displacement of its midpoint. The correction space here has 36340 coefficients. The final recheck uses 539682 spatial sites and eighths of every new time segment.

|Quarter|Segments|Peak ppm|Largest focal ratio|SHA-256 of link-w.npz|
|---|---:|---:|---:|---|
|0|15|97.707813|0.996966768|3fea7bb908468b2d53824bcfcee8d9536aeafda66fe6560ae56b5641dbf3f6f7|
|1|8|82.125627|0.992983341|e44a6b2dfb2992ac186e136790a8bc419c702b1b1962c299fce0a7e7ed1e1c62|
|2|12|100.367730|0.995360485|5a09f1bca3592d7619d2d1cdde2c77e1f94403a53e8f575012fb48897c2315a6|
|3|8|100.615617|0.997653598|2a7d923374b8ac3164ad7c0965ece526bfca31caa5ed358f7879ecd0a741de09|

The worst spectral test is on segment 2 (zero based) in quarter 3 at fraction .75 and the worst focus in that quarter is on segment 4 at its last point. The smallest margins against the height and cylinder tests are .0041438 and .0088770 in quarter 0. There are 39 new vertices besides the three reused interior quarter positions. No all-material enclosure has been applied to these 43 segments here. [Physical midpoint solve](https://github.com/Rogerhu12/math-research-public/blob/f7753b023b3349504f27e7ec4372caa837c90120/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f7753b023b3349504f27e7ec4372caa837c90120/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49010458134, archive 16637882982 SHA-256 c168caba227f200220fc5cb3cc040e82aa954fb429f6a9d51b81d0e04deae227.

## Repair of the transient curvature excess on the eighty-one time intervals

**Numerical evidence.** In [the second-field trial](#eighty-one-spans-with-a-second-spatial-field-on-the-original-fixed-metric) keep the original degree-eighteen position, first spline, metric and interval. On span i numbered from 0 use the second field given by the convex combination of its affine chord and its old time spline, with spline weight clamp((i−8)/10,0,1). The maps still have joined spatial second jets, though time derivatives need not match. The old knot coefficients now give peak 311.720261 ppm, focus .995415563 on the quarter check. Eight simultaneous proposals with three accepted steps (.083, .72, .46) give 311.709142, 305.541345 and 303.322050 ppm.

On the final 12-part check of all 81 spans, including every quarter, the peak remains 303.322050 at time zero near (.23072,.508678). The focus check at R=.298832 is .996296548 at most, the worst sample now in span 2 at 5/12. The sampled initial radius is 1.49354167 and gap .897105926. The whole table was evaluated without the old early return. This is a correction of a physical motion at frozen original target, not a uniform enclosure or a lower error than on the separate 64-span target. [Time correction](https://github.com/Rogerhu12/math-research-public/blob/0b9a3a4c3f366308115dd0431cbc36292bc27031/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0b9a3a4c3f366308115dd0431cbc36292bc27031/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49000961743, archive 16638405469 SHA-256 adaf56a98b0f7a339c2dfb79505bca3e92d444c07ec27e431297a0ac3465bace, coupled-0.npz SHA-256 551a8144f234b6eb9b30102e878c5e9f9c42baac479de7e1c583ad5d08f7e9b0.

## Four attempts to continue the five-position metric at a prescribed waist speed

**Numerical evidence and failed continuation.** Use the actual [eight-level maps](../results/R940-five-complete-poses-at-2-898-ppm-and-a-strict-decrease-below-both-preceding-levels.md) and keep the middle metric fixed. Let $m$ take the difference of the two horizontal intercepts of a displacement. At each new physical position compute the whitened linearization $B$ and quadratic pullback $Q$ on the 18464 displacement coefficients. Project a regularized solve onto $m d=\Delta$, imposing sampled two-sided spectral and focal conditions by alternating linear updates. Two further regularized solves with $m q=m h=0$ fit $Bq=-Q(d)$ and $Bh=Q(d)+Q(q)-Q(d+q)$. Each accepted step is an actual polynomial $Y+sd+s^2q+s^3h$ on $0\le s\le1$, with intercept difference affine in $s$ to solve precision. No jet equation is assumed exact. The check uses $1152\times361$ spatial sites on the four new quarter steps per polynomial. The target address of a leg specifies only its desired waist difference.

|file|from|toward|pieces|net intercept change|fraction of requested change|worst ppm|peak focal ratio|
|---:|---:|---:|---:|---:|---:|---:|---:|
|0|0|9|9|-0.00079285810|0.00218615|15.996383|0.99752400|
|1|18|9|16|0.00495974904|0.00929179|16.113423|0.99751618|
|2|9|0|4|0.00075201506|0.00207353|8.672556|0.99758317|
|3|9|18|6|-0.00305395675|0.00572140|8.594535|0.99757559|

At $R=.298654$ the guard allows a small excess over .9975 but adds a penalty there. Even the best leg covers under one percent before the accepted step has magnitude below $10^{-6}$, prior to the limit of 20 steps. The observed focal bottleneck moves to radial values below .018. Reducing the local jet residual alone has not obtained a connecting arc. In particular no uniform time bound follows from this check.

[Prescribed speed solve](https://github.com/Rogerhu12/math-research-public/blob/787817e92289374d4fef27992e5e6dda84fb14ab/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/787817e92289374d4fef27992e5e6dda84fb14ab/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49015798090, archive 16639300811 SHA-256 4da1a887b169fcc03f2901cf00697c5a3889c1907f05b8057171ad92d178db6a. The SHA-256 values of march-0.npz through march-3.npz in table order are

- e9fcedd2f53f5de2b16fd5600714d06484482b9ef8f3db553328871f6c2d9e02
- b6bdbcad4ddfc121599e86b3753b4160b6438ab7d1250610ada1c6b31f38ebf7
- a680ded214aa1acabb4c79a53a1f32ec4dd0bb300c25bfefad32bf955151569f
- 13ab0c0b959bbbc74bd019650fa7a23710e2db73c91b825c4b966ad8e56461ba

## Scattered spectral and focal tests on the tenth physical position block

**Numerical evidence.** [The repaired polar and scattered solve](https://github.com/Rogerhu12/math-research-public/blob/0dbe501cbc649d053c34eaecdacbaec1e0f238f0/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/0dbe501cbc649d053c34eaecdacbaec1e0f238f0/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49022234450, archive 16641079086 SHA-256 5cc969ba4df46b02a974bc6c57170ed1de320ec23d8a06b06912c6350269e4f4, local-0.npz SHA-256 e6df381ce6838b9497bf745f16384c0c0ee3fbfa9a2fdc91b17e1c4ff95a00f2. Use the preceding five-position projection at level nine with its actual common middle held fixed in space. Add a level with 168 angular intervals per quadrant and 139 extra radial knots, keeping all old displacement blocks. The other two physical positions and their reflected copies move. On the training subset attach independent copies of the comparison tensor as before. The comparison itself is free to change. At every cycle pair each azimuth with its reflection. Combine 104000 uniform index strata with the largest 58000 mirrored spectral and 19333 mirrored focal residuals, merge duplicates and build sparse derivative matrices there. The last resolve used 331782 sites. The actual step is accepted on the full 1570840-site table. The last sparse versus tensor test of a random displacement in the same basis differed by less than $6\cdot10^{-15}$ in these computed jets.

|cycle|accepted multiplier|8-step upper estimate in ppm|
|---:|---:|---:|
|start|0|1.85150258|
|0|1|1.82187964|
|1|0.23|1.73355557|
|2|0.14|1.66552834|
|3|0.14|1.61514148|
|4|0.14|1.58321677|
|5|0.14|1.56427792|
|6|0.23|1.55916851|
|7|0.017|1.55684337|
|8|0.079|1.55204858|
|9|0.037|1.54839473|
|10|0.23|1.53482097|

The last proposal, cycle 11, was rejected. The terminal 60-step center gives 1.534820952 ppm against a pair lower estimate of 1.428677465 at $(.160269,.2649160471777107)$ on the two intermediate exchanged positions, while the arithmetic mean gives 2.13482279. The initial measured radius is 1.49301538, the gap .896451741, and the focal maximum at $R=.298654$ is .995015813. These are floating point tests, with all five positions included on the table. A feasible common metric on entire tangent planes still needs a continuous-domain proof. The time gaps remain open.

## Seventeen real positions with a sixth field and a free comparison form

**Numerical evidence.** [Physical and comparison updates](https://github.com/Rogerhu12/math-research-public/blob/a78a8921fa0fe2872d8c06c0d39b98c22c2e0265/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/a78a8921fa0fe2872d8c06c0d39b98c22c2e0265/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49018985976, archive 16642011033 SHA-256 0e2b4a22309edf558e0b4794184e1fe79ad8982edc066a8b211f9030b14ab809, local-0.npz SHA-256 ebd006a05e1cf9568cb5a3e431cfde1b23c5daa66d1ff3cac24f7af194621fb5. Keep the previous five physical fields and add one of 120 angular cells per quadrant with 77 extra radial knots. The correction of the actual central embedding is nonzero, of coefficient norm .000168514. The two-way displacement and tensor split runs over eight representatives, their exchanges and the moving middle. The common form used to choose steps uses eight center iterations with a threshold depending on the local residual. Evaluate the corrected physical jets and reject updates outside the sampled geometric limits.

The grid with 587860 sites per representative starts at 62.523388 ppm. The five accepted steps are of sizes 1, .23, .67, .14, .008 and reach 58.454812, 57.165598, 53.785453, 53.080304 and 53.069078 ppm. Six further steps fail. Keeping those physical maps, the mean costs 80.983656 ppm. Repricing the same table with 14 and 33 center iterations yields 49.723553 and 46.678957 ppm, with a two-time lower estimate of 46.534505 ppm at $(.306688,.7774326647828697)$ on labels 0 and 4. For this trial the radius parameter is .2988 and the sampled focal maximum .99959698, close to the .99961 step guard. Initial sampled radius and gap are 1.493208132 and .896483755. These tests require a finer focal check at all true angular knots and a uniform common-form enclosure before the numbers can be used as upper bounds on the complete embeddings. They do not include the time gaps.
