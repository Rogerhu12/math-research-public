# Long shoulders after the spatial material waist

These four tests use the actual frozen R1772 cases. The distinct global embedding theorem in the accompanying result applies to the four original R1736 mothers.

The horizontal tangent angle is taken from the fitted plane projection, with its turning density regularized to be strictly positive. The vertical inclination is specified by setting its tangent to a third harmonic of the horizontal tangent angle, of amplitude $.052\sin^4(\pi t)$ or $.040\sin^4(\pi t)$. With the tangent angle as spherical-indicatrix parameter the derivative of its material turning density cancels from torsion divided by curvature. Each accepted boundary march develops the real position at both outgoing rims. Subtract the outer reference position and take this difference and its first two meridional derivatives there. Extend the three jets across widths $1.26,1.68,1.48,2.00$ with the quintic endpoint cardinal polynomials. The inner widths were $.10,.10,.14,.14$. The outer direction and center corrections come from this same position extension. The geometric median restores the angular speed and the outer directions are fitted collectively. All true endpoint positions were independently recovered within $1.2\,10^{-15}$ on the calibration grid.

| Word | Midpoint max $xx$ | Midpoint max mixed | Midpoint max $qq$ | Midpoint max sampled curvature | Midpoint inner belt max Gram | Midpoint center screen | Independent phases with failed boundary stage |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | .079388 | .040758 | 1.66e-7 | 4.314 | 2.86e-6 | .021020 | 4 of 18 |
| 1 | .040474 | .031760 | 1.17e-7 | 3.196 | 1.37e-6 | .014657 | 4 of 18 |
| 2 | .041037 | .034848 | 4.52e-6 | 7.351 | 2.71e-7 | .017882 | 5 of 18 |
| 3 | .037090 | .032315 | 4.90e-6 | 4.448 | 2.17e-7 | .013848 | 5 of 18 |

The fixed reference and component normalization are as in R1776. The finite Fourier reconstruction gives nonzero sampled angular errors. The continuous median director formula prescribes the speed. All four midtime waists have nonzero plane-fit RMS, from $.00766$ to $.01000$. At some other phases the fitted pre-regularization planar curve had negative turning. For example word 2 at $t=.23$ had unregularized minimum $-.10365$ and regularized minimum $.0001534$. The latter was already below the finite boundary march's $.0005$ angular-shape cutoff. Each producer attempted 24 boundary stages. Six stages were rejected in each coarse word and seven in each fine word. The excluded independent times were retained as explicit failed rows. The remaining dependent times received nine or twelve joint optimization iterations. The four inputs miss the requested full-time tolerance.

Original run 48713329101 used commit `d184f6ee047d52198dbcb2edd6877023eba1d3d8`, workflow `.github/workflows/larger-6b811939-osc-frozen-metric.yml`. This pins all shared source and input archive objects, Python 3.12, NumPy 2.2.6 and SciPy 1.15.3. The incremental source is `scripts/r1780/transport-shoulder-source.json`, restoring `transport_shoulder.py`. Each archive contains `transport-shoulder.json` and `transport-shoulder.npz` with the fixed mother, source controls, final clock, checks and failures.

| Word | Original job | Output archive | ZIP bytes | SHA-256 |
| --- | --- | --- | --- | --- |
| 0 | 149741744837 | 16486553509 | 13979 | `bdeceebf292148d155dc43b6deecf0c6a76a5899fb8b4a0bd81e892c09f8c7d8` |
| 1 | 149741744879 | 16487047029 | 21419 | `92899825d020e97a56453e53e7084d3f206538ccd5c701bd564cb5728354e74f` |
| 2 | 149741744759 | 16486856318 | 18297 | `3b489a3877ff5c81fc6d922c415f02a121b79c1bb3908ae1c9690fff7e308e93` |
| 3 | 149741744871 | 16487032385 | 28699 | `0c1751257ebd17b0f2d91001f4664fea7bc8d9c067cefc7a748201ed59fe21f7` |