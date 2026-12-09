# Cartesian development at two higher resolutions of the same frozen material

The coefficient file recovered from run 48402228538 was `frozen-material-K-12-N-224.npz`, SHA-256 bdead93bee12fb41fe7c242c0fad9aaf98e5e865dbdd46b9a51dc6658ffeb490. The coefficient refinements retained the identical binary64 material parameter $\beta=0.09176558865438002$. Each started from the immediately preceding saved nonzero polynomial. The implementation integrates the reference height with the modified mass, recovers the mirror-axis horizontal position by radial quadrature from the actual pole, and keeps both mean terms in the angular integrations. For nonintegral total turning it separates the measured turning factor before interpolating the periodic part of the horizontal velocity. It differentiates the resulting angle and position in the radial variable to price the three Gram entries of the actual developed position. [Reconstruction formulas](../notes/2026-12-09-actual-cartesian-reconstruction-of-the-frozen-compact-darboux-field.md) · [Cartesian source](../scripts/r940_reconstruct_the_frozen_compact_Darboux_waist_in_Cartesian_coordinates_without_projecting_the_returns.py) · [Fixed-material driver](../scripts/r940_continue_only_the_actual_frozen_compact_Darboux_waist_to_16_and_20_angular_modes.py)

| Independent quantity | $K=16,N=256$ | $K=20,N=288$ |
|---|---:|---:|
| Developed radial by angular stations, with pole and waist | 793 × 408 | 889 × 504 |
| Largest relative Gram spectral error | $1.0118200\,10^{-9}$ | $2.1361831\,10^{-10}$ |
| Maximum full angular position return | $3.28\,10^{-14}$ | $3.96\,10^{-15}$ |
| Maximum full turning return, radians | $4.75\,10^{-14}$ | $9.07\,10^{-15}$ |
| Maximum normalized radial-jet return | $1.20\,10^{-11}$ | $8.49\,10^{-13}$ |
| Physical Gauss residual, absolute | $8.58\,10^{-7}$ | $1.16\,10^{-7}$ |
| Peak absolute sampled height-Hessian principal curvature | 3.181460 | 3.182227 |
| Conditional reflected paired-chord witness | .03085932 | .03085991 |

The PDE solver's normalized per-mode collocation peaks were $9.7316\,10^{-9}$ and $4.0532\,10^{-6}$. Each exceeded the original $3\,10^{-9}$ stopping criterion. Both final line searches returned no further accepted step. On the exact saved binary coefficients of $K=20$, re-evaluation with a 112-bit-mantissa Chebyshev recurrence and the same binary reference mass gave $5.3296\,10^{-6}$ at mode 20 and $y=0.9743346083$, where the contributing nonlinear term was about $1.8161\,10^9$. The high-mode normalization and cancellation have a large effect on that metric. The independently measured Gauss and Gram quantities in the table use the physical field. The full Fourier and spatial returns above were measured without projecting them to zero. These finite evaluations leave continuous errors, an exactly closed regular realization, the full tube and the macro threshold open.

Run 48410296771, job 148683711072, produced artifact 16338165932, 22,197,349 bytes, SHA-256 139e725bde4e0d090daa302d4e00b1e35cce590ec149734c8fe2a84bf7340df7. Its $K=16$ coefficient member SHA-256 is 9808e44fc26e4a1433f5f3e90f8cdffc582de10449f53b3216166e3f1b285532. Starting only from that member, run 48410831161, job 148685637037, produced artifact 16338970057, 30,172,485 bytes, SHA-256 552f71f9ea26afe40225b5ed8ce5a83ad0b7d73b4ad6965f0d2bf3bf1db93943. The $K=20$ coefficient member SHA-256 is dae7b2fcc62c2c57de093a348361f73a7ddd1df74c34716b9d7f6e1b1311d078. The $889\times504$ position/derivative member SHA-256 is d6d1b5a656141e3f568cdada5d3b1b9b8a94ddb713d0e4f8f42d604716f0e44f.
