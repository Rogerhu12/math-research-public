# The global material displacement upper bounds of the two returned B11 motions

[Public run 46540549682](https://github.com/Rogerhu12/math-research-public/actions/runs/46540549682) and job 142277774998 completed successfully at 00:04:14 UTC on 2026-12-01, on main head `10ffcd40f6bcc812420dfe84ac8eb24fc01e3e63`. The starting motions were the two actual positive-frame returns from run 46537998369. Five and three combinations, respectively, entered the complete spatial tests. Neither produced an accepted step.

The computed upper bounds hold over **all material labels and times** of each represented path. They use the exact binary stored body, affine and positive-frame coefficients, the global Gaussian and harmonic material estimates, and the fixed lower bound $9/4$ on the true initial diameter. The segment formula includes $\sqrt{(1-u)P_j+uP_{j+1}}$ at each intermediate fraction. [Positive-frame bound, §5](../results/R940B-moving-positive-spatial-frames-on-a-nonaffine-material-motion.md)

| Motion | Directed upper on $\delta_{\rm mat}/D$ | Consequence |
|---|---|---|
| 0 | $10675723072167290278285/37778931862957161709568$ | Strictly below $3/10$, so this entire motion fails the required amplitude. |
| 1 | $52670134849563520787587/75557863725914323419136$ | Above $3/10$, leaving this upper-bound test inconclusive. |

On the separate 224-angle rule, 48,608 spatial labels and 25 sampled times gave labelled rigid-motion lower bounds .09056564817821482 and .27177469733216325 in length units. Finite-label upper values were .09066597777508427 and .27550380270174624. The three-subdivision time Gram envelopes were .05134821037488435 and .05135103931143936. The sampled initial diameter of 10.242913910879034 was retained for the rolling tests. The curvature-radius products reached .9725678949550676 on the lower patch at time 1, coordinates (.41666666666666663, 6.108069566676362), and .9827165083387013 on the upper patch at time 1, coordinates (.5555555555555556, 4.621423043102621). The largest signed-ball defects, less than $7.4\times10^{-15}$ in magnitude, were at duplicate labels on the lower/lower-flat seam. Continuous reach and full spatial metric precision remain open. The first-motion exclusion applies to that motion of the fixed metric.

The run recorded 618,782,205,412 additional exclusive scientific ns. Artifact 15436367946 has 1,333,388 bytes and SHA-256 `f77c96b60753bb1adfe61df23e72f1e184f313f57c1318c5d9acd12023acb90a`.