# Center elimination with one integrated position on the whole material sphere

The four physical mothers and direction controls are exactly those frozen by the R1772 archive table of the source workflow. These differ from the four original mothers used in the global existence result. For each physical word the normalized two remaining metric errors were optimized after exact minimization in its three center-velocity components, adding a small proximal term of weight $.002,.00005,.0005,.000025$ respectively. The meridional speed was scaled on each latitude by its reference root mean square value. The raw director, the initial metric and each set of spatial derivatives all refer to the same physical word.

The center-dependent optimum was differentiated by the stationary equations. A finite-difference directional check at $t=.32$ and independent true endpoint checks preceded the joint Gauss–Newton fit. After updating the five interior time control vectors the code fitted the center correction on an independent material grid, tapered it to zero outside $|x|<7$, and used one clamped cubic meridional spline and one cubic time spline. Integrating from the waist gives physical translations on every latitude, with a fixed translation on the terminal polar regions. The velocity and its taper vanish throughout the two endpoint frames. Independent time tests evaluated spatial derivatives of the resulting single position, so their errors include the effect of the meridional and temporal interpolation.

| Word | Directional Jacobian relative error | Fit iterations | Midpoint max relative $xx$ | Midpoint max mixed | Midpoint sampled max curvature | Largest of three errors at 19 times |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 2.513e-8 | 9 | 0.0036820 | 0.0028204 | 2.30220 | 0.0099002 |
| 1 | 1.133e-6 | 9 | 0.0041110 | 0.0030088 | 2.30333 | 0.0099883 |
| 2 | 1.201e-7 | 11 | 0.0038437 | 0.0028513 | 2.30410 | 0.0094721 |
| 3 | 1.524e-6 | 11 | 0.0039004 | 0.0028317 | 2.29885 | 0.0095907 |

All 76 independent phase checks returned. At the four midpoint tests the physical angular error was below $4.4\,10^{-14}$ and weighted support exceeded $.959$. The largest midpoint meridional errors occurred at $|x|$ between $1.478$ and $1.555$. The highest whole-motion sampled error in each word exceeded $.0094$. The trained RMS objective improved modestly in all four words. No global common metric or continuous quantitative tube is certified by these finite checks.

Original native run 48714417334, trigger `ea277c1d4ebbbc4ad7ed385f769227c83d6ca6b0`, workflow `.github/workflows/larger-6b811939-osc-frozen-metric.yml`. All parental literal source, exact four physical input archives, their digests, and Python 3.12 with NumPy 2.2.6 and SciPy 1.15.3 are fixed in that workflow. The source delta is `scripts/r1784/exact-center-and-continuous-position.json`, restoring `eliminate_center.py`. Each output archive contains `eliminated-center.json` and `eliminated-center.npz`, including the physical coefficients, center nodes and times, the exact represented center corrections and the final shared director controls.

| Word | Original job | Output archive | ZIP bytes | SHA-256 |
| --- | --- | --- | --- | --- |
| 0 | 149745301060 | 16486989372 | 36113 | `b7b0af56b28fb5dba966e4d9e96aaea1943ac910d9557c497be7a7c576932703` |
| 1 | 149745301489 | 16486639697 | 43445 | `c6bd27ae1a5fb0640f9c13a17a41eb1e329aee3c2b841ce82962372cee84fe7a` |
| 2 | 149745301458 | 16487363211 | 64826 | `4c4d30aa06d8890092377bda6b195534fd0f1da29b3fd91aafeee042f38e5396` |
| 3 | 149745301450 | 16488020218 | 73193 | `e51b2e7050c0b61b0f63ac2d6c5139f54d5e5b6f60fa4f54df74f313e94e95e4` |