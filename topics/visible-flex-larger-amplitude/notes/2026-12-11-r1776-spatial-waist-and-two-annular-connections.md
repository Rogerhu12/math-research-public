# Two-sided space-waist development and full annular connections

The source package in `scripts/r1776/spatial-waist-and-two-connections.json` supplies the literal `nonplanar_belt.py`. Its unchanged dependencies and original per-word physical controls are restored by the historical workflow at commit `ae09fc80f5966fdae805f4cd91ea9485ec7a941f`, file `.github/workflows/larger-6b811939-osc-frozen-metric.yml`. That workflow records all dependency paths, pinned commits, exact source objects and four R1772 input archive IDs and SHA-256 digests. The physical metrics come from these input controls. The published R1736 bounds on a different set of four original mothers are not being transferred to them.

Original run 48711993853 completed all four words, 24 distinct prescribed boundary stages in each word on both sides, 11 fitting times and 18 independent time checks. The source used Python 3.12, NumPy 2.2.6 and SciPy 1.15.3 with one BLAS thread. Each outgoing archive contains the entire JSON return and physical controls NPZ. Run provenance, including the exact frozen base inputs, remains in the historical workflow.

| Word | Job | Output archive | ZIP bytes | SHA-256 |
| --- | --- | --- | --- | --- |
| 0 | 149737310797 | 16486427308 | 18613 | `4776b78182414328d8769cf749269106884cefea5c5bc61611f1a9ee6a915f31` |
| 1 | 149737310445 | 16486074407 | 26083 | `058b69a2607702407f5b470e1d11a1abbe0e5a93b35de7fd03be5c258de766dd` |
| 2 | 149737310735 | 16486786406 | 25691 | `7143fc9fff429bd4335851ef30f55a642fff23e8ad8a78d5907f505e670b155a` |
| 3 | 149737310794 | 16484844903 | 36068 | `074c36be3852a0a7176b130fdc51923b25dd3cb3c21a3cc4fb3ea5fb358e0ea5` |

The inner and outer transition coordinates were $(.10,.27)$ for words 0 and 1 and $(.14,.33)$ for words 2 and 3. The two Cauchy sides used 96 or 128 angular sites and fourth-order meridional evolution. The accumulated positions with their meridional first and second jets define one piecewise quintic position spline. Reconstructed angular tangents and transverse position means were blended with the R1772 surfaces, followed by the weighted geometric median and a fit of the outside annuli. Actual endpoint surfaces bypassed the numerical Cauchy march in the position definition and were also checked by separate boundary marches.

| Word | Midpoint max relative $xx$ error | Midpoint max mixed error | Midpoint max relative $qq$ error | Midpoint inner belt max | Midpoint max principal curvature | Midpoint plane-fit RMS at waist |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 15.43542 | .72046 | 1.07e-13 | 3.30e-13 | 2290.1 | .0149507 |
| 1 | 15.62835 | .70902 | 1.15e-13 | 2.13e-13 | 12207.3 | .00947643 |
| 2 | .74864 | .22954 | 2.86e-11 | 4.85e-13 | 48.042 | .0149507 |
| 3 | .41947 | .11715 | 1.58e-12 | 3.55e-13 | 44.403 | .00947643 |

The three errors divide by $E$, $\sqrt{EG}$ and $G$, respectively. The highest midtime strain occurred at $|x|=.2156$ in every word. The first two words also gave negative support at the midpoint. The maximum sampled inner-belt strain across independent times was below $4.78\,10^{-8}$ in each word. Some separately marched full outer strips had larger residuals near endpoint progress. Neither a finite sampled width nor a sampled tolerance proves continuous all-time attainment.

There is a diagnostic independent of the choice of meridional center velocity on a fixed latitude. Write $F=Y+C(x)$ with the angular mean of $Y$ zero and put $U=Y_x$, $V=Y_q$. Any exact choice of center velocity $P$ would satisfy $V\cdot P=f-U\cdot V$ and $2U\cdot P+k=E-|U|^2$ at every angle, with $k=|P|^2$. Dropping the last nonlinear equality gives a linear necessary system in four unknowns. The original signed residual test compensates the failure of its floating-point test vector to annihilate the matrix using a bound for $P$ under a trial relative error at most $.1$. Its midpoint scores for words 2 and 3 were $.20652$ and $.09478$, both at $|x|=.2808$. These floating-point screens do not supply interval exclusions. They identify the latitude shape itself as a source of difficulty in moving from the accurately developed belt to the outer position.