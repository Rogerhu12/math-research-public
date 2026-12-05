# The widened-shoulder two-jet error lies at the shifted transition and decreases under periodic frame reconstruction

Official run 47482633014, job 145556894823, read the previously saved 4096- and 8192-angle Gauss--Codazzi states at all 18 radial stations of each newly widened shoulder. It evaluated the material labels, the turning-frame equations, the derivatives of the spatial positions, and two periodic reconstructions. No evolution or bridge fit was repeated.

At the terminal mouth $s=.50$, the largest discrepancies of the directly differentiated $X_{uu}$ between the two resolutions were 32.0086 and 32.3545 for $\beta=.165,.33$. They occurred at turning angles 1.28701 and 4.92561, away from the periodic seam and near the shifted transitions of the known waist window. The material angles at common turning knots differed by at most $2.67\times10^{-15}$ and $1.78\times10^{-15}$. The mean angular sources for position, velocity, and acceleration were below $2\times10^{-16}$ in each Cartesian component. Neither a material shift nor a large closure residual accounts for the observed error.

| Maximum terminal discrepancy | $\beta=.165$ | $\beta=.33$ |
|---|---:|---:|
| Raw position, 4096 versus 8192 | $6.41\times10^{-6}$ | $5.93\times10^{-6}$ |
| Raw $X_{uu}$, 4096 versus 8192 | 32.0086 | 32.3545 |
| Frame-model $X_{uu}$, 4096 versus 8192 | .005047 | .006557 |
| Largest of the $T,e,N$ field discrepancies | $3.32\times10^{-5}$ | $3.17\times10^{-5}$ |
| Raw $X_{uu}$ versus the same 4096-frame prediction | 31.7308 | 32.4572 |
| Raw $X_{uu}$ versus the same 8192-frame prediction | 2.23280 | 2.31010 |
| Single-primitive $X_{uu}$ versus the same 4096-frame prediction | .55638 | .64718 |
| Single-primitive $X_{uu}$ versus the same 8192-frame prediction | .010960 | .013305 |
| Double-primitive $X_{uu}$ versus the same 8192-frame prediction | .010952 | .013256 |

The single reconstruction integrates $P\rho e$ in the native turning angle and restores the measured mean position. Its two radial derivatives use the actual frame equations and the stored evolution for $m_s$. The double reconstruction first integrates the angular frame acceleration, and then integrates the tangent. Both calculations here still form the composite product on the native grid and evaluate two angular derivatives of a trigonometric interpolant. Their remaining error is concentrated above frequency 1024. On the fine grid, using the ideal continuous product formula for the double primitive instead differs from the differentiated interpolant by .010952 and .013256. The $z$-component of the measured frame-acceleration mean is only $-6.19\times10^{-11}$ and $2.02\times10^{-12}$. The observed residual is consistent with insufficient resolution of the products near the sharp angular transitions. The clean frame-model values are diagnostics until they are realized as derivatives of one Cartesian field. The [original-material primitive](../results/R939-two-periodic-integrals-in-original-material-arclength-recover-one-complete-cartesian-shoulder-from-the-angular-acceleration-of-its-spatial-frame.md) gives a different finite reconstruction in which the angular second derivative is exactly the interpolated acceleration minus its mean.

The differences of the two diagonal state components at the terminal mouth were .003672/.001774 and .003602/.001223. The fine geometric model is not an interval enclosure of the analytic donor. The computation isolates a reconstruction error and does not infer large true principal curvature of either exact hard shoulder. [Earlier full surfaces](../notes/2026-12-05-47481342636-three-complete-polar-surfaces-on-one-metric-with-genuinely-different-waists.md)

The archive is `15917401986`, 93603388 bytes, SHA-256 `3d20bc785655b1db8fbf0aff7abe920b665fb86f3e62a515b546b87810b8e363`. It retains all 72 new station reconstructions, the raw-versus-frame and cross-resolution comparisons, angle locations, and frequency-band summaries. The two finest terminal field SHA-256 hashes are `dd2722d8f0224e9f8349381106d3a7cc5e963a23ec737f5b7a82946407e2f728` and `cbbc2f22e7f523798af9e8e8f0e3ee2ca00a7f799cf32b7ea66abf9f58e90289`. The official source blob is `e93035546790e00b17f1eec45af80eb4ee59facf`, input SHA-256 `1d59cb5ab203e984135114ef138f9b3b32653a0662f25ae03ea347d6d2e23229`, and trigger `25d28956daf8515d42687b32aa8ace04160a06b5`. Scientific time was 5.496 seconds. [Official calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/47482633014)
