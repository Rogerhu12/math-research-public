# The repaired support arrays with their original labels and with arbitrary interior labels

**Numerical evidence.** Starting from the [four-integral tube repair](../results/R940-a-complete-tube-and-both-large-motions-after-the-four-integral-physical-mirror-repair.md), the [physical continuation](https://github.com/Rogerhu12/math-research-public/blob/8eb983c0e86f22de32a05495f8f258ed3a03ab83/topics/visible-flex-new-mechanism/scripts/r940_correct_the_focal_extrema_of_the_returned_four_integral_caps_and_preserve_both_true_mirror_lengths.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/8eb983c0e86f22de32a05495f8f258ed3a03ab83/topics/visible-flex-new-mechanism/computations/20261211-physical-focal-correction-with-four-frozen-integrals.json) in run 48750759188 retain the 33 real section arrays. At every one of the 224 added clock points they solve the four actual integral equations independently with the same raw quadratic control curve, four correction columns and target. The maximum discrete equation residual is below $4.89\cdot10^{-15}$, the smallest sampled singular value is above .90154. Archive 16502594251 has SHA-256 4218c62d952e58cfef8028bb629d4bb1552ffe83e92d8328259cc89fa4b3ea3d. Use `dense-actual.npz` with SHA-256 3a45db1753a2ac4718478dcae81dc806270679b8cdbf717bba647d20b67c9e9e.

## Effect of keeping the former interior labels

The old comparison, area potential and angle fields were kept throughout the geometric repair. Applying those labels on the repaired physical images, using the same root branch, gives the following independent relative spectral maxima. The nine clocks agree with subdivision points of both piecewise affine interpolants up to the accuracy of the repeated physical root solve.

| Time | Spectral error |
| --- | --- |
| 0 | 0.870210902 |
| 0.125 | 0.865340510 |
| 0.25 | 0.863187215 |
| 0.375 | 0.862250583 |
| 0.5 | 0.862560563 |
| 0.625 | 0.864669701 |
| 0.75 | 0.870071929 |
| 0.875 | 0.877091459 |
| 1 | 0.885336794 |

The terminal peak occurs at $u=.947505$, $a=\pi/2$. The angular squared norm error reaches 7.72119 there in the inverse comparison coframe. Physical radius and focal repair while holding labels fixed has therefore destroyed the previous material fit. The [global mirror registration](../results/R940-a-global-regular-registration-with-full-gram-control-on-the-actual-mirrors-and-waist.md) changes these labels and controls the two axes independently of this diagnostic.

## Energy test on the whole cap

The [physical disk calculation](https://github.com/Rogerhu12/math-research-public/blob/87fe5f3037fcd88c43e0cc77a918bd4fc3880d2e/topics/visible-flex-new-mechanism/scripts/r940_test_the_entire_physical_disk_against_the_common_waist_dirichlet_form_and_differentiate_the_physical_gap.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/87fe5f3037fcd88c43e0cc77a918bd4fc3880d2e/topics/visible-flex-new-mechanism/computations/20261211-dirichlet-gap-of-the-whole-repaired-physical-cap.json) in run 48751781093 optimize 144 coefficients of each trial function in the [two-disk test](../results/R940-the-two-disk-dirichlet-test-and-its-physical-derivative-under-the-quarter-waist-shift.md). The polynomial degrees in the free term run from 0 to 11 and the odd angles from 1 to 23. The 13-point radial rule on each knot span and 103-point angular rule on the quadrant were used to solve the positive quadratic problem. The energies were also evaluated with 23 points per span and 179 in angle, without refitting.

| Time | Sine energy divided by $\pi$ | Cosine energy divided by $\pi$ |
| --- | --- | --- |
| 0 | 1.0068167737 | 0.9943536029 |
| 0.25 | 1.0068648058 | 0.9943886062 |
| 0.5 | 1.0069299620 | 0.9943654146 |
| 0.75 | 1.0070231755 | 0.9942649615 |
| 1 | 1.0072453039 | 0.9941631693 |

The absolute energy differences between the rules are below $1.03\cdot10^{-12}$. For a unit coefficient direction at the initial clock, the centered difference at $10^{-7}$ for the reoptimized cosine energy gives .39166692556 against .39166692696 from the fixed-trial analytic derivative. The cosine endpoint product divided by $\pi^2$ is .98854972926, predicting a relative metric obstruction near .0057581 for **any** interior labels with the same material upper disk and waist pairing. This numerical prediction still needs an upper enclosure for the two actual energies. The trial fields and derivatives are in archive 16503493292 with SHA-256 a95d4430973f91e4551b493593da4db87b72c76ec98f01ddf8f07acbdacf2351, member `physical-disk-prices.npz` with SHA-256 ac7a64f724edf6f9665bd0a45b24e1cb8cec6e52b30f6a05ca0d7066da07813d.

The calculation motivates moving the actual physical family with the conformal defects active in the solve. No conclusion for a different physical family or a different waist correspondence follows.
