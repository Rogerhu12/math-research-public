# R1966. Actual material release between two marked times on one complete polynomial movie

**Numerical result.** All four enlarged solves keep a large endpoint chord change while testing the entire polynomial path. The largest sampled discrepancy in the best section still exceeds 292 ppm. The peak moves well inside the first time interval of the position interpolation nodes. On the largest angular space the cap alone is now under 100 ppm in the numerical time check on the spatial grid, while the shoulder still fails there by nearly three times this amount.

## Change of variables and objective

Start with the final section 2 of [R1962](R1962-double-degree-gram-coupling-of-a-single-closed-film.md) after 36 accepted updates, artifact 16516982302, SHA256 4e70904f057d9b12af4001efb6e7353a60c2277fa7197984f1b381d7bc2cae5e. Its coefficients represent actual positions, including the full disk and both seams. Keep its degree six in time, seven position nodes and thirteen residual nodes. Use the spatial inclusion of R1962 separately on the shoulder and regular disk, recovering the coefficients of the two radial polynomials before including them into the higher spaces. This step enlarges the primary Cartesian space, including the initial shape. The reference in each final audit is that field's own first form at zero.

The residual of the half-distance $m(t)$ between the marked opposite waist labels is now $w(t)(m(t)-1.3335+.667t)$ with $w=.64$ at both ends and $w=\gamma$ elsewhere. In the first two cases even the preferred interior amplitudes have been removed from the objective. Keep the R1962 guards for curvature, weighted support, initial radius and large departure from the seed, using its fixed seed normalization in the solver. For a signed Gram difference $v$ from the variable initial field use $v\sqrt{1+(v/\eta)^2}$ before spatial normalization.

Run 48774191636 at a0fc0104175aeb45d1b239f95cdc7add4fc501eb. Use [the source expansion](../scripts/r1966/source.py) with the same R1962 dependencies and SECTION 0 through 3. The table gives the shoulder degree, last angular harmonic and disk radial count, then shoulder, disk and half-angle grid sizes. All four budgets were accepted in full. The two scaled differential errors at centered step $10^{-8}$ were below $7.0\,10^{-9}$.

| Section | $D,M,K$ | Spatial sizes | $\eta$ | $\gamma$ | Accepted |
|---|---|---|---|---|---|
| 0 | 17,14,6 | 37,19,45 | .00019 | 0 | 96 |
| 1 | 21,18,7 | 43,22,49 | .00022 | 0 | 78 |
| 2 | 23,16,7 | 47,21,45 | .00026 | .003 | 70 |
| 3 | 19,21,8 | 41,23,59 | .00022 | .00005 | 64 |

## Independent time and spatial readback

Evaluate the actual position formula on 119 shoulder and 62 disk radii and 288 angles over the full circle. Use 49 equally spaced times for the direct geometry check. Independently recover the three normalized signed Gram polynomials by a degree-12 cosine transform, with the mixed denominator $\sqrt{E_0G_0}$ and diagonal denominators $E_0,G_0$. For each spatial sample apply the R1962 time extension inequality on the 193 angles $j\pi/192$. In the table the three Gram columns are the sample peaks in ppm. The last two columns include the extension term, with the last restricted to the disk. All numbers are rounded floating-point diagnostics, without directed enclosures of roundoff or extension in space.

| Section | Radial | Mixed | Angular | Time estimate | Disk estimate |
|---|---|---|---|---|---|
| 0 | 300.63 | 254.68 | 297.16 | 301.01 | 297.67 |
| 1 | 244.56 | 229.34 | 300.94 | 301.46 | 199.23 |
| 2 | 246.97 | 240.44 | 292.60 | 293.03 | 184.97 |
| 3 | 258.44 | 233.55 | 293.66 | 294.13 | 97.98 |

| Section | Peak $t$ | Shoulder $x$ | $q$ | $m(0)$ | $m(1)$ | Sampled $2\max \Vert P_0\Vert$ |
|---|---|---|---|---|---|---|
| 0 | .044568 | .611961 | .545415 | 1.3334965 | .6665037 | 3.30727 |
| 1 | .034991 | 1.303538 | 6.130469 | 1.3334983 | .6665017 | 3.30733 |
| 2 | .038060 | 1.261788 | 6.108652 | 1.3334981 | .6665016 | 3.30809 |
| 3 | .034991 | 1.220277 | 3.010693 | 1.3334987 | .6665012 | 3.30695 |

For any two positive diagonal values $A,B$ at one material point, the smallest possible maximum relative error over all common positive target entries is $|A-B|/(A+B)$, attained at $(A+B)/2$ by equalizing the two errors. Consequently, even optimizing the reference a posteriori cannot repair the observed diagonal mismatch if the two measured values are retained. Each section has a diagonal pair with measured ratio difference exceeding .000292 relative to its initial value. This gives over 145 ppm by the two-value test. These finite returns do not exclude a change of the physical path. In particular their motion, diameter and curvature samples alone would not provide a reach or image certificate. This is design of different initial metrics and no fixed-input refinement is claimed.

Uncommitted output archives by section with SHA256

- 16516824886  59351378ea80ba87e859a5a1716bcf3e3df5af3baec748d8a851cfb6c09e0d1a
- 16519977988  6c479e03b43000ad3f525b9788ecd073efb4ffd968f84c205a08b3b70ea2dbf6
- 16518726831  152e70e4c42341c85308d9d125eb06709f58cd872f0bea9296860640bd51b6fe
- 16520466699  31d6cc160e150eefb0b139d1fe311f04000fa5675c00990618a1c360e615e2f3
