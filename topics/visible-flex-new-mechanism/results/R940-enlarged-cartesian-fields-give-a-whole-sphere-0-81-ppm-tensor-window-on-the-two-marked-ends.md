# A strict 0.81 ppm common tensor interval on both entire marked spheres

> **Corrected certificate.** The [order-19 primitive and affected-panel retest](./R940-correct-half-turn-enclosures-for-the-end-disks-and-the-full-thick-paths.md) completes the interval proof below. Use its angular constants and retested panels in place of the original even-order half-turn step.

**Proved.** There exist two $C^2$ embedded marked spheres with $D_0<2.98$, both reaches at least $.299$, marked discrepancy greater than $.89981294492$ for both signs of alignment and strictly positive unmarked distance. With $g$ the arithmetic mean of their full first forms, both are strictly within $8.1\cdot10^{-7}$ relative to $g$ everywhere, including the mirrored seam and poles. This pair has different spatial fields from the [one ppm pair](./R940-two-marked-thick-spheres-have-one-full-tensor-strictly-within-one-ppm-on-the-entire-sphere.md). The interpolation and fixed-solution refinement problems remain.

## Construction

Follow steps one and two of the linked proof. Use the last field of step two, before its extra axial solve. Then use [the two-parity enlargement](https://github.com/Rogerhu12/math-research-public/blob/5360d19186231a989716080e8e503696e4295be9/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/5360d19186231a989716080e8e503696e4295be9/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48877975464. Archive 16572431370 SHA-256 9cb1f9900be88b2ba33ca8c9f3538c9902fe57ed43cf66b33e0a9ca9f4723ae0. pair-0.npz SHA-256 c5f688897588f6671af84b0252eb95318e011d0a206b814802acae4d486ca09f, pair-1.npz SHA-256 c31d4cbb9e51caf374215abe98deb959ba3e5ec664656f1b8b78e95fce5d7fbe. It is the **second** new field that defines the maps. Both use the same original marked domain. There are now 55 quintic spans, 41 original-parity coefficients and 19 opposite-parity coefficients per free radial function per coordinate. The boundary variables are identical to those of the one ppm pair. The insertion and padded angular representation followed by 5,840 actual updates are described in [the numerical construction](../notes/R940-the-actual-cartesian-polar-disk-on-the-new-five-frequency-oval-and-its-independent-spectrum.md#enlarging-both-angular-parities-after-the-first-tail-solve).

## Verification

Read the last spatial coefficients as exact binary64 rationals and use the specified decimal profile scales and knots. [The whole-domain verifier](https://github.com/Rogerhu12/math-research-public/blob/2c690724247948eaeba9783dc3f9c107aa61a8b6/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/2c690724247948eaeba9783dc3f9c107aa61a8b6/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48881399553 obtains tube-4096.json SHA-256 eecd1c259e128ef77b0574898d8380ec144d4eb3746ecad9c2e28992299d6d2a, archive 16572649413 SHA-256 a9b7e5280ef710c7f474b0b111b77d1a2576c08e34f0e5eb74ba828adf719df0. It applies the [same interval argument](./R940-two-actual-arclength-end-spheres-have-a-complete-tube-and-a-common-full-tensor-below-135-ppm.md#whole-domain-verifier), with order-12 remainder on each of 4,096 closed angular panels for the half-turn. The two angles are offset by $\pi/2$ at the second end relative to the first. Half-turn symmetry covers the second half, and reflection covers the lower disk. The four independent parts of the cover are

|panel indices, inclusive|accepted leaves|maximum radial depth|unresolved|
|---|---:|---:|---:|
|0 to 1023|192282|5|0|
|1024 to 2047|143397|7|0|
|2048 to 3071|143928|7|0|
|3072 to 4095|191476|5|0|

All 671,083 leaves certify positive definiteness of
$$
 8.1\cdot 10^{-7}(G_0+G_1)\pm(G_0-G_1).
$$
Division by two proves the tensor assertion. The pole divisions use the same regular polar jets. Both focal tests at .299, the nonvanishing area and divided height velocity, and the cylindrical inequality hold simultaneously. The upper pole heights exceed .299 and the entire initial image lies in the open radius 1.49 ball. The [cylindrical criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) therefore proves both whole-surface reach and embedding claims, including the reflected halves.

The moving marks are the same waist antipodes as in the linked proof. The new enclosure of the half-chord difference is $.899812944925384775122497485277634344482842$ with radius less than $6.33\cdot10^{-43}$. This exceeds $.3(2.98)$ and gives the stated marked lower bound. Both waists have positive turn and strict saddle sign on the doubled surface, so [recovery of the mirror oval](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) applies. Its first nonconstant arclength curvature amplitude differs by $.004/1.0477$, excluding congruence on the same pair.