# A complete continuous small-core support in actual spatial height

The bracketed continuous-circle support gives one complete annular spatial map with bounded curvature and no positive defect in the new finite two-sided normal-ball tests. It does not solve the material-metric problem. Its relative Gram error against the previously used reference clock is $20.6122$ and $22.6885$ on the two new layouts. The original lower rim has small position error but a large angular second-derivative error, and neither radial hard jet has been restored.

[Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47334747981) · [job 145047162938](https://github.com/Rogerhu12/math-research-public/actions/runs/47334747981/job/145047162938) · [artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47334747981/artifacts/15840722517) · [preceding branch diagnosis](2026-12-04-47334206928-the-full-native-rim-passes-self-support-and-dense-bracketing-corrects-two-nonmaximal-branches.md).

## One physical position and its derivatives

The lower contracted center curve uses all 16,384 saved native shoulder positions and normals. The upper curve uses 8,192 evaluations of the actual selected analytic core. Both curves have auxiliary radius $.255$. Periodic quintic interpolation defines the two continuous center curves. At each queried normal, the largest sampled support peak starts a derivative bracket. The search expands the bracket until the derivative has opposite signs, bisects it 45 times, and requires a negative second derivative at the resulting stationary point. The coarse circle grid has 16,384 points.

The compact maximum joins the two support functions with width $.004$; there is no smoothing between two peaks of the same circle. As in the registered continuous-support construction, the same support formula supplies the spatial position and every first and second derivative. Its physical height is inverted by 29 bisections and three Newton corrections. Original angular labels on the two rims are joined by a cubic material interpolation. This procedure does not insert a separate Cartesian interpolant or a correction of the original radial acceleration.

This is a new complete execution after the earlier run stopped at its height-monotonicity guard. The preceding branch diagnosis found two nonmaximal coarse Newton selections and corrected them, but neither was active on its new diagnostic layout. It did not identify the precise failed point of the earlier run. The present result therefore demonstrates that the revised bracketed construction completes on its new layouts; it does not retrospectively attribute that earlier failed point to one of the two diagnosed branches.

## Independent layouts and the old reference clock

The physical radial length used only for this material chart is $L=1.05$. The reference profile is the old quintic Hermite clock with its actual endpoint values and first two derivatives. It has not been selected as a qualified common metric. Both layouts use radial offset $.423$ and different angular offsets.

| Measurement | $59\times173$, angular offset $.437$ | $83\times257$, angular offset $.683$ |
|---|---:|---:|
| Relative Gram error | 20.61213313 | 22.68843077 |
| Minimum normalized metric eigenvalue | 0.02966847 | 0.02945816 |
| Maximum absolute principal curvature | 3.921568627451 | 3.921568627452 |
| Minimum support radius | 0.255 | 0.255 |
| Smallest sampled principal curvature of support | 0.00372165785 | 0.00372161981 |
| Maximum origin radius | 1.1470795831 | 1.1470527562 |
| Maximum contracted-center radius | 0.8920859867 | 0.8920842203 |
| Gaussian curvature range | [0.0026300, 13.292992] | [0.0014320, 13.293275] |

The largest height-inversion residual was $1.286\times10^{-13}$. These quantities refer to the same actual position map. A sampled positive first-form minimum establishes immersion at those points; it is not a uniform certificate on the continuous annulus.

## Actual hard-rim residuals

At 97 fresh original material angles, the Euclidean suprema of the componentwise derivative-vector differences were:

| Rim | $X$ | $N$ | $X_u$ | $X_s$ | $X_{uu}$ |
|---|---:|---:|---:|---:|---:|
| Native shoulder | 6.95203e-8 | 2.20767e-8 | 0.000404419 | 1.40556871 | 20.7277606 |
| Analytic core | 1.11578e-12 | 3.45119e-13 | 2.99625e-9 | 0.175856447 | 9.09771e-6 |

The tiny position differences do not imply full jet agreement. In particular the lower angular second derivative is unresolved. Neither literal original hard collar is present in this finite field. A normal correction or a material-coordinate change cannot silently erase this measured discrepancy; a replacement must define and differentiate its own spatial position.

## Finite signed-normal-ball tests and branches

A fresh $29\times71$ grid used radial offset $.367$ and angular offset $.691$. Its annulus and reflection contained 4,118 points. The two ordered signed-ball maxima at the configured test radius $.25$ (the support radius is $.255$) were $-.0003475277$ and $-.00001524963$. The smallest height of either offset on the upper annulus was $.1741260686$.

A second combined cloud also included the saved true-core samples, the native rim samples and the actual pole, with their reflections. Among its 5,874 points the two signed-ball maxima were $-1.930636\times10^{-6}$ and $-7.588040\times10^{-7}$. The complete retained shoulder interiors were not in that cloud. No continuous reach lower bound follows just from these finite pair tests.

For active lower-circle branches the minimum concavity denominator was $.02094199025$, the smallest recorded separation from the other sampled local peak was $1.96948\times10^{-10}$, and the maximum stationarity residual was $4.11145\times10^{-13}$. The corresponding upper-circle denominator was $.13862232356$ and the stationarity residual was $2.05996\times10^{-13}$. The upper-circle separation field used its no-second-peak sentinel; it is not a quantitative continuous gap. Other unsampled peaks and changes of active branch have not been excluded. The saved definition and these diagnostics do not replace the exact hard-curve or continuous-support certificate.

## Provenance, retained data and cost

The public trigger was 2d385b5cc22a20d092ab2163288a4b35bcb37478. The main worker blob was bbc8bb8801369be8262900e57f33aea863372c77, the bracketed support kernel was 65ddb20f3e79a45736006bab6cf3c76697fb113b, and the small support-jet foundation was 7627aac6a909ce9dfacc79514ba891974580b4e4. Configuration blob: 1313a6fb68699c2f53d362e75d8eb72406dd1b61; workflow blob: 15d7240e4e6b0651bd1e00e673de03d92872235b.

| Saved object | Bytes | SHA-256 |
|---|---:|---|
| Entire artifact ZIP 15840722517 | 1197106 | 9021aece273b11947ebdc7fd669530fe3cb524563af866eecdb761286cf98d49 |
| continuous-rim-support-height-world-0.npz | 1196323 | e7ebbcecd8e8c5c2eaab28755d0a97515b5863216c725470246ac0e2658256c8 |
| summary.json | 3495 | 0006e76ab6b945d17433cce46c3c7d81674de17e18e48768960794b7da34276c |

The definition stores both complete finite curves, original material labels, the radius, chart length, compact smoothing widths and coarse search count. Scientific time was 248900838265 ns; the enclosing Python process including import took 249606889241 ns. Old shoulder developments, world optimizations and softmax-world reads were all zero. These two completed layouts and pair tests are now paid. Further work must address an actual unresolved curve jet, a continuous branch, or the material metric, rather than rerun these measurements.

The geometry is useful as a spatial starting surface. The next independent route may work with its actual first form or an actual angular velocity field; it must preserve the original hard data and explicitly produce the required single common metric and its refinement.
